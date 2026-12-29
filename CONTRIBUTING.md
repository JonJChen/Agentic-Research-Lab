# 贡献指南 | Contributing Guide

欢迎提出改进建议、文档修订与新的教学案例！提交 PR 或 Issue 前，请先阅读以下安全红线与自检步骤。  
Contributions, documentation improvements, and new teaching examples are welcome! Please review the safety rules and offline check below before opening a PR or issue.

## 一、严禁提交的内容 | Strictly Prohibited Content

- **未发表研究与受限数据**：切勿提交未公开论文内容、受保密协议约束的数据集或私有研究工作区（如 `research-work/`）。
- **个人隐私与凭据**：严禁包含真实私域会话 ID、API Key、Token、本机个人目录绝对路径或未脱敏日志（如 `debug.log`）。
- **外部资源依赖**：`assets/*.svg` 与文档保持零外链资源，确保离线与 GitHub 均可完整渲染。
- **Unpublished research & restricted data**: Never commit unpublished manuscripts, restricted datasets, or private workspaces (`research-work/`).
- **Private IDs & credentials**: Never include real private session IDs, API keys, tokens, local user paths, or raw debug logs.
- **External assets**: Keep `assets/*.svg` and documentation free of external image/font CDNs so offline rendering stays intact.

## 二、提交前离线自检 | Pre-Submission Offline Check

在仓库根目录运行自带的合成脚本（加 `-B` 避免生成 `__pycache__/`），确认输出与 `docs/EXAMPLE_RESULTS.md` 一致：

```powershell
# Windows (PowerShell / CMD)
python -B .\examples\moving_average.py

# macOS / Linux
python3 -B examples/moving_average.py
```

修改文档或模板时，请同步保持中英文关键边界（唯一 `STATE.md`、显式授权闸门、同版回执）一致。
