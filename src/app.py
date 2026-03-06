"""Entry point for the advanced image editing application."""

from PyQt6 import QtWidgets
from src.ui.main_window import MainWindow


def main():
    import sys
    app = QtWidgets.QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
