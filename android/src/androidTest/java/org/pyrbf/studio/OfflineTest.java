package org.pyrbf.studio;

import android.view.ViewGroup;
import android.webkit.WebView;
import androidx.test.core.app.ActivityScenario;
import androidx.test.ext.junit.runners.AndroidJUnit4;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.TimeUnit;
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
        }
    }
}
