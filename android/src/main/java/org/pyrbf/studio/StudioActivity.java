package org.pyrbf.studio;

import android.Manifest;
import android.annotation.SuppressLint;
import android.app.Activity;
import android.app.AlertDialog;
import android.bluetooth.BluetoothDevice;
import android.bluetooth.BluetoothManager;
import android.bluetooth.BluetoothSocket;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.net.Uri;
import android.webkit.ValueCallback;
import android.os.Build;
import android.os.Bundle;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.widget.FrameLayout;
import android.webkit.JavascriptInterface;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import androidx.browser.customtabs.CustomTabsIntent;
import com.chaquo.python.Python;
import com.chaquo.python.android.AndroidPlatform;
import org.json.JSONObject;
import java.io.IOException;
import java.nio.charset.CodingErrorAction;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.UUID;
import java.util.concurrent.Executors;

public final class StudioActivity extends Activity {
    private static final UUID SERIAL = UUID.fromString("00001101-0000-1000-8000-00805f9b34fb");
    private static final int CONNECT = 1, EXPORT = 2, OPEN = 3;
    private final java.util.concurrent.ExecutorService worker = Executors.newSingleThreadExecutor();
    private final java.util.concurrent.ScheduledExecutorService clock =
            Executors.newSingleThreadScheduledExecutor();
    private WebView view;
    private BluetoothDevice selected;
    private volatile BluetoothSocket active;
    private volatile boolean closed;
    private static final int BOOK = 4;
    private ValueCallback<Uri[]> chooser;
    private int pending;
    private String exportText;
    private JSONObject languages, labels;

    @Override @SuppressLint("SetJavaScriptEnabled")
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        try (var input = getAssets().open("ui.json")) {
            var reader = new java.io.InputStreamReader(input, StandardCharsets.UTF_8);
            StringBuilder json = new StringBuilder();
            char[] buffer = new char[4096];
            for (int n; (n = reader.read(buffer)) != -1;) json.append(buffer, 0, n);
            languages = new JSONObject(json.toString());
            labels = languages.getJSONObject("en");
        } catch (Exception e) {
            throw new IllegalStateException("Missing bundled languages", e);
        }
        // Size the WebView itself to the safe area. Padding a WebView does
        // not reliably inset the web page painted inside it.
        var content = new FrameLayout(this);
        content.setBackgroundColor(0xff172541);
        view = new WebView(this);
        content.addView(view, new FrameLayout.LayoutParams(
                FrameLayout.LayoutParams.MATCH_PARENT, FrameLayout.LayoutParams.MATCH_PARENT));
        if (Build.VERSION.SDK_INT >= 35) {
            content.setOnApplyWindowInsetsListener((container, insets) -> {
                var safe = insets.getInsets(WindowInsets.Type.systemBars()
                        | WindowInsets.Type.displayCutout() | WindowInsets.Type.ime());
                container.setPadding(safe.left, safe.top, safe.right, safe.bottom);
                return WindowInsets.CONSUMED;
            });
        }
        setContentView(content);
        if (Build.VERSION.SDK_INT >= 35) {
            var controls = getWindow().getInsetsController();
            if (controls != null) {
                controls.setSystemBarsAppearance(0, WindowInsetsController.APPEARANCE_LIGHT_STATUS_BARS
                        | WindowInsetsController.APPEARANCE_LIGHT_NAVIGATION_BARS);
            }
            content.requestApplyInsets();
        }
        var settings = view.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setAllowContentAccess(false);
        settings.setAllowFileAccess(false);
        view.setWebChromeClient(new WebChromeClient() {
            @Override public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> callback,
                                                       FileChooserParams params) {
                if (chooser != null) return false;
                chooser = callback;
                try {
                    startActivityForResult(new Intent(Intent.ACTION_OPEN_DOCUMENT)
                        .addCategory(Intent.CATEGORY_OPENABLE).setType("*/*"), BOOK);
                } catch (RuntimeException error) {
                    chooser = null;
                    return false;
                }
                return true;
            }
        });
        view.setWebViewClient(new WebViewClient() {
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
                // The bridge below serves only the packaged page. Links, such as where to
                // get an AI key, open in the browser.
                if (r.hasGesture() && "https".equals(r.getUrl().getScheme())) {
                    try { startActivity(new Intent(Intent.ACTION_VIEW, r.getUrl())); }
                    catch (RuntimeException ignored) {}
                }
                return true;
            }
        });
        view.addJavascriptInterface(new Bridge(), "mobile");
        view.loadUrl("file:///android_asset/index.html");
    }

    private void reply(int id, String json) {
        runOnUiThread(() -> {
            if (!closed) view.evaluateJavascript("window.complete(" + id + ","
                    + JSONObject.quote(json) + ")", null);
        });
    }

    private void fail(int id, String message) {
        reply(id, "{\"error\":" + JSONObject.quote(message) + "}");
    }

    private final class Bridge {
        @JavascriptInterface public void request(int id, String raw) {
            runOnUiThread(() -> {
                if (closed) return;
                try {
                    JSONObject req = new JSONObject(raw);
                    labels = languages.getJSONObject(req.optString("lang", "en"));
                    switch (req.getString("method")) {
                        case "connect":
                            if (Build.VERSION.SDK_INT >= 31 && checkSelfPermission(
                                    Manifest.permission.BLUETOOTH_CONNECT) != PackageManager.PERMISSION_GRANTED) {
                                pending = id;
                                requestPermissions(new String[]{Manifest.permission.BLUETOOTH_CONNECT}, CONNECT);
                            } else choose(id);
                            break;
                        case "upload":
                        case "direct":
                        case "play":
                            if (selected == null) {
                                fail(id, "chooseFirst");
                                return;
                            }
                            submit(id, raw, selected);
                            break;
                        case "guide":
                            Uri guides = Uri.parse("https://aacchhee.github.io/ev3-rbf/editor/build.html").buildUpon()
                                .appendQueryParameter("view", "guides")
                                .appendQueryParameter("lang", req.getString("language"))
                                .build();
                            new CustomTabsIntent.Builder().build().launchUrl(StudioActivity.this, guides);
                            reply(id, "{}");
                            break;
                        case "open":
                            pending = id;
                            startActivityForResult(new Intent(Intent.ACTION_OPEN_DOCUMENT)
                                .addCategory(Intent.CATEGORY_OPENABLE).setType("*/*"), OPEN);
                            break;
                        case "export":
                            pending = id;
                            exportText = req.getString("source");
                            startActivityForResult(new Intent(Intent.ACTION_CREATE_DOCUMENT)
                                .addCategory(Intent.CATEGORY_OPENABLE).setType("text/plain")
                                .putExtra(Intent.EXTRA_TITLE, req.optString("name", "my_lesson.py")), EXPORT);
                            break;
                        default: submit(id, raw, null);
                    }
                } catch (Exception error) { fail(id, "problem"); }
            });
        }
    }

    @SuppressLint("MissingPermission")
    private void choose(int id) {
        try {
            var manager = getSystemService(BluetoothManager.class);
            var bt = manager == null ? null : manager.getAdapter();
            if (bt == null || !bt.isEnabled()) {
                fail(id, "pairFirst");
                return;
            }
            var devices = new ArrayList<>(bt.getBondedDevices());
            devices.removeIf(d -> d.getType() == BluetoothDevice.DEVICE_TYPE_LE);
            if (devices.isEmpty()) {
                fail(id, "pairFirst");
                return;
            }
            String[] labels = new String[devices.size()];
            for (int i = 0; i < labels.length; i++) {
                var d = devices.get(i);
                labels[i] = d.getName() + "   ·   " + d.getAddress().substring(12);
            }
            new AlertDialog.Builder(this).setTitle(this.labels.optString("pair"))
                .setItems(labels, (dialog, index) ->
                    submit(id, "{\"method\":\"battery\"}", devices.get(index)))
                .setOnCancelListener(dialog -> fail(id, "cancelled")).show();
        } catch (SecurityException e) { fail(id, "allow"); }
    }

    @Override public void onRequestPermissionsResult(int code, String[] names, int[] grants) {
        super.onRequestPermissionsResult(code, names, grants);
        if (code == CONNECT && grants.length > 0 && grants[0] == PackageManager.PERMISSION_GRANTED) choose(pending);
        else fail(pending, "allow");
    }

    @Override protected void onActivityResult(int code, int result, Intent data) {
        super.onActivityResult(code, result, data);
        if (code == BOOK && chooser != null) {
            Uri uri = result == RESULT_OK && data != null ? data.getData() : null;
            chooser.onReceiveValue(uri != null && "content".equals(uri.getScheme()) ? new Uri[]{uri} : null);
            chooser = null;
            return;
        }
        if (code == OPEN) {
            if (result != RESULT_OK || data == null || data.getData() == null) {
                fail(pending, "cancelled");
                return;
            }
            int id = pending;
            worker.execute(() -> {
                try (var input = getContentResolver().openInputStream(data.getData())) {
                    if (input == null) throw new IOException();
                    var decoder = StandardCharsets.UTF_8.newDecoder()
                            .onMalformedInput(CodingErrorAction.REPORT)
                            .onUnmappableCharacter(CodingErrorAction.REPORT);
                    var reader = new java.io.InputStreamReader(input, decoder);
                    char[] buffer = new char[2048];
                    var source = new StringBuilder();
                    for (int n; (n = reader.read(buffer)) != -1;) {
                        source.append(buffer, 0, n);
                        if (source.length() > 40000) throw new IOException();
                    }
                    reply(id, "{\"source\":" + JSONObject.quote(source.toString()) +
                            ",\"name\":" + JSONObject.quote(displayName(data.getData())) + "}");
                } catch (IOException | SecurityException e) { fail(id, "file"); }
            });
            return;
        }
        if (code != EXPORT) return;
        if (result != RESULT_OK || data == null || data.getData() == null || exportText == null) {
            fail(pending, "cancelled");
            return;
        }
        try (var stream = getContentResolver().openOutputStream(data.getData(), "wt")) {
            if (stream == null) throw new IOException();
            stream.write(exportText.getBytes(StandardCharsets.UTF_8));
            reply(pending, "{\"name\":" + JSONObject.quote(displayName(data.getData())) + "}");
        } catch (IOException | SecurityException e) { fail(pending, "saveError"); }
        exportText = null;
    }

    /** The name a person sees in the file picker, or nothing if the provider keeps it to itself. */
    private String displayName(Uri uri) {
        String[] column = {android.provider.OpenableColumns.DISPLAY_NAME};
        try (var row = getContentResolver().query(uri, column, null, null, null)) {
            String name = row != null && row.moveToFirst() ? row.getString(0) : null;
            return name == null ? "" : name;
        } catch (RuntimeException e) { return ""; }
    }

    @SuppressLint("MissingPermission")
    private void submit(int id, String raw, BluetoothDevice device) {
        worker.execute(() -> {
            try {
                synchronized (Python.class) {
                    if (!Python.isStarted()) Python.start(new AndroidPlatform(getApplicationContext()));
                }
                var api = Python.getInstance().getModule("studio.api");
                if (device == null) {
                    reply(id, api.callAttr("request_json", raw).toString());
                    return;
                }
                try (BluetoothSocket socket = device.createRfcommSocketToServiceRecord(SERIAL)) {
                    active = socket;
                    if (closed) return;
                    Channel.timed(clock, socket, 12000, () -> { socket.connect(); return true; });
                    Channel link = new Channel(socket.getInputStream(), socket.getOutputStream(), socket, clock);
                    JSONObject result = new JSONObject(api.callAttr("request_json", raw, link).toString());
                    if (result.has("battery")) {
                        String name = device.getName();
                        result.put("device", name == null ? "EV3" : name);
                        runOnUiThread(() -> selected = device);
                    }
                    reply(id, result.toString());
                } finally { active = null; }
            } catch (Exception error) {
                fail(id, device == null ? "Editor could not start: " + error.getMessage()
                    : "interrupted");
            }
        });
    }

    @Override protected void onDestroy() {
        closed = true;
        Channel.close(active);
        worker.shutdownNow();
        clock.shutdownNow();
        view.destroy();
        super.onDestroy();
    }
}
