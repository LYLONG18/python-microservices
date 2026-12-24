"""Regression checks for the PR targets in the repository's CI workflows."""
from pathlib import Path
import unittest

import yaml


WORKFLOWS = Path(__file__).resolve().parents[1] / ".github/workflows"
REQUIRED = ("backend-tests", "frontend-ci", "security-scan", "build-images", "compose-smoke")


def check_trigger(workflow):
    # BaseLoader leaves the GitHub key "on" as a string.
    event = workflow.get("on", {}).get("pull_request") or {}
    if set(event) != {"branches"} or set(event["branches"]) != {"development", "main"}:
        raise ValueError("Require unfiltered pull requests targeting development and main")
    if not workflow.get("jobs"):
        raise ValueError("Missing jobs")
    for job in workflow["jobs"].values():
        if "if" in job or job.get("continue-on-error", "false") != "false":
            raise ValueError("Review conditional or optional PR jobs")


class BranchChecks(unittest.TestCase):
    def test_required_workflows(self):
        for name in REQUIRED:
            with self.subTest(workflow=name):
                source = (WORKFLOWS / f"{name}.yml").read_text(encoding="utf-8")
                check_trigger(yaml.load(source, Loader=yaml.BaseLoader))

    def test_reject_regressions(self):
        for event in ({"branches": ["main"]}, {"branches": ["feat/**", "fix/**"]},
                      {"branches": ["development", "main"], "paths": ["apps/**"]}):
            with self.subTest(event=event), self.assertRaises(ValueError):
                check_trigger({"on": {"pull_request": event}, "jobs": {"test": {}}})


if __name__ == "__main__":
    unittest.main()
