#!/usr/bin/env python3
"""Python runner and input validator for prj-continuous-improvement-kaizen."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "447",
  "slug": "prj-continuous-improvement-kaizen",
  "title": "Running Lightweight Operational Retrospectives and Process Kaizen",
  "description": "Facilitates high-signal operational retrospectives and continuous improvement (Kaizen) loops that convert recurring friction into small, testable process experiments with tracked owners.",
  "category": "Operations, Projects & Leadership",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Cycle Scope & Metrics",
      "detail": "Project/sprint timeframe plus objective metrics (cycle time, defects, missed SLAs)."
    },
    {
      "field": "Participant Group",
      "detail": "Core team members who executed the work (typically 4-10 people)."
    },
    {
      "field": "Prior Retro Actions",
      "detail": "Status of improvement experiments committed in the last retrospective."
    },
    {
      "field": "Session Format",
      "detail": "45-60 minute live or async-hybrid retrospective format."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Review Prior Commitments and Objective Data",
      "actions": [
        "Spend the first 5 minutes grading the previous retro's 1-2 action items (Done / Dropped / In Progress).",
        "Share 3-4 objective cycle metrics (delivery rate, incident count, rework) to ground discussion in facts."
      ]
    },
    {
      "stepTitle": "Gather Silent Input Across Categories",
      "actions": [
        "Run 8 minutes of silent brainstorming using a structured frame (e.g., Start/Stop/Continue, 4Ls, or Sailboat: Wind/Anchors/Rocks).",
        "Require specific examples rather than vague complaints."
      ]
    },
    {
      "stepTitle": "Cluster Themes and Dot-Vote on Leverage",
      "actions": [
        "Group related sticky notes into 4-6 themes and let each participant cast 2-3 votes on the highest-impact friction.",
        "Select only the top 1-2 themes for root-cause analysis."
      ]
    },
    {
      "stepTitle": "Run 5-Whys Root Cause and Design Kaizen Experiments",
      "actions": [
        "Ask 'Why?' 3-5 times on the top theme to get past symptoms to the underlying process gap.",
        "Convert each selected theme into a concrete 2-4 week experiment: 'We will change [X], owned by [Name], and measure success by [Metric] on [Date].'"
      ]
    },
    {
      "stepTitle": "Track Actions in the Main Work Queue",
      "actions": [
        "Put the 1-2 Kaizen tasks directly into the team's active sprint/project tracker so they compete fairly for capacity.",
        "Evaluate experiment results at the next retrospective."
      ]
    }
  ],
  "rules": [
    "Action Cap: maximum 2 improvement experiments per retrospective; 3+ guarantees zero follow-through.",
    "Kaizen Experiment Formula: Change + Single Owner + Review Date + Success Signal.",
    "Tracker Rule: if a retro action is not in the active task board, it does not exist."
  ],
  "pitfalls": [
    "Skipping the review of last cycle's retro actions, signaling that commitments do not matter.",
    "Leaving with vague actions like 'Communicate better' instead of 'Add a 2-minute QA handoff checklist to PR template'.",
    "Letting one vocal member dominate the brainstorm instead of using silent writing first."
  ],
  "checklist": [
    "Retrospective Board summary (data snapshot, clustered themes, vote counts).",
    "Root-cause notes (5-Whys) for top 1-2 friction points.",
    "1-2 Kaizen Experiment cards logged in the active team tracker with owners and review dates.",
    "Prior-retro action closure log."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
