"""Local instructions and the simulated upload must never require a brick or network."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

from models import PROFILES
from runner import Unconfirmed
from studio.api import CHIME, Lesson, request_json, respond
from studio import from_python
from studio.guides.catalogue import HERE, catalogue, snapshot
from studio.guides.collect import collect, input_path, publications, sequences
from studio.guides.publish import publish
from studio.practice import SimulatedBrick


class Guides(unittest.TestCase):
    def test_every_supported_profile_has_an_entry_and_current_ports(self):
        self.assertEqual((HERE / "catalogue.json").read_text(encoding="utf-8"), snapshot())
        rows = catalogue()
        profiles = [p for guide in rows for p in guide["profiles"]]
        self.assertCountEqual([p["id"] for p in profiles], PROFILES.keys())
        for p in profiles:
            self.assertEqual(p["ports"], PROFILES[p["id"]].wiring)
        for row in rows:
            self.assertEqual(row["profiles"][0]["id"], row["id"])
            self.assertEqual(urlsplit(row["url"]).scheme, "https")
        self.assertEqual(sum(row["group"] == "FLLCasts" for row in rows), 138)
        self.assertEqual(sum(url is not None for _, url in publications()), 50)
        self.assertIsNone(dict(publications())["fll-554"])
        self.assertEqual(len({r["id"] for r in rows}), 197)

    def test_partial_public_picture_sequence_cannot_replace_local_work(self):
        self.assertEqual(sum(map(len, sequences().values())), 54)
        with TemporaryDirectory() as folder:
            path = Path(folder) / "balanc3r"
            with patch("studio.guides.collect.fetch", side_effect=[None, TimeoutError()]):
                self.assertIsNone(input_path(path, "balanc3r", None, True))
            self.assertFalse(path.exists())
            path.mkdir()
            (path / "01.jpg").write_bytes(b"local")
            with patch("studio.guides.collect.fetch", side_effect=AssertionError("network")):
                self.assertEqual(input_path(path, "balanc3r", None, True), path)
                self.assertIsNone(input_path(path.parent / "fll-554", "fll-554", None, True))
            self.assertEqual((path / "01.jpg").read_bytes(), b"local")

    @patch("studio.guides.collect.urlopen", side_effect=AssertionError("network"))
    def test_local_book_round_trip_and_truncation(self, _):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "enterprise").mkdir()
            book = folder / "private.ev3book"
            reader = folder / "reader.html"
            reader.write_text("<script></script>", encoding="utf8")
            class Page:
                def thumbnail(self, size):
                    pass

                def save(self, dest, **kwargs):
                    dest.write(b"RIFF\x00\x00\x00\x00WEBP")

            (folder / "enterprise/01.jpg").touch()
            with patch("studio.guides.collect.pictures", return_value=[Page(), Page()]):
                collect(book, folder, False, ["enterprise"])
            publish(book, folder / "site", reader)
            self.assertIn('"enterprise": 2', (folder / "site/build.html").read_text())
            self.assertTrue((folder / "site/pictures/enterprise/2.webp").exists())
            book.write_bytes(book.read_bytes()[:-1])
            with self.assertRaises(ValueError):
                publish(book, folder / "broken", reader)

    @patch("ev3_dc.EV3", side_effect=AssertionError("unexpected Bluetooth"))
    def test_practice_reads_back_and_traces_the_same_bytes(self, _):
        lesson = Lesson(CHIME)
        rehearsal = respond(dict(method="practice", program=CHIME))
        self.assertEqual(rehearsal["events"], lesson.simulate()["events"])
        self.assertEqual(rehearsal["size"], len(lesson.compile()))
        with patch.object(SimulatedBrick, "read_file", return_value=b"wrong"):
            with self.assertRaisesRegex(OSError, "read-back mismatch"):
                respond(dict(method="practice", program=CHIME))
        for method in ("practice", "play"):
            result = request_json(json.dumps(dict(method=method, source="robot.move('forward',1,'seconds')")))
            self.assertIn("error", json.loads(result))

    def test_every_compiled_program_may_run_on_the_robot(self):
        moving = dict(source='robot.motor("B", "clockwise", 1, "seconds")\nrobot.beep(523, 0.1)')
        with patch("robot.run_lesson") as run:
            respond(dict(method="play", **moving), object())
        image, ports, steps = run.call_args.args[1:4]
        self.assertEqual((image, ports, steps), (Lesson(from_python(moving["source"])).compile(), (2,), 2))
        with patch("runner._check_timeout"), patch("runner.wait_idle"), patch("transfer.transfer") as send:
            respond(dict(method="upload", **moving), object())
        self.assertEqual(send.call_args.args[2], image)
        with self.assertRaisesRegex(ValueError, "onlySound"):
            respond(dict(method="direct", **moving), object())
        with patch("robot.run_lesson", side_effect=Unconfirmed):
            self.assertEqual(respond(dict(method="play", **moving), object())["running"], "stopped")
        with patch("robot.run_lesson", side_effect=RuntimeError("step 1: No motor on B")):
            with self.assertRaisesRegex(RuntimeError, r"No motor on B \(Motor B at 75% for 1 s\)"):
                respond(dict(method="play", **moving), object())
