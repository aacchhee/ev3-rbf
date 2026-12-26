"""File interchange invariants for the classroom editor."""
from collections import Counter
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock, patch

from studio import Lesson, from_python
from studio.api import request_json
from studio.comments import tokens
from studio.windows import Bridge


def exchange(method, **kwargs):
    return json.loads(request_json(json.dumps(dict(method=method, **kwargs))))


LESSON = """# Start · начало · Anfang
from studio import classroom, ClassroomRobot


@classroom
def lesson(robot: ClassroomRobot):
    # Sjekk berøring
    if robot.pressed(1, 'pressed'):  # prüfen
        robot.write('Grüße #1', 1)  # экран
    else:
        # Try again
        robot.beep(400, 0.1)  # звук


if __name__ == "__main__":
    lesson.run()
# Slutt
"""


class LessonExchange(unittest.TestCase):
    def test_same_export_for_python_and_browser_number_spelling(self):
        a = exchange("convert", program=from_python("robot.wait(1.0)"))["source"]
        b = exchange("convert", program=from_python("robot.wait(1)"))["source"]
        self.assertEqual(a, b)

    def test_layout_language_host_and_input_mode_do_not_change_export(self):
        expected = LESSON.encode("utf-8")
        self.assertEqual(Lesson(from_python(LESSON)).python().encode(), expected)
        for lang in ("en", "nb", "de", "ru"):
            text = exchange("convert", lang=lang, source=LESSON)
            self.assertEqual(text["source"].encode(), expected)
            req = dict(method="convert", program=text["program"], lang=lang, previous=LESSON)
            desktop = json.loads(Bridge().request(json.dumps(req)))
            mobile = json.loads(request_json(json.dumps(req)))
            self.assertEqual(desktop, mobile)
            self.assertEqual(mobile["source"].encode(), expected)

    def test_original_comments_survive_removal_insert_and_regeneration(self):
        p = from_python(LESSON)
        del p[0]["body"][0]["body"][:]
        p[0]["body"][0]["otherwise"][0]["args"][0] = 670
        after = exchange("convert", program=p, previous=LESSON)["source"]
        self.assertIn("robot.beep(670, 0.1)  # звук", after)
        self.assertNotIn("Grüße", after)
        self.assertEqual(Counter(t.string for t in tokens(after)),
                         Counter(t.string for t in tokens(LESSON)))
        self.assertEqual(from_python(after), p)
        self.assertEqual(Lesson(from_python(after)).python(), after)

    def test_hash_in_strings_is_not_a_comment(self):
        source = """# повтор
robot.write(
    '# als Text',  # innen
    2
)
# повтор
robot.wait(.1)
"""
        result = Lesson(from_python(source)).python()
        self.assertEqual([t.string for t in tokens(result)], ["# повтор", "# innen", "# повтор"])
        self.assertEqual(from_python(result), from_python(source))

    def test_malformed_and_out_of_subset_are_distinct(self):
        self.assertIsNone(exchange("check", source=LESSON)["issue"])
        for source, kind in [("if False", "syntax"), ("import turtle", "unsupported"),
                             ("robot.wait(2)\ninput('x')", "unsupported")]:
            issue = exchange("check", source=source)["issue"]
            self.assertEqual(issue["kind"], kind)
            self.assertEqual(issue["line"], source.count("\n")+1)
            self.assertIn("error", exchange("convert", source=source))

    def test_windows_file_dialog_writes_exact_utf8_no_bom_or_crlf(self):
        window = Mock()
        api = Bridge()
        api._window = window
        with tempfile.TemporaryDirectory() as tmp, patch.dict("sys.modules", webview=Mock()):
            path = Path(tmp) / "lesson.py"
            window.create_file_dialog.return_value = str(path)
            result = api.request(json.dumps(dict(method="export", source=LESSON, lang="nb")))
            self.assertEqual(json.loads(result), {"name": "lesson.py"})
            self.assertEqual(path.read_bytes(), LESSON.encode("utf-8"))
