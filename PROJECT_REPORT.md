# ACADEMIC PROJECT REPORT

---

## **PROJECT TITLE: CLASS MARKS ANALYZER**

- **Course Title:** Python Programming Laboratory
- **Document Type:** Project Report / Practical Assignment Submission
- **Author / Student Name:** [Enter Your Name]
- **Roll Number / Register Number:** [Enter Your Roll Number]
- **Department:** Department of Computer Science and Engineering
- **Academic Year / Semester:** 2026 / Semester Examination

---

## 1. Problem Statement

Create a program in Python 3 that takes the marks of a class as a space-separated list, validates each mark according to academic constraints, and leverages the **NumPy** library to compute descriptive statistics and performance indicators:
1. Mean (Class Average)
2. Median (Middle value)
3. Maximum mark (Highest score)
4. Minimum mark (Lowest score)
5. Population standard deviation (\(\sigma\), default NumPy implementation)
6. Count of students who passed (Pass mark \(\ge 40\))
7. Count of students who failed (Mark \(< 40\))
8. Class pass percentage
9. Count of students scoring strictly above the class average

### Constraints and Specifications:
- Input format: Numbers separated by spaces (e.g., `40 50 60 70 80`).
- Range constraints: Each mark must be between `0` and `100` inclusive.
- Input validation:
  - Any non-numeric token (e.g., `abc`) must trigger: `Invalid marks '<value>'. Enter numbers only.`
  - Any value outside the range \([0, 100]\) must trigger: `Marks must be between 0 and 100.`
- Minimum requirement: Complete solution in a single executable `.py` script run from the console.

---

## 2. Project Objectives

1. Apply Python string manipulation and list parsing techniques to collect dynamic input.
2. Implement validation logic using structured error handling (`try-except` blocks).
3. Utilize NumPy vectors (`ndarray`) and vectorized mathematical functions for performance.
4. Modularize code into distinct, reusable functions (`get_marks`, `analyze_marks`, `display_results`).
5. Present outputs cleanly with readable tabular formatting.

---

## 3. Mathematical & Statistical Formulas

### 3.1 Mean (\(\mu\))
The arithmetic average of the marks of all \(N\) students in the class:
$$\mu = \frac{1}{N} \sum_{i=1}^{N} x_i$$
*Implemented in NumPy using `np.mean(marks)`.*

### 3.2 Median
The value separating the higher half from the lower half of the sorted marks:
- If \(N\) is odd: \(x_{(\frac{N+1}{2})}\)
- If \(N\) is even: \(\frac{x_{(\frac{N}{2})} + x_{(\frac{N}{2} + 1)}}{2}\)
*Implemented in NumPy using `np.median(marks)`.*

### 3.3 Population Standard Deviation (\(\sigma\))
Measures the dispersion of student marks relative to the class mean:
$$\sigma = \sqrt{\frac{1}{N} \sum_{i=1}^{N} (x_i - \mu)^2}$$
*Implemented in NumPy using `np.std(marks)` with default `ddof=0`.*

### 3.4 Pass Percentage
$$\text{Pass Percentage} = \left(\frac{\text{Passed Students}}{\text{Total Students}}\right) \times 100$$
Where passing criteria is \(x_i \ge 40\).

### 3.5 Above Average Students Count
$$\text{Count} = \sum [x_i > \mu]$$

---

## 4. System Flowchart & Algorithm

### 4.1 Flowchart Representation

```mermaid
flowchart TD
    Start([Start]) --> Menu[/Display Main Menu/]
    Menu --> Choice{User Choice}
    
    Choice -- "1 (Custom Input)" --> InputPrompt[/Enter space-separated marks/]
    InputPrompt --> Parse[Split input into tokens]
    Parse --> ValidateToken{Is token numeric?}
    ValidateToken -- No --> Err1[/Print: Invalid marks 'token'. Enter numbers only./]
    Err1 --> InputPrompt
    ValidateToken -- Yes --> RangeCheck{0 <= mark <= 100?}
    RangeCheck -- No --> Err2[/Print: Marks must be between 0 and 100./]
    Err2 --> InputPrompt
    RangeCheck -- Yes --> AppendList[Append to marks list]
    AppendList --> CheckMore{More tokens?}
    CheckMore -- Yes --> ValidateToken
    CheckMore -- No --> ToNumPy[Convert Python list to NumPy Array]
    
    ToNumPy --> CalcStats[Calculate mean, median, max, min, std dev using NumPy]
    CalcStats --> CalcPass[Count passed, failed, pass %, above average]
    CalcPass --> DisplayReport[/Print Formatted Report/]
    DisplayReport --> Menu
    
    Choice -- "2 (Run Test Cases)" --> RunTC[Execute 4 College Assignment Test Cases]
    RunTC --> Menu
    
    Choice -- "3 (Exit)" --> End([Exit Program])
```

### 4.2 Step-by-Step Algorithm
1. **Initialize Console Environment**: Configure standard output encoding to UTF-8 to handle clean box dividers (`│`).
2. **Read Input**: Read a single line containing space-separated tokens.
3. **Validate Tokens**:
   - For each token, attempt to parse as a float. If `ValueError` occurs, display `Invalid marks '<token>'. Enter numbers only.` and re-prompt.
   - Verify \(0 \le \text{mark} \le 100\). If false, display `Marks must be between 0 and 100.` and re-prompt.
4. **Data Transformation**: Collect valid numbers into a Python `list`, then convert to `np.ndarray(dtype=float)`.
5. **Statistical Computation**:
   - `mean = np.mean(marks)`
   - `median = np.median(marks)`
   - `max_val = np.max(marks)`
   - `min_val = np.min(marks)`
   - `std_dev = np.std(marks)`
6. **Student Performance Categorization**:
   - `passed = np.sum(marks >= 40)`
   - `failed = np.sum(marks < 40)`
   - `pass_percentage = (passed / total) * 100`
   - `above_avg = np.sum(marks > mean)`
7. **Display Output**: Print results in a clean formatted report.

---

## 5. Implementation Details

The implementation is contained in `class_marks_analyzer.py` and structured into 5 cohesive functions:

| Function Name | Parameters | Return Type | Responsibility |
| :--- | :--- | :--- | :--- |
| `validate_and_convert_tokens(tokens)` | `tokens (list of str)` | `list of float` | Validates numeric type and \([0, 100]\) range constraints. |
| `get_marks(prompt, raw_input_str)` | `prompt (str)`, `raw_input_str (str)` | `np.ndarray` | Handles console user input or direct string parsing for tests. |
| `analyze_marks(marks)` | `marks (np.ndarray)` | `dict` | Computes all statistical indicators and pass counts. |
| `display_results(stats)` | `stats (dict)` | `None` | Prints structured output with `│` dividers. |
| `run_test_cases()` | `None` | `None` | Automated test runner verifying test cases 1 through 4. |

---

## 6. Test Cases & Verification Results

The program was systematically verified against all assignment test cases:

| Test Case | Category | Input Marks | Expected Output | Status |
| :--- | :--- | :--- | :--- | :---: |
| **Case 1** | Normal Input | `40 50 60 70 80` | Mean: 60.00 │ Median: 60.00<br>Max: 80 │ Min: 40 │ Std Dev: 14.14<br>Passed: 5 of 5 | **PASSED** |
| **Case 2** | Boundary / Minimum | `75` (1 student) | Mean: 75.00 │ Median: 75.00<br>Max: 75 │ Min: 75 │ Std Dev: 0.00 | **PASSED** |
| **Case 3(a)** | Invalid Input (Non-numeric) | `50 abc 70` | `Invalid marks 'abc'. Enter numbers only.` | **PASSED** |
| **Case 3(b)** | Invalid Input (Out of Range) | `50 105 70` | `Marks must be between 0 and 100.` | **PASSED** |
| **Case 4** | Mixed Valid Scenario | `25 50 75 100` | Mean: 62.50 │ Median: 62.50 │ Std Dev: 27.95<br>Passed: 3 │ Failed: 1 │ Pass percentage: 75.00%<br>Above average: 2 students | **PASSED** |

### Execution Screenshot / Console Log:
```text
============================================================
        VERIFYING COLLEGE ASSIGNMENT TEST CASES
============================================================

[Test Case 1: Normal Input]
Marks: 40 50 60 70 80
Mean: 60.00 │ Median: 60.00
Max: 80 │ Min: 40 │ Std Dev: 14.14
Passed: 5 of 5

[Test Case 2: Boundary / Minimum Input]
Marks: 75 (one student)
Mean: 75.00 │ Median: 75.00
Max: 75 │ Min: 75 │ Std Dev: 0.00

[Test Case 3: Invalid Input]
(a) Marks: 50 abc 70
(a) Invalid marks 'abc'. Enter numbers only.
(b) Marks: 50 105 70
(b) Marks must be between 0 and 100.

[Test Case 4: Different Valid Scenario]
Marks: 25 50 75 100
Mean: 62.50 │ Median: 62.50 │ Std Dev: 27.95
Passed: 3 │ Failed: 1 │ Pass percentage: 75.00%
Above average: 2 students

============================================================
        ALL TEST CASES VERIFIED SUCCESSFULLY
============================================================
```

---

## 7. Instructions for Uploading to GitHub

Follow these steps to upload this project to your GitHub repository:

1. **Initialize Git in the project directory:**
   ```bash
   git init
   ```
2. **Add all project files:**
   ```bash
   git add class_marks_analyzer.py README.md PROJECT_REPORT.md requirements.txt
   ```
3. **Commit the changes:**
   ```bash
   git commit -m "Add Class Marks Analyzer project with NumPy analysis and report"
   ```
4. **Create a new repository on [GitHub](https://github.com/new)** named `class-marks-analyzer`.
5. **Link and push to your remote GitHub repository:**
   ```bash
   git branch -M main
   git remote add origin https://github.com/<YOUR_GITHUB_USERNAME>/class-marks-analyzer.git
   git push -u origin main
   ```

---

## 8. Conclusion

The **Class Marks Analyzer** was successfully developed and tested in Python 3 using NumPy. It satisfies all problem statement specifications, bare minimum requirements, and error-handling conditions. The application provides an intuitive console experience while exhibiting high computational efficiency through array vectorization.
