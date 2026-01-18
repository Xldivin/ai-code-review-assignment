# AI Code Review Assignment (Python)

## Candidate
- Name:Shyaka Axel Divin
- Approximate time spent: 70 Minutes

---

# Task 1 — Average Order Value

## 1) Code Review Findings
### Critical bugs
- On the Denominator(count variable) it is wrong we include the canceled orders while we have excluded them on the numerator(total variable) so we have the incorrect average (logic is wrong)
- Also another bug which can rise is wheen we have orders list as empty or have only cancelled orders on the average calculation we will get an error(ZeroDivisionError and application crash).

### Edge cases & risks
- Missing required fields or data which are formatted badly ex:  Orders which are missing "amount" or "status" will cause an Error.
- Invalid data types: Non-numeric "amount" values will raise a TypeError.
- Case sensitivity: Status values like "Cancelled" or "CANCELLED" are not treated differently.
- Negative amounts 

### Code quality / design issues
- Poor Function Naming
- Undefined behavior the functuion of task1.py will have the bad behavior as it is wrong 
- Lack of validation which will result in bad behavior of the functuion
- Case sensitivity not implemented in the first functuion
- Poor error context we don't have a good way to show the errors in the first functuion

## 2) Proposed Fixes / Improvements
### Summary of changes
- Count only non-cancelled orders when computing the average.
- Improve robustness by validating required fields and data types.
- Prevent division by zero by handling empty or fully cancelled order lists.
- Normalize order status comparison to avoid case-sensitivity issues.
- Enhance error messages with contextual information

### Corrected code
See `correct_task1.py`

> Note: The original AI-generated code is preserved in `task1.py`.

 ### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?
- Normal Case: where all orders are completed
- Cancelled Orders Handling : Handling the list of cancelled orders
- Empty list handling: where the list of orders is passed as empty
- Mixed status orders: to Confirm that cancelled orders are fully excluded
- Missing required fields: You should test this also when they are missing fields)
- Invalid data types
- Case sensitivity: 

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates average order value by summing the amounts of all non-cancelled orders and dividing by the number of orders. It correctly excludes cancelled orders from the calculation.

### Issues in original explanation
- At the last sentence it says that it excudes cancelled orders while it does not do it fully.
- It confirms that the functuion is working while it does not.

### Rewritten explanation
- This function incorrectly calculates average order value. While it excludes cancelled orders from the sum, it divides by the total number of orders (including cancelled ones), producing wrong results. It also lacks input validation, crashes on empty/all-cancelled lists (division by zero), and has case-sensitivity issues with status comparison.

## 4) Final Judgment
- Decision: Approve

- Justification: All identified issues in the original implementation have been addressed in the corrected version. The logic now correctly excludes cancelled orders from both the total and the count, prevents division-by-zero errors, validates input structure and data types, handles case-insensitive status values, and provides clearer error handling. As a result, the function produces correct and predictable average.

- Confidence & unknowns: Confidence is high (95%) that the function behaves correctly under normal and edge-case inputs
- Unknown:remaining unknowns are related only to business-level decisions (for example, how to handle fully cancelled order sets).

---

# Task 2 — Count Valid Emails

## 1) Code Review Findings
### Critical bugs
- Flawed validation logic: The functuion only checks if the string contains this @ so it means strings like this "@@, axel@" will be considered as emails (logic is wrong)
- No type safety: The function will crash if emails contains non-string types (e.g., None, integers)

### Edge cases & risks
- Empty email list 
- Non-list inputs (string instead of list) 
- Unexpected iterable objects

### Code quality / design issues
- Lack of validation:invalid emails are ignored without explanation.
- The function does not document its assumptions about input type or validation rules.
- No input validation is performed to ensure emails is a list.
- No logging/debugging support: No way to know why emails were rejected

## 2) Proposed Fixes / Improvements
### Summary of changes
- Add strict input validation to ensure the function only accepts a list as input.
- Implement robust email format validation using a compiled regular expression instead of a simple "@" check.
- Introduce length constraints (maximum 254 characters total, 64 characters for the local part).
- Safely handle non-string elements within the list by ignoring them without crashing.
- Eliminate accidental acceptance of invalid iterable
- Prevent invalid formats.

### Corrected code
See `correct_task2.py`

> Note: The original AI-generated code is preserved in `task2.py`. 


### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?

- Validation Logic Testing: Tests core email validation rules
- Real-world Email Patterns: to test actual email patterns people use 
- Whitespace handling: Verifies that surrounding whitespace is safely trimmed before validation.
- Robustness: Ensures the function does not crash and enforces correct input types.
- Mixed-data scenarios:to Ensures only genuinely valid emails are counted while others are ignored.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function counts the number of valid email addresses in the input list. It safely ignores invalid entries and handles empty input correctly.

### Issues in original explanation
- Misleads the reader into believing the function performs comprehensive email validation.
- Does not mention how invalid entries are handled or why they are ignored.

### Rewritten explanation
- This function iterates over a list of email candidates and counts those that meet defined validation rules. It first ensures that the input provided is a list and safely skips over any non-string elements to prevent runtime errors. Each email is then trimmed of surrounding whitespace and validated using a regular expression that enforces common email formatting rules, including the presence of exactly one @ symbol, valid local and domain components, and reasonable length constraints. Only emails that satisfy all validation conditions are included in the final count, while invalid or malformed entries are ignored.

## 4) Final Judgment
- Decision: Request Changes 

- Justification: All previously identified bugs, edge cases, and design flaws have been addressed. The function now includes robust input validation, improved email format checking.however, it still relies on basic, ASCII-only validation not international emails(non-ASCII) and does not fully verify email deliverability.

- Confidence & unknowns: Confidence is high (90%) that the function behaves correctly under normal and edge-case inputs 

- Unkown: - International Emails(non-ASCII, like "مستخدم@مثال.السعودية") are needed to be accepted, for now the functuion accept the ASCII emails only.

---

# Task 3 — Aggregate Valid Measurements

## 1) Code Review Findings
### Critical bugs
- Incorrect averaging logic: The function counts None values in the denominator.
- Division by zero risk: If values is an empty list ([]) The function raises a ZeroDivisionError.
- No type safety: If a value like "abc" is present, the function will raise a ValueError.

### Edge cases & risks
- List contains None values: None values are ignored in the sum but still counted in the average.
- All values are None : it will give a misleading average
- Empty list: Causes a division by zero error.
- Non-numeric but non-None values: this will raises a ValueError.
- Single valid value: Average is incorrectly divided by total list length.

### Code quality / design issues
- The function uses len(values) as the divisor, which includes None values and leads to an incorrect average.
- There is no handling for empty input lists, causing a potential ZeroDivisionError.
- The function does not handle the case where all values are None, resulting in a misleading output.
- Input validation is missing; non-numeric values can cause a runtime ValueError.
- The function’s behavior does not match its stated purpose, reducing code clarity and reliability.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Count only valid (non-None) values when calculating the average.
- Add check to safely handle empty lists and lists with no valid measurements.
- Validate or safely convert input values to numeric types.
- Improve robustness by preventing runtime errors and misleading results.

### Corrected code
See `correct_task3.py`

> Note: The original AI-generated code is preserved in `task3.py`.

### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?
- Normal input: Ensure correct average calculation with standard numeric values.
- Input with None values: Confirm None values are ignored in the average.
- All values None: Verify the function handles lists with no valid measurements
- Empty list: Check for safe handling of empty input (no crash or exception).
- Non-numeric values: Ensure non-numeric values are ignored and don’t cause runtime errors.
- Mixed edge cases: Test combination of None, numeric, and invalid values.
- Single valid value: Confirm function works with minimal input.
- Large numbers / floats : Confirm that it works on large numbers/float
- Negative numbers: Ensure negative values are correctly included in the average.
- Robustness: Ensures the function does not crash and enforces correct input types.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates the average of valid measurements by ignoring missing values (None) and averaging the remaining values. It safely handles mixed input types and ensures an accurate average

### Issues in original explanation
- Claims the function averages only valid measurements, but it incorrectly counts None values, giving a wrong result.
- Says it safely handles mixed input types, but non-numeric values could cause an error.
- Says it ensures an accurate average, but the original function fails for empty lists or all-None lists, potentially causing a crash.

### Rewritten explanation
- This function calculates the average of all valid numeric measurements in a list. It ignores None and non-numeric values, safely handles empty or invalid inputs, and returns None if no valid measurements are present. Only valid numbers are included in both the sum and the count, ensuring an accurate average.

## 4) Final Judgment
- Decision: Approve 

- Justification: All previously identified bugs, edge cases, and design flaws in the original function have been addressed in the corrected version. The logic now correctly excludes None and non-numeric values from both the total and the count, preventing inaccurate averages. The function safely handles empty lists, lists with all invalid values, and mixed data types without raising errors. As a result, it produces correct, reliable, and predictable averages for any valid input.

- Confidence & unknowns: Confidence is high (95%) that the function behaves correctly under normal and edge-case inputs 

- Unknown:None.
