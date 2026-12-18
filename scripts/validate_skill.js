#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
