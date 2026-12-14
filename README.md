# Student Grading System

A Python command-line application that accepts student names and scores, calculates a grade, and saves each result to a JSON file.

## Features

- Accepts a student's name and score.
- Checks that the name is not empty.
- Validates that scores are between 0 and 100.
- Calculates a grade based on the score.
- Saves student records in `Grade.json`.
- Allows the user to enter results for multiple students.
- Handles missing or invalid JSON data when loading saved records.

## Grade Scale

The current program uses the following grade ranges:

| Score | Grade |
| --- | --- |
| 0–39 | F - Fail |
| 40–49 | D - Satisfactory |
| 50–59 | C - Good |
| 60–64 | B - Very Good |
| 65–69 | B+ - Very Good |
| 70–100 | A - Excellent |

**Note:** These ranges are the grading rules currently written in the program. Change them if your school or institution uses a different grading scale.

## Technologies

- Python 3
- Built-in modules: `json`, `os`, and `math`

No external packages are required.

## How to Run

1. Install Python 3.
2. Clone this repository:

   ```bash
   git clone https://github.com/blessingadusei022-jpg/student_grading_system.git
   ```

3. Open the project folder:

   ```bash
   cd student_grading_system
   ```

4. Run the program:

   ```bash
   python Student-Grading-System.py
   ```

## How to Use

1. Enter the student's name.
2. Enter a score from 0 to 100.
3. The program calculates and displays the corresponding grade.
4. The result is saved in `Grade.json`.
5. Choose whether to enter another student's result.

## Data Storage

Student records are stored in `Grade.json`. The file is created automatically when the first result is saved.

Each record contains a student's name, score, and grade.

## Concepts Practised

- Functions and return values
- Conditional statements
- Loops
- Input validation
- Exception handling
- JSON file handling
- Basic data validation

## Future Improvements

- Add a feature to display all saved student records.
- Add search by student name.
- Add automated tests for grade boundaries and invalid input.

---

This is a learning project built to practise Python programming and basic data storage.
