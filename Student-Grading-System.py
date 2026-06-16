import os
import json

GRADE_FILES = "Grade.json"


def save_to_json(name, score, grade):
    if os.path.exists(GRADE_FILES):
        with open(GRADE_FILES, "r") as f:
           try:
               data = json.load(f)
           except json.JSONDecodeError:
               data = []


    else:
        data = []

    data.append({"name": name,
                 "score": score,
                 "grade": grade
    })
    with open(GRADE_FILES, "w") as f:
        json.dump(data, f, indent=4)
    print(f"Result saved to {GRADE_FILES}!")

def grade_calc(score):
        if score <= 0 and score < 40:
            return "F - Fail"
        elif score >= 40 and score <= 44.99:
            return "D -Satisfactory"
        elif score >= 50 and score <= 54.99:
            return "C - Good"
        elif score >= 55 and score <= 59.99:
            return "C - Good"
        elif score >= 60 and score <= 64.99:
            return "B - Very Good"
        elif score >= 65 and score <= 69.99:
            return "B+ - Very Good"
        else:
            return "A - Excellent"

while True:
    try:
        name = input("Enter student name: ")
        score = float(input("Enter student score: "))
        grade = grade_calc(score)
        save_to_json(name, score, grade)
    except ValueError:
        print("Please enter a correct mark for the student")



























































































































































































































































































































