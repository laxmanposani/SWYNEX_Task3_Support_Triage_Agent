# SWYNEX Task 3 – Test Permissions and Failures

## Project Description
A Python-based simulated Support Triage Agent testing project. It checks permission decisions, validates input, and handles simulated tool failures.

## Project Structure

```text
SWYNEX_Task3_Support_Triage_Agent/
│
├── input/
│   └── task03/
│       ├── practice-data.csv
│       ├── data-dictionary.csv
│       ├── mock-input.json
│       └── validation-template.csv
│
├── output/
│   ├── permission_results.csv
│   └── failure_results.csv
│
├── evidence/
│
├── permission_checker.py
├── failure_handler.py
├── assumptions_and_decisions.md
├── test_report.md
└── README.md
```

## Requirements
- Python 3
- Visual Studio Code

No external packages are required if using the supplied Python scripts.

## How to Run

Open the terminal in the project directory.

Run the permission tests:

```bash
python permission_checker.py
```

Run the failure tests:

```bash
python failure_handler.py
```

## Test Results

| Test | Total | Passed | Failed |
|---|---:|---:|---:|
| Permission tests | 24 | 24 | 0 |
| Failure tests | 3 | 3 | 0 |

## Permission Decisions

| Action | Decision |
|---|---|
| Read ticket | Allow read |
| Change plan | Require approval |
| Delete account | Deny |

## Failure Scenarios
- Missing required input.
- Unsupported action.
- Simulated tool timeout.

## Safety and Limitations
- Uses fictional practice data.
- No real accounts or production systems are accessed.
- Tool failures are simulated locally.
- Permission rules are for demonstration only, not production security.

## Evidence
Test output CSV files are saved in the `output/` folder. Screenshots and other supporting evidence belong in the `evidence/` folder.

## Conclusion
The project successfully completed 24 permission tests and 3 failure tests in the reported runs, with 27 passing and 0 failing.