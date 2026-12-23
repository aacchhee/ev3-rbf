"""File ownership rules for the stock EV3 project directory."""

import ev3_dc as ev


def transfer(fs: ev.FileSystem, name: str, data: bytes) -> str:
    """Upload only to our project directory and verify the bytes on the brick."""
    if name not in ("Lesson", "Chime", "Drive2s", "TouchTurn"):
        raise ValueError("unknown program name")
    project = "../prjs/PyRBF"
    filename = f"{name}.rbf"
    path = f"{project}/{filename}"
    folders, _ = fs.list_dir("../prjs")
    if "PyRBF" not in folders:
        fs.create_dir(project)

    _, files = fs.list_dir(project)
    if any(item[0] == filename for item in files):
        if fs.read_file(path) == data:
            return path
        if name != "Lesson":
            raise FileExistsError(f"{path} differs. Move or rename it before uploading.")

    # ev3_dc 0.9.10.2's default check can match a different file by content.
    fs.write_file(path, data, check=False)
    if fs.read_file(path) != data:
        raise OSError(f"read-back mismatch at {path}. Do not run this copy.")
    return path
