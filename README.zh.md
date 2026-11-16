[English](README.md) · [中文](README.zh.md)

# 工作流程 skill

Jeffrey 的共用 Agent 工作流 skill。目前写入了 Jeffrey 给的操作规则（含整体工作流程、对话开头同步、模型选择、PR 处理，以及「先分类再创建」、项目规则和大仓库探索），其余正文稍后补。

**默认必载**：每次对话第一轮必须调用，不等点名。

**模型选择**（全局）：非执行类工作（设计、制定方案、架构、底层执行逻辑设计）用 Claude Sonnet 5.5（`claude-sonnet-5-5-high`）；按方案去执行用 DeepSeek V4.1 Flash 1017（`deepseek-v41-flash-1017-high`）；执行完的检查环节也用 Sonnet；修改 skill 同样由 Sonnet 来写（即使当前对话跑在别的模型上，也要派 Sonnet 子代理去改），因为 skill 约束所有 agent，不属于纯执行。DeepSeek 是当前可选子代理模型里最便宜的，Jeffrey 在 2026-11-15 决定执行改用它，取代 Composer 2.5。子代理自报的模型不算证据，沙箱内的元数据接口也不算（读到的是父级的模型，不是子代理自己的），要到 Cursor 后台的运行列表按 bc id 核对。详见 `SKILL.md` 的 `## Model selection`。

**工作流程**（全局）：和 Jeffrey 对需求 → 拆任务 → 一个一个做任务 → 执行（模型按「模型选择」）→ 用 Sonnet 检查 → 提交审核 → 审核通过后合并 PR；对话里提了反馈就回到执行并重新检查。详见 `SKILL.md` 的 `## Workflow`。

**对话开头同步**（全局）：云端 VM 从快照启动，仓库和 skill 可能比 GitHub 旧。每条对话第一轮，先把要用到的检出（skill 和项目仓库）快进到 GitHub 默认分支，有变化的重新读一遍。要确认同步成功（不是只跑过）之后再读 skill。详见 `SKILL.md` 的 `## Start of conversation`。

**PR 处理**（全局）：项目里的东西，任务台验收通过后由 agent 直接合并；其他的（skill、别的仓库、工区等）跟 Jeffrey 在对话里核对过、他没意见，就由 agent 直接合并，不用他再单独说一句「合并」。任务台的 `task.accepted` 回调叫醒 agent 后自动合并（先确认这条任务属于当前项目，是才操作 PR）。详见 `SKILL.md` 的 `## Pull requests`。

**规则、Skill 和仓库**（全局）：创建任何 Rule 或 Skill 之前，先判断该写成哪一种，给出建议并等 Jeffrey 确认，确认前不创建任何文件。项目规则（`AGENTS.md`、`CLAUDE.md`、`.mdc`）和大仓库探索由 `SKILL.md` 路由到 `references/project-rules.md` 和 `references/repo-exploration.md`，一次任务只读一份。Skill 的结构和配套文件归 `jeffrey-skills-check-skill` 管，不在这里。体检（`/skill-review`）和 token 用量（`/tokenreview`）是全局命令，不属于本 skill。详见 `SKILL.md` 的 `## Rules, Skills and repos` 和 `## Global commands`。

**每次更新 skill 都必须推到 GitHub**：先查原文，已有内容就改原文、不要往文末堆；改完必须立刻推送，不能只留在本地。Skill 要有 GitHub 仓。这条在任何环境都一样：没有仓就先去建，能建就必须建并推送；只有真的建不了，才提醒 Jeffrey 去建（告诉他仓库名／地址），不能当已经上了 GitHub。

**创建 skill 的规范**（每块都要做）：先问 Jeffrey 叫法（写进该 skill 的 `SKILL.md`，不要编、不要抄进 `.mdc`）→ 英文 `README.md`（GitHub 默认）和中文 `README.zh.md`（顶部点中文即可跳转）→ 其余文件能写英文都写英文 → 当轮推送到 GitHub。

**每次更新都要看 README**：Jeffrey 看中文 README。改 skill 之后必须核对英文 `README.md` 和中文 `README.zh.md` 要不要改、有没有过时说法，不能跳过。

**项目仓库**（不是 skill）：中文 `README.md` 介绍这个项目是干什么的；中文 `DEVLOG.md`（开发日志）记录当前做到哪；其余文件写英文。每次更新都要核对这两份。项目默认不写英文 README，除非 Jeffrey 要求。

- Skill id / frontmatter `name`：`jeffrey-agent-workflow-skill`
- 叫法：见本仓 `SKILL.md` 的 `## Names`
- 仓库：https://github.com/jeffrey0328/jeffrey-agent-workflow-skill（私有）

不是任务台 skill，也不是 `bot-workflow`。任务台流程仍走 `stride-workbench`。

## 安装路径

| 端 | 路径 |
| --- | --- |
| Cursor | `~/.cursor/skills/jeffrey-agent-workflow-skill` |

每台机器只保留一份检出。Jeffrey 的机器上就是这个路径（缺了就在这里克隆）；云端的检出在 `/agent/repos/jeffrey-agent-workflow-skill`，这个路径是指向它的链接。不要留其他副本（项目钩子、Codex、Bot 都不要）。

## 目录

- `README.md` — English（GitHub 默认）
- `README.zh.md` — 中文（本文件）
- `SKILL.md` — 入口（操作规则、工作流程、模型选择、PR 处理和「先分类再创建」已写入，其余待补）
- `references/` — `rule-vs-skill.md`、`project-rules.md`、`repo-exploration.md`
- `examples/` — `claude-md-adapter.md`、`project-rule-bootstrap.mdc`
- `scripts/` — 可选脚本（暂无）
- `local.example.md` → 各机器上的 `local.md`
