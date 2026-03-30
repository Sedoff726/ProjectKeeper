import os
import sys
import traceback

from PySide6.QtWidgets import QApplication, QMessageBox

from logger_setup import setup_logging, get_log_path
from main_window import MainWindow
from styles import APP_STYLE


def handle_exception(exc_type, exc_value, exc_traceback) -> None:
    if issubclass(exc_type, KeyboardInterrupt):
        sys.__excepthook__(exc_type, exc_value, exc_traceback)
        return

    error_text = "".join(traceback.format_exception(exc_type, exc_value, exc_traceback))

    try:
        with open(get_log_path(), "a", encoding="utf-8") as f:
            f.write("\n=== UNHANDLED EXCEPTION ===\n")
            f.write(error_text)
            f.write("\n")
    except Exception:
        pass

    try:
        QMessageBox.critical(
            None,
            "Project Keeper - Ошибка",
            "Произошла необработанная ошибка.\n\n"
            "Подробности записаны в файл:\n"
            f"{get_log_path()}"
        )
    except Exception:
        pass

    sys.__excepthook__(exc_type, exc_value, exc_traceback)


def main() -> None:
    setup_logging()
    sys.excepthook = handle_exception

    app = QApplication(sys.argv)
    app.setApplicationName("Project Keeper")
    app.setStyleSheet(APP_STYLE)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
