"""Spell numbers and text the same way in the simulator and on the EV3 screen."""

import unicodedata

TEXT_LIMIT = 250
# The EV3 fonts only have ASCII. Other languages get their usual replacement letters.
LETTERS = {"æ": "ae", "ø": "o", "å": "a", "ß": "ss", "ä": "ae", "ö": "oe", "ü": "ue", "–": "-", "—": "-",
           "“": '"', "”": '"', "„": '"', "«": '"', "»": '"', "’": "'", "‘": "'", "…": "...", "°": " deg",
           **dict(zip("абвгдеёжзийклмнопрстуфхцчшщъыьэюя",
                      "a b v g d e e zh z i y k l m n o p r s t u f kh ts ch sh shch _ y _ e yu ya".split()))}
LETTERS["ъ"] = LETTERS["ь"] = ""


def number_text(x):
    """Whole numbers have no point. Six digits hide the rounding of EV3 numbers."""
    if isinstance(x, bool):
        return str(x)
    x += 0      # no negative zero
    return f"{x:.0f}" if x == int(x) else f"{x:.6g}"


def ascii_text(text):
    out = []
    for char in unicodedata.normalize("NFC", text):
        if " " <= char <= "~":
            out.append(char)
        elif char.lower() in LETTERS:
            new = LETTERS[char.lower()]
            out.append(new.capitalize() if char != char.lower() else new)
        else:
            plain = unicodedata.normalize("NFD", char)[0]
            out.append(plain if " " <= plain <= "~" else "?")
    return "".join(out)
