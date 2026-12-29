# 首次交接卡 | First Handoff Card

> 把下面的示例标识替换为你自己的课题名称后，直接整块复制即可开题。  
> Replace the sample IDs below with your own topic names, then copy each block as-is.

## 一、标识速查表 | Quick ID Reference

| 字段 / Field | 由谁填写 / Supplied By | 示例（使用时务必替换）/ Example Only |
| --- | --- | --- |
| `direction`（方向） | 你自行命名 / You name it | `moving-average-noise` |
| `topic_id`（课题编号） | 你自行命名唯一值 / Unique ID you assign | `MA-SYN-01` |
| `group_session_id`（组会标识） | 界面可见则抄平台值，否则用本地别名 / Native ID if visible, else `LOCAL_ALIAS` | `LOCAL-G-MA-01` |
| 私聊会话标识 / Private session IDs | 同上，标明 `LOCAL_ALIAS` / Same rule | `LOCAL-C-MA-01`, `LOCAL-B-MA-01`, `LOCAL-V-MA-01`, `LOCAL-T-MA-01` |
| `state_version`（状态版本） | 由总管验收后递增 / Coordinator increments | `0`（初始 / initial） |

> 仅在界面实际看到时填写原生平台 ID；所有模板中的示例值在使用前都需替换。接收方每次回复须先回显标识与版本号。  
> Only claim a native platform ID you actually observed in the UI; replace every illustrative value before use. Every recipient must echo the IDs and version before replying.

---

## 二、开题包（发给总管）| Opening Packet (Send to Coordinator)

```text
direction=moving-average-noise [EXAMPLE: replace]
topic_id=MA-SYN-01 [EXAMPLE: replace]
group_session_id=LOCAL_ALIAS:LOCAL-G-MA-01 [EXAMPLE alias; replace]
Coordinator session=LOCAL_ALIAS:LOCAL-C-MA-01
Builder session=LOCAL_ALIAS:LOCAL-B-MA-01
Challenger session=LOCAL_ALIAS:LOCAL-V-MA-01
Tutor session=LOCAL_ALIAS:LOCAL-T-MA-01
state_version=0; authorization=none

Question:
In a fixed-level, trend-free synthetic series, is trailing MA(7) one-step MAE
lower than last-value naive in both noise regimes (sigma 0.5 and 2.0)?
Discussion only; do not execute.

Coordinator task:
Create and save the single canonical STATE.md in the user's private workspace.
Send the exact same v0 snapshot separately to Builder and Challenger.
Bring attributed replies to group discussion. Tutor answers separately and does not approve.
```

> 总管在你的私有目录（例如 `~/research-work/MA-SYN-01/STATE.md`）复制 [templates/research-state.md](../templates/research-state.md) 建立唯一状态文件；只有总管可写，其他成员只交提案和回执。  
> The Coordinator copies [templates/research-state.md](../templates/research-state.md) once into your private workspace (e.g. `~/research-work/MA-SYN-01/STATE.md`) as the sole canonical `STATE.md`. Only the Coordinator edits it; other members return proposals and receipts only.

---

## 三、交接卡 1：总管 → 构想者 | Handoff 1: Coordinator → Builder

```text
direction=moving-average-noise; topic_id=MA-SYN-01
source=LOCAL_ALIAS:LOCAL-C-MA-01; target=LOCAL_ALIAS:LOCAL-B-MA-01
state_version=0; authorization=discussion only; no execution

Task:
Propose a falsifiable prediction, an alternative explanation, an observable
outcome, and a disconfirmation condition. Echo all IDs and version first.
Return a receipt for v0.
```

---

## 四、交接卡 2：总管 → 验证者 | Handoff 2: Coordinator → Challenger

```text
direction=moving-average-noise; topic_id=MA-SYN-01
source=LOCAL_ALIAS:LOCAL-C-MA-01; target=LOCAL_ALIAS:LOCAL-V-MA-01
state_version=0; authorization=discussion only; no execution

Task:
Independently identify the strongest counterexample, leakage or confounding
risks, and a minimal distinguishing test. Echo all IDs and version first.
Return a receipt for v0.
```

---

## 五、标准回执格式 | Receipt Format

```text
direction=moving-average-noise; topic_id=MA-SYN-01
session_id=LOCAL_ALIAS:LOCAL-B-MA-01; role=Builder
received_state_version=0; checked_current_version=yes
status=agree / disagree / unable-to-assess
evidence_or_output=HYP-01; uncertainty=single synthetic example only
authorization_used=none; signed_at=TBD
```

### 使用提醒 | Handoff Rules
- **验证者回执 / Challenger receipt**：请使用验证者自己的 `LOCAL_ALIAS:LOCAL-V-MA-01`、`role=Challenger` 及对应产出编号（如 `CHALLENGE-01`）。以上均为示例，不是真实平台 ID 或实际产物。 / Use Challenger's own `LOCAL_ALIAS:LOCAL-V-MA-01`, `role=Challenger`, and output ID (e.g. `CHALLENGE-01`). All aliases above are examples only, not issued platform IDs or real artifacts.
- **无共享文件时 / Without shared files**：每次切换会话，直接将最新的完整 `STATE.md` 快照粘贴到消息中；决策后由总管合并保存并下发完整新版快照。 / Paste the complete latest `STATE.md` snapshot directly in each chat message; only the Coordinator merges approved changes and distributes the updated full snapshot.
- **错题或旧版处理 / Mismatched or stale receipts**：若课题编号、会话标识或版本号有误，立即将回执标为待补，向正确会话索取新回执，切勿把旧回执改标签冒充新版。 / If topic, session ID, or version is wrong or stale, mark the receipt `pending` and request a fresh one from the correct conversation; never relabel an old receipt.
