---
name: prj-continuous-improvement-kaizen
description: >-
  Use when: Closing a sprint, project milestone, or operational quarter to capture lessons while context is fresh. Facilitates high-signal operational retrospectives and continuous improvement (Kaizen) loops that convert recurring friction into small, testable process experiments with tracked owners. Produces: Retrospective Board summary (data snapshot, clustered themes, vote counts). | Kích hoạt khi cần: Vận hành Retrospective tinh gọn và cải tiến quy trình Kaizen - Điều phối các buổi retrospective chất lượng cao và vòng lặp Kaizen nhằm biến điểm nghẽn lặp lại thành các thử nghiệm quy trình nhỏ, kiểm chứng được và có người chịu trách nhiệm..
---

# Running Lightweight Operational Retrospectives and Process Kaizen (Vận hành Retrospective tinh gọn và cải tiến quy trình Kaizen)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Operations, Projects & Leadership | **Repository:** `vbc-official/prj-continuous-improvement-kaizen`
> **VI Summary:** Điều phối các buổi retrospective chất lượng cao và vòng lặp Kaizen nhằm biến điểm nghẽn lặp lại thành các thử nghiệm quy trình nhỏ, kiểm chứng được và có người chịu trách nhiệm.

## 1. When to Use / Khi nào kích hoạt
- Closing a sprint, project milestone, or operational quarter to capture lessons while context is fresh.
- A team is repeating the same handoff bugs, delays, or rework cycle after cycle.
- Retrospectives have become stale venting sessions where nothing actually changes afterward.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Focus on systems and processes, not blaming individuals (Prime Directive: everyone did the best job they could with the info available).
- Pick 1-2 high-leverage improvements per cycle and actually finish them, rather than writing a 15-item wishlist that dies in a wiki.
- Treat every process change as a time-boxed experiment with a clear success metric.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Cycle Scope & Metrics** | Project/sprint timeframe plus objective metrics (cycle time, defects, missed SLAs). |
| **Participant Group** | Core team members who executed the work (typically 4-10 people). |
| **Prior Retro Actions** | Status of improvement experiments committed in the last retrospective. |
| **Session Format** | 45-60 minute live or async-hybrid retrospective format. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Action Cap: maximum 2 improvement experiments per retrospective; 3+ guarantees zero follow-through.
- Kaizen Experiment Formula: Change + Single Owner + Review Date + Success Signal.
- Tracker Rule: if a retro action is not in the active task board, it does not exist.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Skipping the review of last cycle's retro actions, signaling that commitments do not matter.
- [!] Leaving with vague actions like 'Communicate better' instead of 'Add a 2-minute QA handoff checklist to PR template'.
- [!] Letting one vocal member dominate the brainstorm instead of using silent writing first.

### Verification Checklist
- [ ] Retrospective Board summary (data snapshot, clustered themes, vote counts).
- [ ] Root-cause notes (5-Whys) for top 1-2 friction points.
- [ ] 1-2 Kaizen Experiment cards logged in the active team tracker with owners and review dates.
- [ ] Prior-retro action closure log.
