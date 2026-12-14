# Import os to check whether the results file exists.
import os
# Import json to read and write student results in JSON format.
import json
# Import math to check that a score is a real, finite number.
import math

# Store the name of the file that will contain student results.
GRADE_FILE = "Grade.json"


def load_results():
    """Read saved student results and return them as a Python list."""
    # Check whether the results file exists before opening it.
    if not os.path.exists(GRADE_FILE):
        # Return an empty list when no results file has been created yet.
        return []

    try:
        # Open the results file in read mode ("r").
        with open(GRADE_FILE, "r") as file:
            # Read the JSON text and convert it into a Python object.
            data = json.load(file)
            # Make sure the saved data is a list before returning it.
            return data if isinstance(data, list) else []
    # Catch invalid JSON or file access errors so the program does not crash.
    except (json.JSONDecodeError, OSError):
        # Start with an empty list if the existing file cannot be read.
        return []


def save_to_json(name, score, grade):
    """Add one student's details to the JSON results file."""
    # Load all student results that have already been saved.
    data = load_results()
    # Add the new student's information as a dictionary in the list.
    data.append({
        "name": name,    # Store the student's name.
        "score": score,  # Store the student's numerical score.
        "grade": grade   # Store the grade calculated for the score.
    })

    # Open the results file in write mode ("w") to save the updated list.
    with open(GRADE_FILE, "w") as file:
        # Convert the Python list into JSON; indent=4 makes it easier to read.
        json.dump(data, file, indent=4)

    # Confirm to the user that the result has been saved.
    print(f"Result saved to {GRADE_FILE}!")


def grade_calc(score):
    """Check a score and return the grade that matches its range."""
    # Reject infinite, NaN, negative, or greater-than-100 scores.
    if not math.isfinite(score) or score < 0 or score > 100:
        # raise ValueError stops this calculation and sends an error to the caller.
        raise ValueError("Score must be between 0 and 100.")

    # Scores below 40 receive an F grade.
    if score < 40:
        return "F - Fail"
    # Scores from 40 up to (but not including) 50 receive a D grade.
    elif score < 50:
        return "D - Satisfactory"
    # Scores from 50 up to (but not including) 60 receive a C grade.
    elif score < 60:
        return "C - Good"
    # Scores from 60 up to (but not including) 65 receive a B grade.
    elif score < 65:
        return "B - Very Good"
    # Scores from 65 up to (but not including) 70 receive a B+ grade.
    elif score < 70:
        return "B+ - Very Good"
    # Any remaining valid score (70 to 100) receives an A grade.
    else:
        return "A - Excellent"


def main():
    """Collect student details, calculate grades, and save each result."""
    # Repeat the process so more than one student can be entered.
    while True:
        # Ask for the student's name and remove spaces at the beginning/end.
        name = input("\nEnter student name: ").strip()
        # Check whether the user entered an empty name.
        if not name:
            # Explain that a name is required.
            print("Student name cannot be empty.")
            # Restart the loop and ask for the name again.
            continue

        try:
            # Ask for the score and convert the entered text into a decimal number.
            score = float(input("Enter student score (0-100): "))
            # Pass the score to the grade function and store the returned grade.
            grade = grade_calc(score)
        except ValueError as error:
            # This handles non-numeric input and invalid scores raised by grade_calc().
            print(f"Invalid score: {error}")
            # Restart the loop so the user can enter a valid score.
            continue

        # Save the student's name, score, and calculated grade to the JSON file.
        save_to_json(name, score, grade)

        # Ask whether the user wants to enter another student's result.
        again = input("Enter another student? (y/n): ").strip().lower()
        # Stop collecting results unless the user enters "y".
        if again != "y":
            # Display a closing message.
            print("Thank you for using the grading system.")
            # End the while loop and finish the program.
            break


# This condition checks whether this file is being run directly.
if __name__ == "__main__":
    # Call main() to start asking for student information.
    main()
