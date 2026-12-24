"""Small, single-threaded EV3 program builder. Building never connects to a brick."""

from __future__ import annotations

import struct

import ev3_dc as ev


# LEGO Firmware Developer Kit, sections 3.1 and 3.2. No transport packet prefix.
IMAGE = struct.Struct("<4sIHHI")
THREAD = struct.Struct("<IHHI")
VERSION = 104  # VM bytecode 1.04, also used by EV3Basic


class Program:
    """Emit one VMTHREAD. Operands are integers or already encoded EV3 bytes."""

    def __init__(self):
        self._code = bytearray()
        self._locals = 0
        self._labels: dict[str, int] = {}
        self._forward: list[tuple[int, str]] = []
        self._timer = None

    def local(self, size: int = 1, *, count: int = 1) -> bytes:
        """Reserve aligned scalar or array storage in this thread."""
        if size not in (1, 2, 4) or type(count) is not int or count < 1:
            raise ValueError("use one or more locals of 1, 2 or 4 bytes")
        offset = (self._locals + size - 1) // size * size
        end = offset + size * count
        if end > 32767:
            raise ValueError("lesson needs more than 32767 local bytes")
        self._locals = end
        # ev3_dc packs LV1 with a signed byte, which fails at 128.
        if offset < 128:
            return ev.LVX(offset)
        return b"\xc2" + struct.pack("<H", offset)

    def emit(self, opcode: bytes, *args: int | bytes) -> None:
        self._code.extend(opcode)
        for arg in args:
            self._code.extend(ev.LCX(arg) if isinstance(arg, int) else arg)

    def label(self, name: str) -> None:
        if name in self._labels:
            raise ValueError(f"duplicate label: {name}")
        self._labels[name] = len(self._code)

    def jump(self, opcode: bytes, target: str, *args: int | bytes) -> None:
        """The VM adds the displacement after reading the final operand."""
        self.emit(opcode, *args)
        pos = len(self._code)
        if target in self._labels:
            # A longer encoded displacement moves the reference point itself.
            for width in (1, 2, 3, 5):
                delta = ev.LCX(self._labels[target] - (pos + width))
                if len(delta) == width:
                    self._code.extend(delta)
                    return
            raise ValueError("branch out of range")

        # Reserve a fixed-width LC4 like EV3Basic. Patching cannot move labels.
        self._code.extend(b"\x83\0\0\0\0")
        self._forward.append((pos + 1, target))

    def tone(self, hz: int, ms: int, volume: int = 20) -> None:
        if not (250 <= hz <= 10000 and 1 <= ms <= 32767 and 0 <= volume <= 100):
            raise ValueError("invalid frequency, duration or volume")
        self.emit(ev.opSound, ev.TONE, volume, hz, ms)
        self.emit(ev.opSound_Ready)

    def timer_local(self) -> bytes:
        """Shared DATA32. Free for temporary values outside WAIT/READY pairs."""
        if self._timer is None:
            self._timer = self.local(4)
        return self._timer

    def wait(self, ms: int) -> None:
        if not 1 <= ms <= 2**31 - 1:
            raise ValueError("wait must be a positive DATA32 interval")
        timer = self.timer_local()
        self.emit(ev.opTimer_Wait, ms, timer)
        self.emit(ev.opTimer_Ready, timer)

    def instructions(self) -> tuple[bytes, int]:
        """Resolve branches and return (VM instructions, local bytes).

        The EV3 firmware adds OBJECT_END to direct commands. A stored image
        has to include that instruction itself.
        """
        body = self._code.copy()
        for field, target in self._forward:
            if target not in self._labels:
                raise ValueError(f"undefined label: {target}")
            struct.pack_into("<i", body, field, self._labels[target] - (field + 4))
        return bytes(body), self._locals

    def compile(self, *, global_bytes: int = 0) -> bytes:
        """Return a self-contained RBF image. Safe to call repeatedly."""
        code, local_bytes = self.instructions()
        body = code + ev.opObject_End
        start = IMAGE.size + THREAD.size
        image = IMAGE.pack(b"LEGO", start + len(body), VERSION, 1, global_bytes)
        thread = THREAD.pack(start, 0, 0, local_bytes)
        return image + thread + body
