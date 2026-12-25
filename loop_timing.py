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


def quick_poll(loop, sensors, definitions=None):
    """Can a path read an input and reach the next test without a positive wait?"""
    def reads(node):
        return any(isinstance(x, ast.Call) and isinstance(x.func, ast.Attribute)
                   and x.func.attr in sensors for x in ast.walk(node))

    def delay(statement):
        if not isinstance(statement, ast.Expr) or not isinstance(statement.value, ast.Call):
            return False
        call = statement.value
        if not isinstance(call.func, ast.Attribute) or call.func.attr != "wait":
            return False
        seconds = call.args[0] if call.args else next(
            (kw.value for kw in call.keywords if kw.arg == "seconds"), None)
        return (isinstance(seconds, ast.Constant) and type(seconds.value) in (int, float)
                and seconds.value > 0)

    summaries = {}

    def helper(call):
        if (definitions and isinstance(call.func, ast.Attribute) and call.func.attr == "call"
                and call.args and isinstance(call.args[0], ast.Constant)):
            name = call.args[0].value
            if name in definitions:
                if name not in summaries:
                    # A cycle cannot prove that every path waits.
                    summaries[name] = {False}
                    summaries[name] = paths(definitions[name], {False})[0]
                return summaries[name]
        return {False}

    def paths(body, states):
        # Each still-undelayed path either has or hasn't sampled an input.
        # There are at most two states even in a long sequence of branches.
        continued = set()
        for stmt in body:
            if not states:
                break
            if delay(stmt) or isinstance(stmt, ast.Break):
                states = set()
            elif isinstance(stmt, ast.Continue):
                continued.update(states)
                states = set()
            elif isinstance(stmt, ast.If):
                incoming = {True} if reads(stmt.test) else states
                yes, skip_yes = paths(stmt.body, incoming)
                no, skip_no = paths(stmt.orelse, incoming)
                states = yes | no
                continued.update(skip_yes | skip_no)
            elif isinstance(stmt, (ast.For, ast.While)):
                # A nested while may skip its entire body. Only a positive
                # literal repeat guarantees at least one pass.
                if isinstance(stmt, ast.While) and reads(stmt.test):
                    states = {True}
                after, skip = paths(stmt.body, states)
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
                    effect = helper(stmt.value)
                    states = {old or sampled for old in states for sampled in effect}
        return states, continued

    end, continued = paths(loop.body, {reads(loop.test)})
    return True in end or True in continued
