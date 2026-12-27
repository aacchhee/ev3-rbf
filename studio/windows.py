"""Windows shell for the same local editor, with explicit native dialogs."""

import json
from pathlib import Path
import re
import socket
from threading import Lock
from urllib.parse import urlencode

from .api import respond
from .language import MAX_SOURCE_CHARS


def address(value):
    value = value.replace(":", "").replace("-", "").strip().upper()
    if not re.fullmatch(r"[0-9A-F]{12}", value):
        raise ValueError("idHint")
    return ":".join(value[i:i + 2] for i in range(0, 12, 2))


class Bridge:
    def __init__(self):
        self._device = None
        self._lock = Lock()

    def request(self, raw):
        try:
            if len(raw) > 120000:
                raise ValueError("tooLarge")
            with self._lock:
                return json.dumps(self._handle(json.loads(raw)), allow_nan=False)
        except Exception as error:
            return json.dumps({"error": str(error) or "Check the lesson or connection"})

    def _handle(self, req):
        method = req["method"]
        if method == "guide":
            import webbrowser
            query = urlencode({"view": "guides", "lang": req["language"]})
            if not webbrowser.open(f"https://aacchhee.github.io/ev3-rbf/editor/build.html?{query}"):
                raise ValueError("problem")
            return {}
        if method == "open":
            import webview
            paths = self._window.create_file_dialog(webview.FileDialog.OPEN, file_types=("Python (*.py)",))
            if not paths:
                raise ValueError("cancelled")
            with Path(paths[0]).open(encoding="utf-8-sig") as file:
                text = file.read(MAX_SOURCE_CHARS + 1)
            if len(text) > MAX_SOURCE_CHARS:
                raise ValueError("tooLarge")
            return {"source": text, "name": Path(paths[0]).name}
        if method == "export":
            import webview
            path = self._window.create_file_dialog(
                webview.FileDialog.SAVE, save_filename=Path(req.get("name") or "my_lesson.py").name, file_types=("Python (*.py)",))
            if not path:
                raise ValueError("cancelled")
            path = Path(path if isinstance(path, str) else path[0])
            if path.suffix.lower() != ".py":
                raise ValueError("file")
            path.write_text(req["source"], encoding="utf-8", newline="\n")
            return {"name": path.name}
        if method not in ("connect", "play", "upload", "direct"):
            return respond(req)
        import ev3_dc as ev
        if method == "connect":
            mac = address(req["address"])
            req = {"method": "battery"}
        else:
            mac = self._device
            if not mac:
                raise ValueError("chooseFirst")
        with ev.FileSystem(protocol=ev.BLUETOOTH, host=mac) as brick:
            result = respond(req, brick)
        if method == "connect":
            self._device = mac
            result["device"] = "EV3 " + mac[-5:]
        return result


def main(*, verify=False):
    import webview
    socket.setdefaulttimeout(8)
    editor = Path(__file__).resolve().parent / "dist" / "editor" / "index.html"
    if not editor.exists():
        raise SystemExit("Build the local editor with npm --prefix studio run build first")
    api = Bridge()
    api._window = webview.create_window(
        "Brick Studio", editor.as_uri(), js_api=api, width=1250, height=800, min_size=(700, 480))
    if not verify:
        webview.start(gui="edgechromium", private_mode=False)
        return

    # Run against the packaged WebView2 and Python interpreter on Windows CI.
    # Use a disposable profile. This path never requests Bluetooth or a file.
    import time
    from unittest.mock import patch
    passed = False

    def smoke():
        nonlocal passed
        view = api._window
        try:
            view.events.loaded.wait(30)
            for _ in range(100):
                if view.evaluate_js("document.querySelector('#simulate:enabled') !== null"):
                    break
                time.sleep(.1)
            else:
                return
            view.evaluate_js("document.getElementById('compile').click()")
            for _ in range(100):
                if view.evaluate_js("document.querySelector('footer').textContent.includes('84 bytes')"):
                    break
                time.sleep(.1)
            else:
                return
            view.evaluate_js("document.getElementById('simulate').click()")
            for _ in range(100):
                if view.evaluate_js("document.getElementById('events').textContent.includes('784 Hz')"):
                    break
                time.sleep(.1)
            else:
                return
            with patch("webbrowser.open", return_value=True) as launch:
                view.evaluate_js("document.getElementById('guides').click()")
                for _ in range(100):
                    if launch.called:
                        launch.assert_called_once_with(
                            "https://aacchhee.github.io/ev3-rbf/editor/build.html?view=guides&lang=en")
                        passed = True
                        return
                    time.sleep(.1)
        finally:
            view.destroy()

    webview.start(smoke, gui="edgechromium", private_mode=True)
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
