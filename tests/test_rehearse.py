"""Check the same sound-only bytes offline, during transfer and in a simulated live run."""

from contextlib import redirect_stderr, redirect_stdout
from hashlib import sha256
from io import StringIO
import unittest
from unittest.mock import patch

import lesson
import rehearse
from outcomes import Result
from tests.test_robot import IDLE, RUNNING, STOPPED, PATH, fake_brick
from vm_trace import trace


# EV3Basic assembly of tests/reference/{Buttons,Touch,Light}.lms.
DIGESTS = {
    "buttons": "d3482adfe223b0c9e412351747a48416578961cbb0641cc3bbd79cb3f67523de",
    "touch": "2ff373593d088a8f86da44dc0a7777b1e4d557b4c5cb124989bcb91826e27221",
    "light": "8408277e4f40af0154bccfe4fb931296ac5633cf7c6a94e073aa4cf6ad831965",
}


class Rehearsal(unittest.TestCase):
    def test_every_case_uses_verified_bytes_and_no_hardware(self):
        self.assertEqual(lesson.EXAMPLES.keys(), DIGESTS.keys())
        self.assertEqual(rehearse.CASES.keys(), DIGESTS.keys())
        with patch("sys.argv", ["rehearse.py"]), patch("ev3_dc.EV3") as connection, \
                patch("ev3_dc.FileSystem") as fs, patch("lesson.Robot.save") as save, \
                redirect_stdout(StringIO()) as output:
            rehearse.main()
        for digest in DIGESTS.values():
            self.assertIn(digest, output.getvalue())
        for cases in rehearse.CASES.values():
            for label, *_ in cases:
                self.assertIn(label, output.getvalue())
        connection.assert_not_called()
        fs.assert_not_called()
        save.assert_not_called()

    def test_simulated_live_and_upload_use_exact_rehearsed_images(self):
        for name, factory in lesson.EXAMPLES.items():
            image = factory().compile()
            self.assertEqual(sha256(image).hexdigest(), DIGESTS[name])
            for target in ("--upload", "--live"):
                reply = bytearray(4)
                trace(image, sensor=29 if name == "light" else 16,
                      sensor_port=3 if name == "light" else 1, samples=[0, 100, 0],
                      mask=0, reply=reply)
                self.assertEqual(reply[-1], Result.DONE)
                fs = fake_brick(IDLE, IDLE, RUNNING, RUNNING + bytes([1, 0, 0]) + reply, STOPPED)
                args = ["lesson.py", "--" + name, target, "001122334455"]
                with patch("sys.argv", args), patch("lesson.ev.FileSystem") as connection, \
                        patch("lesson.socket.setdefaulttimeout"), patch("runner.time.sleep"), \
                        redirect_stdout(StringIO()):
                    connection.return_value.__enter__.return_value = fs
                    lesson.main()
                fs.write_file.assert_called_once_with(PATH, image, check=False)
                fs.read_file.assert_called_once_with(PATH)
                self.assertEqual(fs.send_direct_cmd.call_count, 0 if target == "--upload" else 5)

    def test_custom_samples_and_final_value_held(self):
        for args, expected in [
            (["buttons", "--nxt", "--samples", "49", "50"], "440 880 880 Hz"),
            (["touch", "--nxt", "--samples", "100"], "Touch timeout on 1"),
            (["light", "--samples", "35"], "Light timeout on 3"),
            (["light", "--samples", "35", "34"], "Completed"),
        ]:
            with patch("sys.argv", ["rehearse.py", *args]), redirect_stdout(StringIO()) as out:
                rehearse.main()
            self.assertIn(expected, out.getvalue())

    def test_invalid_args_and_regressions_exit_nonzero(self):
        for args in (["--samples", "0"], ["light", "--samples", "101"],
                     ["light", "--nxt", "--samples", "10"], ["--live", "001122334455"]):
            with patch("sys.argv", ["rehearse.py", *args]), redirect_stderr(StringIO()), \
                    self.assertRaises(SystemExit) as error:
                rehearse.main()
            self.assertEqual(error.exception.code, 2)
        with patch("sys.argv", ["rehearse.py", "buttons"]), redirect_stdout(StringIO()), \
                patch("rehearse.play", return_value=((880,), "Completed")), redirect_stderr(StringIO()), \
                self.assertRaises(SystemExit) as error:
            rehearse.main()
        self.assertEqual(error.exception.code, 1)
