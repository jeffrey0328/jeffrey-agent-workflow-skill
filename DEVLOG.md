# DEVLOG

## 2026-11-13

- 初始化私有 skill 仓 `jeffrey-agent-workflow-skill`（skill id `agent-workflow`）。
- `SKILL.md` 已写入 Jeffrey 给定的操作规则；其余正文仍待补，不编造流程。
- 改为默认必载：每次对话第一轮必须 attach `/agent-workflow`，不等 Jeffrey 点名。
- 定规则：凡有 GitHub 仓的 skill，先查原文（已有则改原文、禁止往文末堆），每次更新后必须在当轮推送到 GitHub。
- 口语「工作流程 skill / 工作流 skill」即本 skill（`agent-workflow`），不是任务台或 `bot-workflow`。
- 所有 skill 的 YAML `description` 和全部标题必须中英双语，避免只说中文时挂不上。
