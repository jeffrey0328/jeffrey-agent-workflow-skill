# DEVLOG

## 2026-11-13

- 初始化私有 skill 仓 `jeffrey-agent-workflow-skill`（skill id `agent-workflow`）。
- `SKILL.md` 仅为占位，正文待 Jeffrey 补充。未写入具体操作流程。
- 改为默认必载：每次对话第一轮必须 attach `/agent-workflow`，不等 Jeffrey 点名。
- 定规则：凡有 GitHub 仓的 skill，每次更新后必须在当轮推送到 GitHub。
- 口语「工作流程 skill / 工作流 skill」即本 skill（`agent-workflow`），不是任务台或 `bot-workflow`。
