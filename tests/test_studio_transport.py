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

    def test_motion_cannot_enter_playback(self):
        link = MemoryChannel()
        for source in ("robot.move('forward', 1, 'seconds')",
                       "for _ in range(2):\n    robot.beep(500, .1)", "robot.led('red')"):
            result = json.loads(request_json(json.dumps(dict(method="play", source=source)), link))
            self.assertIn("error", result)
        self.assertEqual(link.commands, [])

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
