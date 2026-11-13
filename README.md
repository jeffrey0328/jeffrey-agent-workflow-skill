[中文](README.md) · [English](README.en.md)

# 工作流程 skill

Jeffrey 的共用 Agent 工作流 skill。仓库已初始化，正文稍后补。

**默认必载**：每次对话第一轮必须调用，不等点名。

**有 GitHub 仓的 skill**：先查原文，已有内容就改原文、不要往文末堆；改完必须立刻推送到 GitHub，不能只留在本地。

**README**：每个 skill 都要有中文 `README.md` 和英文 `README.en.md`，顶部互跳。Jeffrey 只看 README，所以每次改 skill 都要核对这两份是否过时。

**skill 内其余文件**：能写英文的都写英文。每个 skill 的叫法只写在它自己的 `SKILL.md`（YAML `description` + `## Names`），Cursor 靠 `description` 匹配；不要把叫法抄进 `.mdc`。

- Skill id / frontmatter `name`：`agent-workflow`
- 叫法：见本仓 `SKILL.md` 的 `## Names`
- 仓库：https://github.com/jeffrey0328/jeffrey-agent-workflow-skill（私有）

不是任务台 skill，也不是 `bot-workflow`。任务台流程仍走 `stride-workbench`。

## 安装路径

| 端 | 路径 |
| --- | --- |
| Cursor | `~/.cursor/skills/agent-workflow` |
| Codex | `~/.codex/skills/jeffrey-agent-workflow` |
| Bot | `/home/box/agent-data/workflows/jeffrey-agent-workflow` |

## 目录

- `README.md` — 中文说明（本文件）
- `README.en.md` — English
- `SKILL.md` — 入口（操作规则已写入一部分，其余待补）
- `references/` — 分节正文（待补）
- `scripts/` — 可选脚本（暂无）
- `local.example.md` → 各机器上的 `local.md`
