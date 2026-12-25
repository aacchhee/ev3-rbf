"""Split Philippe Hurbain's TRACK3R MPD into a shared base and rotor kit.

Download the reference MPD from the 31313-1 set at library.ldraw.org/omr/sets/1018.
Pass the path to this optional offline conversion. The output is also supplied.
"""
from hashlib import sha256
from pathlib import Path
import re
import sys

src = Path(sys.argv[1]).read_bytes()
if sha256(src).hexdigest() != "2f459ca6b33ae17dd8fe01ebb729532ca96706f4c53e6748047957bbb1dffb30":
    raise ValueError("Different OMR revision. Review it before selecting component numbers.")
mpd = src.decode("latin-1")
groups = {a.splitlines()[0][7:]: [r for r in a.splitlines() if r.startswith("1 ")]
          for a in re.split(r"(?=^0 FILE )", mpd, flags=re.M) if a.startswith("0 FILE ")}
root = groups["31313 - track3r.ldr"]
assert len(root) == 59
out = ["0 Tracked chassis for Wytch3 and TRACK3R, adapted from TRACK3R by Philippe Hurbain",
       "0 Name: chassis.ldr", "0 Author: Philippe Hurbain [Philo] and ev3-rbf contributors",
       "0 !LICENSE CC BY 2.0 https://creativecommons.org/licenses/by/2.0/",
       "0 // https://library.ldraw.org/omr/sets/1018",
       "0 // Removed fairings, rotor, handset and flexible cables. Flattened and regrouped."]


def xyz(mat, vec):
    return [sum(m*v for m, v in zip(mat[i:i+3], vec)) for i in (0, 3, 6)]


def unpack(line):
    row = line.split(" ", 14)
    return row[1], list(map(float, row[2:5])), list(map(float, row[5:14])), row[14]


def stage(title, indices, subgroup=None):
    if len(out) > 6:
        out.append("0 STEP")
    out.append("0 // " + title)
    origin = (0, 0, 80)
    mat = (1,0,0, 0,1,0, 0,0,1)
    rows = root
    if subgroup is not None:
        _, p, mat, name = unpack(root[subgroup])
        origin = [i+j for i,j in zip(origin, p)]
        rows = groups[name]
    for n in indices:
        col, p, part, name = unpack(rows[n])
        is_tread = name == "31313 - 53992c05.dat"
        # The patterned parts are a plain panel plus a separate sticker.
        if name in {"31313 - 64681d03.dat", "31313 - 64393d03.dat"}:
            name = unpack(groups[name][0])[-1]
        assert name.endswith(".dat") and (" " not in name or is_tread)
        pos = [i+j for i,j in zip(origin, xyz(mat, p))]
        axes = [xyz(mat, part[i::3]) for i in range(3)]
        vals = pos + [v for triple in zip(*axes) for v in triple]
        if is_tread:
            # One flexible loop. Preserve the original formed segment poses
            # around the two rims and the larger gear between them.
            frame = vals[3:]
            out.append("0 // One continuous rubber tread (36 segments).")
            for edge in groups[name]:
                _, at, basis, segment = unpack(edge)
                kind = {"31313 - 53992a.dat": "53992k01.dat",
                        "31313 - 53992b.dat": "53992k02.dat"}[segment]
                p = [a+b for a,b in zip(pos, xyz(frame, at))]
                axes = [xyz(frame, basis[i::3]) for i in range(3)]
                values = p + [v for triple in zip(*axes) for v in triple]
                out.append("1 "+col+" "+" ".join("%g" % v for v in values)+" "+kind)
        else:
            out.append("1 "+col+" "+" ".join("%g" % v for v in vals)+" "+name)


stage("Join the two small grey frames with the central connector. Insert four black pins on each side.", range(11))
stage("Bridge the end frames with four double connectors.", range(11,17))
stage("Seat the first large motor and add the four upright pins for the brick.", range(17,24))
stage("Seat the other large motor. Align the EV3 with the four pins.", range(24,28))
for side, index in [("Left",28), ("Right",29)]:
    stage(side+" track. Pin two short beams to the long rail.", range(6), index)
    stage("Insert the two long axles. Fit one rim, a half bush and the two black spacers.", range(6,12), index)
    stage("Fit the third black spacer. Seat both large gears on the middle axle with the red bush between them.", range(12,18), index)
    stage("Insert the remaining grey axle and half bush. Seat the second rim.", range(18,21), index)
    stage("Close the second rail. Stretch one rubber belt over the rims and gears. Fit the track to the motor.", range(21,24), index)
stage("Place the two red pins above the drive motors.", [48,49])
stage("Thread a grey axle through the medium motor and attach the first pair of red angled connectors.", range(10),50)
stage("Mirror the connectors and add the outer blue axle pins.", range(10,16),50)
stage("Thread the cross axle through the red bushes and the two axle joiners.", range(16,21),50)
stage("Add the bent supports and white teeth at each end.", range(21,29),50)
stage("Brace the motor and fit it to the chassis.", range(29,33),50)
stage("Seat the two retaining axles and red bushes.", range(51,55))
stage("Build the rear sensor bracket around its transverse axle.", range(4),57)
stage("Seat the infrared sensor facing away from the medium motor and attach the bracket.", range(4,12),57)
Path(__file__).with_name("chassis.ldr").write_text("\n".join(out)+"\n", encoding="ascii", newline="\n")

# Keep only the model-specific steps here. Both manuals start with the same chassis.
out = ["0 TRACK3R spinner attachment and panels by Philippe Hurbain",
       "0 Name: spinner.ldr", "0 Author: Philippe Hurbain [Philo] and ev3-rbf contributors",
       "0 !LICENSE CC BY 2.0 https://creativecommons.org/licenses/by/2.0/",
       "0 // https://library.ldraw.org/omr/sets/1018",
       "0 // Removed the stickers and regrouped the rotor and fairings."]
stage("Pin the first white fairing above a track. Fit its L-beam, blue axle pin and white tooth.", range(32,40))
stage("Mirror the fairing and tooth over the other track.", range(40,48))
stage("Join the two black bent arms with the red connectors and short grey axles.", range(6),56)
stage("Add the blue axle pins, two black cams and the centre axle.", range(6,11),56)
stage("Fit both red axles and the grey end brackets. Pin the white blades in pairs and seat the rotor.", range(11,21),56)
(Path(__file__).parent.parent / "track3r" / "spinner.ldr").write_text(
    "\n".join(out)+"\n", encoding="ascii", newline="\n")
