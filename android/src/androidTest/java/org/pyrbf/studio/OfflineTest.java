package org.pyrbf.studio;

import android.view.ViewGroup;
import android.webkit.WebView;
import android.app.Activity;
import android.content.Intent;
import android.net.Uri;
import androidx.test.core.app.ActivityScenario;
import androidx.test.ext.junit.runners.AndroidJUnit4;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.TimeUnit;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.concurrent.atomic.AtomicReference;
import org.junit.Test;
import org.junit.runner.RunWith;
import static org.junit.Assert.*;

@RunWith(AndroidJUnit4.class)
public final class OfflineTest {
    private String eval(ActivityScenario<StudioActivity> app, String code) throws Exception {
        var result = new CompletableFuture<String>();
        app.onActivity(activity -> {
            ViewGroup root = activity.findViewById(android.R.id.content);
            WebView view = (WebView) root.getChildAt(0);
            view.evaluateJavascript(code, result::complete);
        });
        return result.get(10, TimeUnit.SECONDS);
    }

    private void until(ActivityScenario<StudioActivity> app, String condition) throws Exception {
        for (int i = 0; i < 100; i++) {
            if ("true".equals(eval(app, condition))) return;
            Thread.sleep(250);
        }
        fail(condition + " failed. Footer " + eval(app, "document.querySelector('footer')?.textContent"));
    }

    private String importViaPicker(ActivityScenario<StudioActivity> app, byte[] bytes) throws Exception {
        var cache = new AtomicReference<Path>();
        app.onActivity(activity -> cache.set(activity.getCacheDir().toPath()));
        Path file = Files.createTempFile(cache.get(), "student", ".py");
        try {
            Files.write(file, bytes);
            eval(app, "window.fileResult = null; window.complete = (id,json) => window.fileResult = JSON.parse(json)");
            // Deliver a local file as the OPEN result without launching a picker or using a device.
            app.onActivity(activity -> activity.onActivityResult(3, Activity.RESULT_OK,
                    new Intent().setData(Uri.fromFile(file.toFile()))));
            until(app, "window.fileResult !== null");
            return eval(app, "window.fileResult.error || window.fileResult.source");
        } finally {
            Files.deleteIfExists(file);
        }
    }

    @Test public void importedTextRequiresValidUtf8() throws Exception {
        try (var app = ActivityScenario.launch(StudioActivity.class)) {
            until(app, "document.querySelector('#simulate:enabled') !== null");
            String text = "# spill av lyd på nytt · ü";
            assertEquals("\"" + text + "\"", importViaPicker(app, text.getBytes(StandardCharsets.UTF_8)));
            assertEquals("\"file\"", importViaPicker(app, text.getBytes("windows-1252")));
            assertEquals("\"file\"", importViaPicker(app, new byte[]{35, 32, (byte) 0xc3}));
            assertEquals("false", eval(app, "'source' in window.fileResult"));
        }
    }

    @Test public void editorUsesEmbeddedPythonOffline() throws Exception {
        try (var app = ActivityScenario.launch(StudioActivity.class)) {
            until(app, "document.querySelector('#simulate:enabled') !== null");
            eval(app, "document.getElementById('scale').click();document.getElementById('larger').click()");
            until(app, "document.getElementById('scale').textContent === '125%' && " +
                    "parseFloat(getComputedStyle(document.querySelector('.blocklyToolboxCategoryLabel')).fontSize) > 18");
            eval(app, "document.getElementById('convert').click()");
            until(app, "document.getElementById('code').value.includes('robot.beep(523')");
            eval(app, "document.getElementById('simulate').click()");
            until(app, "document.getElementById('events').textContent.includes('784 Hz')");
            eval(app, "document.getElementById('compile').click()");
            until(app, "document.querySelector('footer').textContent.includes('84 bytes')");
            eval(app, "document.getElementById('practice').click()");
            until(app, "document.querySelector('footer').textContent.includes('Simulated EV3') && !busy");
            eval(app, "document.getElementById('guides').click()");
            until(app, "document.getElementById('book').dataset.ready === 'true'");
            eval(app, "document.getElementById('book').close()");
            String python = eval(app, "document.getElementById('code').value");
            eval(app, "document.getElementById('language').value='ru';" +
                    "document.getElementById('language').dispatchEvent(new Event('change'))");
            until(app, "document.documentElement.lang === 'ru' && !busy");
            eval(app, "document.getElementById('blocks').click()");
            until(app, "document.getElementById('canvas').textContent.includes('запущена') && !busy");
            eval(app, "document.getElementById('python').click()");
            // Monaco displays the lesson. The hidden textarea mirrors the exact file contents.
            until(app, "!busy && document.getElementById('python').getAttribute('aria-pressed') === 'true' && " +
                    "document.querySelector('#pythonEditor .monaco-editor .view-line')?.getBoundingClientRect().height > 0 && " +
                    "document.querySelector('#pythonEditor .monaco-editor textarea') !== null");
            assertEquals(python, eval(app, "document.getElementById('code').value"));
        }
    }
}
