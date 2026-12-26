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

MAX_PROBLEMS = 20
METHODS = [op for op, spec in BLOCKS.items()
           if op not in OPS and spec["group"] != "Variables" and spec["kind"] not in ("hat", "loop", "branch")]
HEADERS = ("if", "elif", "else", "while", "for", "def", "with")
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
    (r"Dynamic settings", "Setting"),
    (r"Measured tank moves", "Tank"),
    (r"(?P<op>\w+) needs the classroom runtime", "RobotOnly"),
    (r"Too many inputs for (?P<name>\w+)|(?P<name2>\w+) needs \w+$|Check the (?P<name3>\w+) inputs|"
     r"Check the inputs for (?P<name4>\w+)|Use one duration, speed and turn|"
     r"Use seconds, degrees or rotations", "Inputs"),
    (r"(?P<name>\w+) needs a \w+ from \[(?P<options>.*)\]", "Option"),
    (r"Choose a Python name instead of (?P<name>.+)", "Name"),
    (r"use a frequency of 250 to 10000 Hz|Use a MIDI note", "Tone"),
    (r"use 0\.001 to 10 seconds per action", "Seconds"),
    (r"add at least one action", "Empty"),
    (r"use robot\.pressed\(1\) or a comparison", "Condition"),
    (r"assign (?P<name>\w+) before using it", "Unset"),
    (r"use integer (?:arithmetic|values)|must be an integer from 0 to 100", "Whole"),
    (r"repeat count must be|with a fixed count", "Count"),
    (r"use a literal number|Use literal tones|Use a fixed (?:distance|steering)|whole millimeters", "Fixed"),
    (r"choose a sensor port|choose sensor port|touch input from 1 to 4", "Port"),
    (r"speed must be|nonzero (?:integer )?speed|speeds from|turn must be", "Speed"),
    (r"travel must round|inner (?:speed|travel)", "Travel"),
    (r"limit of|loops exceed|exceed \d+|at most 400 blocks|more than 32767|too large", "Long"),
    (r"Set one distinct wheel pair|two different motor ports|different left and right", "Wheels"),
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
    if re.match(r"else\s+if\b", line):
        return "ElseIf", {}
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


def habit(statement):
    """Name a readable line that robot programs cannot use, from its shape."""
    n = statement
    if isinstance(n, (ast.Import, ast.ImportFrom)):
        return "Import", {}
    if isinstance(n, ast.Return):
        return "Return", {}
    if isinstance(n, (ast.Break, ast.Continue)):
        return "Break", {}
    if isinstance(n, ast.Assign) and (len(n.targets) > 1 or isinstance(n.targets[0], ast.Tuple)):
        return "OneName", {}
    if isinstance(n, ast.Expr) and not isinstance(n.value, (ast.Call, ast.Attribute)):
        return "NoEffect", {}
    head = n.test if isinstance(n, (ast.If, ast.While)) else n.iter if isinstance(n, ast.For) else n
    nodes = list(ast.walk(head))
    called = {id(x.func) for x in nodes if isinstance(x, ast.Call)}
    for x in nodes:
        if isinstance(x, ast.Call) and isinstance(x.func, ast.Name):
            name = x.func.id
            if name in ("print", "input"):
                return name.capitalize(), {}
            if name in BLOCKS:
                return "NeedRobot", {"name": name}
            if name != "range":
                return "Unknown", {"name": name}
        elif isinstance(x, ast.Attribute):
            owner = x.value.id if isinstance(x.value, ast.Name) else None
            if (owner, x.attr) == ("time", "sleep"):
                return "Sleep", {}
            if owner is None:
                return "Unknown", {"name": x.attr}
            if owner != "robot":
                right = closest(owner, ["robot"])
                return ("Typo", {"name": owner, "right": right}) if right else (
                    "Unknown", {"name": f"{owner}.{x.attr}"})
            if x.attr not in BLOCKS and x.attr != "drive":
                right = closest(x.attr, METHODS)
                return ("Typo", {"name": x.attr, "right": right}) if right else ("Method", {"name": x.attr})
            if id(x) not in called:
                return "NeedCall", {"name": x.attr}
            if isinstance(n, ast.Expr) and x is getattr(n.value, "func", None) and \
                    BLOCKS[x.attr]["kind"] in ("value", "bool"):
                return "UseValue", {"name": x.attr}
        elif isinstance(x, ast.Compare) and len(x.ops) > 1:
            return "Between", {}
        elif isinstance(x, ast.Tuple) and all(isinstance(v, ast.Constant) for v in x.elts):
            return "DecimalComma", {}
        elif isinstance(x, (ast.List, ast.Dict, ast.Set, ast.Tuple, ast.ListComp, ast.JoinedStr)):
            return "List", {}
    if isinstance(n, ast.For):
        return "For", {}
    return None


def arguments(statement):
    """The values written directly into a statement's calls."""
    head = getattr(statement, "test", None) or statement
    for call in ast.walk(head):
        if isinstance(call, ast.Call):
            yield from call.args
            yield from (kw.value for kw in call.keywords)


def number_text(value):
    return isinstance(value, str) and re.fullmatch(r"\s*-?\d+(?:[.,]\d+)?\s*", value)


def describe(message, block=None, statement=None):
    """Pick the code and its parameters for a line that Python itself accepts."""
    if statement is not None and block is None:
        found = habit(statement)
        if found:
            return found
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
    if code in ("Fixed", "Whole", "Step") and block is not None:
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
            problem = entry(describe(str(error), block, statements.get(line)), str(error),
                            block=block, stage=stage)
            if problem["params"].get("name") not in gone:
                found.append(problem)
            if block is None or not remove(program, block):
                break
            gone.update(names(block))
    return found


def robot_problems(program, statements, gone):
    """Everything that keeps a valid program off the EV3."""
    start = next((s for s in program if s["op"] == "start"), None)
    found = [entry(("Stacks", {}), "Concurrent events and My Blocks need the classroom runtime",
                   block=s, stage="robot") for s in program if s is not start]
    if start is not None:
        found += peel([start], build, "robot", statements, gone)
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
        line = re.match(r"Line (\d+)", str(error))
        line = int(line[1]) if line else None
        return [entry(describe(str(error), None, statements.get(line)), str(error), line=line)]
    found = []
    for error, n in issues:
        found.append(entry(describe(str(error), None, n), str(error), line=n.lineno))
        gone.update(x.id for x in ast.walk(n) if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Store))
    if not any(s["body"] for s in program) and found:
        return in_order(found)
    found += peel(program, validate, "python", statements, gone)
    robot = robot_problems(program, statements, gone)
    return in_order(found + [p for p in robot if p["code"] != "Empty" or not found])
