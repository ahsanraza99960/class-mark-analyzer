# Class Marks Analyzer 📊

A Python 3 console application that takes the marks of students in a class, validates the input according to strict academic constraints, and leverages **NumPy** to calculate essential statistical metrics, including the mean, median, maximum, minimum, population standard deviation, pass/fail counts, and the number of students performing above the class average.

---

## 🎯 Features

- **Robust Input Validation:**
  - Ensures all entries are numeric (handles errors like `50 abc 70`).
  - Restricts marks strictly to the valid academic range of `0` to `100` (handles errors like `50 105 70`).
  - Handles empty inputs and allows immediate retry in interactive mode.
- **Fast Statistical Analysis with NumPy:**
  - Converts standard Python lists into a NumPy `ndarray` for vector operations.
  - Computes:
    - **Mean** (`np.mean`)
    - **Median** (`np.median`)
    - **Highest (Max)** (`np.max`)
    - **Lowest (Min)** (`np.min`)
    - **Population Standard Deviation** (`np.std` default with `ddof=0`)
- **Student Performance Breakdown:**
  - Pass mark threshold set at **40**.
  - Counts passed and failed students.
  - Computes pass percentage.
  - Determines the count of students scoring strictly above the class average.
- **Dual Operating Modes:**
  - **Interactive Mode:** Allows custom input from the terminal with a friendly menu.
  - **Automated Test Suite Mode:** Runs the 4 college assignment test cases at the press of a button.

---

## 🛠️ Concepts & Technologies Used

- **Language:** Python 3 (Python 3.10+)
- **Libraries:** NumPy (`numpy`)
- **Key Concepts:**
  - Python Lists & String Parsing
  - Functions & Modular Code Design
  - NumPy Arrays & Boolean Masking / Vectorization
  - Descriptive Statistics & Error Handling (`try-except`)

---

## 🚀 Getting Started

### 1. Prerequisites

Make sure Python 3 is installed on your computer. You can check by running:
```bash
python --version
```

### 2. Install Dependencies

Install NumPy using pip:
```bash
pip install -r requirements.txt
```
*(Or install directly with `pip install numpy`)*

### 3. Run the Program

Execute the program from your terminal / command prompt:
```bash
python class_marks_analyzer.py
```

---

## 🧪 Prescribed Assignment Test Cases

The application includes an automated test runner that verifies the 4 prescribed college test cases:

### Test Case 1: Normal Input
- **Input:** `40 50 60 70 80`
- **Output:**
  ```text
  Mean: 60.00 │ Median: 60.00
  Max: 80 │ Min: 40 │ Std Dev: 14.14
  Passed: 5 of 5
  ```

### Test Case 2: Boundary / Minimum Input
- **Input:** `75` (one student)
- **Output:**
  ```text
  Mean: 75.00 │ Median: 75.00
  Max: 75 │ Min: 75 │ Std Dev: 0.00
  ```

### Test Case 3: Invalid Input
- **(a) Non-numeric input:**
  - **Input:** `50 abc 70`
  - **Output:** `(a) Invalid marks 'abc'. Enter numbers only.`
- **(b) Out of range input:**
  - **Input:** `50 105 70`
  - **Output:** `(b) Marks must be between 0 and 100.`

### Test Case 4: Different Valid Scenario
- **Input:** `25 50 75 100`
- **Output:**
  ```text
  Mean: 62.50 │ Median: 62.50 │ Std Dev: 27.95
  Passed: 3 │ Failed: 1 │ Pass percentage: 75.00%
  Above average: 2 students
  ```

---

## 📁 Project Structure

```text
class mark analyzer/
│
├── class_marks_analyzer.py   # Main Python program (single-file solution)
├── requirements.txt          # Python library dependencies
├── README.md                 # Project description and run guide
└── PROJECT_REPORT.md         # Formal academic report for submission
```

---

## 📝 Student Information

- **Name:** [Your Name]
- **Roll Number:** [Your Roll Number]
- **Course:** Python Programming / Computer Science
- **Semester:** [Your Semester]
