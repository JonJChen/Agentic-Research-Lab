# 可复制模板 | Copyable Templates

> 按研究方向复制使用：每个方向使用唯一 `direction` 与 `topic_id`，每个会话位置使用独立 `session_id`。唯一共享状态 `STATE.md` 只由研究总管维护；每次对话首尾请核对会话标识与版本号。  
> Copy per research direction: assign a unique `direction`, `topic_id`, and per-session `session_id`. Only the Coordinator edits the canonical `STATE.md`; verify IDs and version at every handoff.

| 模板文件 / Template | 中文说明 | English Description |
| --- | --- | --- |
| [research-state.md](research-state.md) | 唯一共享研究状态（`STATE.md`） | Sole canonical shared state (`STATE.md`) |
| [handoff.md](handoff.md) | 跨会话交接卡与共享规则 | Cross-session handoff card & workspace rules |
| [receipt.md](receipt.md) | 成员同版回执 | Same-version member receipt |
| [hypothesis.md](hypothesis.md) | 构想者可证伪假设提案 | Builder falsifiable hypothesis proposal |
| [decision-record.md](decision-record.md) | 方向组会决策、分歧与复核记录 | Direction group decision, dispute & review log |
| [experiment-plan.md](experiment-plan.md) | 执行前实验计划与授权请求 | Pre-run experiment plan & authorization request |
| [result-report.md](result-report.md) | 受控执行结果报告 | Scoped execution result report |
| [acceptance.md](acceptance.md) | 研究总管产物验收清单 | Coordinator artifact acceptance checklist |

> **安全边界 / Safety Boundary**：所有授权字段初始为空或 `PENDING — do not execute`；切勿把模板中的请求视作执行授权。 / All authorization fields start blank or `PENDING — do not execute`; a template request never grants permission to run code.
