package org.pyrbf.studio;

import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.Executors;
import java.util.concurrent.ScheduledExecutorService;
import java.util.concurrent.TimeUnit;
import org.junit.After;
import org.junit.Test;
import static org.junit.Assert.*;

public class ChannelTest {
    final ScheduledExecutorService clock = Executors.newSingleThreadScheduledExecutor();
    final ByteArrayOutputStream sent = new ByteArrayOutputStream();

    @After public void done() { clock.shutdownNow(); }

    private Channel channel(byte[] bytes) {
        var input = new ByteArrayInputStream(bytes) {
            @Override public synchronized int read(byte[] b, int off, int len) {
                return super.read(b, off, Math.min(1, len));
            }
        };
        return new Channel(input, sent, input, clock);
    }

    @Test public void fragmentedReplies() throws IOException {
        var link = channel(new byte[]{3,0,1,0,2, 4,0,2,0,2,99});
        assertArrayEquals(new byte[]{3,0,1,0,2}, link.exchange(new byte[]{1}));
        assertArrayEquals(new byte[]{4,0,2,0,2,99}, link.exchange(new byte[]{2}));
        assertArrayEquals(new byte[]{1,2}, sent.toByteArray());
    }

    @Test public void badLengthsAndTruncation() {
        for (var bytes : new byte[][]{{2,0},{0,4},{6,0,1}}) {
            assertThrows(IOException.class, () -> channel(bytes).exchange(new byte[]{1}));
        }
    }

    @Test public void timeoutClosesOwnerAndRejectsLateReply() {
        var closed = new CountDownLatch(1);
        assertThrows(IOException.class, () -> Channel.timed(clock, closed::countDown, 10, () -> {
            try { assertTrue(closed.await(3, TimeUnit.SECONDS)); }
            catch (InterruptedException e) { throw new IOException(e); }
            return true;
        }));
    }
}
