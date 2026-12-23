"""Exercise ev3_dc's real file transfer methods over a fake command channel."""

import struct
import unittest
from unittest.mock import Mock, call, patch

import ev3_dc as ev

from build import EXAMPLES, chime, drive_2s
from robot import Robot
from run_demo import run_once
from upload import brick_id, transfer


class Upload(unittest.TestCase):
    def test_brick_id(self):
        self.assertEqual(brick_id("001653aabbcc"), "00:16:53:AA:BB:CC")

    def test_upload_and_read_back(self):
        fs = object.__new__(ev.FileSystem)
        fs._conn_owner = False  # this test instance owns no connection
        data = chime()
        size = struct.pack("<I", len(data))
        fs.send_system_cmd = Mock(side_effect=[
            b"\x08\x00\x00\x00\x00\x00",  # empty prjs
            b"\x00",                     # directory created
            b"\x08\x00\x00\x00\x00\x00",  # empty PyRBF
            b"\x00\x01",                 # download handle
            b"\x08\x01",                 # transfer complete
            b"\x08" + size + b"\x02" + data,
        ])
        path = transfer(fs, "Chime", data)
        self.assertEqual(path, "../prjs/PyRBF/Chime.rbf")
        remote = path.encode() + b"\0"
        sent = [call.args[0] for call in fs.send_system_cmd.call_args_list]
        self.assertEqual(sent[1], b"\x9b../prjs/PyRBF\0")
        self.assertEqual(sent[3:], [
            b"\x92" + size + remote, b"\x93\x01" + data, b"\x94\xf4\x03" + remote
        ])

    def test_multichunk_lesson_replacement_over_system_commands(self):
        robot = Robot()
        for _ in range(6):
            robot.drive(0.25)
        data = robot.compile()
        self.assertTrue(1017 < len(data) < 2028)
        fs = object.__new__(ev.FileSystem)
        fs._conn_owner = False
        root = b"PyRBF/\n"
        files = b"0" * 32 + b" 00000003 Lesson.rbf\n"

        def listing(content):
            return b"\x08" + struct.pack("<IB", len(content), 0) + content

        fs.send_system_cmd = Mock(side_effect=[
            listing(root), listing(files), listing(b"old"),
            b"\x00\x01", b"\x00\x01", b"\x08\x01",
            b"\x00" + struct.pack("<IB", len(data), 2) + data[:1012],
            b"\x08\x02" + data[1012:],
        ])
        transfer(fs, "Lesson", data)
        sent = [c.args[0] for c in fs.send_system_cmd.call_args_list]
        self.assertEqual(sent[3], b"\x92" + struct.pack("<I", len(data)) +
                         b"../prjs/PyRBF/Lesson.rbf\0")
        self.assertEqual(sent[4:6], [b"\x93\x01" + data[:1017], b"\x93\x01" + data[1017:]])
        self.assertEqual(sent[-1], b"\x95\x02" + struct.pack("<H", len(data) - 1012))

    def test_existing_file_is_preserved(self):
        for name, make in EXAMPLES.items():
            with self.subTest(name=name):
                fs = Mock(spec=ev.FileSystem)
                fs.list_dir.return_value = (("PyRBF",), ((f"{name}.rbf", 1, ""),))
                fs.read_file.return_value = b"other program"
                with self.assertRaises(FileExistsError):
                    transfer(fs, name, make())
                fs.read_file.return_value = make()
                transfer(fs, name, make())
                fs.write_file.assert_not_called()
                fs.del_file.assert_not_called()

    def test_bad_read_back(self):
        fs = Mock(spec=ev.FileSystem)
        fs.list_dir.return_value = (("PyRBF",), ())
        fs.read_file.return_value = b"incomplete"
        with self.assertRaisesRegex(OSError, "mismatch"):
            transfer(fs, "Chime", chime())

    def test_edit_then_repeat_preserves_other_files(self):
        fs = Mock(spec=ev.FileSystem)
        files = {"Chime.rbf": chime(), "Drive2s.rbf": drive_2s(), "notes.txt": b"keep"}
        original = files.copy()
        fs.list_dir.side_effect = lambda path: (("PyRBF",), [(name,) for name in files])
        fs.read_file.side_effect = lambda path: files[path.split("/")[-1]]
        fs.write_file.side_effect = lambda path, data, check: files.update({"Lesson.rbf": data})
        for data in (b"A", b"B", b"B"):
            transfer(fs, "Lesson", data)
        self.assertEqual(files, {**original, "Lesson.rbf": b"B"})
        self.assertEqual(fs.write_file.call_args_list, [
            call("../prjs/PyRBF/Lesson.rbf", data, check=False) for data in (b"A", b"B")
        ])
        self.assertEqual(fs.read_file.call_count, 4)
        fs.del_file.assert_not_called()
        for name in ("../Lesson", "lesson", "Lesson.rbf", "other"):
            with self.assertRaises(ValueError):
                transfer(fs, name, b"anything")

    @patch("runner.time.sleep")
    def test_drive_shortcut_requires_opt_in_verified_file_and_large_pair(self, _sleep):
        fs = Mock(spec=ev.FileSystem)
        with self.assertRaises(PermissionError):
            run_once(fs, "Drive2s")
        fs.read_file.assert_not_called()
        fs.read_file.return_value = b"earlier image"
        with self.assertRaisesRegex(RuntimeError, "tested image"):
            run_once(fs, "Drive2s", allow_motion=True)
        fs.read_file.return_value = drive_2s()
        fs.sensors_as_dict = {ev.PORT_B_SENSOR: 7, ev.PORT_C_SENSOR: 8}
        with self.assertRaisesRegex(RuntimeError, "large motors"):
            run_once(fs, "Drive2s", allow_motion=True)
        fs.send_direct_cmd.assert_not_called()
        fs.sensors_as_dict[ev.PORT_C_SENSOR] = 7
        idle = b"\x40" + bytes(3)
        fs.send_direct_cmd.side_effect = [
            idle, b"\x10", bytes([16, 1, 0, 0, 73, 1, 0, 1]), b"\x40" + bytes(7), idle
        ]
        with patch("builtins.print"):
            run_once(fs, "Drive2s", allow_motion=True)
        self.assertIn(b"../prjs/PyRBF/Drive2s.rbf\0", fs.send_direct_cmd.call_args_list[1].args[0])
        fs.write_file.assert_not_called()

    def test_verified_chime(self):
        fs = Mock(spec=ev.FileSystem)
        with self.assertRaises(ValueError):
            run_once(fs, "TouchTurn")
        fs.read_file.return_value = drive_2s()
        with self.assertRaisesRegex(RuntimeError, "tested image"):
            run_once(fs, "Chime")
        fs.send_direct_cmd.assert_not_called()
        fs.read_file.return_value = chime()
        fs.send_direct_cmd.return_value = b"\x10"
        with self.assertRaisesRegex(RuntimeError, "active"):
            run_once(fs, "Chime")
        fs.send_direct_cmd.side_effect = [b"\x40", b"\x10"]
        with patch("builtins.print"):
            run_once(fs, "Chime")
        self.assertIn(b"../prjs/PyRBF/Chime.rbf\0", fs.send_direct_cmd.call_args.args[0])
