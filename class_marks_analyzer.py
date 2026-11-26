"""
=============================================================================
Project Title : Class Marks Analyzer
Language      : Python 3
Concepts Used : NumPy, Lists, Functions, Statistics
=============================================================================
Student Details (Fill before submission):
  Name        : [Your Name]
  Roll No     : [Your Roll Number]
  Course / Sem: Python Programming / Semester Examination
=============================================================================
Problem Statement:
Create a program that takes the marks of a class as a list, validates them,
and uses NumPy to calculate the mean, median, highest, lowest, standard
deviation, pass count (pass mark = 40), and the number of students above
average.
=============================================================================
"""

import sys
import math
import numpy as np

# Configure console output to handle UTF-8 symbols like '│' on Windows
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass


def validate_and_convert_tokens(tokens):
    """
    Takes a list of space-separated string tokens and validates each one.
    
    Rules:
      1. Must be numeric (int or float).
         Error format: "Invalid marks '<token>'. Enter numbers only."
      2. Must be between 0 and 100 (inclusive).
         Error format: "Marks must be between 0 and 100."
         
    Returns:
      list: Python list of validated float numbers.
    """
    if not tokens:
        raise ValueError("No marks entered. Please enter at least one mark.")

    marks_list = []
    for token in tokens:
        # Step 1: Check if the token is a number
        try:
            val = float(token)
        except ValueError:
            raise ValueError(f"Invalid marks '{token}'. Enter numbers only.")

        # Step 2: Reject nan / inf (they slip past range comparisons)
        if not math.isfinite(val):
            raise ValueError(f"Invalid marks '{token}'. Enter numbers only.")

        # Step 3: Check range [0, 100]
        if val < 0 or val > 100:
            raise ValueError("Marks must be between 0 and 100.")

        marks_list.append(val)

    return marks_list


def get_marks(prompt="Enter marks: ", raw_input_str=None):
    """
    Reads class marks into a Python list and converts it into a NumPy array.
    
    Parameters:
      prompt (str): Text prompt displayed to user in interactive mode.
      raw_input_str (str, optional): Direct string input for testing/automation.
      
    Returns:
      np.ndarray: NumPy array of marks.
    """
    # If a string is passed directly (used in automated testing)
    if raw_input_str is not None:
        tokens = raw_input_str.strip().split()
        marks_list = validate_and_convert_tokens(tokens)
        return np.array(marks_list, dtype=float)

    # Interactive input loop with error handling
    while True:
        try:
            user_input = input(prompt).strip()
            tokens = user_input.split()
            marks_list = validate_and_convert_tokens(tokens)
            
            # Convert python list to numpy array
            marks_array = np.array(marks_list, dtype=float)
            return marks_array
        except ValueError as err:
            print(f"Error: {err}")
            print("Please re-enter the marks.\n")


def analyze_marks(marks):
    """
    Calculates statistics and counts using NumPy functions.
    
    Parameters:
      marks (np.ndarray): NumPy array of student marks.
      
    Returns:
      dict: Dictionary with mean, median, max, min, std_dev, passed, failed,
            pass_percentage, and above_average count.
    """
    total_students = len(marks)

    # Core statistical calculations using NumPy
    mean_val = float(np.mean(marks))
    median_val = float(np.median(marks))
    max_val = float(np.max(marks))
    min_val = float(np.min(marks))
    # Default ddof=0 calculates population standard deviation
    std_dev = float(np.std(marks))

    # Pass mark is 40
    passed_count = int(np.sum(marks >= 40))
    failed_count = int(np.sum(marks < 40))
    pass_percentage = (passed_count / total_students) * 100.0

    # Number of students scoring strictly above the class average (mean)
    above_average = int(np.sum(marks > mean_val))

    return {
        "total": total_students,
        "mean": mean_val,
        "median": median_val,
        "max": max_val,
        "min": min_val,
        "std_dev": std_dev,
        "passed": passed_count,
        "failed": failed_count,
        "pass_percentage": pass_percentage,
        "above_average": above_average,
    }


def format_number(val):
    """Formats a number without trailing zeros if it's an integer, else 2 decimals."""
    if float(val).is_integer():
        return f"{int(val)}"
    return f"{val:.2f}"


def display_results(stats):
    """
    Prints the analysis results neatly to the console.
    """
    mean = stats["mean"]
    median = stats["median"]
    max_str = format_number(stats["max"])
    min_str = format_number(stats["min"])
    std_dev = stats["std_dev"]
    passed = stats["passed"]
    failed = stats["failed"]
    total = stats["total"]
    pass_pct = stats["pass_percentage"]
    above_avg = stats["above_average"]

    print()
    print("-" * 55)
    print("                ANALYSIS RESULTS")
    print("-" * 55)
    print(f"Total Students: {total}")

    print(f"Mean: {mean:.2f} │ Median: {median:.2f} │ Std Dev: {std_dev:.2f}")
    print(f"Max: {max_str} │ Min: {min_str}")
    print(f"Passed: {passed} │ Failed: {failed} │ Pass percentage: {pass_pct:.2f}%")

    student_str = "student" if above_avg == 1 else "students"
    print(f"Above average: {above_avg} {student_str}")
    print("-" * 55)


def run_test_cases():
    """
    Executes the 4 official test cases provided in the assignment statement.
    """
    print("\n" + "=" * 60)
    print("        VERIFYING COLLEGE ASSIGNMENT TEST CASES")
    print("=" * 60)

    # Test Case 1: Normal Input
    print("\n[Test Case 1: Normal Input]")
    print("Marks: 40 50 60 70 80")
    tc1_marks = get_marks(raw_input_str="40 50 60 70 80")
    tc1 = analyze_marks(tc1_marks)
    print(f"Mean: {tc1['mean']:.2f} │ Median: {tc1['median']:.2f}")
    print(f"Max: {format_number(tc1['max'])} │ Min: {format_number(tc1['min'])} │ Std Dev: {tc1['std_dev']:.2f}")
    print(f"Passed: {tc1['passed']} of {tc1['total']}")
    assert (round(tc1['mean'], 2), round(tc1['median'], 2), round(tc1['std_dev'], 2), tc1['passed']) == (60.0, 60.0, 14.14, 5)

    # Test Case 2: Boundary / Minimum Input
    print("\n[Test Case 2: Boundary / Minimum Input]")
    print("Marks: 75 (one student)")
    tc2_marks = get_marks(raw_input_str="75")
    tc2 = analyze_marks(tc2_marks)
    print(f"Mean: {tc2['mean']:.2f} │ Median: {tc2['median']:.2f}")
    print(f"Max: {format_number(tc2['max'])} │ Min: {format_number(tc2['min'])} │ Std Dev: {tc2['std_dev']:.2f}")
    assert (tc2['mean'], tc2['median'], tc2['std_dev']) == (75.0, 75.0, 0.0)

    # Test Case 3: Invalid Input
    print("\n[Test Case 3: Invalid Input]")
    print("(a) Marks: 50 abc 70")
    try:
        get_marks(raw_input_str="50 abc 70")
    except ValueError as e:
        print(f"(a) {e}")

    print("(b) Marks: 50 105 70")
    try:
        get_marks(raw_input_str="50 105 70")
    except ValueError as e:
        print(f"(b) {e}")

    # Test Case 4: Different Valid Scenario
    print("\n[Test Case 4: Different Valid Scenario]")
    print("Marks: 25 50 75 100")
    tc4_marks = get_marks(raw_input_str="25 50 75 100")
    tc4 = analyze_marks(tc4_marks)
    print(f"Mean: {tc4['mean']:.2f} │ Median: {tc4['median']:.2f} │ Std Dev: {tc4['std_dev']:.2f}")
    print(f"Passed: {tc4['passed']} │ Failed: {tc4['failed']} │ Pass percentage: {tc4['pass_percentage']:.2f}%")
    student_word = "student" if tc4['above_average'] == 1 else "students"
    print(f"Above average: {tc4['above_average']} {student_word}")
    assert (tc4['mean'], round(tc4['std_dev'], 2), tc4['passed'], tc4['failed'], tc4['above_average']) == (62.5, 27.95, 3, 1, 2)

    print("\n" + "=" * 60)
    print("        ALL TEST CASES VERIFIED SUCCESSFULLY")
    print("=" * 60 + "\n")


def main():
    """
    Console user interface with menu options.
    """
    print("\n" + "*" * 50)
    print("          CLASS MARKS ANALYZER PROGRAM")
    print("*" * 50)
    print("Note: Enter marks separated by spaces (range 0 to 100).")
    print("      Pass mark is 40. Standard deviation is population std.")
    print("*" * 50)

    while True:
        print("\nMain Menu:")
        print("  1. Enter and Analyze Class Marks")
        print("  2. Run College Assignment Test Cases")
        print("  3. Exit")

        choice = input("Select an option (1-3): ").strip()

        if choice == "1":
            marks = get_marks("\nEnter marks: ")
            results = analyze_marks(marks)
            display_results(results)
        elif choice == "2":
            run_test_cases()
        elif choice == "3":
            print("\nExiting program. Have a great day!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
