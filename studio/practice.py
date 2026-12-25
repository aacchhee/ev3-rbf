"""A fresh in-memory project folder and trace for each simulated sound upload."""

from outcomes import GLOBAL_BYTES, MAGIC, Result, SUCCESS_MS
from transfer import transfer
from vm_trace import trace


class SimulatedBrick:
    def __init__(self):
        self.files = {}

    def list_dir(self, path):
        if path == "../prjs":
            return ["PyRBF"], []
        if path == "../prjs/PyRBF":
            return [], [(name.rsplit("/", 1)[1],) for name in self.files]
        raise FileNotFoundError(path)

    def write_file(self, path, data, *, check):
        self.files[path] = bytes(data)

    def read_file(self, path):
        return self.files[path]

    def rehearse(self, image):
        # Only our fresh compilation of a sound-only Studio lesson may enter here.
        path = transfer(self, "Lesson", image)
        result = bytearray(GLOBAL_BYTES)
        commands = list(trace(self.read_file(path), reply=result))
        if result[0] != MAGIC or result[3] != Result.DONE or commands[-1:] != [("wait", SUCCESS_MS)]:
            raise ValueError("problem")
        elapsed, events = 0, []
        for command in commands[:-1]:
            if command[0] == "tone":
                _, volume, frequency, duration = command
                events.append([elapsed / 1000, "tone", frequency, duration / 1000, volume])
            elif command[0] == "wait":
                _, duration = command
            else:
                raise ValueError("onlySound")
            elapsed += duration
        return dict(seconds=elapsed / 1000, complete=True, events=events,
                    angles=dict.fromkeys("ABCD", 0), display={}, led="off", variables={}, lists={},
                    path=path, size=len(image))
