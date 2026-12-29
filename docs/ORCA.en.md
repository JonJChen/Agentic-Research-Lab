# First Session Setup Guide (English)

> Looking for Chinese? Read the [中文上手指南](ORCA.md). This workflow was originally built around multi-agent collaboration tools such as **Orca**—if you are new to multi-session, local-workspace agent tools, it helps to get familiar with the basics before or while following along; the core rules stay platform-agnostic and also work manually in standard chat tools. This guide walks you through setting up 4 role chats and your first opening handoff in 5–10 minutes.

## 1. Know the Layout: 4 Roles, 5 Conversation Positions

A full setup uses **5 conversation positions**—not 5 separate agents, and you do not need 4 different models:

| Position | Role | What It Does |
| --- | --- | --- |
| Private #1 | **Coordinator** | Interfaces with you, owns the sole `STATE.md`, gathers & verifies proposals |
| Private #2 | **Hypothesis Builder** | Proposes mechanisms, falsifiable hypotheses, and alternatives |
| Private #3 | **Challenger** | Independently finds counterexamples, leakage risks, and minimal tests |
| Private #4 | **Tutor** | Answers conceptual/code questions privately; **never joins group or approves** |
| Group #5 (optional) | **Direction Group** | Coordinator, Builder, and Challenger only; resolves disagreements and logs decisions |

> **No native group chat?** Have the Coordinator collect replies from Builder and Challenger privately, then paste the full state snapshot and both attributed replies into a fresh conversation clearly labeled **"manual group simulation"**. Never fabricate participants or platform IDs.

---

## 2. Five Steps to Your First Opening

### Step 1: Create 4 private chats and paste the English role prompts
Open this repository in your local Orca app (or any chat workspace you use) and create 4 private conversations plus 1 optional direction group. Paste **only** the matching English prompt file into each private chat:

- Coordinator: [roles/en/coordinator.md](../roles/en/coordinator.md)
- Builder: [roles/en/hypothesis-builder.md](../roles/en/hypothesis-builder.md)
- Challenger: [roles/en/challenger.md](../roles/en/challenger.md)
- Tutor: [roles/en/tutor.md](../roles/en/tutor.md)

### Step 2: Run a quick boundary check in each chat
Send the short check below to verify each chat understands its role and limits (this is a text check only):

```text
Follow the role prompt I pasted. Restate your role, your state-write
permission, and your execution boundary.
Current assignment: discussion only; do not run any code or commands.
```

### Step 3: Name your topic and create the sole `STATE.md`
Pick a clear direction name and unique `topic_id` (for example `moving-average-noise` and `MA-SYN-01`), and choose a private workspace path (for example `~/research-work/MA-SYN-01/STATE.md`).

Paste the blank fields from [templates/research-state.md](../templates/research-state.md) into the **Coordinator** chat so the Coordinator creates and saves that sole canonical `STATE.md`. Other roles never edit it directly.

### Step 4: Send the opening packet and gather independent replies
Copy the opening packet from the [First Handoff Card](FIRST_HANDOFF.md), replace the example names with yours, and send it to the Coordinator:

1. The Coordinator sends the **exact same v0 snapshot** separately to Builder and Challenger.
2. Each echoes the direction, topic ID, its own session ID, and version before returning its proposal and receipt.
3. The Coordinator brings both attributed replies into the direction group (or a clearly labeled manual simulation chat). Tutor never approves.

### Step 5: Keep in sync without shared files
If your tool does not share files across chats, paste the full latest `STATE.md` snapshot and handoff block directly as message text:

- **Coordinator is the sole writer**: members only return proposals and receipts.
- **Check IDs on every switch**: verify direction, topic ID, your session ID, and state version.
- **Stop on mismatch or stale version**: ask the Coordinator for the current snapshot; never relabel an old receipt.

---

## 3. Boundaries and Honest Scope

- **Native session IDs vs. `LOCAL_ALIAS`**: This guide assumes no specific UI menus and does not alter existing team settings. Copy a native session ID only when you actually observe it; otherwise assign a clearly marked local alias (such as `LOCAL-C-MA-01` with `LOCAL_ALIAS`) and verify it manually at every handoff.
- **Discussion and plans never authorize execution**: See the [illustrative walkthrough](WALKTHROUGH.en.md) for explicit authorization, acceptance, and version bumps.
- **Unverified scope**: Specific Orca GUI behavior, automatic routing, and live end-to-end human runs have not been verified; this project is a manual workflow, not one-click multi-agent automation.
