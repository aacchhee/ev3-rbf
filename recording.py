"""Bounded, column-oriented sensor data written by a lesson on the EV3."""

import ev3_dc as ev


LOG_PATH = "../prjs/PyRBF/Samples.bin"
MAX_ROWS = 100  # WRITE32 uses a signed DATA8 index.
PREFIX = "PyRBF1 elapsed_ms,"


def _string(text):
    # Use the same inline string operand as EV3Basic and the fault display.
    return b"\x80" + text.encode("ascii") + b"\0"


class Recording:
    """Reserve the file before motion. Buffer in RAM until the pair is released."""

    def __init__(self, p, names):
        self.p, self.names = p, names
        self.handle, self.rows = p.local(2), p.local()
        self.start, self.temp = p.local(4), p.local(4)
        self.size = p.local(2)
        self.columns = [p.local(4, count=MAX_ROWS) for _ in range(len(names) + 1)]
        p.emit(ev.opFile, ev.OPEN_WRITE, _string(LOG_PATH), self.handle)
        header = PREFIX + ",".join(names) + "\n"
        p.emit(ev.opFile, ev.WRITE_TEXT, self.handle, ev.DEL_NONE, _string(header))
        p.emit(ev.opMove8_8, 0, self.rows)
        p.emit(ev.opTimer_Read, self.start)

    def append(self, variables):
        # The compiler proves the row bound across both arms and all repeats.
        p = self.p
        p.emit(ev.opTimer_Read, self.temp)
        p.emit(ev.opSub32, self.temp, self.start, self.temp)
        p.emit(ev.opWrite32, self.temp, self.rows, self.columns[0])
        for name, column in zip(self.names, self.columns[1:]):
            p.emit(ev.opWrite32, variables[name], self.rows, column)
        p.emit(ev.opAdd8, self.rows, 1, self.rows)

    def finish(self, success):
        p = self.p
        p.emit(ev.opFile, ev.WRITE_BYTES, self.handle, 1, self.rows)
        p.emit(ev.opMove8_32, self.rows, self.temp)
        p.emit(ev.opMul32, self.temp, 4, self.temp)
        p.emit(ev.opMove32_16, self.temp, self.size)
        for column in self.columns:
            p.emit(ev.opFile, ev.WRITE_BYTES, self.handle, self.size, column)
        footer = "DONE" if success else "FAIL"
        p.emit(ev.opFile, ev.WRITE_TEXT, self.handle, ev.DEL_NONE, _string(footer))
        p.emit(ev.opFile, ev.CLOSE, self.handle)
