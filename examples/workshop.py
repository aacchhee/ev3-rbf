"""Button-gated, offline programs for the workshop collection."""

from robot import brick_lesson
from workshop import LuuMa, Telegraph


@brick_lesson(robot=Telegraph)
def telegraph(r):
    code = r.read_code()
    letter = r.letter_number(code)
    r.log(code, letter)
    if letter == 0:
        r.show("Try again")
    else:
        r.show("A=1", letter)
        if r.button(2):
            r.print_letter(letter)


@brick_lesson(robot=LuuMa, max_iterations=12)
def luuma(r):
    held = 0
    count = 0
    tick = 0
    while tick < 12:
        tick += 1
        switch = r.pressed()
        if switch and not held:
            style = count % 6
            r.respond(style)
            count += 1
        r.log(switch, count)
        held = switch
        r.wait(0.1)


def cases(demo):
    # Dot then dash, followed by the end-of-letter gap.
    key = (100, 0, 0, 100, 100, 100, 100) + (0,)*6
    yield "telegraph", demo(telegraph, "https://www.youtube.com/watch?v=dIgSKPzLC9g",
                            "Decode and print one letter", {1: (16, key)}, (2,))
    yield "luuma", demo(luuma, "https://www.youtube.com/watch?v=6xCd55oSgO4",
                       "Six switch responses", {1: (16, (100, 0)*6)})
