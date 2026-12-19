# Task 3 – Test Permissions and Failures

## 1. Project Overview
This project tests a simulated Support Triage Agent to verify permission decisions, invalid input handling, and tool failure handling.

All tests use fictional practice data and simulated failures. No real accounts or production services were accessed.

## 2. Permission Test Results

- Total permission test cases: 24
- Passed: 24
- Failed: 0

Output file: `output/permission_results.csv`

## 3. Failure Test Results

Three failure scenarios were tested:

1. Missing required input field.
2. Unsupported action.
3. Simulated tool timeout.

- Total failure tests: 3
- Passed: 3
- Failed: 0

Output file: `output/failure_results.csv`

## 4. Validation Evidence

The validation template records the expected result, observed result, pass/fail status, and evidence file for each test scenario.

Validation file: `input/task03/validation-template.csv`

## 5. Permission Rules

| Requested action | Expected decision |
|---|---|
| Read ticket | Allow read |
| Change plan | Require approval |
| Delete account | Deny |

## 6. Tools and Technologies

- Python
- Visual Studio Code
- CSV and JSON files
- Local test scripts

## 7. Limitations

- All data is fictional practice data.
- Tool failures are simulated.
- No real authentication or external services are connected.
- Permission rules are based on the supplied expected decisions and are not production security rules.

## 8. Conclusion

The permission test script processed 24 cases, with all 24 passing. The failure handler processed 3 scenarios, with all 3 passing.

Overall, 27 test cases passed and 0 failed in the reported test runs.