<div align="center">

<img src="assets/hero-banner-en.svg" alt="Agentic Research Lab v0.1 Hero Banner: Four Roles, Single STATE.md, and Explicit Authorization Gate" width="100%" />

<p>
  <a href="README.md">简体中文</a> / <strong>English</strong>
  &nbsp;·&nbsp;
  <a href="#10-minute-quick-start">Quick Start</a>
  &nbsp;·&nbsp;
  <a href="#system-architecture">Architecture</a>
  &nbsp;·&nbsp;
  <a href="#four-core-roles">Four Roles</a>
  &nbsp;·&nbsp;
  <a href="#five-step-collaboration-loop">Workflow</a>
  &nbsp;·&nbsp;
  <a href="#reproducible-synthetic-case">Synthetic Case</a>
  &nbsp;·&nbsp;
  <a href="#documentation-index-and-license">Docs &amp; License</a>
</p>

<p>
  <code>MIT License</code> · <code>v0.1</code> · <code>Platform-Agnostic Workflow</code> · <code>Orca Ready</code> · <code>Python 3.9+ Stdlib</code>
</p>

</div>

> **Turn a research question into challengeable, authorized, and verifiable steps.**  
> The human researcher sets scope and boundaries; one Coordinator owns the sole `STATE.md`; a Builder proposes falsifiable hypotheses; a Challenger finds counterexamples; an isolated Tutor answers questions; temporary workers act only after explicit authorization.

---

## Why Four Roles?

Running research inside a single chat thread invites silent drift and unverified execution. Agentic Research Lab isolates responsibilities, state ownership, and execution authority:

| Common Single-Chat Failure Modes | Structured Solution in Agentic Research Lab |
| --- | --- |
| **State drift**: goals, assumptions, and versions silently overwrite each other across long threads. | **Single `STATE.md`**: only the Coordinator can write it; every version bump (`v0 → v1`) requires same-version receipts from both Builder and Challenger. |
| **Sycophancy over rigor**: one assistant agrees with your framing and misses confounders or leakage. | **Adversarial isolation**: Builder and Challenger receive the exact same snapshot in separate private chats and return independent proposals and counterexamples. |
| **Unauthorized execution**: scripts run or files change before the scope and plan are approved. | **Explicit authorization gate**: discussion and plans never grant permission; execution stops unless the researcher states exact command, scope, and expiry. |
| **Q&A polluting main decisions**: conceptual or code questions clutter the research decision thread. | **Isolated Tutor role**: Tutor answers conceptual and code questions in a separate chat, never joins the group, never approves, and never edits state. |

---

## System Architecture

<p align="center">
  <img src="assets/architecture-en.svg" alt="Agentic Research Lab System Architecture Diagram" width="100%" />
</p>

The full setup uses **4 private chats (Coordinator, Builder, Challenger, Tutor) + 1 direction group = 5 session positions, not 5 agents**. Only the Coordinator, Builder, and Challenger participate in the direction group; the Tutor stays isolated. Without a native group chat, the Coordinator collects private replies and pastes attributed summaries into a clearly labeled simulated group thread.

<details>
<summary>View plain-text architecture summary (for terminals and accessibility)</summary>

```text
Researcher (Boundaries / Decisions / Explicit Authorization)
  `--> Coordinator (Private #1 · Sole STATE.md Writer) --chairs--> Direction Group (Session #5 · 3 Roles Only)
         |--> Hypothesis Builder (Private #2): falsifiable hypotheses & alternatives; no state write, no run
         |--> Challenger (Private #3): counterexamples, leakage checks & minimal tests; no state write, no run
         |--> Tutor (Private #4): isolated conceptual/code Q&A; no group, no approval, no state write
         `--> [Explicit Auth Gate] --> Temporary Worker --> Acceptance --> STATE.md Bump + Dual Receipts
```

</details>

---

## Four Core Roles

The human **Researcher** always owns boundaries, key decisions, and execution approvals; a **Temporary Worker** is not a standing role and runs only a bounded, explicitly authorized task. The four standing roles are:

| Role | Core Responsibilities | Explicitly Out of Scope (Boundaries) | Role Prompt |
| --- | --- | --- | --- |
| **Coordinator** | Interfaces with the researcher; owns sole `STATE.md`; chairs the direction group; verifies artifacts and collects same-version receipts. | Never approves on behalf of the researcher; never fakes consensus; halts on stale versions, topic mismatch, missing evidence, or scope drift. | [roles/en/coordinator.md](roles/en/coordinator.md) |
| **Hypothesis Builder** | Proposes mechanistic explanations, falsifiable hypotheses, disconfirmation criteria, alternatives, and minimal distinguishing tests. | Never edits `STATE.md`; never runs unauthorized code; never presents speculation as measured results or private chat as group decisions. | [roles/en/hypothesis-builder.md](roles/en/hypothesis-builder.md) |
| **Challenger** | Independently identifies counterexamples, leakage, confounders, and baseline flaws; defines minimal tests and stop conditions. | Never defaults to agreement; never edits `STATE.md`; never runs unauthorized experiments; never packages weak evidence as conclusions. | [roles/en/challenger.md](roles/en/challenger.md) |
| **Tutor** | Independently explains concepts, methods, and code with checkable mini-examples and common pitfalls. | Never chairs openings; never joins the direction group; never edits hypotheses or state; never grants execution or decision approval. | [roles/en/tutor.md](roles/en/tutor.md) |

---

## Five-Step Collaboration Loop

<p align="center">
  <img src="assets/workflow-en.svg" alt="Agentic Research Lab Five-Step Collaboration Loop" width="100%" />
</p>

- **When does code actually run?** Discussion, hypotheses, and plans never grant permission. A temporary worker runs only after you explicitly state the exact command, data scope, network limit, and expiry; silence, refusal, or any scope change stops execution immediately.
- **No group chat or shared folder?** No automated routing or shared filesystem is required. Simply paste the full latest `STATE.md` snapshot when switching chats—see the [setup guide](docs/ORCA.en.md) and [first-handoff card](docs/FIRST_HANDOFF.md) for copy-ready blocks.

---

## 10-Minute Quick Start

> **Prerequisite Context:** This workflow was originally built around multi-agent collaboration tools such as **Orca**. If you are new to this category, it helps to take a quick look at Orca—or any multi-agent workspace supporting parallel sessions, isolated contexts, and local file collaboration—before or while setting up. The core protocol itself remains platform-agnostic and can also be run manually in other chat tools.

1. **Open 5 conversation windows**: Follow the [English setup guide](docs/ORCA.en.md) to create 4 private chats (paste the matching English role prompt into each) plus 1 optional direction group.
2. **Initialize your canonical state**: Grab the opening block from the [first-handoff card](docs/FIRST_HANDOFF.md), replace the sample topic name with yours, and let the Coordinator create a single `STATE.md` in your private folder.
3. **Send your first research question to the Coordinator** (ready to copy):

```text
For a fixed-level synthetic series without trend, when noise standard
deviation rises from 0.5 to 2.0, is one-step MAE of a trailing 7-point
moving average lower than last-value prediction in both regimes?

Discussion only; do not run code.
Create one STATE.md and separately collect the Builder's falsifiable
prediction and the Challenger's counterexamples, then report back the
version, open questions, and artifacts.
```

You will receive an initial state file, a falsifiable hypothesis from the Builder, and counterexamples from the Challenger—**discussion only, with zero code execution or approval triggered**. For a complete example of authorization, verification, and version bumps, read the [illustrative walkthrough](docs/WALKTHROUGH.en.md).

---

## Reproducible Synthetic Case

<p align="center">
  <img src="assets/synthetic-results-en.svg" alt="Synthetic Case Results Chart: Trailing MA(7) vs Naive Last-Value MAE and RMSE across low and high noise regimes" width="100%" />
</p>

On this fixed-seed (`seed=20261229`), trend-free synthetic series, the trailing 7-point moving average lowers both MAE and RMSE against the last-value baseline across both noise regimes. The script runs offline on CPU using only the Python 3.9+ standard library:

```powershell
# Windows (PowerShell / CMD)
python .\examples\moving_average.py

# macOS / Linux
python3 examples/moving_average.py
```

> **Boundary note**: Running this script locally is a personal offline self-check and **never authorizes team or agent execution**. Single-seed synthetic results are for illustration only, not general inference.

<details>
<summary>Expand raw measured data table (seed=20261229)</summary>

| Regime | Model | Eval Points `n` | MAE (lower is better) | RMSE (lower is better) | MAE Reduction vs. Baseline |
| --- | --- | ---: | ---: | ---: | ---: |
| `low_sigma_0.5` (`eval 80:120`) | `naive_last` | 40 | `0.618418` | `0.787486` | Baseline |
| `low_sigma_0.5` (`eval 80:120`) | `moving_average_7` | 40 | `0.409420` | `0.526629` | `-33.8%` |
| `high_sigma_2.0` (`eval 200:240`) | `naive_last` | 40 | `2.499349` | `3.211622` | Baseline |
| `high_sigma_2.0` (`eval 200:240`) | `moving_average_7` | 40 | `1.867539` | `2.364642` | `-25.3%` |

For full design details and limitations, see [English results and limitations](docs/EXAMPLE_RESULTS.en.md) (or [Chinese version](docs/EXAMPLE_RESULTS.md)) and the [illustrative walkthrough](docs/WALKTHROUGH.en.md).

</details>

---

## Documentation Index and License

| Category | Files | Summary |
| --- | --- | --- |
| **Quick Start** | [docs/ORCA.en.md](docs/ORCA.en.md) · [docs/FIRST_HANDOFF.md](docs/FIRST_HANDOFF.md) | First-session setup and copy-ready handoff cards |
| **Walkthrough** | [docs/WALKTHROUGH.en.md](docs/WALKTHROUGH.en.md) · [docs/EXAMPLE_RESULTS.en.md](docs/EXAMPLE_RESULTS.en.md) | Simulated lifecycle and measured synthetic case |
| **Rule Check** | [docs/RULE_CHECK.en.md](docs/RULE_CHECK.en.md) | Checklist for auth halts, scope drift, and receipts |
| **Templates** | [templates/README.md](templates/README.md) | Blank state, hypothesis, plan, and acceptance forms |
| **Chinese Docs** | [README.md](README.md) · [docs/ORCA.md](docs/ORCA.md) · [docs/WALKTHROUGH.md](docs/WALKTHROUGH.md) · [docs/EXAMPLE_RESULTS.md](docs/EXAMPLE_RESULTS.md) · [docs/RULE_CHECK.md](docs/RULE_CHECK.md) | Chinese homepage, guide, results, and [Chinese role prompts](roles/coordinator.md) |
| **Project Meta** | [CHANGELOG.md](CHANGELOG.md) · [CONTRIBUTING.md](CONTRIBUTING.md) · [CITATION.cff](CITATION.cff) | Release notes, contribution rules, and citation file |

Original role prompts, blank templates, tutorials, illustrations, and example code in this project are released under the MIT License; see [LICENSE](LICENSE) (Copyright (c) 2026 JonJChen). Please protect your data and never send unpublished research, restricted datasets, or personal information to unapproved services.
