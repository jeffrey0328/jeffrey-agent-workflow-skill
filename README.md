# 工作流程 / agent-workflow

Jeffrey 的共用 **Agent 工作流** skill。仓库已初始化，正文稍后补。

**默认必载**：每次对话第一轮必须调用，不等点名。

**有 GitHub 仓的 skill**：先查原文，已有内容就改原文、不要往文末堆；改完必须立刻推送到 GitHub，不能只留在本地。

**所有 skill**：YAML `description` 和全部标题必须中英双语，避免只说中文时挂不上。

- Skill id / frontmatter `name`：`agent-workflow`
- 显示名：Agent 工作流
- 口语：**工作流程 skill** / **工作流 skill** 就是指这个，不是任务台 skill，也不是 `bot-workflow`
- 仓库：https://github.com/jeffrey0328/jeffrey-agent-workflow-skill（私有）

不是任务台 skill，也不是 `bot-workflow`。任务台流程仍走 `stride-workbench`。

## 安装路径 / Install paths

| 端 | 路径 |
| --- | --- |
| Cursor | `~/.cursor/skills/agent-workflow` |
| Codex | `~/.codex/skills/jeffrey-agent-workflow` |
| Bot | `/home/box/agent-data/workflows/jeffrey-agent-workflow` |

## 目录 / Layout

- `SKILL.md` — 入口（当前为占位）
- `references/` — 分节正文（待补）
- `scripts/` — 可选脚本（暂无）
- `local.example.md` → 各机器上的 `local.md`
