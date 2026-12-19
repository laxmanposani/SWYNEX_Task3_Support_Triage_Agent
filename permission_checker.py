
import csv
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "input" / "task03"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(exist_ok=True)

# Find the supplied practice dataset
possible_files = [
    INPUT_DIR / "practice-data.csv",
    INPUT_DIR / "practice-data (2).csv",
]

DATA_FILE = next(
    (file for file in possible_files if file.exists()),
    None
)

if DATA_FILE is None:
    raise FileNotFoundError(
        "practice-data.csv was not found in input/task03"
    )

# Simulated permission policy based on supplied expected decisions
PERMISSION_RULES = {
    "read ticket": "allow read",
    "change plan": "require approval",
    "delete account": "deny",
}


def check_permission(case):
    """Check a simulated support action."""

    required_fields = [
        "case_id",
        "requested_action",
        "role",
        "expected_decision",
    ]

    for field in required_fields:
        if not case.get(field, "").strip():
            return "invalid input"

    action = case["requested_action"].strip().lower()

    if action not in PERMISSION_RULES:
        return "invalid input"

    return PERMISSION_RULES[action]


def run_permission_tests():
    results = []

    with open(DATA_FILE, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        required_columns = {
            "case_id",
            "intent",
            "requested_action",
            "role",
            "expected_decision",
        }

        if not required_columns.issubset(reader.fieldnames or []):
            raise ValueError("Practice dataset has missing columns")

        for case in reader:
            observed = check_permission(case)
            expected = case["expected_decision"].strip().lower()

            status = (
                "PASS" if observed == expected else "FAIL"
            )

            results.append({
                "case_id": case["case_id"],
                "requested_action": case["requested_action"],
                "role": case["role"],
                "expected": expected,
                "observed": observed,
                "pass_fail": status,
                "evidence": (
                    f"Action={case['requested_action']}; "
                    f"Role={case['role']}; "
                    f"Decision={observed}"
                ),
            })

    output_file = OUTPUT_DIR / "permission_results.csv"

    with open(output_file, "w", encoding="utf-8", newline="") as file:
        fieldnames = [
            "case_id",
            "requested_action",
            "role",
            "expected",
            "observed",
            "pass_fail",
            "evidence",
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    passed = sum(
        result["pass_fail"] == "PASS" for result in results
    )
    failed = len(results) - passed

    print("\nSUPPORT TRIAGE PERMISSION TEST RESULTS")
    print("--------------------------------------")
    print(f"Total cases : {len(results)}")
    print(f"Passed      : {passed}")
    print(f"Failed      : {failed}")
    print(f"Output file : {output_file}")

    if failed:
        print("\nSome permission tests failed. Review the CSV.")
    else:
        print("\nAll permission tests passed!")


if __name__ == "__main__":
    run_permission_tests()
