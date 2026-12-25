"""Verify the compiled logger and the read-only PC retrieval path offline."""

from contextlib import redirect_stderr, redirect_stdout
from hashlib import sha256
from io import StringIO
from pathlib import Path
import struct
import tempfile
import unittest
from unittest.mock import patch

from lesson import readings
from readings import decode, fetch, main
from recording import LOG_PATH
from robot import brick_lesson
from tests.test_robot import fake_brick, IDLE, RUNNING
from vm_trace import trace


def sample_file():
    return (b"PyRBF1 elapsed_ms,light,error\n\x02" +
            struct.pack("<6i", 0, 100, 35, 70, -5, 30) + b"DONE")


def fake_download(data):
    brick = fake_brick(IDLE)
    brick.list_dir.return_value = ((), (("Samples.bin", len(data), "unused"),))
    brick.read_file.side_effect = None
    brick.read_file.return_value = data
    return brick


class Logger(unittest.TestCase):
    def test_assembled_reference_and_timing_after_mode_settles(self):
        image = readings().compile()
        # Independently assembled from tests/reference/Readings.lms.
        self.assertEqual(sha256(image).hexdigest(),
                         "835c6ffd416deb3a2f56d1a86833f5fe70dfa046874eab918e04d913e95d9bbb")
        files = {}
        events = trace(image, inputs={3: (29, [99, 99, -128, *range(20)])},
                       modes=[2, 0], settling=[1], files=files)
        self.assertFalse(any(e[0] in ("sync", "step_sync", "stop", "speeds") for e in events))
        self.assertEqual(set(files), {LOG_PATH})
        self.assertEqual(decode(files[LOG_PATH]).rows, tuple((300 + 100*i, i) for i in range(20)))

    def test_limits_cover_both_branches_and_all_repeats(self):
        @brick_lesson
        def mismatched(r):
            a = 0
            b = 1
            r.log(a, b)
            r.log(b, a)

        @brick_lesson
        def too_many(r):
            a = 1
            while r.pressed():
                if r.pressed(2):
                    r.log(a)
                else:
                    r.log(a)

        @brick_lesson
        def duplicate(r):
            light = r.reflection()
            r.log(light, light)

        @brick_lesson
        def unnamed(r):
            r.log(r.reflection())

        for factory in (mismatched, too_many, duplicate, unnamed):
            with self.subTest(lesson=factory.__name__), self.assertRaises(ValueError):
                factory()

    def test_zero_rows_is_distinct_from_an_incomplete_run(self):
        @brick_lesson
        def skip(r):
            if r.pressed():
                a = 1
                r.log(a)

        files = {}
        trace(skip().compile(), samples=[0], files=files)
        log = decode(files[LOG_PATH])
        self.assertEqual(log.rows, ())
        self.assertTrue(log.complete)
        with self.assertRaises(ValueError):
            decode(files[LOG_PATH][:-1])


class Retrieval(unittest.TestCase):
    def test_fetch_only_reads_the_project_log_while_idle(self):
        brick = fake_download(sample_file())
        result = fetch(brick)
        self.assertEqual(result.rows, ((0, 35, -5), (100, 70, 30)))
        self.assertTrue(result.complete)
        brick.list_dir.assert_called_once_with("../prjs/PyRBF")
        brick.read_file.assert_called_once_with("../prjs/PyRBF/Samples.bin")
        brick.write_file.assert_not_called()
        brick.del_file.assert_not_called()
        busy = fake_brick(RUNNING)
        with self.assertRaisesRegex(RuntimeError, "already active"):
            fetch(busy)
        busy.read_file.assert_not_called()
        with self.assertRaises(FileNotFoundError):
            fetch(fake_brick(IDLE))
        with self.assertRaisesRegex(ValueError, "oversized"):
            fetch(fake_download(b"x" * 4097))
        brick = fake_download(sample_file())
        brick.read_file.return_value = sample_file()[:-4]
        with self.assertRaisesRegex(ValueError, "incomplete"):
            fetch(brick)

    def test_malformed_files_never_become_csv(self):
        valid = sample_file()
        for data in (b"", valid[:20], valid[:-1], valid + b"x", valid[:-6] + b"DONE",
                     valid.replace(b"error", b"light"), valid.replace(b"light", b"=2+2"),
                     valid.replace(b"\n\x02", b"\n\xff"),
                     valid.replace(struct.pack("<ii", 0, 100), struct.pack("<ii", 200, 100))):
            with self.subTest(data=data), self.assertRaises(ValueError):
                decode(data)

    def test_offline_cli_never_connects_and_preserves_existing_files(self):
        args = ["readings.py", "--demo", "line", "--samples", "20", "40", "100"]
        with tempfile.TemporaryDirectory() as directory, patch("ev3_dc.FileSystem") as connection:
            path = Path(directory) / "samples.csv"
            with patch("sys.argv", args + ["--out", str(path)]), redirect_stderr(StringIO()) as err:
                main()
                self.assertIn("SIMULATED", err.getvalue())
                lines = path.read_text().splitlines()
                self.assertEqual(lines[:4], ["elapsed_ms,light,error,steering", "0,20,-20,-40",
                                             "160,40,0,0", "320,100,60,60"])
                self.assertEqual(len(lines), 17)
                path.write_text("existing observations")
                with self.assertRaises(SystemExit):
                    main()
                self.assertEqual(path.read_text(), "existing observations")
            connection.assert_not_called()

    def test_partial_log_cli_has_a_nonzero_status_and_clean_csv_output(self):
        brick = fake_download(sample_file()[:-4] + b"FAIL")
        with patch("sys.argv", ["readings.py", "--bluetooth", "001122334455"]), \
                patch("readings.ev.FileSystem") as fs, patch("readings.socket.setdefaulttimeout"), \
                redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
            fs.return_value.__enter__.return_value = brick
            with self.assertRaises(SystemExit) as exit_info:
                main()
            self.assertEqual(exit_info.exception.code, 2)
            self.assertIn("Partial", err.getvalue())
            self.assertEqual(out.getvalue(), "elapsed_ms,light,error\n0,35,-5\n100,70,30\n")
