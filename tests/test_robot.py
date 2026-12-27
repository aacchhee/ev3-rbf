"""Exercise the actual user image and inspect the live wire protocol offline."""

from contextlib import redirect_stderr, redirect_stdout
from hashlib import sha256
from io import StringIO
import signal
import struct
import unittest
from unittest.mock import Mock, patch

import ev3_dc as ev

from lesson import lesson, main
from robot import Robot
from runner import start_once
from vm_trace import trace


IDLE = b"\x40"
RUNNING = b"\x10"
STOPPED = IDLE + bytes(7)
QUIET = IDLE + bytes(3)
ACTIVE = RUNNING + b"\x01\0\0\x49\x01\0\0"
PATH = "../prjs/PyRBF/Lesson.rbf"
# Independent wire expectation. Both forward offsets must land past PROGRAM_STOP.
GUARDED_STOP = bytes.fromhex(
    "30 00 61  0c 16 01 60 "           # clear signature, query user slot
    "70 60 10 83 11 00 00 00 "        # skip 17 bytes unless running
    "7f 01 00 00 01 61 "              # read the signature only
    "70 61 81 49 83 02 00 00 00 "     # skip 2 bytes unless signature is 73
    "02 01"                           # stop user slot
)
ACK = b"\x10\x49"


def fake_brick(*responses):
    fs = Mock(spec=ev.FileSystem)
    fs.protocol = ev.BLUETOOTH
    fs._physical_ev3 = Mock()
    fs._physical_ev3._socket.gettimeout.return_value = 5
    fs.list_dir.return_value = (("PyRBF",), ())
    fs.read_file.side_effect = lambda path: fs.write_file.call_args.args[1]
    fs.send_direct_cmd.side_effect = responses
    return fs


def run_both(robot, *, mask=0, **hardware):
    image = robot.compile()
    result = bytearray(4)
    events = trace(image, reply=result, mask=mask, **hardware)
    fs = fake_brick(IDLE, QUIET if mask else IDLE, RUNNING, ACTIVE,
                    RUNNING + b"\x01\0\0" + result, STOPPED, QUIET)
    robot.run_live(fs, allow_motion=True)
    fs.write_file.assert_called_once_with(PATH, image, check=False)
    fs.read_file.assert_called_once_with(PATH)
    return events, fs


@patch("runner.time.sleep")
class SameLesson(unittest.TestCase):
    def test_live_and_saved_chime(self, _sleep):
        robot = lesson()
        self.assertEqual(sha256(robot.compile()).hexdigest(),
                         "2b1cdc81fa8009c03c64d2a5ca385a6f59d9f777d1937d755c8017d38bf22499")
        events, fs = run_both(robot)
        self.assertEqual(events, [
            ("tone", 20, 523, 150), ("wait", 100), ("tone", 20, 784, 250), ("wait", 800)
        ])
        requests = fs.send_direct_cmd.call_args_list
        self.assertTrue(all(c.kwargs["sync_mode"] == ev.SYNC for c in requests))
        self.assertEqual([c.kwargs["global_mem"] for c in requests], [1, 1, 1, 8, 8, 8])
        self.assertEqual(requests[2].kwargs["local_mem"], 8)
        self.assertIn(PATH.encode() + b"\0", requests[2].args[0])
        self.assertEqual(requests[2].args[0].count(b"\x03\x01\x40\x44\x00"), 1)
        for request in requests[3:]:
            self.assertTrue(request.args[0].endswith(b"\x3a\x00\x64\x7f\x01\x00\x00\x04\x64"))

    def test_consecutive_drives_live_and_saved(self, _sleep):
        for ports, mask, indexes in [("BC", 6, (1, 2)), ("AD", 9, (0, 3))]:
            robot = Robot(ports)
            robot.drive(0.5)
            robot.drive(0.5, speed=-20)
            events, fs = run_both(robot, mask=mask)
            self.assertEqual([e for e in events if e[0] == "sync"], [
                ("sync", 0, mask, v, 0, 500, 1) for v in (25, -20)])
            self.assertEqual(events[-2], ("stop", 0, mask, 0))
            commands = [c.args[0] for c in fs.send_direct_cmd.call_args_list]
            checks = [c for c in commands if ev.opOutput_Read in c]
            self.assertEqual(len(checks), 2)
            for ops in checks:
                self.assertIn(bytes([0xA9, 0, mask]), ops)
                for index in indexes:
                    self.assertIn(bytes([0xA8, 0, index]), ops)

    def test_touch_boundary_and_poll_budget(self, _sleep):
        robot = Robot()
        robot.wait_for_touch(port=4, timeout=0.25)
        robot.drive(2, speed=-25)
        for kind in (ev.EV3_TOUCH, ev.NXT_TOUCH):
            events, _ = run_both(robot, mask=6, sensor=kind, sensor_port=4,
                                 samples=[100, 49, 50])
            self.assertEqual(events[:3], [("wait", 100)] * 3)
            self.assertEqual(events[3], ("sync", 0, 6, -25, 0, 2000, 1))
        for samples in ([50, 50, 50], [-128, 50, 50], [49, 101, 49], [0, 0, 0, 50]):
            events = trace(robot.compile(), sensor_port=4, samples=samples)
            self.assertEqual(events.count(("wait", 100)), 3)
            self.assertNotIn("sync", [e[0] for e in events])
            self.assertIn(("text", "Touch timeout on 4"), events)

    def test_distinct_faults_skip_remaining_actions(self, _sleep):
        robot = Robot()
        robot.wait_for_touch(timeout=0.3)
        robot.drive(1)
        robot.beep(1000)
        for hardware, step, message in [
            (dict(sensor=126), 1, "No touch on port 1"),
            (dict(sensor=[16, 126]), 1, "No touch on port 1"),
            (dict(samples=[100] * 3), 1, "Touch timeout on 1"),
            (dict(b=126), 2, "No motor on B"),
            (dict(c=8), 2, "Motor types differ"),
            (dict(lost=18), 2, "Lost motor on C"),
            (dict(busy_ticks=500), 2, "Drive deadline"),
        ]:
            hardware.setdefault("samples", [0, 100])
            events = trace(robot.compile(), **hardware)
            self.assertEqual(events[-4:], [("stop", 0, 6, 0), ("text", message),
                                           ("tone", 20, 262, 400), ("wait", 2000)])
            self.assertNotIn(("tone", 20, 1000, 150), events)
            with self.assertRaisesRegex(RuntimeError, f"step {step}: {message}"):
                run_both(robot, mask=6, **hardware)

    def test_encoder_loss_with_stale_motor_types(self, _sleep):
        robot = Robot()
        robot.beep()
        robot.drive(3, speed=15)
        robot.beep(1000)
        for index, name in [(1, "B"), (2, "C")]:
            for disconnected in (True, False):
                with self.subTest(port=name, disconnected=disconnected):
                    # V1.09E kept reporting two large motors until after release.
                    # The bad encoder stops at 600 ms, the other keeps turning.
                    def counts(i, ms):
                        return 137 + (min(ms, 600) if i == index else ms)

                    hardware = dict(busy_ticks=149, counts=counts,
                                    lost_after_stop=16 + index if disconnected else None)
                    result = bytearray(4)
                    events = trace(robot.compile(), reply=result, **hardware)
                    message = ("Lost motor" if disconnected else "No rotation") + " on " + name
                    self.assertEqual(list(result), [73, 2, index + 1, 4 if disconnected else 10])
                    self.assertEqual(events[2:], [("wait", 20)] * 43 + [
                        ("stop", 0, 6, 0)] + [("wait", 50)] * (2 if disconnected else 10) + [
                        ("text", message), ("tone", 20, 262, 400), ("wait", 2000)])
                    with self.assertRaisesRegex(RuntimeError, f"step 2: {message}"):
                        run_both(robot, mask=6, **hardware)

    def test_rotation_deadline_checks_final_poll_and_rechecks_both_ports(self, _sleep):
        robot = Robot("DA")
        robot.drive(1, speed=-15)
        # Both encoders freeze. Even if D is checked first, A is the lost port.
        with self.assertRaisesRegex(RuntimeError, "step 1: Lost motor on A"):
            run_both(robot, mask=9, counts=lambda i, ms: -42, busy_ticks=9,
                     clock_step=5, lost_after_stop=16)
        events = trace(robot.compile(), mask=9, counts=lambda i, ms: 0, busy_ticks=9,
                       clock_step=5)
        self.assertEqual(events[1:12], [("wait", 20)] * 10 + [("stop", 0, 9, 0)])
        self.assertEqual(events[-3], ("text", "No rotation on D"))

    def test_intermittent_reverse_rotation_and_fresh_baselines(self, _sleep):
        robot = Robot()
        robot.drive(1, speed=-10)
        robot.wait(1)
        robot.drive(0.1)
        # Each encoder advances at least once per 240 ms. A long gap between
        # drives must not count against the second drive's rotation window.
        events, _ = run_both(robot, mask=6, busy_ticks=49,
                             counts=lambda i, ms: -(min(ms, 1000) + i * 40) // 240)
        self.assertEqual(events[-2:], [("stop", 0, 6, 0), ("wait", 800)])

    def test_reflection_waits_for_settled_mode_and_strict_threshold(self, _sleep):
        robot = Robot()
        robot.wait_for_reflection(below=35, timeout=0.6)
        robot.beep(880)
        self.assertIn("reflected light below 35% on 3", robot.steps()[0])
        events, _ = run_both(robot, sensor=29, sensor_port=3, modes=[2, 0],
                             settling=[1, 0], samples=[0, 0, -128, 101, 35, 34])
        self.assertEqual(events, [("wait", 100)] * 6 + [
            ("tone", 20, 880, 150), ("wait", 800)])

    def test_reflection_faults_do_not_trigger_next_action(self, _sleep):
        robot = Robot()
        robot.wait_for_reflection(port=2, below=25, timeout=0.2)
        robot.beep()
        for kind, message in [(16, "No color on port 2"), (29, "Light timeout on 2")]:
            with self.assertRaisesRegex(RuntimeError, message):
                run_both(robot, sensor=kind, sensor_port=2, samples=[25, 100])
            events = trace(robot.compile(), sensor=kind, sensor_port=2, samples=[25, 100])
            self.assertIn(("text", message), events)
            self.assertNotIn(("tone", 20, 440, 150), events)
        for value in (0, 101, True, 0.5):
            with self.assertRaises(ValueError):
                robot.wait_for_reflection(below=value)

    def test_preflight_and_busy(self, _sleep):
        robot = Robot()
        robot.drive(2)
        for value in [False, 1, "yes"]:
            fs = fake_brick()
            with self.assertRaises(PermissionError):
                robot.run_live(fs, allow_motion=value)
            self.assertFalse(fs.mock_calls)
        # A running program that is not one of our lessons is only looked at.
        for replies in [(RUNNING, RUNNING + bytes(7)), (IDLE, RUNNING + bytes(3)), (IDLE, IDLE + b"\1\0\0")]:
            fs = fake_brick(*replies)
            with self.assertRaisesRegex(RuntimeError, "active|busy"):
                robot.run_live(fs, allow_motion=True)
            self.assertEqual(fs.send_direct_cmd.call_count, len(replies))

    def test_both_speed_signs_settle_or_time_out(self, _sleep):
        robot = Robot()
        robot.drive(1)
        for speeds in [b"\x06\0", b"\0\xfa"]:
            moving = IDLE + b"\0" + speeds
            with patch("runner.time.monotonic", side_effect=[0, 0, 0.51]):
                fs = fake_brick(IDLE, moving)
                with self.assertRaisesRegex(RuntimeError, "still moving"):
                    robot.run_live(fs, allow_motion=True)
            fs = fake_brick(IDLE, moving, QUIET, RUNNING, ACTIVE[:-1] + b"\1", STOPPED, QUIET)
            robot.run_live(fs, allow_motion=True)

    def test_never_launch_after_failed_transfer(self, _sleep):
        for failure in [b"partial", TimeoutError()]:
            fs = fake_brick(IDLE)
            fs.read_file.side_effect = [failure]
            with self.assertRaises(OSError):
                lesson().run_live(fs)
            fs.send_direct_cmd.assert_called_once()
        fs = fake_brick(IDLE)
        fs.write_file.side_effect = TimeoutError()
        with self.assertRaises(TimeoutError):
            lesson().run_live(fs)
        fs.send_direct_cmd.assert_called_once()

    def test_no_retry_or_stop_on_failed_transport(self, _sleep):
        for failure in [TimeoutError(), KeyboardInterrupt(), b"", b"\x01\x00"]:
            for before in [(), (RUNNING,), (RUNNING, ACTIVE)]:
                fs = fake_brick(IDLE, IDLE, *before, failure)
                with self.assertRaises((TimeoutError, RuntimeError)):
                    lesson().run_live(fs)
                self.assertEqual(fs.send_direct_cmd.call_count, 3 + len(before))

    def test_stopped_without_marker_never_means_success(self, _sleep):
        for before in [(), (ACTIVE,), (STOPPED[:-1] + b"\x01",)]:
            fs = fake_brick(IDLE, IDLE, RUNNING, *before, STOPPED)
            with self.assertRaisesRegex(RuntimeError, "unconfirmed"):
                lesson().run_live(fs)

    def test_launch_checks_loaded_size_before_start(self, _sleep):
        fs = fake_brick(b"\0")
        with self.assertRaisesRegex(RuntimeError, "launch unconfirmed"):
            start_once(fs, PATH, 779)
        # JR_NEQ32 length, 779, +9 must skip both START and GET_STATUS.
        self.assertTrue(fs.send_direct_cmd.call_args.args[0].endswith(bytes.fromhex(
            "72 40 82 0b 03 83 09 00 00 00 03 01 40 44 00 0c 16 01 60")))
        fs.send_direct_cmd.assert_called_once()

    def test_cancel_before_dispatch_never_sends_start(self, _sleep):
        fs = fake_brick()
        with self.assertRaisesRegex(RuntimeError, "cancelled before launch"):
            start_once(fs, PATH, 779, cancelled=lambda: True)
        fs.send_direct_cmd.assert_not_called()

    def test_late_interrupt_breaks_loop_without_another_start_or_stop(self, _sleep):
        robot = Robot()
        robot.drive(1)
        fs = fake_brick()
        previous = signal.getsignal(signal.SIGINT)
        replies = iter([IDLE, QUIET, RUNNING, ACTIVE[:-1] + b"\1", STOPPED, QUIET] * 2)

        def exchange(*args, **kwargs):
            if fs.send_direct_cmd.call_count == 6:  # final idle reply of the first run
                signal.getsignal(signal.SIGINT)(signal.SIGINT, None)
            return next(replies)

        fs.send_direct_cmd.side_effect = exchange
        with self.assertRaises(KeyboardInterrupt):
            for _ in range(2):
                robot.run_live(fs, allow_motion=True)
        self.assertIs(signal.getsignal(signal.SIGINT), previous)
        commands = [c.args[0] for c in fs.send_direct_cmd.call_args_list]
        self.assertEqual(len(commands), 6)
        self.assertEqual(sum(PATH.encode() in cmd for cmd in commands), 1)
        self.assertNotIn(GUARDED_STOP, commands)

    def test_late_interrupt_preserves_transport_error(self, _sleep):
        fs = fake_brick()
        replies = iter([IDLE, QUIET, RUNNING, ACTIVE[:-1] + b"\1", STOPPED])

        def exchange(*args, **kwargs):
            if fs.send_direct_cmd.call_count == 6:
                signal.getsignal(signal.SIGINT)(signal.SIGINT, None)
                raise TimeoutError("link lost")
            return next(replies)

        fs.send_direct_cmd.side_effect = exchange
        robot = Robot()
        robot.drive(1)
        with self.assertRaisesRegex(TimeoutError, "link lost"):
            robot.run_live(fs, allow_motion=True)
        self.assertEqual(fs.send_direct_cmd.call_count, 6)

    def test_reject_unbounded_bluetooth_before_upload(self, _sleep):
        for timeout in (None, 0, float("inf")):
            fs = fake_brick()
            fs._physical_ev3._socket.gettimeout.return_value = timeout
            with self.assertRaisesRegex(ValueError, "finite Bluetooth timeout"):
                lesson().run_live(fs)
            fs.send_direct_cmd.assert_not_called()
            fs.write_file.assert_not_called()

    def test_cancel_requests_one_guarded_stop_and_checks_idle(self, sleep):
        sleep.side_effect = KeyboardInterrupt
        fs = fake_brick(IDLE, IDLE, RUNNING, ACTIVE, ACK, IDLE)
        with self.assertRaisesRegex(RuntimeError, "cancelled"):
            lesson().run_live(fs)
        calls = fs.send_direct_cmd.call_args_list
        self.assertEqual(calls[-2].args[0], GUARDED_STOP)
        self.assertEqual(calls[-1].args[0], b"\x0c\x16\x01\x60")

    def test_multiple_ctrl_c_during_launch_monitor_stop_and_confirmation(self, _sleep):
        for presses in ((3,), (3, 3), (4,), (4, 4), (4, 5), (4, 6), (4, 5, 6)):
            with self.subTest(presses=presses):
                fs = fake_brick()
                robot = Robot()
                robot.drive(3)
                responses = iter([IDLE, QUIET, RUNNING] +
                                 ([ACTIVE] if presses[0] == 4 else []) + [ACK, QUIET])
                previous = signal.getsignal(signal.SIGINT)

                def exchange(*args, **kwargs):
                    for _ in range(presses.count(fs.send_direct_cmd.call_count)):
                        signal.getsignal(signal.SIGINT)(signal.SIGINT, None)
                    return next(responses)

                fs.send_direct_cmd.side_effect = exchange
                with self.assertRaisesRegex(RuntimeError, "cancelled. User slot now idle"):
                    robot.run_live(fs, allow_motion=True)
                self.assertIs(signal.getsignal(signal.SIGINT), previous)
                ops = [c.args[0] for c in fs.send_direct_cmd.call_args_list]
                self.assertEqual(ops.count(GUARDED_STOP), 1)
                self.assertEqual(ops[-2], GUARDED_STOP)
                self.assertEqual(ops[-1], ops[1])
                self.assertEqual(sum(PATH.encode() in cmd for cmd in ops), 1)
                _sleep.assert_not_called()

    def test_cancel_polls_after_slot_stops_without_reissuing_stop(self, sleep):
        robot = Robot("AD")
        robot.drive(3)
        busy = bytes([64, 1, 0, 0])
        moving = bytes([64, 0, 6, 251])
        for residual, final, expected_ms, message in [
            (moving, QUIET, 800, "User slot now idle"),
            (busy, QUIET, 800, "User slot now idle"),
            (moving, moving, 2000, "User slot stopped.*motion.*A 6%.*D -5%"),
            (busy, busy, 2000, "User slot stopped.*still busy.*A 0%.*D 0%"),
            (busy, RUNNING + bytes(3), 50, "Stop unconfirmed"),
            (moving, TimeoutError(), 50, "Stop unconfirmed"),
        ]:
            with self.subTest(residual=residual, final=final):
                elapsed = 0
                fs = fake_brick()
                responses = iter([IDLE, QUIET, RUNNING, ACTIVE, ACK])

                def exchange(*args, **kwargs):
                    if fs.send_direct_cmd.call_count <= 5:
                        return next(responses)
                    if elapsed < expected_ms:
                        return residual
                    if isinstance(final, Exception):
                        raise final
                    return final

                def advance(seconds):
                    nonlocal elapsed
                    if fs.send_direct_cmd.call_count == 4:
                        raise KeyboardInterrupt
                    elapsed += round(seconds * 1000)
                    if elapsed > 2100:
                        raise AssertionError("unbounded idle check")

                fs.send_direct_cmd.side_effect = exchange
                sleep.side_effect = advance
                with patch("runner.time.monotonic", side_effect=lambda: elapsed / 1000):
                    with self.assertRaisesRegex(RuntimeError, message):
                        robot.run_live(fs, allow_motion=True)
                self.assertEqual(elapsed, expected_ms)
                ops = [c.args[0] for c in fs.send_direct_cmd.call_args_list]
                self.assertEqual(ops.count(GUARDED_STOP), 1)
                self.assertEqual(ops[5:], [ops[1]] * (expected_ms // 50 + 1))

    def test_cancel_startup_and_unrecognized_slot(self, sleep):
        # A zero signature at startup skipped the opcode. Recheck once.
        sleep.side_effect = [KeyboardInterrupt, None]
        fs = fake_brick(IDLE, IDLE, RUNNING, ACTIVE, RUNNING + b"\0", ACK, IDLE)
        with self.assertRaisesRegex(RuntimeError, "cancelled. User slot now idle"):
            lesson().run_live(fs)
        self.assertEqual([c.args[0] for c in fs.send_direct_cmd.call_args_list[4:6]],
                         [GUARDED_STOP, GUARDED_STOP])
        sleep.side_effect = KeyboardInterrupt
        fs = fake_brick(IDLE, IDLE, RUNNING, ACTIVE, RUNNING + b"\x5a")
        with self.assertRaisesRegex(RuntimeError, "Stop unconfirmed"):
            lesson().run_live(fs)
        self.assertEqual(fs.send_direct_cmd.call_count, 5)
        self.assertEqual(fs.send_direct_cmd.call_args.args[0], GUARDED_STOP)

    def test_stop_failure_or_failed_confirmation_has_no_retry(self, sleep):
        sleep.side_effect = KeyboardInterrupt
        previous = signal.getsignal(signal.SIGINT)
        for replies in [(TimeoutError(),), (b"",), (ACK, TimeoutError()), (ACK, RUNNING)]:
            fs = fake_brick(IDLE, IDLE, RUNNING, ACTIVE, *replies)
            with self.assertRaisesRegex(RuntimeError, "Stop unconfirmed"):
                lesson().run_live(fs)
            self.assertEqual(fs.send_direct_cmd.call_count, 4 + len(replies))
            self.assertEqual(fs.send_direct_cmd.call_args_list[4].args[0], GUARDED_STOP)
            self.assertIs(signal.getsignal(signal.SIGINT), previous)

    def test_custom_signal_handler_is_preserved(self, _sleep):
        with patch("runner.signal.getsignal", return_value=object()), \
                patch("runner.signal.signal") as install:
            run_both(lesson())
        install.assert_not_called()

    def test_invalid_running_result_requests_guarded_stop(self, _sleep):
        for code in (1, 127, 2):  # premature DONE, unknown code, missing motor with port 0
            fs = fake_brick(IDLE, IDLE, RUNNING, ACTIVE[:-1] + bytes([code]), ACK, IDLE)
            with self.assertRaisesRegex(RuntimeError, "(invalid|unknown).*User slot now idle"):
                lesson().run_live(fs)
            self.assertEqual(fs.send_direct_cmd.call_args_list[-2].args[0], GUARDED_STOP)
        fs = fake_brick(IDLE, IDLE, RUNNING, b"\x40\x02" + bytes(6))
        with self.assertRaisesRegex(RuntimeError, "program failed"):
            lesson().run_live(fs)
        self.assertEqual(fs.send_direct_cmd.call_count, 4)

    def test_deadline_depends_on_lesson(self, _sleep):
        robot = Robot()
        robot.wait(10)
        with patch("runner.time.monotonic", side_effect=[0, 0, 0, 8, 30, 31]):
            fs = fake_brick(IDLE, IDLE, RUNNING, ACTIVE, ACTIVE, ACK, IDLE)
            with self.assertRaisesRegex(TimeoutError, "deadline"):
                robot.run_live(fs)
        self.assertEqual(fs.send_direct_cmd.call_args_list[-2].args[0], GUARDED_STOP)


class Recording(unittest.TestCase):
    def test_mixed_lesson_reuses_locals_and_budgets_one_final_brake_or_recheck(self):
        robot = Robot()
        for _ in range(25):
            robot.drive(1)
            robot.wait_for_touch(timeout=0.25)
            robot.wait_for_reflection(below=30, timeout=0.3)
            robot.beep()
        self.assertLessEqual(struct.unpack_from("<I", robot.compile(), 24)[0], 28)
        with patch("robot.run_lesson") as run:
            robot.run_live(fake_brick(), allow_motion=True)
        self.assertEqual(run.call_args.args[-1], 25 * (1500 + 300 + 300 + 150) + 500)

    def test_touch_after_diagnostics(self):
        robot = Robot()
        robot.wait_for_touch(4, timeout=0.25)
        self.assertEqual(sha256(robot.compile()).hexdigest(),
                         "5445e917e2b065a75653dc2110e618c96982e0a9fbe257d29d125f953b83a7d5")

    def test_step_limit_and_preview(self):
        robot = lesson()
        self.assertEqual(robot.steps()[1], "2. Wait 0.1 s")
        with self.assertRaisesRegex(ValueError, "100 steps"):
            for _ in range(101):
                robot.beep()
        self.assertEqual(len(robot.steps()), 100)

    def test_short_drive_warning_uses_recorded_duration(self):
        robot = Robot("AD")
        robot.drive(0.2)
        robot.drive(0.299, speed=-15)
        robot.drive(0.2999)  # rounds to 300 ms
        robot.drive(0.3)
        robot.wait(0.1)
        robot.beep()
        image = robot.compile()
        warning = ". Short drive. A stalled or disconnected motor may go undetected."
        self.assertEqual(robot.steps(), [
            "1. Drive AD at 25% for 0.2 s" + warning,
            "2. Drive AD at -15% for 0.299 s" + warning,
            "3. Drive AD at 25% for 0.3 s",
            "4. Drive AD at 25% for 0.3 s",
            "5. Wait 0.1 s",
            "6. Beep 440 Hz at 20% for 0.15 s",
            "Maximum driving time: 1.099 s (up to 4 drives)",
        ])
        self.assertEqual(robot.compile(), image)

    def test_live_preview_warns_for_each_repeated_short_drive(self):
        robot = Robot()
        for _ in range(20):
            robot.drive(0.24)
        with patch("sys.argv", ["lesson.py", "--live", "001122334455", "--drive"]), \
                patch("lesson.lesson", return_value=robot), patch("lesson.ev.FileSystem"), \
                patch("lesson.socket.setdefaulttimeout"), patch("robot.run_lesson") as run, \
                redirect_stdout(StringIO()) as out:
            main()
        self.assertEqual(out.getvalue().count("Short drive."), 20)
        self.assertEqual(out.getvalue().splitlines()[:21], robot.steps())
        self.assertEqual(robot.steps()[-1], "Maximum driving time: 4.8 s (up to 20 drives)")
        run.assert_called_once()
        self.assertEqual(run.call_args.args[1], robot.compile())

    def test_reject_drive_without_live(self):
        with patch("sys.argv", ["lesson.py", "--drive"]), redirect_stderr(StringIO()) as err:
            with self.assertRaises(SystemExit):
                main()
        self.assertIn("--drive requires --live", err.getvalue())

    def test_upload_error_is_readable(self):
        with patch("sys.argv", ["lesson.py", "--upload", "001122334455"]), \
                patch("lesson.ev.FileSystem", side_effect=OSError("link lost")), \
                patch("lesson.socket.setdefaulttimeout"), redirect_stdout(StringIO()), \
                redirect_stderr(StringIO()) as err:
            with self.assertRaises(SystemExit):
                main()
        self.assertIn("link lost", err.getvalue())
        self.assertNotIn("Traceback", err.getvalue())

    def test_repeated_actions_share_scratch_space(self):
        robot = Robot()
        for _ in range(12):
            robot.wait_for_touch(timeout=1)
            robot.drive(seconds=0.25)
        events = trace(robot.compile(), samples=[0, 100] * 12)
        self.assertEqual(events.count(("sync", 0, 6, 25, 0, 250, 1)), 12)

    def test_ports_duration_and_validation(self):
        robot = Robot(motors="AD")
        robot.drive(seconds=1.5)
        self.assertIn(("sync", 0, 9, 25, 0, 1500, 1), trace(robot.compile(), mask=9))
        for invalid in ("BB", "ZC", "ABC", None):
            with self.assertRaises(ValueError):
                Robot(motors=invalid)
        for invalid in (0, -1, 0.0001, 11, float("nan"), float("inf"), True):
            with self.assertRaises(ValueError):
                robot.drive(seconds=invalid)
        with self.assertRaises(ValueError):
            robot.wait_for_touch(port=0)
        with self.assertRaises(ValueError):
            robot.wait_for_touch(timeout=0.1)
        with self.assertRaises(ValueError):
            robot.drive(seconds=2, speed=True)
        with self.assertRaises(ValueError):
            Robot().compile()
