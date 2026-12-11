import sys
from PyQt6.QtWidgets import QApplication
from controller import GradesController


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GradesController()
    window.show()
    sys.exit(app.exec())