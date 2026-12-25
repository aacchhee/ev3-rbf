"""Local instructions and the simulated upload must never require a brick or network."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit

from models import PROFILES
from studio.api import CHIME, Lesson, request_json, respond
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
