import os
import json
import math

GRADE_FILE = "Grade.json"


def load_results():
    if not os.path.exists(GRADE_FILE):
        return []

    try:
        with open(GRADE_FILE, "r") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_to_json(name, score, grade):
    data = load_results()
    data.append({
        "name": name,
        "score": score,
        "grade": grade
    })

    with open(GRADE_FILE, "w") as file:
        json.dump(data, file, indent=4)

    print(f"Result saved to {GRADE_FILE}!")


def grade_calc(score):
    if not math.isfinite(score) or score < 0 or score > 100:
        raise ValueError("Score must be between 0 and 100.")

    if score < 40:
        return "F - Fail"
    elif score < 50:
        return "D - Satisfactory"
    elif score < 60:
        return "C - Good"
    elif score < 65:
        return "B - Very Good"
    elif score < 70:
        return "B+ - Very Good"
    else:
        return "A - Excellent"


def main():
    while True:
        name = input("\nEnter student name: ").strip()
        if not name:
            print("Student name cannot be empty.")
            continue

        try:
            score = float(input("Enter student score (0-100): "))
            grade = grade_calc(score)
        except ValueError as error:
            print(f"Invalid score: {error}")
            continue

        save_to_json(name, score, grade)

        again = input("Enter another student? (y/n): ").strip().lower()
        if again != "y":
            print("Thank you for using the grading system.")
            break


if __name__ == "__main__":
    main()
