# End-to-End Walkthrough (Illustrative Dialogue)

> All dialogue below is a written example to demonstrate handoff and authorization rules—**not** a live model transcript, **not** an observed Orca session, and **not** execution permission. The only actual run is the bundled offline synthetic self-check in [EXAMPLE_RESULTS.en.md](EXAMPLE_RESULTS.en.md).

## Step 1: Open the Topic & Gather Independent Views

- **You → Coordinator**: Send the opening packet from the [First Handoff Card](FIRST_HANDOFF.md) with `discussion only; do not execute`.
- **Coordinator**: Copies the state template once into your private workspace to save the sole canonical `STATE.md` at `v0` (`authorization=none`), then sends identical `v0` snapshots separately to Builder and Challenger.
- **Builder (private chat)**: *"Prediction: MA(7) achieves lower MAE than last-value in both regimes; falsified if either regime fails."* Returns its `v0` proposal and receipt.
- **Challenger (private chat)**: *"Trends or abrupt level shifts can make a moving average lag; audit past-only slicing and report each regime separately."* Returns its counterexample and receipt. **Still no code execution.**

---

## Step 2: Direction Group Debate & Plan

- **Direction Group (Coordinator, Builder, and Challenger only)**: The Coordinator brings both attributed replies into the group, logs the disagreement, and narrows the claim strictly to this synthetic generator and seed. Material edits are peer-reviewed by the other member.
- **Tutor stays isolated**: You can ask the Tutor privately to explain MAE vs. RMSE, but the Tutor never joins the group, never approves, and never edits state.
- **Plan pending approval**: Only after group discussion does the Coordinator update the state to plan-pending and draft `experiment-plan.md`.

---

## Step 3: Explicit Authorization Gate

Plans never authorize runs. Execution depends strictly on your explicit response:

| Your Response | Coordinator / Worker Action |
| --- | --- |
| *"Discuss only"*, silence, or refusal | `STOP: no explicit authorization; no run performed.` |
| Command or scope changes later | **Stop immediately** and request fresh approval; old approvals never carry over. |
| *"I explicitly authorize running only `examples/moving_average.py` locally on CPU with seed 20261229, no network or other research data, ending after this run."* | Log verbatim scope, timestamp, and approver, then run **only** that bounded command. |

---

## Step 4: Scoped Execution & Artifact Acceptance

After explicit approval, the temporary worker runs the specified script and returns raw stdout and environment details.

- **Coordinator verification**: Checks exact command, scope, all four MAE/RMSE metrics, baseline comparison, past-only slicing, deviations, and limitations against acceptance criteria.
- **Missing evidence halts progress**: Any mismatch or missing output blocks acceptance and prevents a completion version bump.

---

## Step 5: Version Bump (`v0 → v1`) & Dual Receipts

1. **Bump the sole state**: Once accepted, the Coordinator records evidence and limitations and advances `STATE.md` from `v0` to `v1`.
2. **Send full `v1` snapshots**: The Coordinator distributes the complete `v1` snapshot separately to Builder and Challenger.
3. **Collect both exact-`v1` receipts**: Each replies from its own session ID confirming `received_state_version=1` with `agree / disagree / unable-to-assess`.
4. **Strict sync check**: Wrong direction, topic, session ID, or stale `v0` receipts stay pending—never relabel an old receipt. Mark synchronized only after both exact-`v1` receipts arrive.

> **Honest note**: The script output recorded in this repository is a local maintenance self-check on synthetic data, not an authorization from a simulated researcher and not a real research finding.
