"""Advisory only. Inspect a loop's syntax without running the lesson or changing its timing."""

import ast


# Shared by the Python-only preview, the simulator and both Studio shells.
POLL_ADVICE = {
    "en": "The brick can read the sensor faster than the simulator and reach the loop limit early. "
          "Add a wait of 0.1 seconds on every pass.",
    "nb": "EV3-klossen kan lese sensoren raskere enn simulatoren og nå løkkegrensen tidlig. "
          "Legg inn en ventetid på 0,1 sekunder i hver runde.",
    "de": "Der EV3-Stein kann den Sensor schneller abfragen als der Simulator und das Schleifenlimit "
          "früher erreichen. Füge in jedem Durchlauf eine Wartezeit von 0,1 Sekunden ein.",
    "ru": "Блок EV3 может опрашивать датчик быстрее симулятора и раньше достичь предела повторений. "
          "Добавьте ожидание на 0,1 секунды в каждый проход цикла.",
}


def advice(lang):
    return POLL_ADVICE.get(lang, POLL_ADVICE["en"])


def _positive(value, known):
    return ((isinstance(value, ast.Constant) and type(value.value) in (int, float) and value.value > 0)
            or (isinstance(value, ast.Name) and value.id in known))


def _positive_inputs(fn, arg, known):
    """Propagate proven positive, read-only inputs through My Block calls."""
    # A call supplies one value or a chain of robot.args() pairs.
    values = []
    while (isinstance(arg, ast.Call) and isinstance(arg.func, ast.Attribute)
           and arg.func.attr == "args"):
        values.append(arg.args[0])
        arg = arg.args[1]
    values.append(arg)
    written = {n.id for n in ast.walk(fn) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)}
    return frozenset(p.arg for p, v in zip(fn.args.args, values)
                     if p.arg not in written and _positive(v, known))


def quick_poll(loop, sensors, timed, definitions=None):
    """Can a path sample an input and reach the next test without a blocking action?"""
    def reads(node):
        return any(isinstance(x, ast.Call) and isinstance(x.func, ast.Attribute)
                   and x.func.attr in sensors for x in ast.walk(node))

    summaries = {}

    def helper(call, known):
        if not (definitions and isinstance(call.func, ast.Attribute) and call.func.attr == "call"
                and len(call.args) == 2 and isinstance(call.args[0], ast.Constant)):
            return {False}
        fn = definitions.get(call.args[0].value)
        if fn is None:
            return {False}
        positive = _positive_inputs(fn, call.args[1], known)
        key = (fn.name, positive)
        if key not in summaries:
            # Bound analysis even for recursive or highly branching calls.
            if len(summaries) >= 400:
                return {False}
            summaries[key] = {False}
            summaries[key] = paths(fn.body, {False}, positive)[0]
        return summaries[key]

    def paths(body, states, known=frozenset()):
        # Each still-undelayed path either has or hasn't sampled an input.
        # There are at most two states even in a long sequence of branches.
        continued = set()
        for stmt in body:
            if not states:
                break
            if isinstance(stmt, ast.Break):
                states = set()
            elif isinstance(stmt, ast.Continue):
                continued.update(states)
                states = set()
            elif isinstance(stmt, ast.If):
                incoming = {True} if reads(stmt.test) else states
                yes, skip_yes = paths(stmt.body, incoming, known)
                no, skip_no = paths(stmt.orelse, incoming, known)
                states = yes | no
                continued.update(skip_yes | skip_no)
            elif isinstance(stmt, (ast.For, ast.While)):
                # A nested while may skip its entire body. Only a positive
                # literal repeat guarantees at least one pass.
                if isinstance(stmt, ast.While) and reads(stmt.test):
                    states = {True}
                after, skip = paths(stmt.body, states, known)
                positive = (isinstance(stmt, ast.For) and isinstance(stmt.iter, ast.Call)
                            and stmt.iter.args and isinstance(stmt.iter.args[0], ast.Constant)
                            and type(stmt.iter.args[0].value) is int and stmt.iter.args[0].value > 0)
                if positive and not any(isinstance(x, ast.Break) for x in ast.walk(stmt)):
                    states = after | skip
                else:
                    states = states | after | skip
            else:
                if reads(stmt):
                    states = {True}
                if isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Call):
                    if timed(stmt.value, lambda value: _positive(value, known)):
                        states = set()
                    else:
                        effect = helper(stmt.value, known)
                        states = {old or sampled for old in states for sampled in effect}
        return states, continued

    end, continued = paths(loop.body, {reads(loop.test)})
    return True in end or True in continued
