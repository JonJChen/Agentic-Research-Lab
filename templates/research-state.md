# 唯一共享研究状态（仅总管可写）| Canonical Shared Research State (Coordinator Only)

- direction: `moving-average-noise` `[EXAMPLE: replace]`
- topic_id: `MA-SYN-01` `[EXAMPLE: replace]`
- group_session_id: `LOCAL_ALIAS:LOCAL-G-MA-01` `[EXAMPLE / LOCAL_ALIAS: replace]`
- state_version: `0`
- status: `scoping`
- coordinator: `Coordinator; session LOCAL_ALIAS:LOCAL-C-MA-01` `[EXAMPLE / LOCAL_ALIAS: replace]`
- researcher_constraints: `synthetic example only; no external resources`
- authorization: `none`

## 研究问题与范围 | Question and Scope
- question: `Does trailing MA(7) have lower one-step MAE than last-value naive in both noise regimes?`
- in_scope: `discussion and plan only until explicit authorization`
- out_of_scope: `real research data, network, other files`
- falsification: `either evaluated regime has MAE(MA7) >= MAE(naive)`

## 当前记录 | Current Record
- observations: `none yet`
- hypotheses: `pending Builder proposal`
- alternatives/counterexamples: `pending Challenger review`
- decision_id: `none`
- plan_id / result_id: `none / none`
- acceptance: `not run; pending authorization`
- next_action: `collect independent v0 proposals`

## 当前版本双成员回执 | Receipts for This Exact Version
- Builder session `LOCAL_ALIAS:LOCAL-B-MA-01`: `pending v0`
- Challenger session `LOCAL_ALIAS:LOCAL-V-MA-01`: `pending v0`
- independent reviewer for material change: `pending`

## 变更日志 | Change Log
| version | change | basis | researcher authorization/decision | reviewer | matching receipts |
| --- | --- | --- | --- | --- | --- |
| 0 | created from opening question | opening only | no execution authorization | n/a | pending |

> 请将这唯一一份权威文件保存在你的私有目录中（例如 `~/research-work/MA-SYN-01/STATE.md`）。以上值均为示例，使用时务必替换，切勿把个人研究数据放入可分发模板仓库。  
> Save the sole canonical file in your private workspace (e.g. `~/research-work/MA-SYN-01/STATE.md`). All values above are illustrative examples; replace them per direction and never store private research data in the distributable repository.
