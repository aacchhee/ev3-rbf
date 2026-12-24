"""Compile checked integer expressions to the stock EV3 VM."""

import ev3_dc as ev

from logic import Expr, VALUE_LIMIT
from outcomes import Result
from sensors import SOURCES


COMPARE32 = {"<": ev.opJr_Lt32, "<=": ev.opJr_Lteq32, "==": ev.opJr_Eq32,
             "!=": ev.opJr_Neq32, ">=": ev.opJr_Gteq32, ">": ev.opJr_Gt32}


class Values:
    """Use aligned DATA32 storage and check every arithmetic result before reuse."""

    def __init__(self, program, fault, sample, encoder=None):
        self.p = program
        self.fault = fault
        self.sample = sample
        self.encoder = encoder
        self.variables = {}
        self.serial = 0

    def label(self):
        self.serial += 1
        return f"value_{self.serial}"

    def assign(self, action):
        self.store(action.name, self.evaluate(action.expr))

    def store(self, name, source):
        if name not in self.variables:
            self.variables[name] = self.p.local(4)
        self.p.emit(ev.opMove32_32, source, self.variables[name])

    def absolute(self, source):
        result, done = self.p.local(4), self.label()
        self.p.emit(ev.opMove32_32, source, result)
        self.p.jump(ev.opJr_Gteq32, done, result, 0)
        self.p.emit(ev.opSub32, 0, result, result)
        self.p.label(done)
        return result

    def evaluate(self, expr):
        """Return a constant or local operand. Evaluate sensor leaves left to right."""
        if not isinstance(expr, Expr):
            return expr
        p, op = self.p, expr.op
        if op == "int":
            return expr.value
        if op == "var":
            return self.variables[expr.value]
        if op == "encoder":
            return self.encoder(expr.value)
        if op == "button":
            key, result = p.local(), p.local(4)
            p.emit(ev.opUI_Button, ev.PRESSED, expr.value, key)
            p.emit(ev.opMove8_32, key, result)
            return result
        if op in SOURCES:
            sensor = SOURCES[op][0]
            raw = self.sample(sensor, expr.value, self.label())
            if sensor.raw_count:
                return raw[0]
            result = p.local(4)
            if op == "reflection":
                p.emit(ev.opMove8_32, raw, result)
            else:
                done = self.label()
                p.emit(ev.opMove32_32, 0, result)
                p.jump(ev.opJr_Lt8, done, raw, 50)
                p.emit(ev.opMove32_32, 1, result)
                p.label(done)
            return result
        x = self.evaluate(expr.args[0])
        if op == "abs":
            return self.absolute(x)
        result = p.local(4)
        if op == "lookup":
            # A small literal table becomes branches. No indirect memory accesses.
            done = self.label()
            for i, item in enumerate(expr.value):
                next_item = self.label()
                p.jump(ev.opJr_Neq32, next_item, x, i)
                p.emit(ev.opMove32_32, item, result)
                p.jump(ev.opJr, done)
                p.label(next_item)
            p.jump(ev.opJr, self.fault(Result.MATH))
            p.label(done)
            return result
        if op == "neg":
            p.emit(ev.opSub32, 0, x, result)
            return result
        y = self.evaluate(expr.args[1])
        if op in ("min", "max"):
            done = self.label()
            p.emit(ev.opMove32_32, x, result)
            p.jump(ev.opJr_Lteq32 if op == "min" else ev.opJr_Gteq32, done, x, y)
            p.emit(ev.opMove32_32, y, result)
            p.label(done)
            return result
        error = self.fault(Result.MATH)
        if op in ("//", "%"):
            # EV3 DIV32 truncates towards zero. Python floors the quotient.
            remainder, sign, done = p.local(4), p.local(4), self.label()
            p.jump(ev.opJr_Eq32, error, y, 0)
            p.emit(ev.opDiv32, x, y, result)
            p.emit(ev.opMul32, result, y, remainder)
            p.emit(ev.opSub32, x, remainder, remainder)
            p.emit(ev.opMul32, remainder, y, sign)
            p.jump(ev.opJr_Gteq32, done, sign, 0)
            p.emit(ev.opSub32, result, 1, result)
            p.emit(ev.opAdd32, remainder, y, remainder)
            p.label(done)
            return result if op == "//" else remainder
        p.emit({"+": ev.opAdd32, "-": ev.opSub32, "*": ev.opMul32}[op], x, y, result)
        p.jump(ev.opJr_Lt32, error, result, -VALUE_LIMIT)
        p.jump(ev.opJr_Gt32, error, result, VALUE_LIMIT)
        return result

    def drive(self, action):
        """Check the same limits as a literal drive, then narrow to VM motor widths."""
        p = self.p
        speed, turn = self.evaluate(action.speed), self.evaluate(action.turn)
        error = self.fault(Result.PARAMETERS)
        if action.seconds is not None:
            seconds = self.evaluate(action.seconds)
            p.jump(ev.opJr_Lt32, error, seconds, 1)
            p.jump(ev.opJr_Gt32, error, seconds, action.ms // 1000)
            amount = p.local(4)
            p.emit(ev.opMul32, seconds, 1000, amount)
        elif isinstance(action.rotations, Expr):
            rotations = self.evaluate(action.rotations)
            p.jump(ev.opJr_Lt32, error, rotations, 1)
            # 32767 * 360 * 100 still fits in DATA32.
            amount = p.local(4)
            p.emit(ev.opMul32, rotations, 360, amount)
        elif action.measured:
            amount = self.evaluate(action.degrees)
            p.jump(ev.opJr_Lt32, error, amount, 1)
        else:
            amount = action.ms
        magnitude = self.absolute(speed)
        p.jump(ev.opJr_Eq32, error, magnitude, 0)
        p.jump(ev.opJr_Gt32, error, magnitude, 100)
        ratio = self.absolute(turn)
        p.jump(ev.opJr_Gt32, error, ratio, 200)
        p.emit(ev.opSub32, 100, ratio, ratio)
        ratio = self.absolute(ratio)
        pivot, product = self.label(), p.local(4)
        p.jump(ev.opJr_Eq32, pivot, ratio, 0)
        p.emit(ev.opMul32, magnitude, ratio, product)
        p.jump(ev.opJr_Lt32, error, product, 100)
        if action.measured:
            p.emit(ev.opMul32, amount, ratio, product)
            p.jump(ev.opJr_Lt32, error, product, 100)
        p.label(pivot)
        wire_speed, wire_turn = p.local(), p.local(2)
        p.emit(ev.opMove32_8, speed, wire_speed)
        if len(action.ports) == 1:
            return wire_speed, 0, 0, amount
        if action.ports[0] < action.ports[1]:
            p.emit(ev.opSub32, 0, turn, product)
            p.emit(ev.opMove32_16, product, wire_turn)
        else:
            p.emit(ev.opMove32_16, turn, wire_turn)
        return wire_speed, wire_turn, turn, amount
