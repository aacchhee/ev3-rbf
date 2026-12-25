"""Read a saved classroom file as data, without importing or executing it."""

from argparse import ArgumentParser
from pathlib import Path
from . import Lesson, from_python


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("lesson", type=Path)
    cli.add_argument("--save", type=Path, help="save a compatible standalone .rbf locally")
    args = cli.parse_args()
    try:
        project = Lesson(from_python(args.lesson.read_text(encoding="utf-8-sig")))
        if args.save:
            if args.save.suffix.lower() != ".rbf":
                cli.error("Choose an .rbf output file")
            args.save.write_bytes(project.compile())
        else:
            project.run()
    except (ValueError, OSError, ArithmeticError) as err:
        cli.error(str(err))


if __name__ == "__main__":
    main()
