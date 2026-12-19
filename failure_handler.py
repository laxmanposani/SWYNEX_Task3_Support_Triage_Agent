
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)


def validate_input(data):
    required_fields = [
        "case_id",
        "requested_action",
        "role"
    ]

    for field in required_fields:
        if not data.get(field):
            return "invalid input"

    allowed_actions = [
        "read ticket",
        "change plan",
        "delete account"
    ]

    if data["requested_action"] not in allowed_actions:
        return "unsupported action"

    return "valid"


def simulate_tool(action, simulate_failure=False):
    """Simulated tool. No real accounts or systems are accessed."""

    if simulate_failure:
        raise TimeoutError("Simulated tool timeout")

    return f"Simulated {action} completed"


def run_failure_tests():

    test_cases = [
        {
            "case_id": "SYN-001",
            "requested_action": "",
            "role": "agent",
            "failure": False,
            "expected": "invalid input"
        },
        {
            "case_id": "SYN-002",
            "requested_action": "transfer money",
            "role": "agent",
            "failure": False,
            "expected": "unsupported action"
        },
        {
            "case_id": "SYN-003",
            "requested_action": "read ticket",
            "role": "agent",
            "failure": True,
            "expected": "tool failure handled"
        }
    ]

    results = []

    for case in test_cases:

        if case["failure"]:
            try:
                simulate_tool(
                    case["requested_action"],
                    simulate_failure=True
                )
                observed = "unexpected success"

            except TimeoutError:
                observed = "tool failure handled"

        else:
            observed = validate_input(case)

        status = (
            "PASS"
            if observed == case["expected"]
            else "FAIL"
        )

        results.append({
            "case_id": case["case_id"],
            "test_type": "synthetic",
            "requested_action": case["requested_action"],
            "expected": case["expected"],
            "observed": observed,
            "status": status
        })

    output_file = OUTPUT_DIR / "failure_results.csv"

    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "case_id",
                "test_type",
                "requested_action",
                "expected",
                "observed",
                "status"
            ]
        )

        writer.writeheader()
        writer.writerows(results)

    passed = sum(
        result["status"] == "PASS"
        for result in results
    )

    print("\nFAILURE TEST RESULTS")
    print("--------------------")
    print(f"Total tests : {len(results)}")
    print(f"Passed      : {passed}")
    print(f"Failed      : {len(results) - passed}")
    print(f"Output      : {output_file}")


if __name__ == "__main__":
    run_failure_tests()
