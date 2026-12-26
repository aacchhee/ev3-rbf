"""Check formatting advice without changing the student's lesson."""

import json
import unittest

from studio.api import request_json, respond


class IndentationTests(unittest.TestCase):
    def test_tabs_and_two_spaces_are_advice_only(self):
        for indent in ("\t", "  "):
            source = f"if robot.pressed(1):\n{indent}robot.wait(0.1)"
            result = respond({"method": "check", "source": source})
            self.assertIsNone(result["issue"])
            self.assertEqual(result["indent"], 2)

    def test_missing_indentation_has_a_line(self):
        result = respond({"method": "check", "source": "if robot.pressed(1):\nrobot.wait(0.1)"})
        self.assertEqual(result["indent"], 2)
        self.assertEqual(result["issue"]["kind"], "syntax")

    def test_old_mac_source_uses_python_line_numbers(self):
        source = "# note\rif robot.pressed(1):\r  robot.wait(0.1)\r"
        result = json.loads(request_json(json.dumps({"method": "check", "source": source})))
        self.assertIsNone(result["issue"])
        self.assertEqual(result["indent"], 3)
        self.assertGreater(respond({"method": "compile", "source": source})["size"], 0)

    def test_no_advice_for_alignment_comments_or_multiline_strings(self):
        for text in ("if robot.pressed(1):\n    robot.wait(0.1)",
                     "robot.wait(\n  0.1\n)",
                     "  # comment\nrobot.wait(0.1)",
                     'robot.write("""hello\n  world""", 1)'):
            self.assertNotIn("indent", respond({"method": "check", "source": text}))
