<div align="center">

<img src="assets/hero-banner-zh.svg" alt="Agentic Research Lab v0.1 首屏主视觉：四岗位协作、唯一 STATE.md 与显式授权闸门" width="100%" />

<p>
  <strong>简体中文</strong> / <a href="README.en.md">English</a>
  &nbsp;·&nbsp;
  <a href="#10-分钟快速上手">快速开始</a>
  &nbsp;·&nbsp;
  <a href="#系统架构">系统架构</a>
  &nbsp;·&nbsp;
  <a href="#四个核心岗位">四岗分工</a>
  &nbsp;·&nbsp;
  <a href="#五步协作闭环">协作流程</a>
  &nbsp;·&nbsp;
  <a href="#可复现合成案例">合成案例</a>
  &nbsp;·&nbsp;
  <a href="#文档索引与开源许可">文档索引</a>
</p>

<p>
  <code>MIT License</code> · <code>v0.1</code> · <code>Platform-Agnostic Workflow</code> · <code>Orca Ready</code> · <code>Python 3.9+ Stdlib</code>
</p>

</div>

> **把研究问题拆解为可质疑、可授权、可验收的协作闭环。**  
> 研究者主持边界与决策，研究总管维护唯一 `STATE.md`，构想者提出可证伪假设，验证者独立找反例，讲师隔离答疑；临时执行者只能在研究者明确授权后行动。

---

## 为什么需要四个 Agent

单对话 AI 做科研容易在多轮交互中逐渐失控。Agentic Research Lab 用岗位隔离、唯一状态与显式授权闸门，将常见问题结构化收敛：

| 单对话 AI 做科研的常见痛点 | Agentic Research Lab 的结构化解法 |
| --- | --- |
| **状态漂移**：长对话后研究目标、假设与版本互相覆盖，难以追溯。 | **唯一 `STATE.md`**：仅研究总管可写，每次升版（`v0 → v1`）需收齐双成员同版回执。 |
| **只顺从不质疑**：模型顺着提问者思路补全理由，忽略混杂与泄漏风险。 | **构想与验证隔离**：构想者与验证者在独立私聊中接收同版快照，分别提交假设与最强反例。 |
| **未授权乱改乱跑**：讨论尚未定稿便直接执行脚本、改文件或扩范围。 | **显式授权闸门**：任何讨论或计划都不是授权；未获研究者明示命令、范围与时效一律停止。 |
| **概念追问污染主线**：在主研究线程里追问术语或代码细节，稀释决策上下文。 | **独立讲师岗位**：讲师仅在独立私聊做教学答疑，不入组会、不审批、不改共享状态。 |

---

## 系统架构

<p align="center">
  <img src="assets/architecture-zh.svg" alt="Agentic Research Lab 系统架构图" width="100%" />
</p>

完整配置包含 **四私聊（总管、构想者、验证者、讲师）+ 一方向组会 = 5 个会话位置，不是 5 个 Agent**。方向组会仅由总管、构想者、验证者三岗参与；讲师保持独立答疑。无原生群组时，可由总管私聊收集意见后，在明确标注为“人工汇总”的对话中模拟组会。

<details>
<summary>查看纯文本版架构摘要（适合终端阅读与无障碍访问）</summary>

```text
研究者（主持边界 / 决策 / 明确授权）
  └──> 研究总管（私聊 #1 · 唯一 STATE.md 写权限） ──主持──> 方向组会（会话 #5 · 仅三岗参与）
         ├──> 构想者（私聊 #2）：提出可证伪假设与替代解释，不改状态、不执行
         ├──> 验证者（私聊 #3）：独立寻找反例、泄漏与区分实验，不改状态、不执行
         ├──> 讲师（私聊 #4）：独立概念与代码答疑，不入组会、不审批、不改状态
         └──> [显式授权闸门] ──> 临时执行者（Worker）──> 总管验收 ──> STATE.md 升版 + 双成员同版回执
```

</details>

---

## 四个核心岗位

人类 **研究者（Researcher）** 始终主持研究边界、关键决策与执行授权；**临时执行者（Worker）** 不是长期岗位，仅在研究者明确授权后按限定计划运行。四个长期岗位职责与边界如下：

| 岗位 | 核心职责 | 明确不做（边界） | 岗位提示词 |
| --- | --- | --- | --- |
| **研究总管（Coordinator）** | 统一对接研究者；维护唯一 `STATE.md`；主持方向组会；验收执行产物并收齐双成员同版回执。 | 不替研究者授权；不伪造共识；过期版本、串题、缺证或超授权时一律暂停。 | [roles/coordinator.md](roles/coordinator.md) |
| **构想者（Hypothesis Builder）** | 提出机制解释、可证伪主假设、反证条件与替代解释；建议最小区分实验。 | 不编辑 `STATE.md`；不执行未授权实验；不把设想写成结果或将私聊视作组会决策。 | [roles/hypothesis-builder.md](roles/hypothesis-builder.md) |
| **验证者（Challenger）** | 独立寻找反例、数据泄漏、混杂与基线缺陷；提出能区分假设的最小实验与停止条件。 | 不默认赞同构想者；不编辑 `STATE.md`；不执行未授权实验；不把证据不足包装成结论。 | [roles/challenger.md](roles/challenger.md) |
| **讲师（Tutor）** | 独立回答概念、方法与代码阅读问题；提供可核对的小例子并指出易错点。 | 不主持开题；不入方向组会；不修改假设或共享状态；不替研究者授权或审批决策。 | [roles/tutor.md](roles/tutor.md) |

---

## 五步协作闭环

<p align="center">
  <img src="assets/workflow-zh.svg" alt="Agentic Research Lab 五步协作闭环" width="100%" />
</p>

- **什么时候才跑代码？** 讨论、假设或实验计划都不算授权。只有当你明确写清「跑什么命令、用什么数据、是否联网、何时失效」后，临时执行者才会按范围运行；未明确同意、沉默或计划变更时一律停下。
- **没有群聊或共享文件夹怎么用？** 不依赖任何自动路由或共享文件。每次切换对话时，把最新的 `STATE.md` 整段粘贴过去即可保持同步，具体操作见 [上手教程](docs/ORCA.md) 与 [首次交接卡](docs/FIRST_HANDOFF.md)。

---

## 10 分钟快速上手

> **前置了解**：这套科研协作流程最初基于 **Orca** 等多 Agent 协作工具搭建。如果你之前没接触过这类工具，建议提前或现在顺手了解一下 Orca（或其他支持多会话并行、上下文隔离与本地工作区协作的多 Agent 平台）作为前置知识；核心协作规则本身与具体平台解耦，也可以迁移到其他对话工具手动运行。

1. **打开 5 个对话窗口**：照着 [中文上手教程](docs/ORCA.md) 新建 4 个私聊（分别贴入对应中文岗位提示词）和 1 个可选的方向组会。
2. **让总管建好初始档案**：打开 [首次交接卡](docs/FIRST_HANDOFF.md)，把开题包里的示例名称换成你的课题名，让总管在你的私有目录里建好唯一一份 `STATE.md`。
3. **发给总管第一个研究问题**（可直接复制）：

```text
固定水平、无趋势的合成序列中，当噪声标准差从 0.5 升到 2.0 时，
过去 7 点移动平均的一步预测 MAE 是否都低于最近值预测？

现在只讨论、不运行代码。
请创建唯一 STATE.md，并分别收集构想者的可证伪预测和验证者的反例，
最后向我回报当前版本、未决问题和已生成文件。
```

发出后你会收到一份初始研究状态、构想者的假设以及验证者的反例——**这一步只做讨论，不会跑代码，也不会触发任何执行授权**。想看授权、验收与状态升版的完整示范，见 [端到端短演示](docs/WALKTHROUGH.md)。

---

## 可复现合成案例

<p align="center">
  <img src="assets/synthetic-results-zh.svg" alt="合成案例实测结果图表：低噪声与高噪声分段下 7 点移动平均对比最近值基线的 MAE 与 RMSE" width="100%" />
</p>

在这条固定种子（`seed=20261229`）的无趋势合成序列里，7 点移动平均在低噪声与高噪声两段的 MAE 和 RMSE 都明显低于最近值基线。该脚本仅依赖 Python 3.9+ 标准库、纯 CPU 离线运行，你可以在本地一键复现：

```powershell
# Windows (PowerShell / CMD)
python .\examples\moving_average.py

# macOS / Linux
python3 examples/moving_average.py
```

> **边界提醒**：这是供你个人离线体验的合成样例，**绝不等于对团队或任何 Agent 的执行授权**。单样本固定种子结果仅作教学演示，不推断普遍结论。

<details>
<summary>展开查看原始实测数据表（seed=20261229）</summary>

| 噪声分段 | 模型 | 评估点数 `n` | MAE（越低越好） | RMSE（越低越好） | 相对基线 MAE 降幅 |
| --- | --- | ---: | ---: | ---: | ---: |
| `low_sigma_0.5`（`eval 80:120`） | `naive_last` | 40 | `0.618418` | `0.787486` | 基线 |
| `low_sigma_0.5`（`eval 80:120`） | `moving_average_7` | 40 | `0.409420` | `0.526629` | `-33.8%` |
| `high_sigma_2.0`（`eval 200:240`） | `naive_last` | 40 | `2.499349` | `3.211622` | 基线 |
| `high_sigma_2.0`（`eval 200:240`） | `moving_average_7` | 40 | `1.867539` | `2.364642` | `-25.3%` |

完整设计与局限说明见 [合成案例结果](docs/EXAMPLE_RESULTS.md)，协作流程示范见 [端到端短演示](docs/WALKTHROUGH.md)。

</details>

---

## 文档索引与开源许可

| 类别 | 文件入口 | 一句话说明 |
| --- | --- | --- |
| **上手指南** | [docs/ORCA.md](docs/ORCA.md) · [docs/FIRST_HANDOFF.md](docs/FIRST_HANDOFF.md) | 首次配置对话与复制即用的交接卡片 |
| **演示案例** | [docs/WALKTHROUGH.md](docs/WALKTHROUGH.md) · [docs/EXAMPLE_RESULTS.md](docs/EXAMPLE_RESULTS.md) | 完整模拟流程演示与合成样例实测说明 |
| **规则核查** | [docs/RULE_CHECK.md](docs/RULE_CHECK.md) | 授权停止、范围变更与回执规则的核对清单 |
| **空白模板** | [templates/README.md](templates/README.md) | 状态、假设、计划、报告与验收空白模板 |
| **英文版本** | [README.en.md](README.en.md) · [docs/ORCA.en.md](docs/ORCA.en.md) · [docs/WALKTHROUGH.en.md](docs/WALKTHROUGH.en.md) · [docs/EXAMPLE_RESULTS.en.md](docs/EXAMPLE_RESULTS.en.md) · [docs/RULE_CHECK.en.md](docs/RULE_CHECK.en.md) | 英文首页、教程、案例与 [英文岗位提示词](roles/en/coordinator.md) |
| **项目信息** | [CHANGELOG.md](CHANGELOG.md) · [CONTRIBUTING.md](CONTRIBUTING.md) · [CITATION.cff](CITATION.cff) | 版本记录、贡献安全规范与引用元数据 |

本项目原创岗位提示词、空白模板、教程、图示与示例代码均采用 MIT 协议，详见 [LICENSE](LICENSE)（Copyright (c) 2026 JonJChen）。使用时请注意数据安全，切勿将未公开研究、受限数据或个人隐私提交给未经批准的外部服务。
