import os
import sys


def _configure_console_streams():
    """Make stdout/stderr safe for Persian text on every Windows setup.

    Windowed PyInstaller builds may have no console stream at all, while
    redirected streams fall back to the ANSI code page (for example cp1252).
    Startup messages contain Persian characters, so both streams must use an
    encoding that can represent them instead of the legacy code page.
    """
    for name in ("stdout", "stderr"):
        stream = getattr(sys, name, None)
        if stream is None:
            setattr(
                sys,
                name,
                open(os.devnull, "w", encoding="utf-8", errors="backslashreplace"),
            )
            continue
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            try:
                reconfigure(encoding="utf-8", errors="backslashreplace")
            except (AttributeError, OSError, TypeError, ValueError):
                # Leave non-standard streams untouched; normal console and
                # redirected streams are always reconfigurable in Python 3.13.
                pass


_configure_console_streams()


def self_test(report_path):
    import json
    import logging
    import tempfile
    import traceback
    from pathlib import Path

    report = {"ok": False}
    try:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
            os.environ["OMID_DATA_DIR"] = folder
            os.environ["QT_QPA_PLATFORM"] = "offscreen"
            from omid_pro.app import OmidApplication, QTimer, WindowManager, cv2, np, pyautogui
            from omid_pro.auth import verify_credentials
            from omid_pro.login import LoginDialog
            from PyQt5.QtGui import QFontDatabase
            import win32clipboard
            import pynput
            from PIL import Image
            assert cv2 is not None and np is not None and pyautogui is not None
            sample = np.random.default_rng(42).integers(0, 256, (12, 12), dtype=np.uint8)
            assert float(cv2.matchTemplate(sample, sample, cv2.TM_CCOEFF_NORMED)[0, 0]) > 0.99
            WindowManager.list_windows = lambda self: []
            sys.argv = [sys.argv[0], "--dashboard"]
            app = OmidApplication()
            login = LoginDialog()
            assert not login._emblem.isNull()
            assert "Vazirmatn" in QFontDatabase().families()
            assert verify_credentials("امید", "افشین")
            assert not verify_credentials("امید", "راکت")
            login.close()
            QTimer.singleShot(300, app.window.close)
            assert app.run() == 0
            logging.shutdown()
            report = {"ok": True, "qt": True, "opencv": cv2.__version__,
                      "clipboard_import": True, "login_screen": True,
                      "bundled_font": True, "credential_gate": True}
    except Exception:
        report["error"] = traceback.format_exc()
    Path(report_path).write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--self-test":
        sys.exit(self_test(sys.argv[2]))
    from omid_pro.app import main
    main()
