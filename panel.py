"""Stock-firmware display and LED actions for classroom examples."""

from dataclasses import dataclass

import ev3_dc as ev

from logic import Expr, command
from outcomes import Result


COLORS = ("off", "green", "red", "orange", "green_flash", "red_flash",
          "orange_flash", "green_pulse", "red_pulse", "orange_pulse")


@dataclass(frozen=True)
class Panel:
    text: str
    label: str | None = None
    numbers: tuple[Expr, ...] = ()
    font: int = 0
    led: int | None = None
    drawing: str = ""

    def emit(self, p, values):
        if self.drawing:
            if self.drawing == "clear":
                p.emit(ev.opUI_Draw, ev.CLEAN)
            else:
                coords = []
                for operand, limit in zip(self.numbers, (177, 127, 177, 127)):
                    value = values.evaluate(operand)
                    if isinstance(value, int):
                        coords.append(value)
                    else:
                        p.jump(ev.opJr_Lt32, values.fault(Result.SCREEN), value, 0)
                        p.jump(ev.opJr_Gt32, values.fault(Result.SCREEN), value, limit)
                        small = p.local(2)
                        p.emit(ev.opMove32_16, value, small)
                        coords.append(small)
                p.emit(ev.opUI_Draw, ev.LINE if len(coords) == 4 else ev.PIXEL, 1, *coords)
            p.emit(ev.opUI_Draw, ev.UPDATE)
        elif self.led is not None:
            p.emit(ev.opUI_Write, ev.LED, self.led)
        elif self.label is not None:
            p.emit(ev.opUI_Draw, ev.CLEAN)
            p.emit(ev.opUI_Draw, ev.SELECT_FONT, self.font)
            p.emit(ev.opUI_Draw, ev.TEXT, 1, 2, 8, b"\x80" + self.label.encode("ascii") + b"\0")
            for row, number in enumerate(self.numbers):
                value = p.local(4)
                p.emit(ev.opMove32_F, values.evaluate(number), value)
                p.emit(ev.opUI_Draw, ev.VALUE, 1, 2, 38 + row * 28, value, 6, 0)
            p.emit(ev.opUI_Draw, ev.UPDATE)
            p.emit(ev.opUI_Draw, ev.SELECT_FONT, 0)
        else:
            raise ValueError("choose a label or LED pattern")


class PanelCommands:
    @command
    def clear_screen(self):
        self._record(Panel("Clear screen", drawing="clear"))

    def _draw(self, name, *coords):
        for value, limit in zip(coords, (177, 127, 177, 127)):
            if not (isinstance(value, Expr) and value.op == "var"
                    or type(value) is int and 0 <= value <= limit):
                raise ValueError("use named values or screen coordinates in x=0..177 and y=0..127")
        self._record(Panel(name + " " + ", ".join(map(str, coords)), numbers=coords, drawing=name))

    @command
    def pixel(self, x, y):
        self._draw("Pixel", x, y)

    @command
    def line(self, x1, y1, x2, y2):
        self._draw("Line", x1, y1, x2, y2)

    @command
    def led(self, color: str):
        """Set both status lights to a stock EV3 pattern."""
        if color not in COLORS:
            raise ValueError("choose an EV3 LED pattern")
        self._record(Panel(f"LED {color}", led=COLORS.index(color)))

    @command
    def show(self, label: str, *numbers: int, font=0):
        """Clear the display and show a short ASCII label with up to three values."""
        if type(font) is not int or font not in range(4):
            raise ValueError("choose font 0 to 3")
        if (not isinstance(label, str) or not label.isascii() or not label.isprintable()
                or not 1 <= len(label) <= (21, 28, 10, 21)[font]):
            raise ValueError("choose a short printable ASCII label that fits the font")
        if len(numbers) > 3:
            raise ValueError("show up to three named values")
        for n in numbers:
            if not (isinstance(n, Expr) and n.op == "var" or type(n) is int and abs(n) <= 32767):
                raise ValueError("show a named value or small integer")
        names = " ".join(map(str, numbers))
        self._record(Panel(f"Show {label} {names}".rstrip(), label, numbers, font))
