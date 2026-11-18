[English](README.md) · [中文](README.zh.md)

# 工作流程 skill

Jeffrey 的共用 Agent 工作流 skill。目前写入了 Jeffrey 给的操作规则（含整体工作流程、对话开头同步、PR 处理，以及「先分类再创建」、项目规则和大仓库探索），其余正文稍后补。

**默认必载**：每次对话第一轮必须调用，不等点名。

**工作流程**（全局）：和 Jeffrey 对需求并把所有决策前置定下来（该他拍板的先问他，执行阶段不再做决策）→ 拆成尽可能多的小纯执行任务和少量高级任务，每个任务带交接单和脚本检查 → 一个一个做任务 → 执行 → 检查（能用脚本判断的由纯执行模型跑脚本，高级模型只判断脚本覆盖不了的）→ 提交审核 → 审核通过后合并 PR；对话里提了反馈就回到执行并重新检查。用任务台（Stride）推进项目时，由一个主对话负责推进，并给每个任务新开一个对话（怎么开由当前 agent 应用自己的规则决定）；提示词开头带标记 `【纯执行】` 或 `【高级】`，来自任务里存的档位（`执行档位`），由新开对话办法按档位映射解析成模型（先项目覆盖配置，再 skill 默认配置）。任务对话从做到收反馈都留在同一个对话里，直到验收通过。详见 `SKILL.md` 的 `## Workflow`、Stride 插件的 `/stride-dispatch` 命令和 `references/delegate-new-chat.md`。

**纯执行**（全局）：这里子代理没法切模型，所以纯执行（方案已定、只剩照着做）可以交给按档位选模型的新对话。当前 agent 应用的办法支持时，agent 直接程序化建对话（模型来自档位映射：项目级配置文件覆盖 skill 默认配置，提示词填好并发送，不用手动点）；不支持时先询问 Jeffrey 怎么处理，按他的回答办。盯新对话的 transcript 是工具不是默认步骤：对话里或管辖 skill 要求等结果时才启动，等这一轮结束后 agent 自己验收。新开对话的具体办法写在该 agent 应用自己的 `<agent>-spec.md` 里（在本 skill 仓库对应 agent 的分支上），默认分支不带。不需要思考的任务直接派：修改内容已经明确、不用先做判断或先定方案、做完跑一个测试就能知道对不对；其他纯执行只有写交接文件明显比自己做省事才派，写交接的工作量接近或大于自己做，就直接自己做。见 `references/delegate-new-chat.md`。

**对话开头同步**（全局）：云端 VM 从快照启动，仓库和 skill 可能比 GitHub 旧。每条对话第一轮，先把要用到的检出（skill 和项目仓库）快进到 GitHub 默认分支，有变化的重新读一遍。要确认同步成功（不是只跑过）之后再读 skill。详见 `SKILL.md` 的 `## Start of conversation`。

**Git 工作方式**（全局）：所有工作都在主目录里做，不另开文件夹或工作树；不直接改默认分支；每件事开工前先把已有改动推送，再从最新的默认分支新建分支，做完开 PR 并合并，合并后切回默认分支更新到最新，并删掉用完的分支。详见 `SKILL.md` 的 `## Git workflow`。

**PR 处理**（全局）：项目里的东西，任务台验收通过后由 agent 直接合并；其他的（skill、别的仓库、工区等）要在对话里告诉 Jeffrey 合并的是什么（文件、每一条改了或加了什么，逐条写出来，不能只说“13 条”；他不看 PR，也不能让他去看 PR），他同意才由 agent 合并；内容是他已经在对话里确认过的，就不要再问，直接合并，合完用一两句话说合了什么，不用他再单独说一句「合并」。任务台的 `task.accepted` 回调叫醒 agent 后自动合并（先确认这条任务属于当前项目，是才操作 PR）。详见 `SKILL.md` 的 `## Pull requests`。

**规则、Skill 和仓库**（全局）：创建任何 Rule 或 Skill 之前，先判断该写成哪一种，给出建议并等 Jeffrey 确认，确认前不创建任何文件。项目规则（`AGENTS.md`、各 agent 专属适配器文件、`.mdc`）和大仓库探索由 `SKILL.md` 路由到 `references/project-rules.md` 和 `references/repo-exploration.md`，一次任务只读一份。某个 agent 独有的内容放哪：不在 skill、plugin、`AGENTS.md` 这些共用部分里；该 agent 自己的规则、脚本、命令放它自己的 config 仓库（每个 agent 一个仓库，不开分支）；多个 agent 共用的 skill 里只有某个 agent 才用的部分，放在这个 skill 自己仓库的对应 agent 分支上，做成 skill 文件夹里的一个 `<agent>-spec.md`（`SKILL.md` 里只写这条命名规则当索引，规则本身在 `jeffrey-skills-check-skill`），由该 agent 的 skills 父仓引用这个分支（见 `references/rule-vs-skill.md`）。Skill 的结构和配套文件归 `jeffrey-skills-check-skill` 管，不在这里。体检（`/skill-review`）和 token 用量（`/tokenreview`）是全局命令，不属于本 skill。详见 `SKILL.md` 的 `## Rules, Skills and repos` 和 `## Global commands`。

**向 Jeffrey 提问**（全局）：答案是「是／不是」或只有几种可能的问题，用提问卡片并预设选项；开放式的问题（比如问名字）仍用普通对话。详见 `SKILL.md` 的 `## Asking Jeffrey`。

**无关输入**（全局）：一个对话只做一件事或几件相关的事。新消息和本对话已做的内容明显毫无关联时，agent 不做这件事，说明原因，然后用卡片问新对话用哪个模型：预设几个 agent 根据这条消息自主判断合适的选项（各带一句理由），外加一个自己填模型名的选项；选好后按当前 agent 应用的新开对话办法、用选定的模型开新对话，把你的原话作为提示词。拿不准时用卡片问你「开新对话」还是「在这里继续」；有关联就继续做。对话的第一条消息不算无关。详见 `SKILL.md` 的 `## Unrelated input`。

**每次更新 skill 之后都要先问 Jeffrey**（用卡片）：改了什么，要不要推送；他同意了才提交并推送到 GitHub（没有仓库要新建，也先问）。他自己敲的推送命令（如 `/push-git`、`/cursor-config-push`）本身就算同意，不再重复问。先查原文，已有内容就改原文，不要往文末堆。

**Skill 的结构、README 和配套文件、叫法、文件用什么语言**，都归 `/jeffrey-skills-check-skill`（`skill-authoring.md`）管，不在这里。

**项目仓库**（不是 skill）：中文 `README.md` 介绍这个项目是干什么的；中文 `DEVLOG.md`（开发日志）记录当前做到哪；其余文件写英文。每次更新都要核对这两份。项目默认不写英文 README，除非 Jeffrey 要求。

- Skill id / frontmatter `name`：`jeffrey-agent-workflow-skill`
- 叫法：见本仓 `SKILL.md` 开头的 `description`
- 仓库：https://github.com/jeffrey0328/jeffrey-agent-workflow-skill（私有）

## 安装路径

| 端 | 路径 |
| --- | --- |
| 当前 Agent 应用 | `<skills path>/jeffrey-agent-workflow-skill` |

每台机器只保留一份检出。Jeffrey 的机器上就是这个路径（缺了就在这里克隆）；云端的检出在 `/agent/repos/jeffrey-agent-workflow-skill`，这个路径是指向它的链接。不要留其他副本（项目钩子、其他 Agent 应用的目录都不要）。

## 目录

- `README.md` — English（GitHub 默认）
- `README.zh.md` — 中文（本文件）
- `SKILL.md` — 入口（操作规则、工作流程、PR 处理和「先分类再创建」已写入，其余待补）
- `references/` — `rule-vs-skill.md`、`project-rules.md`、`repo-exploration.md`、`delegate-new-chat.md`
- `examples/` — `agent-adapter.md`、`project-rule-bootstrap.mdc`
- `local.example.md` → 各机器上的 `local.md`
