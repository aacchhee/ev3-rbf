"""Check the 45544 survey limits, shafts and rolling plane of a generated classroom rover."""
from collections import Counter
from pathlib import Path
from sys import argv
from math import dist
import json

HERE = Path(__file__).resolve().parent
LIMITS = {
    ("2780", 0): 60, ("6558", 1): 30, ("32054", 4): 22, ("3749", 19): 8,
    ("32123b", 14): 10, ("3713", 71): 10, ("44294", 71): 5, ("60485", 71): 2,
    ("32316", 71): 4, ("32524", 71): 4, ("32278", 15): 6, ("32526", 15): 4,
    ("32526", 71): 2, ("32009", 15): 4, ("48989", 71): 6, ("49130", 71): 4,
    ("41897", 0): 2, ("56908", 71): 2, ("4185b", 72): 4, ("92911", 72): 1,
    ("3648b", 72): 4, ("10928", 72): 4,
    ("99948", 494): 1, ("95646", 15): 1, ("95658", 15): 2,
}


def check(key):
    rows = json.loads((HERE / key / "transforms.json").read_text(encoding="utf8"))
    counts = Counter((p, c) for p, c, *_ in rows)
    assert all(n <= LIMITS[p] for p, n in counts.items()), counts

    def positions(part):
        return [xyz for pid, _, xyz, _ in rows if pid == part]

    def paired(part):
        left, right = sorted(positions(part))
        assert dist(left, [-right[0], *right[1:]]) < 1e-6, (part, left, right)
        return right

    def on_axis(part, axis):
        return sorted(abs(x) for x, y, z in positions(part)
                      if x > 0 and dist(axis[1:], [y, z]) < 1e-6)

    motor, hub = paired("95658"), paired("56908")
    assert motor[0] == 140
    if positions("41897"):
        wheel = paired("41897")
        assert dist(hub, wheel) == 0 and dist(hub[1:], motor[1:]) == 0
        assert hub[0] == 210 and on_axis("44294", motor) == [180]
        # Shaft starts at +110 and ends at +250. The -X side mirrors it.
        assert on_axis("3713", motor) == [180, 240]
        floor = wheel[1] + 70
    else:
        assert hub[0] == 280 and on_axis("44294", motor) == [170]
        assert on_axis("3648b", motor) == [200] and on_axis("10928", hub) == [200]
        assert on_axis("32123b", motor) == [105, 235]
        assert on_axis("60485", hub) == [240] and on_axis("32123b", hub) == [235]
        assert on_axis("3713", hub) == [160, 250, 310]
        assert abs(dist(motor[1:], hub[1:]) - 40) < 1e-6
        floor = hub[1] + 54
    if positions("4185b"):
        support = paired("4185b")
        assert support[0] == 135 and on_axis("3749", support) == [130]
        assert on_axis("32123b", support) == [145]
        assert paired("32524")[0] == 120 and paired("32009")[0] == 100
        assert len(positions("32526")) == 6
        rear_floor = support[1] + 30
    else:
        support, = positions("99948")
        socket, = positions("92911")
        assert dist(socket, support) == 0 and support[0] == 0
        bridge, = [xyz for xyz in positions("32278") if xyz[0] == 0]
        tie, = positions("32524")
        assert abs(dist(bridge, support) - 40 * 2**.5) < 1e-5
        assert abs(dist(tie, support) - 20 * 10**.5) < 1e-5
        rear_floor = support[1] + 22.5
    error = abs(floor - rear_floor)
    assert error < 1e-5, error
    assert min(motor[2], support[2]) < positions("95646")[0][2] < max(motor[2], support[2])
    print(key, len(rows), "rigid placements, kit, axles and supports OK, nominal floor error", error, "LDU")


if __name__ == "__main__":
    for name in argv[1:]:
        check(name)
