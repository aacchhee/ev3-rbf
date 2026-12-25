"""Retain Python comments as source text, never as translated block fields."""

import ast
from collections import Counter
from difflib import SequenceMatcher
from io import StringIO
import tokenize


def tokens(source):
    return [tok for tok in tokenize.generate_tokens(StringIO(source).readline)
            if tok.type == tokenize.COMMENT]


def anchors(source):
    """A statement has an identity independent of its indentation and literal values."""
    lines = source.split("\n")
    output = {}
    for stmt in ast.walk(ast.parse(source)):
        if not isinstance(stmt, ast.stmt):
            continue
        key = type(stmt).__name__
        if isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Call):
            key += ":" + ast.unparse(stmt.value.func)
        elif isinstance(stmt, (ast.Assign, ast.AugAssign)):
            key += ":" + ast.unparse(stmt.targets[0] if isinstance(stmt, ast.Assign) else stmt.target)
        elif isinstance(stmt, ast.FunctionDef):
            key += ":" + stmt.name
            for decorator in stmt.decorator_list:
                output[decorator.lineno-1] = ("decorator", ast.unparse(decorator))
        elif isinstance(stmt, ast.With):
            key += ":" + ast.unparse(stmt.items[0].context_expr.func)
        elif isinstance(stmt, ast.If) and stmt.orelse:
            for lineno in range(stmt.body[-1].end_lineno, stmt.orelse[0].lineno):
                if lines[lineno].lstrip().startswith("else:"):
                    output[lineno] = ("else", "else")
        output[stmt.lineno-1] = (key, ast.unparse(stmt).split("\n", 1)[0])
    return sorted(output.items())


def matches(old, new):
    """Match intact statements first and then corresponding edited statements."""
    mapping = {}
    diff = SequenceMatcher(None, [x[1] for x in old], [x[1] for x in new], autojunk=False)
    for tag, a, b, c, d in diff.get_opcodes():
        if tag == "equal":
            for i, j in zip(range(a, b), range(c, d)):
                mapping[old[i][0]] = new[j][0]
        elif tag == "replace":
            changed = SequenceMatcher(None, [x[1][0] for x in old[a:b]],
                                      [x[1][0] for x in new[c:d]], autojunk=False)
            for i, j, n in changed.get_matching_blocks():
                for offset in range(n):
                    mapping[old[a+i+offset][0]] = new[c+j+offset][0]
    return mapping


def preserve(source, generated):
    """Keep every comment, even from a deleted statement or a multiline expression."""
    if not source:
        return generated
    comments = tokens(source)
    if not comments:
        return generated
    original = source.split("\n")
    lines = generated.rstrip("\n").split("\n")
    old, new = anchors(source), anchors(generated)
    mapping = matches(old, new)
    before = {}
    inline = set()
    for token in comments:
        row, col = token.start
        row -= 1
        if original[row][:col].strip() and row in mapping and mapping[row] not in inline:
            index = mapping[row]
            lines[index] += "  " + token.string
            inline.add(index)
            continue
        # An orphan stays just before the next surviving statement or at file end.
        target = next((mapping[i] for i, _ in old if i >= row and i in mapping), len(lines))
        indent = ""
        if target < len(lines):
            line = lines[target]
            indent = line[:len(line) - len(line.lstrip())]
        before.setdefault(target, []).append(indent + token.string)
    result = []
    for i in range(len(lines) + 1):
        result.extend(before.get(i, ()))
        if i < len(lines):
            result.append(lines[i])
    output = "\n".join(result) + "\n"
    if Counter(c.string for c in tokens(output)) != Counter(c.string for c in comments):
        raise ValueError("Cannot preserve comments safely")
    return output
