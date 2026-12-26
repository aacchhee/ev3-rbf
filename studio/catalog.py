"""Shared vocabulary. A list is a menu, @ a name, other defaults are sockets."""

BLOCKS = {}
GROUPS = dict(Motors="#2465c5", Movement="#ad3782", Display="#7046c7", Sound="#b4387b",
              Events="#ac6500", Control="#bd510b", Sensors="#007e90", Operators="#26774e",
              Variables="#bd5009", **{"My Blocks": "#c03956"})


def add(op, kind="action", **args):
    BLOCKS[op] = dict(group=group, kind=kind, args=args)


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

# What robot.color() and robot.button() return for each name.
NUMBERS = {"color": ("none", "black", "blue", "green", "yellow", "red", "white", "brown"),
           "button": ("none", "left", "center", "right", "up", "down")}

group = "Motors"
add("motor", ports=PORTS, direction=TURN, amount=1, unit=UNIT)
add("motor_at", ports=PORTS, amount=1, unit=UNIT, speed=25)
add("motor_to", port=PORT, angle=90, speed=25)
add("motor_start", ports=PORTS, direction=TURN)
add("motor_stop", ports=PORTS)
add("motor_speed", ports=PORTS, speed=25)
add("motor_brake", ports=PORTS, mode=BRAKE)
add("motor_start_at", ports=PORTS, speed=25)
add("motor_power", ports=PORTS, power=25)
add("reset_degrees", ports=PORTS)
add("degrees", "value", port=PORT)
add("speed", "value", port=PORT)

group = "Movement"
add("move", direction=["forward", "backward"], amount=1, unit=UNIT)
add("steer", turn=0, amount=1, unit=UNIT)
add("start_steer", turn=0)
add("stop_moving")
add("move_speed", speed=25)
add("wheels", left=PAIR, right=["C", "A", "B", "D"])
add("move_brake", mode=BRAKE)
add("drive", turn=0, amount=1, unit=UNIT, speed=25)
add("tank", amount=1, unit=UNIT, left=25, right=25)
add("start_drive", turn=0, speed=25)
add("start_tank", left=25, right=25)

group = "Display"
add("image_for", image=IMAGES, seconds=1)
add("image", image=IMAGES)
add("write", text="Hello", line=1)
add("draw", text="Hi", x=0, y=0, font=["normal", "small", "large", "bold"])
add("line", x1=0, y1=0, x2=177, y2=127)
add("pixel", x=89, y=64)
add("clear")
add("led", color=LIGHT)

group = "Sound"
add("sound", name=SOUNDS)
add("start_sound", name=SOUNDS)
add("beep", hz=523, seconds=0.15)
add("start_beep", hz=440)
add("stop_sounds")
add("volume", percent=20)
add("note", note=60, seconds=0.2)

group = "Events"
add("start", "hat")
add("when_color", "hat", port=3, color=COLORS)
add("when_touch", "hat", port=1, state=STATE)
add("when_distance", "hat", port=4, test=CMP, value=15, unit=DIST)
add("when_angle", "hat", port=2, test=ANGLE, value=45)
add("when_button", "hat", button=BUTTONS, state=STATE)
add("when", "hat", condition=True)
add("receive", "hat", message="go")
add("broadcast", message="go")
add("broadcast_wait", message="go")
add("when_timer", "hat", seconds=1)

group = "Control"
add("wait", seconds=0.1)
add("wait_until", condition=True)
add("repeat", "loop", count=3)
add("forever", "loop")
add("until", "loop", condition=True)
add("if", "loop", condition=True)
add("if_else", "branch", condition=True)
add("stop", scope=["this stack", "all stacks", "exit program"])
add("stop_others")

group = "Sensors"
add("light_is", "bool", port=3, test=CMP, value=35)
add("reflection", "value", port=3)
add("calibrate", port=3, level=["minimum", "maximum", "reset"])
add("wait_color", port=3, color=COLORS)
add("color_is", "bool", port=3, color=COLORS)
add("color", "value", port=3)
add("ambient_is", "bool", port=3, test=CMP, value=40)
add("ambient", "value", port=3)
add("wait_touch", port=1, state=STATE)
add("pressed", "bool", port=1, state=STATE)
add("wait_distance", port=4, test=CMP, value=15, unit=DIST)
add("distance_is", "bool", port=4, test=CMP, value=15, unit=DIST)
add("distance", "value", port=4, unit=DIST)
add("wait_angle", port=2, test=ANGLE, value=45)
add("angle_is", "bool", port=2, test=ANGLE, value=45)
add("angle", "value", port=2)
add("reset_angle", port=2)
add("gyro_rate", "value", port=2)
add("rgb", "value", part=["red", "green", "blue"], port=3)
add("proximity", "value", port=4)
add("remote", "value", port=4, channel=1)
add("beacon_heading", "value", port=4)
add("beacon_distance", "value", port=4)
add("wait_button", button=BUTTONS, state=STATE)
add("button_is", "bool", button=BUTTONS, state=STATE)
add("button", "value")
add("timer", "value")
add("reset_timer")

group = "Operators"
add("random", "value", low=1, high=10)
for op, sign in zip(("plus", "minus", "multiply", "divide", "less", "equal", "greater"),
                    ("+", "−", "×", "÷", "<", "=", ">")):
    add(op, "bool" if sign in "<=>" else "value", a=1, b=2)
add("and", "bool", a=True, b=True)
add("or", "bool", a=True, b=False)
add("not", "bool", a=True)
add("join", "value", a="Hi ", b="there")
add("length", "value", text="Hello")
add("mod", "value", a=5, b=2)
add("round", "value", value=1.5)
add("math", "value", function="abs floor ceil sqrt sin cos tan asin acos atan ln log exp pow10".split(), value=1)

group = "Variables"
add("variable", "value", name="@score")
add("set", name="@score", value=0)
add("change", name="@score", value=1)
add("items", "value", name="@scores")
add("append", value=1, name="@scores")
add("delete", index=1, name="@scores")
add("delete_all", name="@scores")
add("insert", value=1, index=1, name="@scores")
add("replace", index=1, name="@scores", value=5)
add("item", "value", index=1, name="@scores")
add("size", "value", name="@scores")

group = "My Blocks"
add("define", "hat", name="@greet", params="@value")
add("call", name="@greet", arguments="Hi")
add("args", "value", a=1, b=2)
add("result", "value", name="@greet", arguments="Hi")
add("return", value=0)

# Inputs that Python may leave out. The first menu entry or the default is used.
DEFAULTS = {("beep", "seconds"), ("note", "seconds"), ("write", "line"), ("call", "arguments"), ("result", "arguments"),
            ("motor_to", "speed")}
for op, spec in BLOCKS.items():
    if spec["group"] == "Sensors":
        # Python only allows them at the end of a call.
        for key in reversed(spec["args"]):
            if key not in ("port", "state", "unit", "channel"):
                break
            DEFAULTS.add((op, key))

# Steps that Python has and blocks do not. They run on the EV3 but never appear in the palette.
PYTHON = {op: dict(group="Python", kind=kind, args=args) for op, kind, args in (
    ("print", "action", dict(text="")),
    ("break", "action", {}),
    ("continue", "action", {}),
    ("leave", "action", {}),
    ("choose", "value", dict(condition=True, a=1, b=0)),
    ("power", "value", dict(a=2, b=3)),
    ("least", "value", dict(a=1, b=2)),
    ("most", "value", dict(a=1, b=2)),
    ("trunc", "value", dict(value=1.5)),
    ("decimals", "value", dict(value=1.5, spec="0.1f")),
    ("copies", "value", dict(text="-", times=20)),
    ("total", "value", dict(name="@scores")),
    ("lowest", "value", dict(name="@scores")),
    ("highest", "value", dict(name="@scores")),
    ("contains", "bool", dict(value=1, name="@scores")),
    ("find", "value", dict(value=1, name="@scores")),
    ("occurs", "value", dict(value=1, name="@scores")),
    ("sort", "action", dict(name="@scores", descending=False)),
)}
STEPS = {**BLOCKS, **PYTHON}
# What a student wrote, for the message that blocks have no such step.
WRITTEN = {"leave": "return", "choose": "if … else", "power": "**", "least": "min()",
           "most": "max()", "trunc": "int()", "decimals": "{:.1f}", "total": "sum()", "lowest": "min()",
           "highest": "max()", "contains": "in", "find": "index()", "occurs": "count()",
           "sort": "sort()", "copies": "* 20", "print": "print()"}
