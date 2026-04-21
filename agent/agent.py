import json
from pathlib import Path
from mock_llm import mock_claude

CROSSWALK_PATH = Path(__file__).parent.parent / "crosswalk" / "iam_crosswalk.json"

TEST_UITKOMST = (
    "Control test IAM Q4: 2 van 5 accounts niet gereviewed. Status: FAIL"
)

def laad_crosswalk(pad: str) -> dict:
    with open(pad, encoding="utf-8") as f:
        return json.load(f)

def bouw_prompt(test_uitkomst: str, crosswalk: dict) -> str:
    frameworks = [m["framework"] for m in crosswalk["framework_mappings"]]
    return (
        f"Analyseer deze control test uitkomst: {test_uitkomst}\n"
        f"Relevante frameworks: {', '.join(frameworks)}"
    )

def print_finding(finding: dict) -> None:
    print("\n=== ICFCOP Finding ===")
    print(f"Condition : {finding['condition']}")
    print(f"Criterion : {finding['criterion']}")
    print(f"Cause     : {finding['cause']}")
    print(f"Effect    : {finding['effect']}")
    print("\nCross-framework impact:")
    for impact in finding["cross_framework_impact"]:
        print(f"  - {impact['framework']} {impact['control_id']} -> {impact['status']}")

def main():
    crosswalk = laad_crosswalk(CROSSWALK_PATH)
    prompt = bouw_prompt(TEST_UITKOMST, crosswalk)
    finding = mock_claude(prompt)
    print_finding(finding)

main()
