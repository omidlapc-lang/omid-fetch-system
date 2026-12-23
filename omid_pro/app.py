"""Application entry: login gate, then studio shell."""
from __future__ import annotations

import sys

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QIcon
from PyQt5.QtWidgets import QApplication, QDialog

from .common import (
    APP_ICON,
    APP_NAME,
    APP_VERSION,
    HAS_PYGETWINDOW,
    HAS_PYNPUT,
    HAS_WIN32,
    USER_DATA_DIR,
    pyautogui,
)
from .login import LoginDialog
from .main_window import CompactPanel
from .studio_window import StudioMainWindow
from .theme import StyleSheet, ThemeManager

# Public alias used by tests and launchers
MainWindow = StudioMainWindow


class OmidApplication:
    """نقطه ورود اصلی برنامه"""

    def __init__(self, qt_app=None):
        self.app = qt_app or QApplication.instance() or QApplication(sys.argv)
        self.app.setApplicationName(APP_NAME)
        self.app.setApplicationVersion(APP_VERSION)
        if APP_ICON.is_file():
            self.app.setWindowIcon(QIcon(str(APP_ICON)))
        self.app.setLayoutDirection(Qt.RightToLeft)
        try:
            self.app.setFont(QFont("Vazirmatn", 10))
        except Exception:
            pass
        # Dialogs and menus are top-level windows; palette must be app-wide.
        self.app.setStyleSheet(StyleSheet.main())
        self.window = MainWindow()
        self.compact = CompactPanel(self.window)
        self.window.compact_panel = self.compact
        ThemeManager.apply(self.window.settings.theme, [self.window, self.compact])

    def run(self) -> int:
        if "--coordinates" in sys.argv:
            for index in range(self.window.tabs.count()):
                if self.window.tabs.tabText(index) == "مختصات":
                    self.window.tabs.setCurrentIndex(index)
                    break
            self.window.show()
        elif "--compact" in sys.argv:
            self.compact.show()
        else:
            for index in range(self.window.tabs.count()):
                if self.window.tabs.tabText(index) == "داشبورد":
                    self.window.tabs.setCurrentIndex(index)
                    break
            self.window.show()
        return self.app.exec_()


def main() -> None:
    if sys.platform == "win32":
        try:
            import ctypes
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception:
            pass

    print(f"{APP_NAME} v{APP_VERSION}")
    print(f"مسیر داده: {USER_DATA_DIR}")
    print("-" * 50)

    missing = []
    if pyautogui is None:
        missing.append("pyautogui")
    if not HAS_WIN32:
        missing.append("pywin32")
    if not HAS_PYGETWINDOW:
        missing.append("PyGetWindow")
    if not HAS_PYNPUT:
        missing.append("pynput")

    if missing:
        print("هشدار: برخی کتابخانه‌ها نصب نیستند:")
        for m in missing:
            print(f"  - {m}")
        print("برای نصب: pip install " + " ".join(missing))
        print("برنامه در حالت محدود اجرا می‌شود (حالت آزمایشی توصیه می‌شود).\n")

    qt_app = QApplication.instance() or QApplication(sys.argv)
    login = LoginDialog()
    if login.exec_() != QDialog.Accepted:
        print("ورود به برنامه لغو شد.")
        return

    app = OmidApplication(qt_app)
    sys.exit(app.run())


if __name__ == "__main__":
    main()
