"""Check every model.ldr for measurable Technic joint and overlap errors."""

from argparse import ArgumentParser
import json
from pathlib import Path

from connections import Library, issues, model


def label(row, index):
    step, part, _ = row
    return f"#{index + 1} step {step} {Path(part).stem}"


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path, help="Official LDraw parts ZIP")
    parser.add_argument("models", nargs="*", type=Path, help="Limit verification to named model.ldr files")
    parser.add_argument("--root", type=Path, default=Path(__file__).parent / "models")
    args = parser.parse_args()
    root = args.root.resolve()
    files = sorted(p.resolve() for p in args.models) if args.models else sorted(root.rglob("model.ldr"))
    if not files:
        parser.error(f"No model.ldr files in {root}")
    library = Library(args.library)
    allowed = {}
    exceptions = Path(__file__).with_name("joint-exceptions.json")
    for entry in json.loads(exceptions.read_text(encoding="utf-8")):
        key = (entry["model"], entry["finding"], tuple(entry["placements"]))
        if key in allowed or not entry["reason"].strip():
            raise ValueError(f"Duplicate or unexplained exception: {key}")
        allowed[key] = entry["reason"]
    failed = False
    checked = set()
    for file in files:
        name = file.relative_to(root).as_posix()
        checked.add(name)
        try:
            rows = model(library, file)
            faults = 0
            for kind, indices, description in issues(library, rows):
                key = (name, kind, tuple(index + 1 for index in indices))
                positions = ", ".join(label(rows[index], index) for index in indices)
                reason = allowed.pop(key, None)
                if reason:
                    print(f"{name}: allowed {kind}: {positions} ({reason})")
                else:
                    print(f"{name}: {kind}: {positions} — {description}")
                    faults += 1
            print(f"{name}: {len(rows)} placements, {faults} faults", flush=True)
            failed |= faults != 0
        except (OSError, ValueError) as error:
            print(f"{name}: check could not complete: {error}", flush=True)
            failed = True
    for key in allowed:
        if key[0] in checked or not args.models:
            print(f"Unused exception: {key}")
            failed = True
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
