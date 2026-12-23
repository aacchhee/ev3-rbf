"""Exercise ev3_dc's real file transfer methods over a fake command channel."""

import struct
import unittest
from unittest.mock import Mock, call, patch

import ev3_dc as ev

from build import chime, drive_2s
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

    def test_existing_file_is_preserved(self):
        fs = Mock(spec=ev.FileSystem)
        fs.list_dir.return_value = (("PyRBF",), (("Chime.rbf", 1, ""),))
        fs.read_file.return_value = b"other program"
        with self.assertRaises(FileExistsError):
            transfer(fs, "Chime", chime())
        fs.read_file.return_value = chime()
        transfer(fs, "Chime", chime())
        fs.write_file.assert_not_called()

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

    def test_verified_chime_only(self):
        fs = Mock(spec=ev.FileSystem)
        with self.assertRaises(ValueError):
            run_once(fs, "Drive2s")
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
