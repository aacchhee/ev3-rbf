"""Keep the student's own text when a lesson has been changed in blocks.

Only statements whose blocks changed are written anew. Everything else keeps its spacing, quotes and
comments. The result is read again, and must mean the same as the blocks.
"""

import ast
from difflib import SequenceMatcher
from io import StringIO
import re
from textwrap import indent
import tokenize

from .comments import tokens
from .language import HEAD, TAIL, natural, render, stacks_of, tidy, to_python, validate
from .reader import main_guard


class Lost(ValueError):
    """The text and the steps do not line up well enough to keep the text."""


def edited(program, previous):
    """The previous text with the changes that were made in blocks."""
    validate(program)
    if not previous or not previous.strip():
        return to_python(program, bare=True)
    wrapped = is_wrapped(previous)
    plain = to_python(program, bare=not wrapped)
    try:
        text = Text(previous).revise(program)
        if meaning(text) == meaning(plain) and comments(text) == comments(previous):
            return text
    except (Lost, ValueError, SyntaxError, tokenize.TokenError):
        pass
    return to_python(program, previous, bare=not wrapped)


def keeps(source):
    """Whether a change in blocks leaves the other lines of this text alone."""
    try:
        text = Text(source)
        return text.revise(text.program) == source
    except (Lost, ValueError, SyntaxError, tokenize.TokenError):
        return False


def meaning(source):
    """The stacks of a text. Their order on the canvas does not matter."""
    return sorted(map(render, stacks_of(source)))


def comments(source):
    return sorted(token.string for token in tokens(source))


def is_lesson(n):
    return isinstance(n, ast.FunctionDef) and (
        n.name == "lesson" or [ast.unparse(d) for d in n.decorator_list] == ["classroom"])


def is_wrapped(source):
    return any(map(is_lesson, ast.parse(source).body))


# The wrapper that lets a saved file run in any Python editor.

def inner_lines(source):
    """Lines that continue a string. Indentation there belongs to the text of the string."""
    inside, opened = set(), []
    for token in tokenize.generate_tokens(StringIO(source).readline):
        kind = tokenize.tok_name[token.type]
        if kind == "FSTRING_START":
            opened.append(token.start[0])
        first = opened.pop() if kind == "FSTRING_END" else token.start[0] if kind == "STRING" else token.end[0]
        inside.update(range(first + 1, token.end[0] + 1))
    return inside


def wrap(source):
    """The file to save: the student's text inside a lesson function."""
    try:
        if is_wrapped(source) or not source.strip():
            return source
        inside = inner_lines(source)
        lines = [line if i in inside or not line.strip() else "    " + line
                 for i, line in enumerate(source.rstrip("\n").split("\n"), 1)]
        text = HEAD + "\n".join(lines) + TAIL
        compile(text, "lesson", "exec")
        return text if meaning(text) == meaning(source) else source
    except (ValueError, SyntaxError, tokenize.TokenError):
        return source


def unwrap(source):
    """The student's own text from a file that Brick Studio saved. Other files stay as they are."""
    text = source.replace("\r\n", "\n")
    if not (text.startswith(HEAD) and text.endswith(TAIL)):
        return source
    try:
        inside = inner_lines(text)
        first = HEAD.count("\n")
        lines = text[len(HEAD):-len(TAIL)].split("\n")
        for i, line in enumerate(lines, first + 1):
            if i not in inside and line.strip():
                if not line.startswith("    "):
                    return source
                lines[i - first - 1] = line[4:]
        plain = "\n".join(lines) + "\n"
        return plain if meaning(plain) == meaning(text) else source
    except (ValueError, SyntaxError, tokenize.TokenError):
        return source


# Editing

class Part:
    """One statement, or several on the same line, with the steps that were read from it."""

    def __init__(self, n):
        self.nodes, self.steps = [n], []
        self.first = min([n.lineno, *(d.lineno for d in getattr(n, "decorator_list", ()))])
        self.last = n.end_lineno


def parts_of(nodes):
    out = []
    for n in sorted(nodes, key=lambda n: (n.lineno, n.col_offset)):
        part = Part(n)
        if out and part.first <= out[-1].last:
            out[-1].nodes.append(n)
            out[-1].last = max(out[-1].last, part.last)
        else:
            out.append(part)
    return out


def assign(parts, steps):
    """Give each statement its steps. They must come in the order of the text."""
    at = 0
    for step in steps:
        line = getattr(step, "line", None)
        while at < len(parts) and line is not None and line > parts[at].last:
            at += 1
        if line is None or at == len(parts) or not parts[at].first <= line <= parts[at].last:
            raise Lost("A step without a line of its own")
        parts[at].steps.append(step)


def align(parts, new):
    """For each statement, where its steps are now: exact matches first, then the same kinds of steps."""
    found = {}

    def look(a, b, c, d, key):
        old = [(i, key(step)) for i in range(a, b) for step in parts[i].steps]
        same = {}
        for tag, i, j, k, _ in SequenceMatcher(None, [x for _, x in old], [key(s) for s in new[c:d]],
                                               autojunk=False).get_opcodes():
            if tag == "equal":
                same.update((i + n, c + k + n) for n in range(j - i))
        at = 0
        for i in range(a, b):
            size = len(parts[i].steps)
            places = [same.get(at + n) for n in range(size)]
            if size and None not in places and places == list(range(places[0], places[0] + size)):
                found[i] = places[0]
            at += size

    look(0, len(parts), 0, len(new), render)
    exact = sorted(found.items())
    edges = [(-1, 0), *((i, at + len(parts[i].steps)) for i, at in exact)]
    for (i, c), (j, d) in zip(edges, [*exact, (len(parts), len(new))]):
        look(i + 1, j, c, d, kind)
    return found


def kind(step):
    return step["op"], step["args"][0] if step["op"] in ("set", "change", "call", "define") else None


class Text:
    def __init__(self, source):
        self.source = source
        self.lines = source.split("\n")
        self.program = stacks_of(source)
        self.inside = inner_lines(source)
        strings = re.findall(r"""(?<!["'\w])(["'])(?!\1)""", source)
        self.double = strings.count('"') > strings.count("'")
        tree = ast.parse(source).body
        self.lesson = next((n for n in tree if is_lesson(n)), None)
        self.items = []
        for n in tree:
            if n is self.lesson:
                self.items += n.body
            elif not main_guard(n):
                self.items.append(n)

    # Writing new text

    def written(self, steps, margin):
        """New lines for these steps."""
        return self.spelled("\n".join(map(render, natural(self.now, steps))), margin)

    def spelled(self, text, margin):
        text = tidy(text)
        if self.double:
            out = text.split("\n")
            for token in reversed(list(tokenize.generate_tokens(StringIO(text).readline))):
                if (token.type == tokenize.STRING and token.string[0] == "'" and token.start[0] == token.end[0]
                        and not re.search(r'["\\]', token.string)):
                    row, a, b = token.start[0] - 1, token.start[1], token.end[1]
                    out[row] = out[row][:a] + '"' + token.string[1:-1] + '"' + out[row][b:]
            text = "\n".join(out)
        return indent(text, margin).split("\n")

    def margin(self, line):
        text = self.lines[line - 1]
        return text[:len(text) - len(text.lstrip())]

    def notes(self, first, last):
        """The comments in these lines."""
        return [token for token in tokens(self.source) if first <= token.start[0] <= last]

    def rewritten(self, part, steps):
        """A changed statement. Its comments stay with it."""
        margin = self.margin(part.first)
        new, notes = self.written(steps, margin), self.notes(part.first, part.last)
        if len(notes) == 1 and (part.first == part.last or notes[0].start[0] == part.first):
            text = self.lines[notes[0].start[0] - 1]
            gap = re.search(r"\s*$", text[:notes[0].start[1]])[0]
            return [new[0] + (gap or "  ") + notes[0].string, *new[1:]]
        return [margin + note.string for note in notes] + new

    # Reading along

    def region(self, first, last, nodes, old, new):
        """Rewrite the statements of one block of text, from line first to line last."""
        parts = parts_of(nodes)
        assign(parts, old)
        places = align(parts, new)
        margin = self.margin(parts[0].first)
        out, at, line = [], 0, first
        active = [i for i, part in enumerate(parts) if part.steps]
        spoken = False      # a statement stands here already

        def add(end):
            nonlocal at, spoken
            if at < end:
                out.extend(self.written(new[at:end], margin))
                at, spoken = end, True

        for i, part in enumerate(parts):
            if i in places and i != (active or [None])[0]:
                add(places[i])      # new steps stand right below the statement before them
            out += self.lines[line - 1:part.first - 1]
            line = part.last + 1
            if i in places:
                add(places[i])
                steps = new[at:at + len(part.steps)]
                at += len(steps)
                out += self.statement(part, steps)
                spoken = True
            elif part.steps:
                out += [margin + note.string for note in self.notes(part.first, part.last)]
            elif new and all(isinstance(n, ast.Pass) for n in part.nodes):
                out += [margin + note.string for note in self.notes(part.first, part.last)]
            else:
                out += self.lines[part.first - 1:part.last]
                spoken = True
        add(len(new))
        if not spoken:
            out.append(margin + "pass")
        return out + self.lines[line - 1:last]

    def statement(self, part, new):
        old = part.steps
        if list(map(render, old)) == list(map(render, new)):
            return self.lines[part.first - 1:part.last]
        bodies = [i for i, step in enumerate(old) if "body" in step]
        n = part.nodes[0]
        if (len(part.nodes) == 1 and len(bodies) == 1 and getattr(n, "body", None)
                and not (n.lineno <= n.body[0].lineno <= self.header_end(n))
                and [kind(s)[0] for s in old] == [kind(s)[0] for s in new]):
            try:
                return self.compound(part, n, new, bodies[0])
            except Lost:
                pass
        return self.rewritten(part, new)

    def header_end(self, n):
        """The last line of the part up to the colon."""
        end = n.lineno
        for child in ast.iter_child_nodes(n):
            if child not in n.body and child not in getattr(n, "orelse", ()) and hasattr(child, "end_lineno"):
                end = max(end, child.end_lineno)
        return end

    def compound(self, part, n, new, at):
        """A statement with statements inside: write the first line anew only if it changed."""
        old = part.steps
        before, after = old[at], new[at]
        # A for loop counts in a step of its own, which has no line inside the loop.
        hidden = 0
        while hidden < len(before["body"]) and getattr(before["body"][hidden], "line", None) == n.lineno:
            hidden += 1
        ends = self.header_end(n)

        def head(steps, filling=()):
            shell = dict(steps[at], body=steps[at]["body"][:hidden] + list(filling))
            if "otherwise" in shell:
                shell["otherwise"] = []
            return [*steps[:at], shell, *steps[at + 1:]]

        if [s["op"] for s in before["body"][:hidden]] != [s["op"] for s in after["body"][:hidden]]:
            raise Lost("The loop counts in another way")
        lines = self.lines[part.first - 1:ends]
        if list(map(render, head(old))) != list(map(render, head(new))):
            margin = self.margin(n.lineno)
            if n.lineno != ends or part.first != n.lineno:
                raise Lost("The first line is long")
            shell = head(new, [{"op": "wait", "args": [0]}])
            fresh = "\n".join(map(render, natural(self.now, shell))).split("\n")
            fresh = fresh[:next(i for i, line in enumerate(fresh) if line.startswith("    "))]
            if len(fresh) != 1 or not fresh[0].endswith(":"):
                raise Lost("The loop needs more than one line")
            head_line = self.spelled(fresh[0] + "\n    pass", "")[0]
            if self.lines[n.lineno - 1].lstrip().startswith("elif"):
                head_line = "el" + head_line
            note = "".join("  " + token.string for token in self.notes(n.lineno, ends))
            lines = [margin + head_line + note]
        body_end = n.body[-1].end_lineno
        out = lines + self.region(ends + 1, body_end, n.body, before["body"][hidden:], after["body"][hidden:])
        if "otherwise" in before:
            first = n.orelse[0]
            if self.lines[first.lineno - 1].lstrip().startswith("elif"):
                out += self.lines[body_end:first.lineno - 1]
                inner = Part(first)
                inner.steps = before["otherwise"]
                if [s["op"] for s in inner.steps] != [s["op"] for s in after["otherwise"]]:
                    raise Lost("The other part has more steps now")
                if list(map(render, inner.steps)) == list(map(render, after["otherwise"])):
                    return out + self.lines[first.lineno - 1:part.last]
                return out + self.compound(inner, first, after["otherwise"], 0)
            word = next((i for i in range(body_end + 1, first.lineno)
                         if self.lines[i - 1].lstrip().startswith("else")), None)
            if word is None:
                raise Lost("The other part stands on one line")
            out += self.lines[body_end:word]
            out += self.region(word + 1, n.orelse[-1].end_lineno, n.orelse, before["otherwise"], after["otherwise"])
        elif getattr(n, "orelse", None):
            raise Lost("A loop with else")
        return out

    # The whole file

    def revise(self, program):
        self.now = program
        plain = next((s for s in self.program if s["op"] == "start" and getattr(s, "line", None) is None), None)
        stacks = [s for s in self.program if s is not plain]
        parts = parts_of(self.items)
        named = {}
        for stack in stacks:
            part = next((p for p in parts if p.first <= stack.line <= p.last), None)
            if part is None or id(part) in named or len(part.nodes) != 1:
                raise Lost("Two stacks from one place")
            named[id(part)] = stack
        # Which stack is which now? The same one, then one with the same name, then one of the same kind.
        left, pairs = list(program), {}
        old = [(id(plain), plain)] if plain else []
        old += [(key, stack) for key, stack in named.items()]
        for test in (lambda a, b: render(a) == render(b), lambda a, b: kind(a) == kind(b) and a["args"] == b["args"],
                     lambda a, b: kind(a) == kind(b), lambda a, b: a["op"] == b["op"]):
            for key, stack in old:
                match = next((b for b in left if test(stack, b)), None) if key not in pairs else None
                if match is not None:
                    pairs[key] = match
                    left.remove(match)
        flat = [n for p in parts if id(p) not in named for n in p.nodes]
        steps = pairs.get(id(plain), {"body": []})["body"] if plain else []
        loose = parts_of(flat)
        assign(loose, plain["body"] if plain else [])
        places = align(loose, steps)
        where = {part.first: (i, part) for i, part in enumerate(loose)}
        margin = self.margin(self.lesson.body[0].lineno) if self.lesson else ""
        first_step = next((i for i, part in enumerate(loose) if part.steps), None)
        out, line, at, spoken = [], 1, 0, False
        written = natural(program)
        late = [s for s in left if s["op"] != "define"]
        early = [s for s in left if s["op"] == "define"]
        last_item = parts[-1].last if parts else 0

        def stack_text(stack):
            i = next(i for i, s in enumerate(program) if s is stack)
            return self.spelled(render(written[i]), margin)

        def add(end):
            nonlocal at, spoken
            if at < end:
                out.extend(self.written(steps[at:end], margin))
                at, spoken = end, True

        def put_early():
            nonlocal spoken
            for stack in early:
                out.extend([*stack_text(stack), "", ""] if not margin else stack_text(stack))
                spoken = True
            early.clear()

        for part in parts:
            i, _ = where.get(part.first, (None, None))
            stack = named.get(id(part))
            known = i in places if stack is None else id(part) in pairs
            if i in places and i != first_step:
                add(places[i])
            out += self.lines[line - 1:part.first - 1]
            line = part.last + 1
            note = [self.margin(part.first) + n.string for n in self.notes(part.first, part.last)]
            if stack is not None:
                if known:
                    out += self.stack(part, stack, pairs[id(part)], written[
                        next(i for i, s in enumerate(program) if s is pairs[id(part)])])
                    spoken = True
                else:
                    out += note
                continue
            loose_part = loose[i]
            if known:
                put_early()
                add(places[i])
                new = steps[at:at + len(loose_part.steps)]
                at += len(new)
                out += self.statement(loose_part, new)
                spoken = True
            elif loose_part.steps:
                out += note
            elif all(isinstance(n, ast.Pass) for n in part.nodes) and (steps or left or named):
                out += note
            else:
                out += self.lines[part.first - 1:part.last]
                spoken = True
        put_early()
        add(len(steps))
        for stack in late:
            if out and out[-1].strip() and spoken:
                out.append("")
            out += stack_text(stack)
            spoken = True
        if not spoken:
            out.append(margin + "pass")
        out += self.lines[line - 1:] if last_item else self.lines
        return "\n".join(out)

    def stack(self, part, old, new, written):
        """An event or a function."""
        if render(old) == render(new):
            return self.lines[part.first - 1:part.last]
        n = part.nodes[0]
        ends = self.header_end(n)
        if n.body[0].lineno <= ends:
            return self.spelled(render(written), self.margin(part.first))
        lines = self.lines[part.first - 1:ends]
        if old["args"] != new["args"]:
            margin = self.margin(n.lineno)
            if ends != n.lineno or part.first != n.lineno:
                raise Lost("The first line is long")
            header = render(dict(written, body=[])).split("\n")[0]
            note = "".join("  " + token.string for token in self.notes(n.lineno, ends))
            lines = [margin + self.spelled(header + "\n    pass", "")[0] + note]
        body = self.region(ends + 1, n.body[-1].end_lineno, n.body, old["body"], new["body"])
        shared = written["body"][0]["names"] if written["body"] and written["body"][0]["op"] == "global" else []
        named = {name for g in ast.walk(n) if isinstance(g, ast.Global) for name in g.names}
        missing = [name for name in shared if name not in named]
        if missing:
            lines.append(self.margin(n.body[0].lineno) + "global " + ", ".join(missing))
        return lines + body
