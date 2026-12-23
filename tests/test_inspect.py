"""Exercise the inspector without opening a connection or running a lesson."""

from contextlib import redirect_stdout
from io import StringIO
import struct
import unittest
from unittest.mock import Mock, patch

import ev3_dc as ev

from inspect_brick import main, snapshot


# Independent direct-command expectations. Type 0, mode -1 (3f) preserve
# the active mode. No program launch, output writes, sensor setup or waits.
MOTOR_READS = bytes.fromhex("""
    99 05 00 10 60 61 a8 00 00 62 40 b3 00 00 64
    99 05 00 11 68 69 a8 00 01 6a 40 b3 00 01 6c
    99 05 00 12 70 71 a8 00 02 72 40 b3 00 02 74
    99 05 00 13 78 79 a8 00 03 7a 40 b3 00 03 7c
""")
INPUT_READS = bytes.fromhex("""
    99050000 60 61 9b0000 62 9d0000003f 64 9915000010 68 9906000008 78
    99050001 e120 e121 9b0001 e122 9d0001003f e124 9915000110 e128 9906000108 e138
    99050002 e140 e141 9b0002 e142 9d0002003f e144 9915000210 e148 9906000208 e158
    99050003 e160 e161 9b0003 e162 9d0003003f e164 9915000310 e168 9906000308 e178
""")


def sensor(kind=126, value=0, mode=0, name=b"", unit=b"", busy=0):
    return struct.pack("<BBBx f16s8s", kind, mode, busy, value, name, unit)


MOTORS = b"".join(struct.pack("<BBbx i", kind, 0, speed, count) for kind, speed, count in
                  [(126, 0, 0), (7, -15, -420), (7, 15, 421), (8, 0, 180)])
INPUTS = (sensor(1, 0, name=b"NXT-TOUCH") + sensor(6, 22.4, name=b"NXT-TEMP-C", unit=b"c") +
          sensor(29, 5, 2, b"COL-COLOR", b"col") + sensor(30, 34, 0, b"US-DIST-CM", b"cm"))


def brick(*replies):
    device = Mock(spec=ev.EV3)
    device.name = "Test EV3"
    device.system.fw_version = "V1.09E"
    device.battery.percentage = 77
    device.send_direct_cmd.side_effect = replies
    return device


class Inspector(unittest.TestCase):
    def test_port_layout_and_read_only_wire_commands(self):
        device = brick(MOTORS, INPUTS)
        output = snapshot(device)
        for fragment in ("Test EV3", "V1.09E", "77%", "B  EV3 Large", "-15%   -420 deg",
                         "D  EV3 Medium", "Released", "NXT Temperature", "22.4 C",
                         "Red", "mode 2 COL-COLOR", "34 cm"):
            self.assertIn(fragment, output)
        self.assertEqual(device.send_direct_cmd.call_count, 2)
        first, second = device.send_direct_cmd.call_args_list
        self.assertEqual(first.args, (MOTOR_READS,))
        self.assertEqual(first.kwargs, dict(local_mem=4, global_mem=32, sync_mode=ev.SYNC))
        self.assertEqual(second.args, (INPUT_READS,))
        self.assertEqual(second.kwargs, dict(local_mem=0, global_mem=128, sync_mode=ev.SYNC))

    def test_invalid_busy_unknown_and_empty(self):
        sensors = (sensor(16, float("nan")) + sensor(29, 60, busy=1) +
                   sensor(45, 4, name=b"custom\nmode", unit=b"mV") + sensor())
        output = snapshot(brick(MOTORS, sensors))
        self.assertEqual(output.count("Waiting for data"), 2)
        self.assertIn("Type 45", output)
        self.assertIn("custom?mode", output)
        self.assertIn("4 mV", output)
        self.assertTrue(output.endswith("4  -"))

    def test_watch_reads_hotplug_and_both_temperature_ports(self):
        updated = (sensor(16, 1) + sensor(6, -1.5, unit=b"c") +
                   sensor(6, 20.5, unit=b"c") + sensor(2, 47, unit=b"pct"))
        device = brick(MOTORS, INPUTS, MOTORS, updated)
        with patch("sys.argv", ["inspect_brick.py", "--usb", "--watch"]), \
                patch("builtins.input", return_value="001122334455"), \
                patch("inspect_brick.ev.EV3") as connection, \
                patch("inspect_brick.socket.setdefaulttimeout"), \
                patch("inspect_brick.time.sleep", side_effect=[None, KeyboardInterrupt]), \
                redirect_stdout(StringIO()) as out:
            connection.return_value.__enter__.return_value = device
            main()
        connection.assert_called_once_with(protocol=ev.USB, host="00:11:22:33:44:55")
        self.assertEqual(device.send_direct_cmd.call_count, 4)
        for item in ("Released", "Pressed", "-1.5 C", "20.5 C", "47 %"):
            self.assertIn(item, out.getvalue())

    def test_short_packet_fails_without_retry(self):
        device = brick(MOTORS, INPUTS[:-1])
        with self.assertRaisesRegex(OSError, "incomplete"):
            snapshot(device)
        self.assertEqual(device.send_direct_cmd.call_count, 2)
