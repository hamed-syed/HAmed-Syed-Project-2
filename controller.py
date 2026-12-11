from pathlib import Path
from PyQt6 import uic
from PyQt6.QtWidgets import QWidget
from model import GradesModel


class GradesController(QWidget):
    """grade form"""

    def __init__(self) -> None:

        super().__init__()
        ui_file = Path(__file__).with_name("project2_grades.ui")
        uic.loadUi(str(ui_file), self)
        self.__model = GradesModel()
        self.submitGradesButton.clicked.connect(self.submit_grades)

    def submit_grades(self) -> None:
        """Submit entered grades."""
        student_name = self.studentNameInput.text().strip()
        attempts = self.attemptsSpinBox.value()
        score_inputs = [
            self.score1Input,
            self.score2Input,
            self.score3Input,
            self.score4Input
        ]

        scores = []
        for index in range(attempts):
            scores.append(score_inputs[index].text())

        try:
            total = self.__model.save_grades(student_name, scores)
            self.messageLabel.setText(f"Total score: {total}")
        except ValueError as error:
            self.messageLabel.setText(str(error))
        except OSError:
            self.messageLabel.setText("Could not open or save grades.csv.")