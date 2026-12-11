import csv
from pathlib import Path


class GradesModel:
    """Save student grades."""

    def __init__(self) -> None:
        """Set the CSV file."""
        self.__file_path = Path(__file__).with_name("grades.csv")

    def save_grades(self, student_name: str, scores: list[str]) -> float:
        """Save grades and return the total."""
        if student_name == "":
            raise ValueError("Enter a student name.")

        score_values = []
        for score in scores:
            try:
                number = float(score)
            except ValueError:
                raise ValueError("Enter a number for each score.")

            if not 0 <= number <= 100:
                raise ValueError("Scores must be from 0 to 100.")

            score_values.append(number)

        total = sum(score_values)

        with self.__file_path.open("a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([student_name, len(score_values)] + score_values + [total])

        return total