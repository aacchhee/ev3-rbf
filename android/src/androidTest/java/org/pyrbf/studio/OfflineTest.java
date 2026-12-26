package org.pyrbf.studio;

import android.os.Build;
import android.view.ViewGroup;
import android.view.WindowInsets;
import android.webkit.WebView;
import android.app.Activity;
import android.app.Instrumentation;
import android.content.Intent;
import android.content.pm.ActivityInfo;
import android.net.Uri;
import androidx.test.core.app.ActivityScenario;
import androidx.test.ext.junit.runners.AndroidJUnit4;
import androidx.test.platform.app.InstrumentationRegistry;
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
    private WebView webView(Activity activity) {
        ViewGroup root = activity.findViewById(android.R.id.content);
        ViewGroup container = (ViewGroup) root.getChildAt(0);
        return (WebView) container.getChildAt(0);
    }

    private String eval(ActivityScenario<StudioActivity> app, String code) throws Exception {
        var result = new CompletableFuture<String>();
        app.onActivity(activity -> {
            webView(activity).evaluateJavascript(code, result::complete);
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

    private void assertSafeBounds(ActivityScenario<StudioActivity> app) {
        if (Build.VERSION.SDK_INT < 35) return;
        app.onActivity(activity -> {
            WebView web = webView(activity);
            var insets = web.getRootWindowInsets();
            assertNotNull(insets);
            var bars = insets.getInsets(WindowInsets.Type.systemBars() | WindowInsets.Type.displayCutout());
            var bounds = activity.getWindowManager().getCurrentWindowMetrics().getBounds();
            int[] position = new int[2];
            web.getLocationOnScreen(position);
            assertTrue("WebView is underneath the Android status bar", position[1] >= bounds.top + bars.top);
            assertTrue("WebView is underneath the Android navigation bar",
                    position[1] + web.getHeight() <= bounds.bottom - bars.bottom);
            assertTrue("WebView is underneath a left inset", position[0] >= bounds.left + bars.left);
            assertTrue("WebView is underneath a right inset",
                    position[0] + web.getWidth() <= bounds.right - bars.right);
        });
    }

    @Test public void compactToolbarFitsBelowAndroidSystemBars() throws Exception {
        try (var app = ActivityScenario.launch(StudioActivity.class)) {
            until(app, "document.querySelector('#simulate:enabled') !== null");
            app.onActivity(activity -> activity.setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_LANDSCAPE));
            until(app, "innerWidth > innerHeight");
            assertSafeBounds(app);
            app.onActivity(activity -> activity.setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_PORTRAIT));
            until(app, "innerHeight > innerWidth");
            assertSafeBounds(app);
            app.onActivity(activity -> {
                WebView web = webView(activity);
                var layout = web.getLayoutParams();
                layout.width = Math.min(web.getWidth(),
                        Math.round(350 * activity.getResources().getDisplayMetrics().density));
                web.setLayoutParams(layout);
            });
            until(app, "document.documentElement.classList.contains('android-compact')");
            eval(app, "connected={device:'LEGO1',battery:37};renderConnection()");
            assertEquals("true", eval(app, "document.getElementById('brickGauge').offsetWidth > 0 && " +
                    "document.getElementById('brickPercent').offsetWidth === 0 && " +
                    "document.getElementById('connect').getAttribute('aria-label').includes('37%') && " +
                    "document.getElementById('brickGauge').style.getPropertyValue('--charge') === '37%'"));
            assertEquals("true", eval(app, """
                    (() => {
                        const bar = document.querySelector('header');
                        const buttons = ['menu','connect','simulate','play'].map(id => document.getElementById(id));
                        const rects = buttons.map(button => button.getBoundingClientRect());
                        return getComputedStyle(bar).flexWrap === 'nowrap' && bar.scrollWidth <= bar.clientWidth &&
                            rects.every(rect => rect.width > 0 && rect.top < rects[0].bottom &&
                                rect.bottom > rects[0].top) &&
                            document.querySelector('#tools #language') !== null &&
                            document.querySelector('#tools .scale') !== null;
                    })()
                    """));
            eval(app, "document.getElementById('menu').click();document.getElementById('larger').click()");
            until(app, "document.getElementById('scale').textContent==='125%' && " +
                    "document.getElementById('menu').getAttribute('aria-expanded')==='true'");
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

    @Test public void guidesUseTheClassroomCustomTab() throws Exception {
        var instrumentation = InstrumentationRegistry.getInstrumentation();
        var launched = new CompletableFuture<Intent>();
        var monitor = new Instrumentation.ActivityMonitor() {
            @Override public Instrumentation.ActivityResult onStartActivity(Intent intent) {
                if (!Intent.ACTION_VIEW.equals(intent.getAction())) return null;
                launched.complete(intent);
                return new Instrumentation.ActivityResult(Activity.RESULT_CANCELED, null);
            }
        };
        try (var app = ActivityScenario.launch(StudioActivity.class)) {
            until(app, "document.querySelector('#simulate:enabled') !== null");
            instrumentation.addMonitor(monitor);
            eval(app, "document.getElementById('guides').click()");
            Intent intent = launched.get(10, TimeUnit.SECONDS);
            assertTrue(intent.hasExtra("android.support.customtabs.extra.SESSION"));
            assertEquals("https", intent.getData().getScheme());
            assertEquals("aacchhee.github.io", intent.getData().getHost());
            assertEquals("/ev3-rbf/editor/build.html", intent.getData().getPath());
            assertEquals("guides", intent.getData().getQueryParameter("view"));
            assertEquals(eval(app, "language"), "\"" + intent.getData().getQueryParameter("lang") + "\"");
            assertEquals("true", eval(app, "document.getElementById('book') === null"));
        } finally {
            instrumentation.removeMonitor(monitor);
        }
    }
}
