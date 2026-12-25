"""Build two independent review manuals. Both consume the same captions and plates."""
from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
import re
from render import COMMON, HERE, TRACKED, stages


def inventory(rows):
    counts = Counter(pid for pid, *_ in rows)
    curves = counts.pop("53992k02", 0)
    straights = counts.pop("53992k01", 0)
    items = [f"{n} × `{pid}`" for pid,n in counts.items()]
    if curves or straights:
        if (curves, straights) != (12,24):
            raise ValueError("Expected one complete rubber tread")
        items.append("1 × rubber tread (53992)")
    return " · ".join(items)


def document(robot):
    witch = robot == "wytch3"
    name = "Wytch3" if witch else "TRACK3R with spinner"
    other = "TRACK3R" if witch else "Wytch3"
    common = stages(HERE / "tracked-base/chassis.ldr")
    groups = stages(HERE / robot / "model.ldr")
    if len(common) != COMMON or len(groups) != TRACKED[robot]:
        raise ValueError("Unexpected manual length")
    lines = [f"# {name}", "",
             f"Build from loose parts in {len(groups)} stages. Start with a 31313 Home set. "
             "Dark or coloured pieces are new to a stage. Previously fitted pieces appear in pale grey. "
             "Some assemblies are easier to see separately before you attach them.", "",
             "**Drawing review** · Check [the originals and open questions](AUDIT.md) before building. "
             "The poses have no physical fit test. Use the originals for cables and hidden joints.", "",
             f"![{name} in its final pose]({robot}-reference.png)", ""]
    for n, (comments, parts) in enumerate(groups, 1):
        if n <= COMMON:
            source, base = common[n-1]
            if base != parts or comments[-1] != source[-1]:
                raise ValueError(f"{robot} step {n} is out of sync")
            label = source[-1] if n == 1 else source[0]
            plate = f"../tracked-base/steps/track3r-reference-{n:02}.png"
        else:
            label = comments[0]
            plate = f"steps/{robot}-reference-{n:02}.png"
        if not (HERE / robot / plate).is_file():
            raise FileNotFoundError(plate)
        lines += [f"## {n}", ""]
        if n == 5:
            booklet = "https://www.lego.com/cdn/product-assets/product.bi.core.pdf/6124045.pdf#page="
            lines += [f"Set aside the four black 13-hole beams (41239) from the [31313 parts list]({booklet}47). "
                      f"Use one as the [first rail]({booklet}15) and one to [close the track]({booklet}19). "
                      f"Save the other two for the [second track]({booklet}20). Each short black beam has three holes.", ""]
        if witch and n > COMMON:
            first, last, label = re.fullmatch(r"(\d+)-(\d+)\. (.+)", label).groups()
            photos = "../../../../lessons/ev3lessons/wytch3/"
            lines += [f"[Original photos {first}–{last}](https://ev3lessons.com/RobotDesigns/instructions/wytch3.pdf#page={first})"
                      f" · [Start]({photos}{first}.webp) · [Result]({photos}{last}.webp)", ""]
        lines += [label, "", inventory(parts), "", f"![{label}]({plate})", ""]
        if n == COMMON:
            lines += [f"**Base complete.** Stages 1–{COMMON} also appear in the {other} guide. "
                      "The next stage uses the parts for this robot.", ""]
            if witch:
                lines += ["Compare [the first chassis photo](../../../../lessons/ev3lessons/wytch3/2.webp). "
                          "Leave the sides exposed. The broom mounts on the medium motor.", ""]
    lines += ["[Model file](model.ldr) · [Sources, licences and review notes](AUDIT.md)", "",
              "Chassis adapted from [Philippe Hurbain](https://library.ldraw.org/omr/sets/1018) "
              "under [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/)."]
    if witch:
        lines += ["Wytch3 by Ahmad Sahar, Tomafuwi Productions, © 2020 EV3Lessons.com. "
                  "Adaptation under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)."]
    return "\n".join(lines)+"\n"


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--check", action="store_true")
    args = cli.parse_args()
    for key in TRACKED:
        path = HERE / key / "BUILD.md"
        text = document(key)
        if args.check:
            if path.read_text(encoding="utf8") != text:
                raise ValueError("Regenerate "+str(path))
        else:
            path.write_text(text, encoding="utf8", newline="\n")
        print(key, TRACKED[key], "stages")
