"""Turn refusals into located, coded problems. The interface owns the wording.

The compiler and parser keep their own short messages, which the standalone
library shares. This module maps them, and typical beginner mistakes, to codes.
Each code has two texts in locales/*.yml: p<Code> says what is wrong and
p<Code>Try says what to do.
"""

import ast
from difflib import get_close_matches
import keyword
import re

from .catalog import BLOCKS
from .compiler import build
from .language import MAX_SOURCE_CHARS, OPS, Located, stacks_of, validate
from .reader import BUILTINS, LIBRARIES, MODULES, Refusal

MAX_PROBLEMS = 20
FOLLOWING = ("Unknown", "Unset", "ListUse", "NeedCall", "NotFunction", "For", "NoReturn", "TextPart")
METHODS = [op for op, spec in BLOCKS.items()
           if op not in OPS and op != "return" and spec["group"] != "Variables" and spec["kind"] not in ("hat", "loop", "branch")]
HEADERS = ("if", "elif", "else", "while", "for", "def", "with")
# What other robot libraries call the same thing.
OTHER_NAMES = {"forward": "move", "move_forward": "move", "backward": "move", "back": "move", "go": "move",
               "run": "start_drive", "turn": "drive", "turn_left": "steer", "turn_right": "steer", "left": "steer",
               "right": "steer", "brake": "stop_moving", "stop_all": "stop_moving", "stop_motors": "stop_moving",
               "stop_motor": "motor_stop", "run_motor": "motor_at", "start_motor": "motor_start_at",
               "sleep": "wait", "delay": "wait", "pause": "wait", "touch": "pressed", "is_pressed": "pressed",
               "light": "reflection", "gyro": "angle", "ultrasonic": "distance", "reset_gyro": "reset_angle",
               "show": "write", "print": "write", "log": "write", "display": "write", "text": "write",
               "speak": "sound", "say": "sound", "play_tone": "beep", "tone": "beep", "play_sound": "sound",
               "set_speed": "move_speed", "clear_display": "clear", "time": "timer"}
CONSTANTS = {"true": "True", "false": "False", "none": "None"}

# First match wins. Python words these the same way from version 3.10 on.
SYNTAX = [(re.compile(pattern), code) for pattern, code in (
    (r"was never closed|unmatched|does not match opening", "Bracket"),
    (r"unterminated", "Quote"),
    (r"expected an indented block", "Inside"),
    (r"unexpected indent|unindent|inconsistent use of tabs", "Indent"),
    (r"call to 'print'", "Print"),
    (r"forgot a comma", "Comma"),
    (r"leading zeros", "Zero"),
    (r"invalid decimal literal", "NameNumber"),
    (r"expected ':'", "Colon"),
)]
ROBOT = [(re.compile(pattern), code) for pattern, code in (
    (r"(?P<op>\w+) is not on the virtual brick", "Virtual"),
    (r"The list has (?P<count>\d+) items", "ListItem"),
    (r"not in the list", "NotInList"),
    (r"Only numbers can be sorted", "SortText"),
    (r"Simulation step limit|Too many active stacks|Too many nested calls", "Endless"),
    (r"Too many inputs for (?P<name>\w+)|(?P<name2>\w+) needs \w+$|Check the (?P<name3>\w+) inputs|"
     r"Check the inputs for (?P<name4>\w+)|Use one duration, speed and turn|"
     r"Use seconds, degrees or rotations|(?P<name5>\w+) expects \d+ inputs|simple inputs|several inputs", "Inputs"),
    (r"(?P<name>\w+) needs a \w+ from \[(?P<options>.*)\]", "Option"),
    (r"Choose a Python name instead of (?P<name>.+)", "Name"),
    (r"use a frequency of 250 to 10000 Hz|Use a MIDI note", "Tone"),
    (r"add at least one action", "Empty"),
    (r"assign (?P<name>\w+) before using it", "Unset"),
    (r"Define (?P<name>\w+) first", "NoBlock"),
    (r"(?P<name>\w+) cannot call itself", "SelfCall"),
    (r"Keep numbers and text apart in if", "MixedChoice"),
    (r"Keep numbers and text apart in (?P<name>\w+)", "Mixed"),
    (r"Use return in a function", "Return"),
    (r"Use str\(\) to put", "JoinText"),
    (r"A number never equals text", "TextNumber"),
    (r"Use a number here|Compare a number", "NotNumber"),
    (r"Text can only be compared", "TextCompare"),
    (r"has no answer|zero to a negative|(?:division|modulo) by zero|math domain|expected a positive", "NoAnswer"),
    (r"Put the smaller number first", "Order"),
    (r"Use a whole number|must be an integer", "Whole"),
    (r"choose a sensor port", "Port"),
    (r"speed must be|nonzero speed|turn must be", "Speed"),
    (r"Choose a number from (?P<low>\S+) to (?P<high>\S+)", "Range"),
    (r"at most \d+ blocks|too large", "Long"),
    (r"different left and right", "Wheels"),
)]


def closest(word, options):
    exact = [o for o in options if o.lower() == word.lower()]
    return next(iter(exact or get_close_matches(word, options, 1, .7)), None)


def syntax(error, text):
    """Name a mistake Python cannot read. Only the first one is certain."""
    message = getattr(error, "msg", None) or str(error)
    found = re.search(r"invalid (?:character|non-printable character) '?(.)", message)
    if found:
        if found[1] in "“”„«»‘’‚‹›":
            return "SmartQuote", {"char": found[1]}
        return "Char", {"char": found[1]}
    lines = re.split(r"\r\n|[\r\n]", text)
    number = getattr(error, "lineno", None) or 1
    line = lines[number - 1] if number <= len(lines) else ""
    # Words inside strings and comments are not code.
    line = re.sub(r"""("[^"]*"|'[^']*')""", "''", line).split("#")[0].strip()
    first = re.match(r"\w*", line)[0]
    if line.startswith(("//", "/*", "--")):
        return "Comment", {}
    if first.lower() in HEADERS and first not in HEADERS:
        return "KeywordCase", {"name": first, "right": first.lower()}
    if re.match(r"else\s+(?:if\b|[^:\s])", line):
        return "ElseIf", {}
    arrow = re.search(r"=>|=<|<>|=!", line)
    if arrow:
        return "Compare", {"name": arrow[0], "right": {"=>": ">=", "=<": "<="}.get(arrow[0], "!=")}
    if re.search(r"&&|\|\||!(?!=)", line):
        return "Symbols", {}
    if re.search(r"\bthen\b", line):
        return "Then", {}
    if re.match(r"(repeat|forever|loop)\b.*:$", line, re.I):
        return "Repeat", {}
    if re.search(r"\+\+|--$", line):
        return "PlusPlus", {}
    if first in ("if", "elif", "while") and re.search(r"[^=<>!:]=[^=]", line):
        return "Equals", {}
    for pattern, code in SYNTAX:
        if pattern.search(message):
            return code, {}
    if re.match(r"elif\s*:", line):
        return "Unfinished", {}
    if first in ("else", "elif"):
        return "ElseAlone", {"name": first}
    taken = re.match(r"(\w+)\s*=(?!=)", line)
    if taken and keyword.iskeyword(taken[1]):
        return "NameTaken", {"name": taken[1]}
    spaced = re.match(r"([^\W\d]\w*(?:[ -]+\w+)+)\s*=(?!=)", line)
    if spaced and not keyword.iskeyword(first):
        return "NameSpace", {"name": spaced[1], "right": re.sub(r"[ -]+", "_", spaced[1])}
    if message.startswith("cannot assign"):
        return "AssignLeft", {}
    if re.search(r"([=+\-*/%<>,]|\b(?:and|or|not|in))\s*:?$", line):
        return "Unfinished", {}
    if first in HEADERS and not line.endswith(":"):
        return "Colon", {}
    return "Syntax", {}


def meant(error):
    """The code of a refused line. A name nobody knows may just be misspelled."""
    code, params = error.code, dict(error.params)
    name, owner = params.get("name"), params.pop("owner", None)
    if code == "Method":
        right = OTHER_NAMES.get(name) or closest(name, METHODS)
    elif code == "NoFunction" and "." in name:
        module, word = name.split(".", 1)
        right = closest(word, LIBRARIES[module])
        right = right and f"{module}.{right}"
    elif code == "Import":
        right = closest(name, [m for m in MODULES if m != "studio"])
    elif code == "Unknown":
        if name.lower() in CONSTANTS:
            return "KeywordCase", {"name": name, "right": CONSTANTS[name.lower()]}
        name = owner or name
        right = closest(name, ["robot", *MODULES] if owner else [*BUILTINS, "sleep"])
        if not owner and not right and closest(name, METHODS):
            right = "robot." + closest(name, METHODS)
    else:
        right = None
    return ("Typo", {"name": name, "right": right}) if right and right != name else (code, params)


def arguments(statement):
    """The values written directly into a statement's calls."""
    head = getattr(statement, "test", None) or statement
    for call in ast.walk(head):
        if isinstance(call, ast.Call):
            yield from call.args
            yield from (kw.value for kw in call.keywords)


def number_text(value):
    return isinstance(value, str) and re.fullmatch(r"\s*-?\d+(?:[.,]\d+)?\s*", value)


def describe(error, block=None, statement=None):
    """Pick the code and its parameters for a line that Python itself accepts."""
    if isinstance(error, Refusal):
        return meant(error)
    message = str(error)
    code, params = "Statement" if block is None else "Step", {}
    for pattern, name in ROBOT:
        found = pattern.search(message)
        if found:
            code = name
            params = {k.rstrip("0123456789"): v.strip("'\"") for k, v in found.groupdict().items() if v}
            break
    values = list(arguments(statement)) if statement is not None else []
    if code == "Inputs":
        params.setdefault("name", block["op"] if block else "")
        if params["name"] == "wait" and message.count("Too many") and len(values) == 2:
            return "DecimalComma", {}
    if code == "Option":
        options = [o.strip().strip("'") for o in params["options"].split(",")]
        for value in values:
            if isinstance(value, ast.Name) and value.id in options:
                return "Quotes", {"name": value.id}
        for value in values:
            if isinstance(value, ast.Constant) and isinstance(value.value, str) and value.value not in options:
                right = closest(value.value, options) if len(value.value) > 2 else None
                if right:
                    return "Typo", {"name": value.value, "right": right}
        params["options"] = ", ".join(options[:6]) + (", …" if len(options) > 6 else "")
    if code == "Unset":
        name = params["name"]
        if name.lower() in CONSTANTS:
            return "KeywordCase", {"name": name, "right": CONSTANTS[name.lower()]}
    if code in ("NotNumber", "Whole", "Step") and block is not None:
        for value in block["args"]:
            if number_text(value):
                return "NumberText", {"name": value.strip()}
    return code, params


def entry(found, message, *, line=None, block=None, stage="python"):
    code, params = found
    message = re.sub(r"^(?:Line|lesson line) \d+(?: ·|:) ", "", message)
    return dict(code=code, params=params, stage=stage, detail=message,
                line=line if line is not None else getattr(block, "line", None),
                path=getattr(block, "path", None), op=block["op"] if block else None)


def refused(error):
    """Explain a step that stopped the simulation."""
    return entry(describe(error, error.block), str(error), block=error.block, stage="robot")


def locate(program):
    """Copy the program, remembering where each statement stood."""
    def copy(block, path):
        out = Located({k: v for k, v in block.items() if k not in ("body", "otherwise")})
        out.line, out.path = getattr(block, "line", None), path
        for field in ("body", "otherwise"):
            if field in block:
                out[field] = [copy(b, [*path, field, i]) for i, b in enumerate(block[field])]
        return out
    return [copy(stack, [i]) for i, stack in enumerate(program)]


def remove(blocks, target):
    for i, block in enumerate(blocks):
        if block is target:
            del blocks[i]
            return True
        if any(remove(block[f], target) for f in ("body", "otherwise") if f in block):
            return True
    return False


def names(block):
    """Variables a removed statement might have set. Their absence is not a second mistake."""
    if block["op"] in ("set", "change"):
        yield block["args"][0]
    for field in ("body", "otherwise"):
        for child in block.get(field, ()):
            yield from names(child)


def peel(program, check, stage, statements, gone):
    """Collect one problem per statement: note it, take it out, and check the rest."""
    found = []
    while len(found) < MAX_PROBLEMS:
        try:
            check(program)
            break
        except (ValueError, TypeError, ArithmeticError, RecursionError) as error:
            block = getattr(error, "block", None)
            line = getattr(block, "line", None)
            problem = entry(describe(error, block, statements.get(line)), str(error),
                            block=block, stage=stage)
            if problem["params"].get("name") not in gone:
                found.append(problem)
            if block is None or not remove(program, block):
                break
            gone.update(names(block))
    return found


def robot_problems(program, statements, gone):
    """Everything that keeps a valid program off the EV3."""
    found = peel(program, build, "robot", statements, gone) if program else []
    # Taking out the only wrong step also leaves nothing to run.
    return [p for p in found if p["code"] != "Empty" or len(found) == 1]


def in_order(found):
    seen, out = set(), []
    for p in sorted(found, key=lambda p: p["line"] or 0):
        if p["line"] is None or p["line"] not in seen:
            out.append(p)
        seen.add(p["line"])
    return out[:MAX_PROBLEMS]


def find(request):
    """All problems in a request. A syntax error stands alone: nothing after it can be read."""
    if "program" in request:
        program = locate(validate(request["program"]))
        return robot_problems(program, {}, set())
    text = request["source"]
    if len(text) > MAX_SOURCE_CHARS:
        return [entry(("TooLarge", {}), "")]
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError, RecursionError, MemoryError) as error:
        return [entry(syntax(error, text), getattr(error, "msg", None) or str(error),
                      line=getattr(error, "lineno", None))]
    statements, issues, gone = {}, [], set()
    for n in ast.walk(tree):
        if isinstance(n, ast.stmt) and not isinstance(n, (ast.FunctionDef, ast.With)):
            statements.setdefault(n.lineno, n)
    try:
        program = locate(stacks_of(text, issues))
    except (ValueError, TypeError, RecursionError) as error:
        line = getattr(error, "line", None)
        return [entry(describe(error, None, statements.get(line)), str(error), line=line)]
    found = []
    for error, n in issues:
        # One mistake often makes later lines fail too. Name the first one only.
        used = {x.id for x in ast.walk(n) if isinstance(x, ast.Name)}
        if not (getattr(error, "code", None) in FOLLOWING and used & gone):
            found.append(entry(describe(error, None, n), str(error), line=getattr(error, "line", n.lineno)))
        gone.update(x.id for x in ast.walk(n) if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Store))
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
            gone.add(n.name)
        if isinstance(n, (ast.Import, ast.ImportFrom)):
            gone.update(a.asname or a.name for a in n.names)
    # A function that mixes kinds is refused at each return and call. Its first return is enough.
    mixed = {p["params"]["name"]: p for p in reversed(in_order(found)) if p["code"] == "ReturnOne"}
    found = [p for p in found if p["code"] not in ("ReturnOne", "ReturnMany")
             or mixed.get(p["params"]["name"], p) is p]
    if not any(s["body"] for s in program) and found:
        return in_order(found)
    if not found and program and all(s["op"] == "define" for s in program):
        return [entry(("NeverCalled", {"name": program[0]["args"][0]}), "", line=program[0].line)]
    found += peel(program, validate, "python", statements, gone)
    robot = robot_problems(program, statements, gone)
    return in_order(found + [p for p in robot if p["code"] != "Empty" or not found])
