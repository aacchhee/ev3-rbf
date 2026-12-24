"""Original classroom adaptations of two JK Brickworks machines, with project wiring."""

from model_base import Mechanism, Model, rock, travel
from robot import brick_method, command


class Telegraph(Mechanism):
    @command
    def stamp(self):
        """Press and lift a spring-loaded pen once, relative to the raised position."""
        rock(self, "A", 10)

    @command
    def carriage(self, degrees=10):
        self.motor("B", degrees=travel(degrees, 60), speed=15 if degrees > 0 else -15)

    @command
    def feed_paper(self, degrees=10):
        self.motor("C", degrees=travel(degrees, 60), speed=15 if degrees > 0 else -15)

    @brick_method(max_iterations=40)
    def read_code(self):
        """Sample one Morse letter every 50 ms. Prefix 1, then dot 0 or dash 1."""
        code = 1
        held = 0
        gap = 0
        ticks = 0
        while ticks < 40:
            ticks += 1
            if self.pressed():
                held += 1
                gap = 0
            else:
                if held > 0:
                    if code >= 16:
                        code = 0
                        break
                    code *= 2
                    if held >= 4:
                        code += 1
                    held = 0
                gap += 1
                if gap >= 6 and code > 1:
                    break
            self.wait(0.05)
        if gap < 6:
            code = 0
        return code

    @brick_method
    def letter_number(self, code):
        """Index the two halves of the Morse tree. Zero indicates an invalid letter."""
        number = 0
        if code >= 2 and code < 16:
            number = (0, 0, 5, 20, 9, 1, 14, 13, 19, 21, 18, 23, 4, 11, 7, 15)[code]
        elif code >= 16 and code < 32:
            number = (8, 22, 6, 0, 12, 0, 16, 10, 2, 24, 3, 25, 26, 17, 0, 0)[code - 16]
        return number

    @brick_method
    def print_letter(self, number):
        """Print one uppercase letter (A=1) with a 3 by 5 raster, row-major low bit first."""
        if number > 0 and number <= 26:
            if number <= 13:
                bits = (23530, 15083, 25166, 15211, 29647, 5071, 27470, 23533, 29847, 11044, 23277, 29257, 23549)[number - 1]
            else:
                bits = (24573, 11114, 4843, 20330, 23275, 14478, 9367, 31597, 11117, 24557, 23213, 9389, 29351)[number - 14]
            for _ in range(5):
                for _ in range(3):
                    if bits % 2 == 1:
                        self.stamp()
                    self.carriage(10)
                    bits //= 2
                self.carriage(-30)
                self.feed_paper(10)


class LuuMa(Mechanism):
    @command
    def lever(self, degrees=20):
        self.motor("A", degrees=travel(degrees, 30), speed=15 if degrees > 0 else -15)

    @command
    def lid(self, degrees=15):
        self.motor("B", degrees=travel(degrees, 25), speed=15 if degrees > 0 else -15)

    @command
    def evade(self, degrees=20):
        _ = travel(degrees, 30)
        self.motor("C", degrees=abs(degrees), speed=15 if degrees > 0 else -15)
        self.motor("C", degrees=abs(degrees), speed=-15 if degrees > 0 else 15)

    @brick_method
    def respond(self, style=0):
        """Six bounded response variations. Leave every axis at its starting position."""
        if style == 1:
            self.wait(0.4)
        elif style == 2:
            self.evade(20)
        elif style == 3:
            self.evade(-20)
        self.lid(15)
        if style == 4:
            self.wait(0.6)
        self.lever(20)
        if style == 5:
            self.wait(0.4)
        self.lever(-20)
        self.lid(-15)


WORKSHOP = {
    "telegraph": Model(31313, "Telegraph and Printer", Telegraph, "telegraph",
                       {"A": "medium", "B": "large", "C": "large", "1": "touch"}),
    "luuma": Model(31313, "LuuMa EV3", LuuMa, "luuma",
                   {"A": "medium", "B": "large", "C": "large", "1": "touch"}),
}
