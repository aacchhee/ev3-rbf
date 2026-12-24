"""Stock-firmware display and LED actions for classroom examples."""

from dataclasses import dataclass

import ev3_dc as ev

from logic import Expr, command


COLORS = ("off", "green", "red", "orange", "green_flash", "red_flash",
          "orange_flash", "green_pulse", "red_pulse", "orange_pulse")


@dataclass(frozen=True)
class Panel:
    text: str
    label: str | None = None
    numbers: tuple[Expr, ...] = ()
    font: int = 0
    led: int | None = None

    def emit(self, p, values):
        if self.led is not None:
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
