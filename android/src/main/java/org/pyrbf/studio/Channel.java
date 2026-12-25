package org.pyrbf.studio;

import java.io.Closeable;
import java.io.DataInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.util.concurrent.ScheduledExecutorService;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicBoolean;

/** One blocking exchange at a time. RFCOMM reads need not align with EV3 frames. */
public final class Channel {
    private final DataInputStream input;
    private final OutputStream output;
    private final Closeable owner;
    private final ScheduledExecutorService clock;

    Channel(InputStream input, OutputStream output, Closeable owner, ScheduledExecutorService clock) {
        this.input = new DataInputStream(input);
        this.output = output;
        this.owner = owner;
        this.clock = clock;
    }

    public int timeoutMillis() { return 5000; }

    static void close(Closeable resource) {
        if (resource != null) {
            try { resource.close(); } catch (IOException ignored) {}
        }
    }

    interface Operation<T> { T run() throws IOException; }

    static <T> T timed(ScheduledExecutorService clock, Closeable owner,
                       long millis, Operation<T> operation) throws IOException {
        AtomicBoolean pending = new AtomicBoolean(true);
        var alarm = clock.schedule(() -> {
            if (pending.getAndSet(false)) close(owner);
        }, millis, TimeUnit.MILLISECONDS);
        try {
            T result = operation.run();
            if (!pending.getAndSet(false)) throw new IOException("EV3 timeout");
            return result;
        } finally {
            pending.set(false);
            alarm.cancel(false);
        }
    }

    public byte[] exchange(byte[] frame) throws IOException {
        return timed(clock, owner, timeoutMillis(), () -> {
            output.write(frame);
            output.flush();
            int size = input.readUnsignedByte() | (input.readUnsignedByte() << 8);
            if (size < 3 || size > 1022) throw new IOException("Invalid EV3 frame size");
            byte[] reply = new byte[size + 2];
            reply[0] = (byte) size;
            reply[1] = (byte) (size >>> 8);
            input.readFully(reply, 2, size);
            return reply;
        });
    }
}
