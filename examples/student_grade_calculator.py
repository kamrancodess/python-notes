"""Calculate a student's grade from marks."""


def calculate_percentage(obtained_marks: float, total_marks: float) -> float:
    """Return percentage from obtained and total marks."""
    if total_marks <= 0:
        raise ValueError("Total marks must be greater than zero.")
    return (obtained_marks / total_marks) * 100


def get_grade(percentage: float) -> str:
    """Return grade based on percentage."""
    if percentage >= 90:
        return "A+"
    if percentage >= 80:
        return "A"
    if percentage >= 70:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 50:
        return "D"
    return "Needs Improvement"


def main() -> None:
    """Run a sample grade calculation."""
    obtained_marks = 420
    total_marks = 500

    percentage = calculate_percentage(obtained_marks, total_marks)
    grade = get_grade(percentage)

    print("Student Grade Calculator")
    print("------------------------")
    print(f"Marks      : {obtained_marks}/{total_marks}")
    print(f"Percentage : {percentage:.2f}%")
    print(f"Grade      : {grade}")


if __name__ == "__main__":
    main()
