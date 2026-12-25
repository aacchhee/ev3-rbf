"""Bridge the pinned ev3_dc connection to a bounded Android RFCOMM exchange."""

import struct

import ev3_dc as ev
from ev3_dc.ev3 import _PhysicalEV3


class _Packets:
    def __init__(self, channel):
        self.channel = channel
        self.reply = None

    def gettimeout(self):
        return self.channel.timeoutMillis() / 1000

    def send(self, request):
        if self.reply is not None or request[4] not in (0, 1):
            raise OSError("Expected one synchronous EV3 command")
        reply = bytes(self.channel.exchange(request))
        if (not 5 <= len(reply) <= 1024 or struct.unpack_from("<H", reply)[0] + 2 != len(reply)
                or reply[2:4] != request[2:4]):
            raise OSError("Incomplete or unrelated EV3 reply")
        if request[4] == 1:
            if (len(reply) < 7 or reply[4] != 3 or reply[5] != request[5]
                    or reply[6] not in (0, 8)):
                raise OSError("EV3 file command failed")
        elif reply[4] != 2 or len(reply) != 5 + (struct.unpack_from("<H", request, 5)[0] & 1023):
            raise OSError("EV3 command returned unexpected data")
        self.reply = reply
        return len(request)

    def recv(self, size):
        reply, self.reply = self.reply, None
        if not reply or len(reply) > size:
            raise OSError("Missing EV3 reply")
        return reply


class _AndroidConnection(_PhysicalEV3):
    def __init__(self, channel):
        self._devices = set()  # Java owns and closes this single connection.
        self.channel = channel
        super().__init__(ev.BLUETOOTH, "ANDROID")

    def connect_bluetooth(self):
        self._socket = _Packets(self.channel)


class AndroidBrick(ev.FileSystem):
    """Reuse ev3_dc's battery, command encoding and filesystem implementation."""
    def __init__(self, channel):
        self._conn_owner = False
        self._verbosity = 0
        self._sync_mode = ev.SYNC
        self._physical_ev3 = _AndroidConnection(channel)
