# Order Validator

A small Python tool that validates Nile Gadgets text-based orders against business rules, rejects invalid records with readable reasons without crashing, and prints a summary report[cite: 4, 5, 6].

## How to Run

```powershell
py main.py
```

## Expected Output

```text
=== Order Validation Report ===
Orders checked: 10
Valid orders: 5
Rejected orders: 5
Paid revenue: 399.5
Valid orders per status: paid 2 / shipped 1 / pending 1 / cancelled 1
Valid orders per size: large 1 / medium 1 / small 3
Rejected details:
  - B003: Invalid quantity=0 for order B003
  - B004: invalid literal for int() with base 10: 'three'
  - B006: missing field 'price'
  - B007: Invalid price=-10.0 for order B007
  - B008: Invalid status='refunded' for order B008
```[cite: 14]

## Files

* `validator.py`: Defines `ALLOWED_STATUSES`, `validate_order`, `classify_order`, and `summarize`[cite: 5].
* `main.py`: Runs the sample orders through `validator` with `ValueError` and `KeyError` handling and prints the report[cite: 6].
* `checks.py`: Runs hand-checked verification tests against `validator`[cite: 6].
* `README.md`: Documents usage, expected output, project files, and debugging notes[cite: 7].
* `.gitignore`: Excludes `__pycache__/`, `.venv/`, and `.env` from Git[cite: 6].

## Debugging Note

While running `main.py` in VS Code PowerShell, `python main.py` failed with an alias error and `git` was not recognized in the terminal output[cite: 13, 15]. Checking the terminal traceback and path results showed that `py` worked for Python and Git was not yet installed[cite: 14, 17, 18]. Installing Git via `winget` and restarting VS Code resolved the command lookup[cite: 18, 19].

An AI assistant was used to explain steps and error messages while building this assignment[cite: 7].