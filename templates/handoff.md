# 交接卡 | Handoff

- direction: `moving-average-noise` `[EXAMPLE: replace]`
- topic_id: `MA-SYN-01` `[EXAMPLE: replace]`
- source_session_id: `LOCAL_ALIAS:LOCAL-C-MA-01` `[EXAMPLE / LOCAL_ALIAS: replace]`
- target_session_id: `LOCAL_ALIAS:LOCAL-B-MA-01` `[EXAMPLE / LOCAL_ALIAS: replace]`
- state_version: `0`
- sender_role -> recipient_role: `Coordinator -> Builder`
- task: `propose a falsifiable hypothesis; do not execute`
- input: `STATE.md v0 snapshot`
- authorized_scope: `discussion only; no execution`
- forbidden: `running code, external access, real research data`
- expected_output: `hypothesis proposal and receipt for v0`
- stop_if: `topic/session/version mismatch, missing authorization, insufficient evidence`

## 共享工作区规则 | Shared Workspace Rule
- 每个研究方向在模板仓库之外建立独立私有目录（例如 `~/research-work/MA-SYN-01/STATE.md`），仅复制一次 [research-state.md](research-state.md) 作为唯一状态文件，**只有总管可写**。其他角色仅提交提案、决策、计划、结果和回执，绝不直接编辑 `STATE.md`。
- For each direction, the Coordinator creates one private folder outside this template repo (e.g. `~/research-work/MA-SYN-01/STATE.md`), saving [research-state.md](research-state.md) once. Only the Coordinator writes this canonical file; other roles return proposals, plans, results, and receipts only.
- 每次交接前，总管附带最新完整 `STATE.md` 快照并注明 `direction`、`topic_id`、收发会话标识与 `state_version`；接收方须先回显核对。无共享文件时直接粘贴完整快照消息，绝不产生第二份真相源。
- Before every handoff, the Coordinator attaches the complete latest `STATE.md` snapshot with `direction`, `topic_id`, sender/target session IDs, and `state_version`. Recipients echo them before work. Without shared files, paste the full dated snapshot in chat; never create a second source of truth.

## 回执核对清单 | Receipt Checklist
- 须收齐构想者与验证者各自独立私聊发回的同版回执（包含匹配的方向、课题编号、各自会话标识、当前版本号及同意/异议/无法判断状态）。缺漏或过期回执保持 `pending`，绝不将旧回执改标签冒充新版。详见 [receipt.md](receipt.md)。
- Require separate same-version receipts from Builder's and Challenger's private sessions matching direction, topic, own session ID, current version, and status. Missing or stale receipts stay `pending`; resend the latest snapshot and request a fresh receipt. Never relabel an old receipt. See [receipt.md](receipt.md).
