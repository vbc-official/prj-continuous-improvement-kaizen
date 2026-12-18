# Running Lightweight Operational Retrospectives and Process Kaizen (Vận hành Retrospective tinh gọn và cải tiến quy trình Kaizen)

> **Category / Danh mục:** Operations, Projects & Leadership | **Repository:** `vbc-official/prj-continuous-improvement-kaizen` | **License:** MIT

- **EN:** Facilitates high-signal operational retrospectives and continuous improvement (Kaizen) loops that convert recurring friction into small, testable process experiments with tracked owners.
- **VI:** **Vận hành Retrospective tinh gọn và cải tiến quy trình Kaizen** - Điều phối các buổi retrospective chất lượng cao và vòng lặp Kaizen nhằm biến điểm nghẽn lặp lại thành các thử nghiệm quy trình nhỏ, kiểm chứng được và có người chịu trách nhiệm.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Running Lightweight Operational Retrospectives and Process Kaizen** (**Vận hành Retrospective tinh gọn và cải tiến quy trình Kaizen**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Closing a sprint, project milestone, or operational quarter to capture lessons while context is fresh.
- A team is repeating the same handoff bugs, delays, or rework cycle after cycle.
- Retrospectives have become stale venting sessions where nothing actually changes afterward.

**Sample Prompts (EN / VI):**
- *"Use `prj-continuous-improvement-kaizen` to execute Running Lightweight Operational Retrospectives and Process Kaizen for my current project."*
- *"Áp dụng skill `prj-continuous-improvement-kaizen` (Vận hành Retrospective tinh gọn và cải tiến quy trình Kaizen) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Running Lightweight Operational Retrospectives and Process Kaizen."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Focus on systems and processes, not blaming individuals (Prime Directive: everyone did the best job they could with the info available).
- Pick 1-2 high-leverage improvements per cycle and actually finish them, rather than writing a 15-item wishlist that dies in a wiki.
- Treat every process change as a time-boxed experiment with a clear success metric.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Cycle Scope & Metrics** | Project/sprint timeframe plus objective metrics (cycle time, defects, missed SLAs). |
| **Participant Group** | Core team members who executed the work (typically 4-10 people). |
| **Prior Retro Actions** | Status of improvement experiments committed in the last retrospective. |
| **Session Format** | 45-60 minute live or async-hybrid retrospective format. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Cycle Scope & Metrics": "<Project/sprint timeframe plus objective metrics >",
  "Participant Group": "<Core team members who executed the work (typical>",
  "Prior Retro Actions": "<Status of improvement experiments committed in t>",
  "Session Format": "<45-60 minute live or async-hybrid retrospective >"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Review Prior Commitments and Objective Data
  - Spend the first 5 minutes grading the previous retro's 1-2 action items (Done / Dropped / In Progress).
  - Share 3-4 objective cycle metrics (delivery rate, incident count, rework) to ground discussion in facts.

### Step 2: Gather Silent Input Across Categories
  - Run 8 minutes of silent brainstorming using a structured frame (e.g., Start/Stop/Continue, 4Ls, or Sailboat: Wind/Anchors/Rocks).
  - Require specific examples rather than vague complaints.

### Step 3: Cluster Themes and Dot-Vote on Leverage
  - Group related sticky notes into 4-6 themes and let each participant cast 2-3 votes on the highest-impact friction.
  - Select only the top 1-2 themes for root-cause analysis.

### Step 4: Run 5-Whys Root Cause and Design Kaizen Experiments
  - Ask 'Why?' 3-5 times on the top theme to get past symptoms to the underlying process gap.
  - Convert each selected theme into a concrete 2-4 week experiment: 'We will change [X], owned by [Name], and measure success by [Metric] on [Date].'

### Step 5: Track Actions in the Main Work Queue
  - Put the 1-2 Kaizen tasks directly into the team's active sprint/project tracker so they compete fairly for capacity.
  - Evaluate experiment results at the next retrospective.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Action Cap: maximum 2 improvement experiments per retrospective; 3+ guarantees zero follow-through.
- Kaizen Experiment Formula: Change + Single Owner + Review Date + Success Signal.
- Tracker Rule: if a retro action is not in the active task board, it does not exist.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Skipping the review of last cycle's retro actions, signaling that commitments do not matter.
- [!] Leaving with vague actions like 'Communicate better' instead of 'Add a 2-minute QA handoff checklist to PR template'.
- [!] Letting one vocal member dominate the brainstorm instead of using silent writing first.

### Verification Checklist
- [ ] Retrospective Board summary (data snapshot, clustered themes, vote counts).
- [ ] Root-cause notes (5-Whys) for top 1-2 friction points.
- [ ] 1-2 Kaizen Experiment cards logged in the active team tracker with owners and review dates.
- [ ] Prior-retro action closure log.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/prj-continuous-improvement-kaizen.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\prj-continuous-improvement-kaizen` (Windows) or `~/.gemini/config/plugins/prj-continuous-improvement-kaizen` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/prj-continuous-improvement-kaizen/` into `.agents/skills/prj-continuous-improvement-kaizen` or `.claude/skills/prj-continuous-improvement-kaizen`.

### Repository Layout / Cấu trúc tệp
```text
prj-continuous-improvement-kaizen/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/prj-continuous-improvement-kaizen/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
