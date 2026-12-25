"""Shared vocabulary. A list is a menu, @ a name, other defaults are sockets."""

BLOCKS = {}
GROUPS = dict(Motors="#2465c5", Movement="#ad3782", Display="#7046c7", Sound="#b4387b",
              Events="#ac6500", Control="#bd510b", Sensors="#007e90", Operators="#26774e",
              Variables="#bd5009", **{"My Blocks": "#c03956"})


def add(op, label, kind="action", **args):
    BLOCKS[op] = dict(group=group, label=label, kind=kind, args=args)


PORT = list("ABCD")
PAIR = ["B", "A", "C", "D"]
UNIT = ["seconds", "degrees", "rotations"]
TURN = ["clockwise", "counterclockwise"]
BRAKE = ["brake", "hold", "float"]
PORTS = PORT + ["".join(x for i, x in enumerate(PORT) if mask & 1 << i)
                for mask in range(1, 16) if bin(mask).count("1") > 1]
CMP = ["<", ">", "=", "<=", ">="]
DIST = ["cm", "inches", "mm"]
STATE = ["pressed", "released"]
COLORS = ["red", "black", "blue", "green", "yellow", "white", "brown", "none"]
BUTTONS = ["center", "left", "right", "up", "down"]
ANGLE = CMP + ["changed by"]
LIGHT = ["green", "red", "orange", "green_pulse", "red_pulse", "orange_pulse",
         "green_flash", "red_flash", "orange_flash", "off"]
IMAGES = ["smile", "heart", "tick", "cross", "arrow", "surprised"]
SOUNDS = ["chime", "click", "alert", "pop"]

group = "Motors"
add("motor", "motor %1 %2 for %3 %4", ports=PORTS, direction=TURN, amount=1, unit=UNIT)
add("motor_at", "motor %1 for %2 %3 at %4 %", ports=PORTS, amount=1, unit=UNIT, speed=25)
add("motor_start", "start %1 %2", ports=PORTS, direction=TURN)
add("motor_stop", "stop motor %1", ports=PORTS)
add("motor_speed", "set %1 speed to %2 %", ports=PORTS, speed=25)
add("motor_brake", "set %1 to %2 at stop", ports=PORTS, mode=BRAKE)
add("motor_start_at", "start %1 at %2 % speed", ports=PORTS, speed=25)
add("motor_power", "start %1 at %2 % power", ports=PORTS, power=25)
add("reset_degrees", "reset %1 degrees", ports=PORTS)
add("degrees", "%1 degrees turned", "value", port=PORT)
add("speed", "%1 speed", "value", port=PORT)

group = "Movement"
add("move", "move %1 for %2 %3", direction=["forward", "backward"], amount=1, unit=UNIT)
add("steer", "steer %1 for %2 %3", turn=0, amount=1, unit=UNIT)
add("start_steer", "start moving with steering %1", turn=0)
add("stop_moving", "stop moving")
add("move_speed", "set movement speed to %1 %", speed=25)
add("wheels", "set left %1 and right %2", left=PAIR, right=["C", "A", "B", "D"])
add("move_brake", "set movement stop to %1", mode=BRAKE)
add("drive", "steer %1 for %2 %3 at %4 %", turn=0, amount=1, unit=UNIT, speed=25)
add("tank", "move for %1 %2 left %3 right %4", amount=1, unit=UNIT, left=25, right=25)
add("start_drive", "start steering %1 at %2 %", turn=0, speed=25)
add("start_tank", "start left %1 right %2", left=25, right=25)

group = "Display"
add("image_for", "show %1 for %2 seconds", image=IMAGES, seconds=1)
add("image", "show image %1", image=IMAGES)
add("write", "write %1 on line %2", text="Hello", line=1)
add("draw", "write %1 at x %2 y %3 in %4", text="Hi", x=0, y=0, font=["normal", "small", "large", "bold"])
add("clear", "clear display")
add("led", "set status light %1", color=LIGHT)

group = "Sound"
add("sound", "play %1 until done", name=SOUNDS)
add("start_sound", "start sound %1", name=SOUNDS)
add("beep", "beep %1 Hz for %2 s", hz=523, seconds=0.15)
add("start_beep", "start beep %1 Hz", hz=440)
add("stop_sounds", "stop all sounds")
add("volume", "set volume to %1 %", percent=20)
add("note", "play note %1 for %2 s", note=60, seconds=0.2)

group = "Events"
add("start", "when program starts", "hat")
add("when_color", "when %1 sees %2", "hat", port=3, color=COLORS)
add("when_touch", "when touch %1 is %2", "hat", port=1, state=STATE)
add("when_distance", "when distance %1 %2 %3 %4", "hat", port=4, test=CMP, value=15, unit=DIST)
add("when_angle", "when angle %1 %2 %3", "hat", port=2, test=ANGLE, value=45)
add("when_button", "when %1 is %2", "hat", button=BUTTONS, state=STATE)
add("when", "when %1", "hat", condition=True)
add("receive", "when I receive %1", "hat", message="go")
add("broadcast", "broadcast %1", message="go")
add("broadcast_wait", "broadcast %1 and wait", message="go")
add("when_timer", "when timer exceeds %1 s", "hat", seconds=1)

group = "Control"
add("wait", "wait %1 seconds", seconds=0.1)
add("wait_until", "wait until %1", condition=True)
add("repeat", "repeat %1 times", "loop", count=3)
add("forever", "forever", "loop")
add("until", "repeat until %1", "loop", condition=True)
add("if", "if %1 then", "loop", condition=True)
add("if_else", "if %1 then", "branch", condition=True)
add("stop", "stop %1", scope=["this stack", "all stacks", "exit program"])
add("stop_others", "stop other stacks")

group = "Sensors"
add("light_is", "reflection %1 %2 %3", "bool", port=3, test=CMP, value=35)
add("reflection", "reflection %1", "value", port=3)
add("calibrate", "calibrate %1 %2", port=3, level=["minimum", "maximum", "reset"])
add("wait_color", "wait for %1 to see %2", port=3, color=COLORS)
add("color_is", "%1 sees %2", "bool", port=3, color=COLORS)
add("color", "color ID %1", "value", port=3)
add("ambient_is", "ambient %1 %2 %3", "bool", port=3, test=CMP, value=40)
add("ambient", "ambient light %1", "value", port=3)
add("wait_touch", "wait for touch %1 %2", port=1, state=STATE)
add("pressed", "touch %1 is %2", "bool", port=1, state=STATE)
add("wait_distance", "wait for distance %1 %2 %3 %4", port=4, test=CMP, value=15, unit=DIST)
add("distance_is", "distance %1 %2 %3 %4", "bool", port=4, test=CMP, value=15, unit=DIST)
add("distance", "distance %1 in %2", "value", port=4, unit=DIST)
add("wait_angle", "wait for angle %1 %2 %3", port=2, test=ANGLE, value=45)
add("angle_is", "angle %1 %2 %3", "bool", port=2, test=ANGLE, value=45)
add("angle", "angle %1", "value", port=2)
add("reset_angle", "zero gyro %1", port=2)
add("gyro_rate", "angular speed %1", "value", port=2)
add("wait_button", "wait for %1 %2", button=BUTTONS, state=STATE)
add("button_is", "%1 is %2", "bool", button=BUTTONS, state=STATE)
add("button", "brick button", "value")
add("timer", "timer in seconds", "value")
add("reset_timer", "reset timer")

group = "Operators"
add("random", "random %1 to %2", "value", low=1, high=10)
for op, sign in zip(("plus", "minus", "multiply", "divide", "less", "equal", "greater"),
                    ("+", "−", "×", "÷", "<", "=", ">")):
    add(op, "%1 " + sign + " %2", "bool" if sign in "<=>" else "value", a=1, b=2)
add("and", "%1 and %2", "bool", a=True, b=True)
add("or", "%1 or %2", "bool", a=True, b=False)
add("not", "not %1", "bool", a=True)
add("join", "join %1 and %2", "value", a="Hi ", b="there")
add("length", "length of %1", "value", text="Hello")
add("mod", "%1 mod %2", "value", a=5, b=2)
add("round", "round %1", "value", value=1.5)
add("math", "%1 of %2", "value", function="abs floor ceil sqrt sin cos tan asin acos atan ln log exp pow10".split(), value=1)

group = "Variables"
add("variable", "%1", "value", name="@score")
add("set", "set %1 to %2", name="@score", value=0)
add("change", "change %1 by %2", name="@score", value=1)
add("items", "list %1", "value", name="@scores")
add("append", "add %1 to %2", value=1, name="@scores")
add("delete", "delete item %1 of %2", index=1, name="@scores")
add("delete_all", "empty list %1", name="@scores")
add("insert", "insert %1 at %2 in %3", value=1, index=1, name="@scores")
add("replace", "replace item %1 of %2 with %3", index=1, name="@scores", value=5)
add("item", "item %1 of %2", "value", index=1, name="@scores")
add("size", "length of list %1", "value", name="@scores")

group = "My Blocks"
add("define", "define %1 with inputs %2", "hat", name="@greet", params="@value")
add("call", "run %1 with %2", name="@greet", arguments="Hi")
add("args", "inputs %1 and %2", "value", a=1, b=2)
