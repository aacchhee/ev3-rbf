"""Protocol tests with an in-memory EV3. There is no discovery or Bluetooth socket."""
import json
import struct
import unittest
from unittest.mock import patch

from lesson import lesson
from studio.api import CHIME, request_json
from studio.windows import Bridge, address
from tests.test_robot import ACTIVE, IDLE, RUNNING, STOPPED, PATH


class MemoryChannel:
    def __init__(self, *direct, corrupt=False):
        self.direct = iter(direct)
        self.corrupt = corrupt
        self.file = b""
        self.commands = []

    def timeoutMillis(self):
        return 5000

    def exchange(self, frame):
        self.commands.append(frame)
        if frame[4] == 0:
            body = b"\x02" + next(self.direct)
        else:
            code = frame[5]
            if code == 0x99:  # list
                data = b"PyRBF/\n" if frame[8:] == b"../prjs\0" else b""
                result = b"\x08" + struct.pack("<IB", len(data), 1) + data
            elif code == 0x92:  # create file
                if frame[10:] != PATH.encode() + b"\0":
                    raise ValueError("Unexpected write path")
                result = b"\0\x01"
            elif code == 0x93:  # write
                self.file = frame[7:]
                result = b"\x08\x01"
            elif code == 0x94:  # read back
                data = b"bad" if self.corrupt else self.file
                result = b"\x08" + struct.pack("<IB", len(data), 1) + data
            else:
                raise ValueError(f"Unexpected command {frame.hex()}")
            body = bytes((3, code)) + result
        return struct.pack("<H", len(body) + 2) + frame[2:4] + body


@patch("ev3_dc.ev3.sleep", lambda _: None)
@patch("runner.time.sleep", lambda _: None)
class StudioLink(unittest.TestCase):
    def test_android_chime_uses_existing_verified_image(self):
        link = MemoryChannel(IDLE, IDLE, RUNNING, ACTIVE,
                             RUNNING + b"\x01\0\0\x49\x03\0\x01", STOPPED)
        result = json.loads(request_json(json.dumps(dict(method="play", program=CHIME)), link))
        self.assertNotIn("error", result)
        self.assertEqual(link.file, lesson().compile())
        self.assertEqual(sum(PATH.encode() in f and f[4] == 0 for f in link.commands), 1)
        self.assertEqual(result["mask"], 0)

    def test_send_only_verifies_the_file_without_starting(self):
        for corrupt in (False, True):
            link = MemoryChannel(IDLE, corrupt=corrupt)
            result = json.loads(request_json(json.dumps(dict(method="upload", program=CHIME)), link))
            self.assertEqual("error" in result, corrupt)
            self.assertEqual(link.file, lesson().compile())
            self.assertEqual(sum(f[4] == 0 for f in link.commands), 1)
            self.assertEqual(link.commands[-1][5], 0x94)

    def test_direct_sound_writes_no_file_and_only_sends_the_two_tones(self):
        import ev3_dc as ev
        link = MemoryChannel(IDLE, IDLE, b"", IDLE, b"")
        result = json.loads(request_json(json.dumps(dict(method="direct", program=CHIME)), link))
        self.assertNotIn("error", result)
        self.assertEqual(link.file, b"")
        self.assertTrue(all(f[4] == 0 for f in link.commands))
        self.assertEqual([f[7:] for f in link.commands if f[5:7] == b"\0\0"],
                         [ev.opSound + ev.TONE + ev.LCX(20) + ev.LCX(hz) + ev.LCX(ms)
                          for hz, ms in [(523, 150), (784, 250)]])

    def test_active_user_slot_prevents_transmission(self):
        for method, replies in (("upload", [RUNNING]), ("play", [RUNNING, RUNNING + bytes(7)]),
                                ("direct", [RUNNING])):
            link = MemoryChannel(*replies)
            result = json.loads(request_json(json.dumps(dict(method=method, program=CHIME)), link))
            self.assertIn("error", result)
            self.assertEqual(len(link.commands), len(replies))
            self.assertEqual(link.file, b"")

    def test_corrupt_copy_never_started(self):
        link = MemoryChannel(IDLE, corrupt=True)
        result = request_json(json.dumps(dict(method="play", program=CHIME)), link)
        self.assertIn("read-back mismatch", result)
        self.assertFalse(any(PATH.encode() in f and f[4] == 0 for f in link.commands))

    def test_battery_only(self):
        link = MemoryChannel(struct.pack("<2fB", 7.2, 0, 93))
        self.assertEqual(json.loads(request_json('{"method":"battery"}', link)), {"battery": 93})
        self.assertEqual(len(link.commands), 1)

    def test_bad_replies(self):
        for malformed in (b"", b"\x03\0\0\0\x02", bytes(16)):
            link = MemoryChannel()
            link.exchange = lambda request: malformed
            self.assertIn("error", json.loads(request_json('{"method":"battery"}', link)))

    def test_programs_that_cannot_be_sent_never_reach_the_link(self):
        link = MemoryChannel()
        for source, methods in (("robot.move('forward', 1, 'seconds')", ("direct",)),
                                ("for _ in range(2):\n    robot.beep(500, .1)", ("direct",)),
                                ("robot.beep(100, .1)", ("play", "direct", "upload")),
                                ("while True:\n    robot.beep(500, .1)", ("direct",))):
            for method in methods:
                result = json.loads(request_json(json.dumps(dict(method=method, source=source)), link))
                self.assertIn("error", result)
        self.assertEqual(link.commands, [])

    def test_windows_explicit_commands_need_no_overwrite_dialog(self):
        bridge = Bridge()
        bridge._device = "AA:BB:CC:DD:EE:FF"
        with patch("ev3_dc.FileSystem") as connect, patch("studio.windows.respond", return_value={}) as respond:
            for method in ("upload", "play", "direct", "play"):
                request = {"method": method, "program": CHIME}
                self.assertEqual(json.loads(bridge.request(json.dumps(request))), {})
                respond.assert_called_with(request, connect.return_value.__enter__.return_value)
            self.assertEqual(connect.call_count, 4)

    def test_windows_no_connection_when_editing_or_cancelling(self):
        bridge = Bridge()
        with patch("ev3_dc.FileSystem") as connect:
            result = json.loads(bridge.request(json.dumps(dict(method="compile", program=CHIME))))
            self.assertEqual(result["size"], 84)
            self.assertIn("error", bridge.request('{"method":"play"}'))
            connect.assert_not_called()
        self.assertEqual(address("aabbccddeeff"), "AA:BB:CC:DD:EE:FF")
        with self.assertRaises(ValueError):
            address("not a brick")

    def test_windows_guides_open_the_classroom_with_the_editor_language(self):
        bridge = Bridge()
        with patch("webbrowser.open", return_value=True) as launch:
            result = bridge.request('{"method":"guide","language":"nb"}')
        self.assertEqual(json.loads(result), {})
        launch.assert_called_once_with(
            "https://aacchhee.github.io/ev3-rbf/editor/build.html?view=guides&lang=nb")
