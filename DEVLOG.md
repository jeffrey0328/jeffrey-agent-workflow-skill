# DEVLOG

## 2027-01-02 13:30 +08
- 改了什么：复述单独发一条、里面不带提问卡片，确认卡片之后单独发；本应用的做法记在应用专属说明里。
- 为何：复述和卡片放在同一条回复时用户看不到复述，用户要求分开发。
- 涉及：需求访谈流程、应用专属说明、中英文说明；小节标题未改，关联记录无需改。

## 2027-01-02 13:00 +08
- 改了什么：对话语言一节指向说人话技能的名词规矩：名词首次使用先解释，用户描述的内容有专门叫法时告诉用户。
- 为何：用户提出这两条要求，并在卡片上选定规矩只写进说人话技能、由本技能指过去、不改全局指令。
- 涉及：提问规范的语言一节、中英文说明和关联记录；名词规矩正文在说人话技能。

## 2027-01-02 12:52 +08
- 改了什么：提问时凡是在几种做法里选，每个选项都写明好处和要接受什么，没有要接受的也简短说明；仍不标推荐。原来只要求写代价或取舍。
- 为何：用户要求提问时把每个选择的好处和要接受的东西描述清楚。
- 涉及：提问规范的选项一节、中英文说明。该节标题已改，没有其他文件按标题引用它，关联记录无需改。

## 2027-01-02 12:49 +08
- 改了什么：提问结束后固定加一道复述确认：复述目标、范围和完成标准，标明哪些是用户原话、哪些是推断，用卡片确认后才动手或拆任务；没经过提问的清楚要求仍直接做。原来只在重要取舍时复述。
- 为何：用户要求在认为都了解清楚后复述一次让用户确认。
- 涉及：需求访谈流程、独立对话流程的开工一步、技能入口常驻要点、中英文说明和关联记录。技能触发描述未改。

## 2027-01-01 19:43 +08
- 做了什么：现成已有做法的功能，先找现有方案、再判断、再执行；按执行出错的代价分工：小改动由中档模型查找并判断、小模型执行，涉及扣费、隐私或多处联动的由小模型查找、主对话判断、中档模型执行；只有查完仍需设计判断时才请最强模型出方案，且先问用户。
- 为何：用户指出朗读这类功能直接请最强模型写方案不对，应先找现成方案再判断执行，并在卡片上选定按难度分工。
- 涉及：`references/workflow.md`、`DEVLOG.md`；未改小节标题，交叉引用无需更新。

## 2026-12-31 20:50 +08
- 改了什么：对话中任何时候用户提出需求，先判断能否确定用户要什么；不能就按需求访谈追问，直到无需猜测；已经清楚的直接做。
- 为何：用户要求把判断需求是否清晰作为每次接到需求的第一步。用户选择只写进本技能，不加全局指令。
- 涉及：技能入口常驻要点、需求访谈流程、中英文说明和关联记录。技能触发描述未改。

## 2026-12-31 20:30 +08
- 改了什么：设计档从只管出图改为做网页里可点的交互页面，图片生成和改图仍归它；改稿留在原会话、不走失败升级，定稿做进产品归执行档。主对话之外新开的任何活都先推荐模型和思考强度、用户选了才开；同时开几个时，同类模块合成一题，内容有差别又拿不准时逐件问。话题不相关另开对话也要先选。修掉一处过时的检查项引用。
- 为何：用户现在更需要可点的交互页面，并要求主对话之外的活统一按推荐后自选的方式定模型。
- 涉及：档位与推荐规则、项目流程、派发入口、无任务台流程、角色映射、对话规范、外部命令行的出图例外、中英文说明和关联记录。设计品味技能里指向设计档的生图说明仍然成立，未改。

## 2026-12-24 10:44
- 改了什么：统一任何任务的需求访谈，接管设计库，并在发现可复用原则时先询问是否入库。
- 为何：设计原则按产品与文档分开维护。
- 涉及：技能引用与说明。

## 2026-12-23 20:09 +08
- 改了什么：工作流程技能改为按需加载。涉及工作流程或用户点名时加载；普通问候跳过。技能首次使用前仍先同步。
- 为何：用户希望取消每次新开对话的默认加载。
- 涉及：全局指令、技能触发描述、仓库守则、应用说明、中英文使用说明和关联记录。

## 2026-12-22 23:40 +08
- 改了什么：写明任务台任务由谁验收：改了界面或要用户看东西的归人工验收，只靠跑检查能判定的归 Agent 验收，混合的归人工；主对话的复核不再写成代替验收。
- 为何：这条划分原先在任务台技能里，2026-12-19 瘦身时删掉后无处定义，加上流程写着主对话自己验收，导致带界面改动的任务被自动验收。
- 涉及：`references/workflow.md`（新增验收归属一节）、`references/verification.md`、`references/cross-reference.md`。

## 2026-12-22 23:20 +08
- 改了什么：给验收录屏定了按人手速度操作的时间标准；要用户看录屏的任务台任务一律设为人工验收。
- 为何：用户反映最近的录屏操作太快看不清；任务被自动验收后，用户进任务台找不到待验收项。
- 涉及：`references/verification.md`；无标题改名。

## 2026-12-20 12:38 +08
- 改了什么：将共用正文里的执行派发口径从写死「子代理」放宽为「按当前应用规范指定的派发载体（子代理、协作工作池或新对话）」，未指定专用拆分载体的应用仍优先用子代理，所有派发载体都必须显式传入已确认的模型；同步更新本应用规格文件，明确所有需要拆分的任务直接调用 `swarm` 并强制每个工作节点显式指定 `model`。
- 为何：本应用实测 `invoke_subagent` 传 `Model: "flash"` 仍回退为继承主对话模型，用户要求本应用所有需要拆分的任务统一走 `swarm` 且必须显式指定模型，同时保持共用正文对其他应用通用。
- 涉及：`references/tier-models.md`、`references/delegate-new-chat.md`、`README.md`、`README-EN.md`、`DEVLOG.md` 与本应用规格文件（仅应用基线分支）；无标题改名，关联记录核对无需改动。

## 2026-12-19 13:00 +08
- 改了什么：派发任何新子代理时必须显式传入已确认的模型，只读检查和第二意见也一样。无法指定时改用能指定的途径，或先报告阻塞。
- 为何：用户要求代理不得沿用默认或继承模型。
- 涉及：档位推荐和派发规则；技能入口与中英文说明已核对。

## 2026-12-19 12:00 +08
- 改了什么：取消项目和全局的固定档位选模，按工作职责与思考强度逐次推荐；使用时发现订阅或模型不可用，保留档位要求重新推荐。确认选择和结果逐条写入技能目录下的本机历史，版本控制忽略该文件。补明单一验收结论的技能更新走短任务流程，彼此独立的执行工作在允许时主动并行。验证通过后，先说明改动和验证结果，再用一张卡片询问尚未决定且当前可行的合并或打包事项。已有规则授权自动合并时不重复询问；适用的打包决定仍要确认。确认实施方案不等于批准合并或打包，验证构建不算交付包，打包也不授权发布或安装；单独更新技能无需产品打包。
- 为何：订阅分散且会变化，用户要先看推荐、实际不可用才重选，并希望历史只留在本机；验证完成后要主动确认尚未决定的交付动作。
- 涉及：档位推荐、派发入口、模型池检查、本机历史脚本、验证后的收尾流程、外部执行者的并行指针、中英文说明及关联记录。

## 2026-12-18 22:07 +08
- 改了什么：工作流程技能按「先止漏、再瘦身」重排。① 总目录改成顶部五条每次都要遵守的核心规矩（先同步、中文与汇报形状、有选项的问题都上卡片、判断不猜、写入归高级档），加一张按情形列全必读项的路线表（同一文件可出现在多行）；技能描述第一句写明每次对话行动前加载、用任何别的技能前先同步它的检出、工作换阶段就重新加载，触发词放在前三百字内。② 新增 `scripts/preflight.py`：一条命令对本次要读的技能检出和项目仓库取回并快进只落后远程的干净检出，其余旗标连同处理办法报出；开场同步规则改为先跑这一条，`git_state.py` 留作细查。③ 新增 `scripts/check_hub.py` 检查总目录引用的路径存在、每份参考都被路由、没有「hub §」断链、描述前三百字含加载与同步。④ 验收与维护实践从项目规则文件拆出为 `references/acceptance.md`，按情形直接路由。⑤ 项目规则编写（含两个示例模板）迁到规范检查技能，大仓库探索也迁去；库的统一结构与通用库根键迁到设计品味技能。⑥ 独立对话流程并入 `references/workflow.md` 的「独立对话流程」一节，删原文件。⑦ 看门狗、「新开对话要告知」各自独立成节，提问一节拆出「结尾问题也上卡片」「卡片自带上下文」等小标题。⑧ 四次真实漏写成 `examples/case-index.md` 案例，经验记录填上「已提炼」表。⑨ 全局指令文件加一行，要求每次对话行动前先加载本技能、用别的技能前先同步；`opencode-spec.md` 记下这行的位置与原文作为安装绑定。⑩ 所有指向旧总目录小节的指针改为直接指向参考文件，关联记录、两份说明和本机配置示例同步。
- 为何：用户指出实际执行里漏得厉害（调用技能前没先同步、回复规矩和结尾卡片屡次没做到），要求用自然语言说到相关内容就能命中、命中一处又不漏别的；采纳 Opus 5.5 只读分析方案：不拆成多个技能，改成核心规矩常驻、按情形列全必读项、脚本兜底，并把不属于工作流程的内容归回已有归属的技能。
- 涉及：`SKILL.md`、`references/`（`acceptance.md` 新；`workflow.md`、`conversation-norms.md`、`delegate-new-chat.md`、`external-cli-dispatch.md`、`git-workflow.md`、`startup-and-layout.md`、`tier-models.md`、`configuration-updates.md`、`agent-shapes.md`、`project-without-board.md`、`requirements-interview.md`、`update-loop.md`、`cross-reference.md` 改；`chat-workflow.md`、`project-rules.md`、`repo-exploration.md`、`library-structure.md` 迁出）、`scripts/`（`preflight.py`、`test_preflight.py`、`check_hub.py`、`test_check_hub.py` 新）、`examples/case-index.md`（新；原两个模板随项目规则迁出）、`memory/pitfalls.md`、`opencode-spec.md`、`AGENTS.md`、`local.example.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；规范检查技能、设计品味技能与视频剪辑技能侧的指针和日志另行同步。

## 2026-12-18 20:50 +08
- 改了什么：开场同步的触发改为每个对话里第一次调用某个技能时，先同步该技能的检出，再按它的内容行事；同一对话里再次调用不再同步。项目仓库仍在第一轮同步。
- 为何：用户发现技能落后远程十二个提交却用了旧规则，原因是同步只绑在对话第一轮，没绑在技能被调用的那一刻。
- 涉及：开场同步一节及其路由行。

## 2026-12-18 12:36 +08
- 改了什么：执行档默认派子代理，整件任务和拆出的小块都可用；应用无法用子代理满足所选模型、工具、工作目录和结果回传要求，或用户指定新对话时，才改用新对话。执行档做事、高级档验收和并行判据继续适用。
- 为何：用户指出执行档是职责，不等于新对话；派发方式取决于当前应用支持，默认走子代理。
- 涉及：档位、派发、项目流程、独立对话流程、角色映射、项目规则示例、两份介绍及关联记录。各应用的工具接法和模型配置未改。

## 2026-12-18 11:47 +08
- 改了什么：高级档负责拆分、裁定和验收，整件任务由执行档新对话承担，步骤明确的小块可派执行档子代理，同一问题两轮未过由高级档接手。符合条件的就并行：输入就绪、无结果依赖、写入隔离、独占资源不冲突、可分别核验并安全合入。需要隔离的独立分支可用项目内的工作树，确认合并并保全改动后移除和复查。补充了续开主对话需交接的内容。
- 为何：本次分阶段工作先由主对话直接执行了几块机械步骤，用户随后明确执行和高级档的分工、要求能并行的都并行，并要求工作树用完合并后删除。
- 涉及：档位、项目流程与守则、对话交接、外部执行、版本管理与验证说明；同步两份介绍及关联记录。触发方式和档位配置不变。

## 2026-12-16 22:33 +08
- 改了什么：纠错规则「检查先证明会失败」一节删掉检查例外的「到期日」要求；例外仍写在出错行上，带原因和用户批准。经验记录新增一条通用教训：无人读取、无触发后果的保障字段，若既有机制已强制复查，就删掉。
- 为何：用户指出到期日没必要——一处正文加就地修改已杜绝前后矛盾。核实：体检脚本不读行内例外与日期，规则未定义到期后的行为，舰队从未出现过带日期的例外；日期想防的「临时豁免变永久」已由既有触发强制——例外在出错行上，门禁在每次使用／更新该内容前都跑，届时重新裁定。按「错不可能再发生就删规则」删除。
- 涉及：`references/corrections.md`、`memory/pitfalls.md`、`DEVLOG.md`；无标题改名，关联记录无需改；两份 README 未写例外细节，不改；检查技能侧无到期日口径，无需同步；未新增脚本（行内例外格式尚不存在，无可查对象）。

## 2026-12-16 22:15 +08
- 改了什么：①纠错规则「从第一次被指出开始」新增适用范围判断：建检查前先判断它只针对当前项目、跨技能还是单技能领域——只针对当前项目的检查只存在该项目里，并记进项目 AGENTS.md 的规则↔强制表（强制栏写明脚本）；跨技能的进检查技能体检脚本；其余进对应技能脚本目录。检查技能侧的放置口径（门禁流程、必备条、两份介绍）由其自身日志记录同步。②本应用规格文件补上数据与缓存根目录（`~/.blackbean/data`、`~/.blackbean/cache`，旧数据／缓存根已迁移删除），并把子代理验证记录里的会话库路径改到当前位置。③记录用户当前档位选择（高级档、执行档改为本机池内型号，兜底档改为 gpt-6.3-astra），单独经合并请求进基线分支。④开场同步：两仓库快进到远端基线；本地 12-14 的旧误报修法已被远端 12-15 的新修法超越，用户裁定取远端，旧改动丢弃。
- 为何：用户提出「还需要判断检查脚本是不是只能针对当前项目，如果是应该只在项目里存，并在 AGENTS.md 中记录」。范围判断本身靠判断（无法机械判定），项目内记录由已有的规则↔强制表全查强制（强制栏空着即必修），不新增脚本。
- 涉及：`references/corrections.md`、`references/cross-reference.md`、`README.md`、`README-EN.md`、`opencode-spec.md`（仅基线分支）、`tier-models.json`（仅基线分支）、`DEVLOG.md`；无标题改名；检查技能侧同步另见其日志。

## 2026-12-15 14:50 +08
- 改了什么：把 `opencode-spec.md` 里的全局配置根路径从 `~/.config/opencode` 改成 `~/.blackbean`——全局技能目录、全局配置文件 `opencode.json`、全局指令文件 `AGENTS.md` 三条路径改写；带「observed」的说法按今天（2026-12-15）在本机的复看重写：技能目录与 `opencode.json` 确实在该根下，`AGENTS.md` 尚未存在；代理环境一节里 `service.json` 的 `HTTPS_PROXY` 观察改到 `~/.blackbean/service.json`（本机复看仍有该 env 项，读它的人仍未追踪）；并补一句旧根目录 `~/.config/opencode` 自 2026-12-15 起废弃不用。
- 为何：本应用 2026-12-15 把全局配置根路径迁到 `~/.blackbean`，旧目录不再使用（依据：本机全局技能与配置文件的实际位置、`service.json` 的实际内容）。原 spec 写的是旧路径，代理据此把内容写进了已废弃目录。
- 涉及：`opencode-spec.md`、`DEVLOG.md`；两份 README 未写该路径，不改；`references/cross-reference.md` 不登记 `*-spec.md`，不改；四个档位键与 `kind.txt` 不变。

## 2026-12-15 11:25 +08
- 改了什么：修掉派发前检查 C4 的一个误报：疑似密钥词（`sk-`、`token`）原来扫整个「提供商/模型名」，提供商名里合法含有这些字母时（如本机的 `alibaba-token-plan-cn`）会被当成密钥拦下。现在给了 `--provider-sep` 时只扫分隔符后的模型部分，没给时仍扫整个值；`byok:` 前缀与 UUID 检查不变。`references/tier-models.md` 的 C4 条同步改写；`scripts/test_tier_check.py` 加 4 条用例（共 34 条全过）；`memory/pitfalls.md` 记一条。用本机真实模型池复跑：误报消失，C5 的提供商询问照常报出。
- 为何：上一改动（提供商询问）用真实模型池验证时暴露此误报，确认是旧脚本已有行为（非本次引入），用户裁定修掉。
- 涉及：`scripts/tier_check.py`、`scripts/test_tier_check.py`、`references/tier-models.md`（C4 条）、`memory/pitfalls.md`、`DEVLOG.md`（本条）；无被引标题改名，关联记录无需改；中英文 README 的「模型名真实且不含密钥形态」表述仍准确，不改；四个档位键与 `kind.txt` 不变。

## 2026-12-15 11:17 +08
- 改了什么：新增「同一模型有多个提供商时问用户用哪个」规范。① `references/tier-models.md` § Values 加「提供商也是用户选择的一部分」：选模型时同一模型挂不同提供商各列一个候选，代理不替用户挑；每次派发前都再出卡问一次（即使档位里已记录提供商），答案只定本次派发、不写回档位表；§ Pre-dispatch checks 新增 C5（按模型名给模型池分组，执行档每个候选与兜底档的生效模型若有多个提供商就报告，主对话出卡问、答后才派发；高级档是跑着的对话本身、不被派发，不在此查），开头路由表加一行。② `scripts/tier_check.py` 加 `--provider-sep` 实现 C5（报告级，不改退出码语义）；`scripts/test_tier_check.py` 加 7 条用例，共 30 条全过。③ `references/conversation-norms.md`「不让用户重复」补一句：用户明说每次都问的选择是每次的新选择，不算已答过的问题。④ `references/agent-shapes.md`、`references/project-without-board.md`、`references/startup-and-layout.md` 的 C1–C4 改 C1–C5。⑤ `opencode-spec.md` 记录本应用提供商分隔符为 `/`（依据已记录的模型池 id 形态，应用专属、只进基线分支）。⑥ 中英文 README 的档位条、脚本检查条与对话纪律条同步，关联记录更新。
- 为何：用户 2026-12-15 要求「工作流程加一条：如果同一个模型有多个提供商的时候来问我用哪个」；确认卡上用户选了「每次用前都问」（即使档位里已记录也照问），故写成每次派发前的常设选择，并落进派发前检查脚本让它每次都跑。
- 涉及：`references/tier-models.md`、`references/conversation-norms.md`、`references/agent-shapes.md`、`references/project-without-board.md`、`references/startup-and-layout.md`、`references/cross-reference.md`、`scripts/tier_check.py`、`scripts/test_tier_check.py`、`opencode-spec.md`、`README.md`、`README-EN.md`、`DEVLOG.md`（本条）；无被引标题改名；四个档位键不变；`kind.txt` 不变。

## 2026-12-12 03:20 +08
- 改了什么：新增 `scripts/check_reply.py` 和 `scripts/test_check_reply.py`，检查回复草稿里的英文词，报告模式下再检查代码名、文件名、反引号和“改了什么、再说实际变化（好处、风险）”的顺序；`SKILL.md` 顶部加了一条“每份报告”的常驻提示，要求发送前先跑这个检查；`references/conversation-norms.md` 的 Language 一节指向它；`references/cross-reference.md` 登记了新脚本；`memory/pitfalls.md` 记了根因。
- 为何：用户 2026-12-12 两次指出报告没按他的工作流程写，并追问为什么规则写了还要提醒。根因是技能只作为薄索引加载，我只读了当前任务看起来需要的章节，回复规则从来不显得“相关”，发送前也没有任何检查。按 `references/corrections.md`，能脚本化的部分用脚本消掉，不再靠记忆。
- 涉及：`scripts/check_reply.py`、`scripts/test_check_reply.py`（6 项测试，被拒绝的那份报告是回归用例）、`SKILL.md`、`references/conversation-norms.md`、`references/cross-reference.md`、`memory/pitfalls.md`、`DEVLOG.md`。没有改标题和文件名。句子是否通顺、是否属实仍是判断，没有脚本。

## 2026-12-12 02:40 +08
- 改了什么：`scripts/git_land.py` 里所有 `gh` 调用都显式带上 origin 的仓库（新函数 `origin_slug`），`scripts/test_git_land.py` 加了对应的测试（共 12 项全过）；`memory/pitfalls.md` 记了这次的失败和原因。
- 为何：给 fork 落地时 `gh pr create` 因为没设默认仓库而指向 upstream，报“没有可比较的提交”；这类仓库（既有 origin 又有 upstream）每次落地都会重复，按 `references/corrections.md` 直接用脚本消掉，不靠提醒。
- 涉及：`scripts/git_land.py`、`scripts/test_git_land.py`、`memory/pitfalls.md`、`DEVLOG.md`。没有改标题和文件名，不需要同步交叉引用。

## 2026-12-12 02:00 +08
- 改了什么：`memory/pitfalls.md` 记了三条失败：提交了需要人审的任务却没挂监听；同一并行块里读取依赖前一步复制出来的文件，结果把 404 页登记成了产出；用户让判断时只读了文件没有写就结束。`local.example.md` 加了 `BUN_PATH`（本机 bun 不在 PATH 里时的绝对路径），本机的 `local.md` 已填。
- 为何：用户 2026-12-12 连续纠正这几处；其中“挂监听”在看板技能里本来就有规则，属于已有规则没有执行手段，按 `references/corrections.md` 应在 Stride 仓库的 `stride-workbench` 里补一条命令，不改本技能里的复制件。
- 涉及：`memory/pitfalls.md`、`local.example.md`、`local.md`（git 忽略）、`DEVLOG.md`。没有改标题和文件名，不需要同步交叉引用；这三条都还没有可脚本化的检查。
## 2026-12-12 01:10 +08
- 改了什么：「向用户提问」一节补全：凡是用户能用「选一个预设答案」或「是／否」回答的问题，不论出现在回复结尾、进度汇报、总结还是等用户确认的方案里，一律用当前 agent 的问题卡片，不写成普通文字；普通文字只留给开放式问题。
- 为何：用户 2026-12-12 再次要求；原规则（2026-12-01 起）已写明回复结尾的问题也要上卡片，但实际执行时仍有几次把「要不要我……」写成普通文字，补上「所有可能出现问题的位置都算」，免得被当成只管对话中间的提问。
- 涉及：`references/conversation-norms.md`（§ Asking the user）、`DEVLOG.md`；无标题改动，关联记录和中英文介绍无需修改；这条是对话行为，没法用脚本检查技能内容来拦，所以仍是判断类规则。

## 2026-12-11 23:50 +08
- 改了什么：新增模型档位检查脚本 `scripts/tier_check.py`（附测试 `scripts/test_tier_check.py`），把 `references/tier-models.md` 派单前四道检查原文照搬成命令：C1 全局文件存在、四个键（advanced、pure、design、fallback）不多不少，缺键、未知键（含旧的 `host`、`decompose`）都报必须修复；C2 每个值合法（有模型名、run 是 agent 或 cli、cli 字段只在 run 为 cli 时出现且是 agent／claude／codex 之一、advanced 只能 run: agent、只有 pure 可以是列表、不许有注释或版本键）；C3 给了 `--project` 时检查项目覆盖文件：键必须是全局键的子集、值不能与全局相同，文件不存在不算错，只报「项目跟随全局文件」并在 JSON 里写 `override.exists=false`；C4 模型名里不许出现 `byok:`、UUID、`sk-`、`token`，给了 `--pool` 时每个 run: agent 的模型（含 advanced）都必须在 agent 自己的模型池里，没给就提示一条「模型名未对照池检查」。脚本只读不写，档位的值永远是用户自己的选择；有必须修复项时退出码为 1，`--json` 输出固定结构。`tier-models.md` 的派单前检查一节、开场同步一节（项目还要跑这个脚本看档位是否已设置、项目有没有覆盖文件）、Layout 表、关联记录和中英文介绍同步。
- 为何：用户要求项目检查要覆盖「当前 agent 里每个档位的模型有没有设置、项目有没有覆盖文件」，而这四道检查原来只有文字，靠主对话自觉去查。
- 涉及：`scripts/tier_check.py`（新）、`scripts/test_tier_check.py`（新，23 条测试，只用临时文件、不联网）、`references/tier-models.md`、`references/startup-and-layout.md`、`references/cross-reference.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；脚本测试通过；全局档位文件 `tier-models.json` 目前不存在，脚本如实报缺失，没有替用户写任何值；`kind.txt` 不变。

## 2026-12-11 23:40 +08
- 改了什么：①新增落地脚本 `scripts/git_land.py`：把干完的工作分支按 Git 流程一次落地——有基线分支时先 PR 合进 `<agent>/main`，再把不含专属说明文件的公共提交摘到从主干切出的分支（该分支与主干的差异里不许出现任何 `*-spec.md`）经 PR 合进主干，再用 `sync/<agent>-main-trunk-<hash4>` 把主干合回基线分支，最后检出停回基线分支并删掉合完的分支；没有基线分支时直接 PR 合进主干。开始前先跑位置检查，落后、脏工作区、直接改在受保护分支上都不开工；遇到冲突、被拒的推送、没合上的 PR 就停下说明，从不强推，也不删没合上的分支；`--dry-run` 只列出每一步和分支名，不跑任何写操作或 gh 调用。②`git_state.py` 抽出共用的「基线分支是否存在」判断（`branches`），两个脚本用同一条规则，原有命令行和 8 条测试不变。③新增 `references/update-loop.md`（观察、记录、变成步骤、案例，外加第五条「自己去发现」），从 `SKILL.md` 路由行和 Layout 指到它；`memory/pitfalls.md` 追加三条通用记录（脚本文件被执行策略拦住、非 ASCII 文字经管道传给 Python 被弄乱、同一个多步落地函数一场对话手写五次）；Git 流程里加一句用 `git_land.py` 落地，Layout 表、关联记录、中英文介绍同步。
- 为何：用户要求凡是能写成脚本的都写成脚本，并希望演进型技能把工作里显出的东西吸收进来；这场对话里同一个「落地」函数手写了五次，正是该脚本化的步骤。
- 涉及：`scripts/git_land.py`（新）、`scripts/test_git_land.py`（新，用本地裸远程和假 gh 跑完整落地，不联网）、`scripts/git_state.py`、`references/update-loop.md`（新）、`references/git-workflow.md`、`references/startup-and-layout.md`、`references/cross-reference.md`、`memory/pitfalls.md`、`SKILL.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；脚本测试通过；`kind.txt` 不变。

## 2026-12-11 23:10 +08
- 改了什么：①纠错规则新增「从第一次被指出开始」：用户每指出一个错，立刻判断它能不能变成脚本检查（哪怕只能查一部分），能就在同一次改动里做出来，放在对应技能的脚本里，跨技能的放进检查技能的体检脚本；查不了的留作判断规则并写明原因；汇报里说明现在能查出什么。原有的「同类出现两次再按最高层去修」保留。②位置检查脚本新增一个标志：主干或基线分支上有未提交的改动时报「直接在受保护分支上改」，其他分支上的未提交改动仍报原来的标志；补两条测试。③开场同步和 Git 流程里对应提一句，入口路由行和中英文介绍同步。
- 为何：用户 2026-12-11 要求每次指出错误都要想能不能变成脚本检查；这次对话里「直接在主干工作区改了东西」就是一个可以脚本化的错，其他两个（技能引用了已不存在的技能、演进型技能没写更新机制）由检查技能的体检脚本新增检查覆盖。
- 涉及：`references/corrections.md`、`scripts/git_state.py`、`scripts/test_git_state.py`、`SKILL.md`、`references/startup-and-layout.md`、`references/git-workflow.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；脚本测试通过；关联记录无标题改动，无需修改；`kind.txt` 不变。

## 2026-12-11 22:40 +08
- 改了什么：对话规则里新增「汇报格式」：每次改动后的汇报，项目和技能一样，先说改了什么内容，再说带来的具体变化（好处、风险、需要用户接受什么），不罗列代码文件、命令和专业术语；没有风险或不需要接受什么时，用一句话写明，不省略。中英文介绍同步一句。
- 为何：用户 2026-12-11 要求无论项目还是技能改完都要汇报，且汇报先讲改了什么、再讲带来的变化，不讲代码文件和术语。
- 涉及：`references/conversation-norms.md`（§ Language）、`README.md`、`README-EN.md`、`DEVLOG.md`；关联记录无标题改动，无需修改；`kind.txt` 不变。

## 2026-12-11 22:10 +08
- 改了什么：①Git 流程顺序改了：有 `<agent>/main` 时，工作分支从最新的 `<agent>/main` 切出，通过检查后先合并进 `<agent>/main`，再把其中公共的部分从主干切出的分支经 PR 合进主干，检出停在 `<agent>/main`；没有基线分支（该 agent 在仓库里没有专属说明文件）时从主干切、经 PR 合进主干，检出停在主干。②开工前的步骤写全：没有仓库或远程先建；检出要停在它该在的分支、与远程一致、已含最新主干；本地没做完的先判断怎么处理，要暂存就先在自己的分支上本地提交；再切到最新起点分支切出工作分支。③这些检查改由新增的脚本 `scripts/git_state.py` 执行（附测试 `scripts/test_git_state.py`），文字只写何时跑、每个标志怎么处理；开场同步对 skill 和项目都要求「停在基线分支的检出已含最新主干」。④判断上报链：不是纯执行的先自己判断，判断不了才找用户；有上级对话的纯执行对话先报上级，没有上级的独立纯执行对话开子对话或子代理判断；上级判断不了才按流程找用户。⑤任务可并行：互不改同一个文件的任务可以拆开同时进行，共改同一个文件的依次做。⑥README 中英文、外部命令行调度里的起点分支、关联记录同步。
- 为何：用户 2026-12-11 的几条要求：从 `<agent>/main` 切分支并先合进它再合公共部分进主干；开工前先检查位置、与远程是否一致并处理本地未完成的改动；使用前也要查是否落后远程主干；需要判断的先自己判断、逐级上报、最后才找用户；能写成脚本的检查不要只靠文字约束；互不改同一文件的活可以并行。
- 涉及：`references/git-workflow.md`、`references/startup-and-layout.md`、`references/external-cli-dispatch.md`、`references/workflow.md`、`references/cross-reference.md`、`scripts/git_state.py`（新）、`scripts/test_git_state.py`（新）、`README.md`、`README-EN.md`、`DEVLOG.md`；脚本测试 7 项通过；`kind.txt` 不变；项目 CI 若限制基线分支上非合并提交只能改配置路径，需逐个项目确认是否放行任务分支的合并。

## 2026-12-11 20:45 +08
- 改了什么：去掉与虚幻引擎技能的全部关联：入口删掉「虚幻引擎玩法 → 对应技能」一行并把「虚幻引擎探索」改成「monorepo 探索」；项目规则说明里，规则与技能触发表的示例改成通用占位，「分级纪律」去掉对该技能的提及，「作用域内插件规则」「反面做法」「编译」等处的虚幻引擎措辞改成通用说法（标题 10.3 改名）；仓库探索说明里去掉虚幻引擎的目录和描述文件名，「虚幻引擎插件示例」改名为「插件示例」。
- 为何：用户要求全局技能不再保留任何与虚幻引擎技能的关联；该技能已不存在，指针已失效。
- 涉及：`SKILL.md`、`references/project-rules.md`、`references/repo-exploration.md`、`DEVLOG.md`；已检索，没有其他文件引用被改的标题（含 10.3 和「插件示例」），关联记录无需修改；功能和触发范围未变，中英文介绍无需修改。

## 2026-12-11 09:50 +08
- 改了什么：Git 工作流程写明默认流程：项目没有特殊要求时，所有带仓库的改动通过检查后先合进主干；只有这个 agent 在该仓库里有专属说明文件，才有 `<agent>/main` 基线分支，再把合并的提交摘到它上面；没有说明文件就不建基线分支，检出停在主干。`references/git-workflow.md` 的「检出停在哪」「合并后切回哪」「基线分支只在有专属文件时才有」三处改写；`references/startup-and-layout.md` 开场同步里「正常状态」的说法跟着改；`references/tier-models.md` 的新项目问询补一句：没有基线分支的项目不触发问询、按全局档位文件走；两份说明页的 Git 条同步。项目自己的规则另有规定的，仍以项目为准。
- 为何：用户明确了默认流程应该是先合主干、有说明文件才再进 `<agent>/main`；此前的写法默认每个仓库都有基线分支且检出停在那里，导致本技能仓库在没有 opencode 说明文件时也被迫停在一条从 `qoder/main` 切出的分支上。
- 涉及：`references/git-workflow.md`、`references/startup-and-layout.md`、`references/tier-models.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；无 `##` 标题改动，`kind.txt` 不变。未改：兄弟技能 `jeffrey-agent-check-skill` 里 `rule-norms.md` § Which home 对基线分支的说法（另一个技能，需要的话单独改）。

## 2026-12-11 09:20 +08
- 改了什么：从这条分支删掉 `qoder-spec.md`，并删掉关联记录里「Root spec files (this branch only)」那一节（它只登记这个文件）。
- 为何：用户指出主干和 opencode 基线上都不该有别的应用的专属说明。查下来，主干 `origin/main` 本来就没有；这条分支（和 `opencode/installed`）是 2026-12-03 从 `qoder/main` 切出来的，所以带着这个文件，且与 `origin/qoder/main` 上的逐字相同，删除不丢内容。本仓库里还没有 `opencode/main`，也没有 opencode 的专属说明，这两件留给用户定。
- 涉及：`qoder-spec.md`（删除）、`references/cross-reference.md`、`DEVLOG.md`；无 `##` 标题改动（关联记录里只删一整节），`kind.txt` 不变。`opencode/installed` 分支未动。

## 2026-12-11 08:55 +08
- 改了什么：档位从六个收成四个，并取消按任务分「纯执行」「高级」。去掉调度（`host`）和拆解（`decompose`）两个档位，它们的活全归高级档：高级档就是主对话自己，负责出计划（对齐需求、拆任务、写每个任务的交接单和验收脚本）、接住执行中冒出来的判断、验收（自己把检查重跑一遍，不信执行者的「已通过」）、派单、归因、写记忆／规则／技能，自己不做执行。每个任务的执行都归执行档（键名仍叫 `pure`，免得已有的档位文件失效，叫法改为「执行」），不再给任务标「执行档位：纯执行／高级」，也不再逐个任务判档；任务表 `.tasks/index.md` 去掉档位列。升级兜底改成一条往上走的链：同一个问题执行档改了两次都没过，由高级档自己接手去改（这是高级档唯一做的执行），高级档也改了两轮没过，才换兜底档开新对话，兜底档也两轮没过就停下交用户；每一档各计两轮，一轮的算法不变；独立活儿没有验收脚本时用户口头判的失败照旧计轮；设计出图照旧永不走兜底。旧档位文件里还留着 `host`、`decompose` 的，由发派前校验的未知键那一步出卡问是删掉还是换名，并由用户决定高级档是否接手它们的旧值。`references/tier-models.md` 的档位表、哪个档位管什么、写记忆规则技能的归属、新项目问询（四题一卡）、校验、兜底、换模型途径、`## Host` 一节改名为 `## Main chat`；`references/workflow.md` 的拆任务、执行、检查三步和「遇到判断」一节；`references/chat-workflow.md` 四步改为主对话定做法、确认、记录并派执行、验收；`references/delegate-new-chat.md` 的「何时派」收成一条（所有任务的执行都派）；`references/agent-shapes.md`、`references/project-without-board.md`、`references/configuration-updates.md`、`references/project-rules.md`、`references/external-cli-dispatch.md`、`references/external-worker.md`、`references/git-workflow.md`、`references/conversation-norms.md` 里把「宿主」改成主对话、去掉档位标记的说法；关联记录里对 `§ Host` 的引用同步改为 `§ Main chat`；两份说明页的功能条与常见改动行同步。
- 为何：用户要求按这轮对话里的做法改写工作流程：任务不再分执行还是高级，调度档的职责并入高级档，高级档只出计划、做执行中的判断、做验收，同一个问题改两次都改不好就升到高级档去改，还改不好再换兜底档。
- 涉及：`references/tier-models.md`、`references/workflow.md`、`references/chat-workflow.md`、`references/delegate-new-chat.md`、`references/agent-shapes.md`、`references/project-without-board.md`、`references/configuration-updates.md`、`references/project-rules.md`、`references/external-cli-dispatch.md`、`references/external-worker.md`、`references/git-workflow.md`、`references/conversation-norms.md`、`references/cross-reference.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；`## Host` 标题改名为 `## Main chat`（引用已同步），`kind.txt` 不变。未改：`qoder-spec.md`（应用专属，在各应用基线分支上维护）、用户的全局档位文件（取值只由用户定）、`stride-workbench`（任务描述里的档位标记在那边）。

## 2026-12-11 00:45 +08
- 改了什么：验证说明新增一节「验收演示视频」：功能做完要让用户验收时，录一段真实产物的演示视频。八步——先证明改动成立；用用户真正会用的构建，从只含已提交内容的干净副本里跑（副本只在工作流程允许的范围内建：用户同意、放在项目文件夹里；工作区里有别的会话未提交改动又不能开副本时，先说明并问）；隔离（临时档案和数据目录，不碰用户已装的程序、后台服务、登录和数据，不发布不安装，为录制临时开的调试端口只留在临时副本里、不进提交）；先写故事（起点、每个动作、结果，每个动作一条说明、结果停够时间）；按工具箱的录制步骤录；交付前自己抽帧逐张读（只有应用、没有别的窗口和隐私、结果可见含原生视图画的内容）；交付时给绝对路径并说清展示了什么、没能展示什么，等用户下结论后才安装或发布；清掉自己建的东西、保留视频，其他临时文件删前先问。入口的验证路由行补触发词，关联记录补对工具箱录像说明和 Git 工作一节的引用，两份说明页的功能条与常见改动行同步。
- 为何：用户要求把给功能录演示视频验收的流程写成技能：怎么录（工具、代码、用法）放工具箱，什么时候录、怎么走进验收放在这里，因为验收流程归工作流程技能管，产品开发技能自己的规范也这么划分。
- 涉及：`references/verification.md`、`SKILL.md`、`references/cross-reference.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；无 `##` 标题改动（新增一节），`kind.txt` 不变。

## 2026-12-11 00:33 +08
- 改了什么：合入主干 2026-12-10 的两条改动，并按本分支拆薄后的结构落位。① 开场同步新增一步：项目检出停在基线分支时，干活前必须已含最新主干（取回后 `git rev-list --count HEAD..origin/main` 为零），落后先走更新流程（项目规则定了自己的就用它，否则把主干合进基线分支再推送）；落在 `references/startup-and-layout.md` 的开场同步一节和 `references/git-workflow.md` 的项目主干一条。② 把写死的应用名和工具名改通用：「当前停用」提示改成各应用专属说明文件里的派发窗口限制（有该文件才适用），落在 `references/conversation-norms.md` 和 `references/cross-reference.md`；提问卡、检索等措辞改动自动合入 `references/project-rules.md`、`references/delegate-new-chat.md`、`references/repo-exploration.md`、`references/external-cli-dispatch.md`。入口文件冲突时保留本分支版本；更新日志两边条目都保留；关联记录保留本分支引用，补上主干新增的「基线落后主干时的更新流程」一处。
- 为何：用户要求在这条重写分支上继续写新内容之前，先把主干上别的应用新增的改动并进来，避免之后冲突。
- 涉及：`references/startup-and-layout.md`、`references/git-workflow.md`、`references/conversation-norms.md`、`references/cross-reference.md`、`README.md`、`README-EN.md`（主干两句自动合入）、`DEVLOG.md`；无 `##` 标题改动，两份说明页无需另改。

## 2026-12-10 10:31 +08
- 改了什么：对话开头同步加一步「落后主干检查」：项目检出停在基线分支的，抓取后数落后主干的提交数（`git rev-list --count HEAD..origin/main`），不为零就先走更新流程再干活——项目规则定了自己的更新流程按项目的，没定就把主干直接合进基线分支（沿用既有的合并步骤）再推送；Git 规矩里「基线落后主干是正常的」改写为「任务之间允许落后、干活前必须已含最新主干」；外部派单的分支纪律补上从基线切分支前的含主干检查（原先主文件引用该检查但那节没写）；两份 README 的同步条与 Git 条同步。
- 为何：用户 2026-12-10 裁定：干活前至少保证不落后于主干，落后先走更新流程；大部分项目可直接把主干合进基线分支，有些项目有自己的特定流程。
- 涉及：`SKILL.md`、`references/external-cli-dispatch.md`、`references/cross-reference.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；无文件或小节增删，关联记录只补引用范围。

## 2026-12-07 20:12 +08
- 改了什么：把主干今天新增的三组机制接进本分支的精简结构——新增 `references/verification.md`、`references/corrections.md`、`references/unattended-runs.md`；入口路由表加三行；`references/workflow.md` 第 4 步补「先把动作变成可逆的」、第 5 步补「在真实产物上验证」；`references/startup-and-layout.md` 的目录表与 `references/cross-reference.md` 的关联记录按本分支结构登记三个新文件；主干今天的三条日志原样并入。
- 为何：用户要求拉取全局技能更新。本分支停在 12-05 的入口精简版，主干今天新增的验证、纠正、无人值守三组机制和「动作先变可逆」一条没有进来；合并时保留本分支结构，把主干内容接进来，主干本身未改。
- 涉及：`SKILL.md`、`references/workflow.md`、`references/startup-and-layout.md`、`references/cross-reference.md`、`references/verification.md`（新）、`references/corrections.md`（新）、`references/unattended-runs.md`（新）、`references/tier-models.md`、`references/project-rules.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；`kind.txt` 未改（仍为演进）。

## 2026-12-07 13:45 +08
- 改了什么：去文字审查的归属搬到检查技能（那边新增 `references/de-prose-audit.md`），本技能的 `references/corrections.md` 只留触发和指针；规则↔强制表写明机器可读的形态（表头写明规则和强制它的东西、每行强制栏不留空、没有强制的写成判断类并在行里写明理由），并注明体检脚本在全查时查这张表；路由表、关联记录、两份 README 同步。
- 为何：用户 2026-12-07 裁定：内容审查的标准与做法归检查技能这一家，本技能只留触发；规则表进体检脚本，所以表的形态要写死到脚本能读。
- 涉及：`references/corrections.md`、`SKILL.md`、`references/cross-reference.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；配套的检查技能改动在它自己的仓库里。

## 2026-12-07 13:16 +08
- 改了什么：工作流程第 4 步加一条「先把动作变成可逆的」——撤销不明显的那一步，先在分支上做（工作树仍按 § Git workflow 的规矩，只在用户当场同意时开）、试运行并观察它实际碰了什么、备份要毁掉的东西、留一条命令能回滚；并写明把动作变成可逆不等于把判断交给执行者，判断仍然停下上报。两份 README 的工作流程条目同步。
- 为何：用户 2026-12-07 在冲突点 1（代理遇到判断一律停下问，对比「可逆的事直接做完、事后纠正」）上裁定：只采纳「先把事情变成可逆」这一条，不改「谁也不许猜判断」，也不写入可逆／不可逆的判断流程和固定清单。
- 涉及：`SKILL.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；关联记录无文件或小节增删，未改。

## 2026-12-07 13:00 +08
- 改了什么：新增三份参考文件——验证（对真实产物、项目内验证技能与功能地图、评审读产物、形式化验证的七条要求、第二意见指针）、纠正（同一类纠正第二次出现按架构／类型／检查／测试／文字分层修、新检查先在真实历史错误上失败、规则↔强制表、去文字审查与盲测）、无人值守（四条前提、契约四件套、每轮一次改动一次验证一行日志、早上审计、只验证不合并、事件自动化两条）。主文件工作流程第 5 步、路由表与目录表同步；档位模型「切换模型」加第二意见（跨厂商、模型由用户选、不改档位归属）；项目规则第 12 节加「验证产物留存」，并把「记录每次派发」扩成含结果指标（是否被回滚或被后续改动修掉、验证占 token 的比例）；关联记录加三行；两份 README 的功能介绍、怎么用、常见改动同步。
- 为何：用户 2026-12-07 在看完一场公开演讲并逐项对比后裁定，按其提出的组合方案把「执行与验证」「纠正的归宿」「无人值守」三组机制写进本技能。四个冲突点里「按角色分模型」「自动合并」「不写计划」用户明确不采纳；「可逆与不可逆怎么判断」暂不写入，等用户裁定后再补。
- 涉及：`SKILL.md`、`references/verification.md`（新）、`references/corrections.md`（新）、`references/unattended-runs.md`（新）、`references/tier-models.md`、`references/project-rules.md`、`references/cross-reference.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；`kind.txt` 未改（仍为演进）。

## 2026-12-05 10:51 +08
- 改了什么：入口保留首次加载规则、按情境跳转和全局命令；主流程、对话规范、配置维护、版本管理、启动与目录正文分层，保留所有旧标题并核对跳转和关联记录。
- 为何：用户要求精简入口，并以含开工前未提交改动的原始底稿逐节复核，保留原规则、默认行为、旧引用和例外。
- 涉及：`SKILL.md`、`references/workflow.md`、`references/conversation-norms.md`、`references/configuration-updates.md`、`references/git-workflow.md`、`references/startup-and-layout.md`、`references/cross-reference.md`、`DEVLOG.md`；功能与使用方式未变，两份 README 经检查无需修改。

## 2026-12-03 23:58 +08
- 改了什么：「记忆更新」一节的告知规则改为「写入前先问、写完必告知」：任何新增、修改、删除记忆（含索引行、用户画像更新，含用户亲口要求记住或忘记的）先用问题卡片给用户看范围、改动和理由，同意后才写；画像自动维护改为当回合提出更新、走同一道门；外部安装流程记进记忆的两处注明同样过门；两份 README 的功能介绍同步。门槛细则在检查技能的 `references/memory-norms.md` § Write。
- 为何：用户 2026-12-03 明确「以后写入记忆前必须问我」，适用所有写入；本技能原来的「就地更新并通告」与之冲突。
- 涉及：`SKILL.md`、两份 README、`DEVLOG.md`；关联记录无文件或小节增删，未改。

## 2026-12-03 20:13 +08
- 改了什么：检查技能重组后，本仓指向它的指针改到新家。`SKILL.md` § Updating skills 与 `AGENTS.md` 的技能规范指针改为「common.md（共用规范）+ skill-authoring.md（技能形状）」；`references/project-rules.md` 三处（局部读取、肯定否定配对正文、完成清单）改指 common.md 对应节；`references/external-cli-dispatch.md` 的命名豁免指针改指 common.md § Agent-app names；`references/cross-reference.md` 两处被引／引用行同步。
- 为何：检查技能把文件语言、措辞禁令、肯定否定配对、松紧判据、局部读取迁入新的通用模块 common.md，原节已不在 skill-authoring.md。
- 涉及：`SKILL.md`、`AGENTS.md`、`references/project-rules.md`、`references/external-cli-dispatch.md`、`references/cross-reference.md`、`DEVLOG.md`；本仓能力与流程未变，两份 README 未改。

## 2026-12-03 19:10 +08
- 改了什么：档位判定改为「看需不需要判断、不看活的种类」：高级档职责、设计类任务内的还原/设计页面归属、独立对话判档口径与两份 README 同步改写——设计还原或设计页面只要已确认的设计依据把决定都定死了就归纯执行，还有决定要做的才归高级。
- 为何：用户 2026-12-03 在分镜工作台任务 391 的档位确认卡上裁定「高级还是执行不取决于是不是设计而是需不需要做判断」。
- 涉及：`references/tier-models.md`、`references/chat-workflow.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；关联记录无文件/标题增删,无需改。

## 2026-12-03 17:50 +08
- 改了什么：删「交互与设计约五批结单」原则（project-rules §12 与两份 README）；§ Git workflow 新增「临时文件用完先问用户是否删除」。
- 为何：用户 2026-12-03 裁定两条设计迭代原则都删；临时产物记忆条删、规则改写入工作流程。
- 涉及：`references/project-rules.md`、`README.md`、`README-EN.md`、`SKILL.md`、`DEVLOG.md`。

## 2026-12-03 17:30 +08
- 改了什么：看门狗单一家（30分钟主动查在派单概念处写一次，外部命令行只留特有探测＋指针）；看板分工归本技能、stride 只管工具怎么用。
- 为何：用户 2026-12-03 指出半小时属派单流程内容不该按方式各写一遍；裁定看板分工只在工作流程保留。
- 涉及：`references/external-cli-dispatch.md`、`references/delegate-new-chat.md`、`DEVLOG.md`。

## 2026-12-03 17:05 +08
- 改了什么：§ Asking the user 新增「选项带代价、不带倾向」：列选项与代价由用户选，不标推荐项；问归属用大白话说清是哪个 skill／记忆／规则及其内容，不甩参考文件名。
- 为何：用户 2026-12-03 裁决「卡片只列选项＋代价、不带倾向」，并纠正卡片里甩文件名的问法。
- 涉及：`SKILL.md`、`DEVLOG.md`；README 问卡描述仍准确，未改。

## 2026-12-03 16:05 +08
- 改了什么：跨家去重（用户下令「记忆、技能、AGENTS.md、规则不能有重复」）。①肯定式／否定式配对规范：project-rules §3 与检查清单里的整段复述改为指向检查技能 skill-authoring § Positive / negative norms（唯一家），并修掉失效的「§ Writing norms」引用。②记忆写入门：SKILL § Memory updates 首段复述改为指向 memory-norms § Write，只留「写后告知」这一自有部分。③host 代写规则：SKILL § Updating skills「Skill writer」与 § Memory updates「Memory writer」两段复述改为指向 tier-models § Not configured here。④私密输入契约：external-cli-dispatch § Claude Code「Connection」里通用契约整段改为指向 toolbox private-input.md，只留 Claude 特有字段与参数。同时吸收记忆独特内容：SKILL § Default required 加「attach≠Read 小节、sync 脚本缺失仍加载」；project-rules §12 加「exit 0 不证明干活、管道退出码陷阱、间歇＝未修＋变异检查、host 亲跑验收、运行状态要硬证据」五条；delegate-new-chat § Stride tasks 加「按档位判跟进：同档回原对话、异档开新对话」并新增 § Multi-variant requests（「两个对话分别用 X/Y」＝本对话当调度者）；chat-workflow § Which flow 加「访谈定的路线图阶段属项目工作」。
- 为何：用户 2026-12-03 下令去重，拿不准的问用户；归属明确的按 content-boundaries「一条内容一个家、技能规则优先于记忆复述」直接清。独特事实先吸收进技能再压记忆。
- 涉及：`SKILL.md`、`references/project-rules.md`、`references/external-cli-dispatch.md`、`references/delegate-new-chat.md`、`references/chat-workflow.md`、`DEVLOG.md`。两份 README 仍按高层能力描述、无新增用户可见旋钮，未改。关联记录：delegate-new-chat 新增小节暂无专门引用，整文件指针仍覆盖，未改。qoder-spec 的问卡复述与档位冲突在代理分支另行修。

## 2026-12-03 15:30 +08
- 改了什么：任务工作的合并方向恢复为用户原规则：任务分支从最新主干切出，合并请求进主干，验收合并后把该提交摘取（cherry-pick）回应用基线分支并推送；删掉「摘取回主干」辅助分支（`<agent>/task-<任务号>-trunk-<hash4>`），保留主干同步回基线分支；分支保护的基点条款改为「主干或已含主干的基线分支」，基线非合并提交只改配置路径一条加「摘取主干已验收提交」例外；外部命令行派单的分支纪律改为从最新主干 `origin/main` 切任务分支；合并请求表与两份 README 同步。
- 为何：用户 2026-12-03 重申其 2026-11-17 定的方向「做完通过合并进主干，再 cherry-pick 到应用主干」。2026-11-21 提交 `6731a7b` 曾把方向翻成「先合基线、主干经 cherry-pick 收 squash」，当时日志称之为「纠正」，查无用户拍板记录；按用户裁定恢复原方向。
- 涉及：`SKILL.md`（Git workflow、Pull requests）、`references/external-cli-dispatch.md`（Branch discipline）、`README.md`、`README-EN.md`、`DEVLOG.md`；关联记录无文件或小节增删，未改。应用专属 spec 里覆盖文件读法的表述在应用基线分支另行同步。

## 2026-12-01 22:10 +08
- 改了什么：「向用户提问」一节新增一条：凡能带预设选项的问题，包括一轮回复结尾顺手问的「要不要……」，一律发提问卡片，不许写成普通文字问句；回复结束前先检查有没有这类问题，同一轮里把所有待定的事合成一轮卡片。原文里只写了 `AskQuestion` 这个工具名，改成「各应用的工具名写在该应用的规格文件里」；Qoder 规格文件新增「Question cards」一节，写明本应用用 `AskUserQuestion`。
- 为何：用户 2026-12-01 指出已经说过无数遍，能给预设答案的问题要发卡片，而我在回复结尾用普通文字问了「要不要一起清掉」。查原文发现两处缺口：工具名与本应用不一致、没覆盖回合结尾的顺手一问。
- 涉及：`SKILL.md`、`qoder-spec.md`（仅 Qoder 基线分支有）、`DEVLOG.md`。

## 2026-12-01 21:30 +08
- 改了什么：涉及密钥的步骤不再要求 AI 每次现写脚本，改成直接用工具箱技能里的通用隐私输入脚本（`jeffrey-agent-toolbox-skill` 的 `references/private-input.md`）：用户粘贴一条命令、在自己的终端里输入，完成文件唤醒 AI，AI 只检查有没有配好并删掉完成文件。外部命令行文档的连接一节和隐私一节（有该节的分支）同步。
- 为何：用户 2026-12-01 要求一份通用脚本，可填一个或多个隐私信息、带运行参数、指定存放路径，运行完通知对话；该脚本已放进工具箱，这里改成引用它，避免两处各写一套。
- 涉及：`references/external-cli-dispatch.md`、`SKILL.md`（有隐私一节的分支）、`DEVLOG.md`。

## 2026-12-01 20:30 +08
- 改了什么：涉及密钥和其他隐私信息的操作步骤改成「由 AI 写好一份完整脚本，用户只管运行；脚本运行中提示用户输入地址和密钥（密钥隐藏输入），先备份再写入命令行自己的配置文件」；用户不用改任何字段。之后 AI 只检查有没有配好，不打印、不读取内容，并删掉脚本。外部命令行文档的连接一节和隐私一节（有该节的分支）同步。
- 为何：用户 2026-12-01 要求涉及密钥的步骤由 AI 写好、用户直接运行，运行中再输入密钥和其他隐私信息，密钥不经过对话。
- 涉及：`references/external-cli-dispatch.md`、`SKILL.md`（有隐私一节的分支）、`DEVLOG.md`。

## 2026-12-01 19:10 +08
- 改了什么：①凡指用户的地方一律写「用户 / the user」，不再用「他、his、he」，也不用「they / their」代指用户；②外部命令行文档里不再写服务商域名，Claude Code 一节改成「先检查有没有配好，没配好就向用户要地址、由用户在 AI 看不到的地方录入密钥，技能里不存任何具体配置」；③两份 README 里「仓库是私有的」改成「仓库是公开的」。
- 为何：用户 2026-12-01 明确「代指我的只能是用户」，且服务商名不该出现在公开仓库；仓库已公开，说私有是错的。
- 涉及：`SKILL.md`、`README.md`、`README-EN.md`、`AGENTS.md`、`qoder-spec.md`、`references/` 下 7 份、`DEVLOG.md` 里旧条目的服务商名；密钥怎么提供的具体办法等用户选定后再写进文档。

## 2026-12-01 17:20 +08
- 改了什么：触发描述里「用户问工作流程说了什么时也要加载」这句通用话换成它实际涵盖的内容清单：档位与模型、任务拆分与交接、合并请求与 Git 分支、向用户提问、记忆与技能更新、安装外部技能；开头仍是每次对话开头加载。
- 为何：用户 2026-12-01 说想的是把技能涉及的内容作为描述；实测设计品味、说人话两个技能靠内容描述就能被问到内容时加载，不需要通用句。
- 涉及：`SKILL.md`、`DEVLOG.md`；正文和 README 未动。

## 2026-12-01 15:40 +08
- 改了什么：触发描述开头加一句：除了每次对话开头加载，用户问「工作流程里有没有某条规定」「这个流程怎么说」这类话时也要加载（涉及流程、档位、合并请求、Git、向用户提问、记忆更新）。
- 为何：用户 2026-12-01 举例，问工作流程里有没有某条规定时就应该调用本技能。原描述只写了对话开头加载，对话中途或压缩之后被问到时不会再触发。
- 涉及：`SKILL.md`、`DEVLOG.md`；正文未动，两份 README 描述的是使用方式，触发情形没有变化到需要改。

## 2026-12-01 10:28 +08
- 改了什么：升级兜底的计数改了两处。①一轮的定义写明：执行的模型改了东西并跑了验收（没有脚本就跑测试）没通过，才算一轮；只查原因没改动、主对话或用户再看一眼结果，都不算。②取消「只有代码类失败才计数」：不论原因是代码、环境还是规格，改两轮都没过就在新对话里交给兜底模型，原因分类只写进重派简报，告诉兜底模型往哪查。「兜底再失败两轮就停下来交给用户」不变。
- 为何：用户 2026-12-01 明确「任何形式的修改两次之后还改不好就要让兜底来改」，并纠正计数口径是「执行的模型改了两次、两次测试都没过」，不是主对话看了两次。此前的写法把环境类失败排除在外，间歇性故障会一直留在原模型上反复查。
- 涉及：`references/tier-models.md`（兜底一节）、`references/project-rules.md`（验收与维护实践）、`references/project-without-board.md`、`references/agent-shapes.md`、`README.md`、`README-EN.md`、`DEVLOG.md`。

## 2026-11-30 13:10 +08
- 改了什么：写 skill、写记忆、写项目规则不再按「当前对话是不是调度档模型」来决定谁写。改成：这是调度档的活，当前对话本身在做调度就直接写，不是就可以新开对话（用调度档的模型）来写；从不判断当前对话是什么模型。同步删掉 `references/tier-models.md` 里「对话模型与调度档配置不一致就提醒一次」那条，改为明说档位模型只决定要新开的对话或子代理用什么模型。涉及 `SKILL.md` 的两条写入者规则、`references/tier-models.md` 两处、`references/project-rules.md` 一处、两份 README 的对应描述。
- 为何：用户 2026-11-30 澄清：档位只用来在新开对话和开子代理时选模型，对话里不需要判断当前是什么模型，也不需要随时换。
- 涉及：`SKILL.md`、`references/tier-models.md`、`references/project-rules.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；无 `##` 标题改动；`kind.txt` 不变。角色式应用的「写入者固定」一条（`references/agent-shapes.md`）没改，留待用户另行裁定。

## 2026-11-30 12:40 +08
- 改了什么：新增 `references/library-structure.md`，规定建库的统一结构：一个通用库根目录下放各个 `<类别>-library`，每个库固定「整体 / 零件 / 原则」三块；文件夹和文件一律英文命名；条目格式、原则文件格式、建库五步、不碰云同步和 git 仓库、已有库不合结构时下次动它改齐。`SKILL.md` 路由表加一行、目录表加这个文件；`local.example.md` 加 `COMMON_LIBRARY_ROOT`；两份 README 各加一条功能介绍、一行怎么用、一行常见改动；`references/cross-reference.md` 新增对应条目。
- 为何：用户 2026-11-30 要求设计一个通用库的目录结构写进工作流程 skill，以后任何建库都按这个结构来；设计库已按此结构建好（本机通用库根目录下的 `design-library`），统一后别的库不用再各定各的。
- 涉及：`references/library-structure.md`（新增）、`SKILL.md`、`local.example.md`、`README.md`、`README-EN.md`、`references/cross-reference.md`、`DEVLOG.md`；无已有 `##` 标题改动；`kind.txt` 不变。

## 2026-11-29 18:40 +08
- 改了什么：四处过期的「技能改完先问用户再推送」统一成已有的规则：`SKILL.md` § Updating skills 开头一句、`AGENTS.md` 的技能更新一条、`references/delegate-new-chat.md` 收尾一步、`references/tier-models.md` 补全档位时推送配置库一句，都改成指向 § Updating skills——agent 配置类仓库检查通过且没有需要用户决定的内容时 agent 自己提交合并推送，其他仓库先问。
- 为何：该节已于 2026-11-29 改成 agent 直接推送，这四处还留着旧说法，互相矛盾；用户 2026-11-29 决定直接删掉旧的「先问」。
- 涉及：`SKILL.md`、`AGENTS.md`、`references/delegate-new-chat.md`、`references/tier-models.md`、`DEVLOG.md`；无 `##` 标题改动。

## 2026-11-29 18:20 +08
- 改了什么：`references/tier-models.md` 去掉「原来的返工档已删除」和「此前记忆用高级档、规则与技能用顶级模型走命令行」两处历史说明，现行规则原样保留。
- 为何：用户 2026-11-29 裁定：「某天从哪里迁来、以前是什么」这类历史句可以删，历史归更新日志。
- 涉及：`references/tier-models.md`、`DEVLOG.md`。

## 2026-11-29 18:00 +08
- 改了什么：`references/external-cli-dispatch.md` 删掉整节「费用政策」（订阅金额、取消时间、预付额度、价格比例），并去掉模型键那条里指向它的半句；`references/cross-reference.md` 里指向该节的两处同步删除。外部派单文档只保留怎么派单、什么情况下用哪种外部命令行。额度用完后的充值与等待流程不动。
- 为何：用户 2026-11-29 裁定：订阅金额、取消时间这类账号信息可以删，外部派单只需要写怎么派、什么情况用，这是工作流程。
- 涉及：`references/external-cli-dispatch.md`、`references/cross-reference.md`、`DEVLOG.md`；未改任何被引的标题。

## 2026-11-29 17:40 +08
- 改了什么：总说明、说明文件、两份 README、更新日志、应用规格和参考文件里仍指用户的「他、他的、him、his、himself」改成中性写法（英文用 they/their/themselves，容易歧义处直接写 the user；中文写「用户」「用户的」），约一百七十处。
- 为何：用户 2026-11-29 要求改成中性写法。
- 涉及：`SKILL.md`、`AGENTS.md`、`README.md`、`README-EN.md`、`DEVLOG.md`、`qoder-spec.md`、`references/` 下七个文件；无 `##` 标题改动。

## 2026-11-29 17:10 +08
- 改了什么：全文去掉人名：总说明、说明文件、两份 README、更新日志、应用规格和参考文件里指代使用者的人名改成「用户」（英文 the user），日期署名只留日期，没有日期的名字标记去掉；总说明里带人名的那一节标题改名为「Asking the user」，各参考文件和关联记录里引用它的地方同步。技能文件夹名、仓库名、网址等标识符不动。
- 为何：用户 2026-11-29 要求所有技能和配置里不写用户本人或其他人的名字。
- 涉及：`SKILL.md`、`AGENTS.md`、`README.md`、`README-EN.md`、`DEVLOG.md`、`qoder-spec.md`、`memory/pitfalls.md`、`references/` 下九个文件、`references/cross-reference.md`；被引的 `##` 标题只有带人名的那一节改名，引用已同步；`kind.txt` 不变。

## 2026-11-29 17:00 +08
- 改了什么：把混在步骤里的经验剥出来。`SKILL.md` § Start of conversation 去掉「2026-11-14 实测新虚拟机缺 PR」的括号和「2026-11-15 真实案例」一条，三步和检查步骤原样保留；§ Git workflow 去掉「取代 2026-11-26 例外」的历史句，规则本身不变。`references/external-cli-dispatch.md`：代理一节去掉「重试约 1 小时 45 分后正常结束」的括号；「沙箱与 Gradle」一条由实测叙述改写成三步（用完全访问沙箱启动并保留代理环境、加重跑参数、启动失败先按第一步重启再报失败）。`references/repo-exploration.md` 去掉「用户看到智能体卡住」的症状叙述，改成「递归列目录前先指明目录」的约束。被剥出的两件事（旧快照被当成现行规则、代理没开导致的假死）记进新建的 `memory/pitfalls.md`，每条写明症状、原因、下次怎么做，并指回仍在原处的步骤；§ Layout 加 `memory/` 一行，关联记录加对应一节。
- 为何：用户 2026-11-29 裁定经验只有能写成「做一件事的有序步骤」才进 skill 内容，并要求把现有 skill 里混在一起的部分理出来，且不能改到不能用。
- 涉及：`SKILL.md`、`references/external-cli-dispatch.md`、`references/repo-exploration.md`、`references/cross-reference.md`、`memory/pitfalls.md`（新）、`DEVLOG.md`；未改任何被引的 `##` 标题。「费用政策」一节含订阅与价格等账号信息，是否拆分待用户裁定，本次未动。

## 2026-11-29 16:50 +08
- 改了什么：还原上一轮对项目规则「启动模板」的删除：`references/project-rules.md` 的 §4 模板（八步启动顺序、小中大三档、技能触发表、不许做清单）、§5 的示例行、§6 代码地图指针、§10.1 最小示例、完成清单里的档位一条、归属表里的措辞都恢复原样；`examples/project-rule-bootstrap.mdc` 恢复，`SKILL.md` 目录表和 `references/cross-reference.md` 同步恢复。
- 为何：用户 2026-11-29 裁定这份模板要保留。这些是不需要看实际情况判断的具体步骤，有必要，之前把它们当成「内置现成答案」是分类错了。
- 涉及：`references/project-rules.md`、`SKILL.md`、`references/cross-reference.md`、`examples/project-rule-bootstrap.mdc`、`DEVLOG.md`；内容与删除前一致；`kind.txt` 不变。

## 2026-11-29 16:05 +08
- 改了什么：`references/cross-reference.md` 维护规则里删掉「特意写死」的理由句，「改文件前先读关联记录」这一步本身不变。
- 为何：用户 2026-11-29 澄清：不需要根据实际情况判断的步骤本来就该写死，不必另外说明理由。
- 涉及：`references/cross-reference.md`、`DEVLOG.md`；无 `##` 标题改动。

## 2026-11-29 15:40 +08
- 改了什么：`SKILL.md` § Rules, Skills and repos 里「每次只读一个参考文件、先搜标题再读」改成「读任务需要的参考文件，不要一次全读」。
- 为何：用户 2026-11-29 裁定这类读法规定放宽成只写结果。项目规则参考文件里同类的分段读写法另行讨论，这次没动。
- 涉及：`SKILL.md`、`DEVLOG.md`；无 `##` 标题改名。

## 2026-11-29 15:35 +08
- 改了什么：`references/cross-reference.md` 的维护规则里，「改文件前先读关联记录」一条补了一句理由，写明它是特意写死的固定步骤。
- 为何：按新原则（默认不限制模型自主性）逐个检查个人技能时，用户 2026-11-29 裁定这条保留，属于「步骤特别确定」，要在旁边写明属于哪种例外。
- 涉及：`references/cross-reference.md`、`DEVLOG.md`；无 `##` 标题改动。

## 2026-11-29 15:07 +08
- 改了什么：删掉全局规则「做设计先问按哪套原则」（原来弹卡问用 frontend-design 还是 taste-skill）；两份自述文件的简介、功能条、怎么用表里对应的内容同步删去。设计类任务不再由本技能规定怎么选原则，改由品味技能按自己的描述自动挂载。
- 为何：用户 2026-11-29 裁定设计相关只保留品味技能，另外两套试过不好用并停用。
- 涉及：SKILL.md、README.md、README-EN.md、DEVLOG.md。

## 2026-11-29 15:00 +08
- 改了什么：`SKILL.md` § Updating skills 就地改写：agent 配置类仓库（skill 仓库、skills 总库、个人配置库）改完后，检查通过、隐私扫描干净、没有需要用户决定的内容时，agent 自己提交、合并、推送，事后告诉用户改了什么，拿不准才问；强推和改写历史不在许可内；其他仓库仍然先问；新建缺失的仓库仍然先问。§ Pull requests 表加一行对应，并在要点里加一条「事后一句话告知」，「其他」一行去掉 skill 修改。两份 README 同步。
- 为何：用户 2026-11-29 补充：agent 配置相关仓库的合并，没有需要用户决定的内容就直接合并，不必每次都问，拿不准才问。
- 涉及：`SKILL.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；`references/` 无引用这两处，不改；`kind.txt` 不变。

## 2026-11-29 12:00 +08
- 改了什么：新增 `references/requirements-interview.md`，写明「由 agent 主动发起的提问流程」：一说想法或要求就由 agent 自己开始提问；用 agent 对领域的了解带着你问；每轮把未定决策合成一批卡片，只问你的决策、技术细节自己定并记下，没有实质依据的选项不放；你延后的话题视为关闭；问到执行不用再猜为止，再用你的话复述等你纠正，你的最新说法为准。`SKILL.md` § Workflow 第一步就地改写并指向它，路由表加一行；两份 README 的功能介绍加一条；关联记录加一节。具体要问哪些话题由对应领域的 skill 提供（产品开发的话题在产品开发 skill 的起手文件）。
- 为何：用户 2026-11-29 理清工作流程 skill 与产品开发 skill 的边界：无论做产品还是别的事，都希望由模型主动发起提问流程来挖掘用户想要的具体内容，这一流程放在工作流程 skill 更合适；产品 skill 只留产品特有的话题。
- 涉及：`references/requirements-interview.md`（新）、`SKILL.md`、`README.md`、`README-EN.md`、`references/cross-reference.md`、`DEVLOG.md`（本条）；`qoder-spec.md`、`kind.txt` 不变。

## 2026-11-28 21:10 +08
- 改了什么：档位由七个改为六个，取消小重拆档：① `references/tier-models.md`：档位表删小重拆一行，「推荐①」列改为「起点建议」并改成当前取值；取值由「池内显示名或命令行引用」两种写法，改为统一对象，含 `model`、`run`（`agent` 应用直接用／`cli` 外部命令行，后者为备选路径）、`cli` 三个字段，一档只写一种方式、用不了就停下问用户、不自动切换；纯执行候选全用不了、升级兜底连续失败两轮，都停下交用户决定；删去「拆解档与执行档用不同模型家族」的建议；预检 C2、C4、新项目询问、档位数同步改为六档。② 写记忆、写 skill、写项目规则都由调度档（`host`）的模型承担，改动在 `SKILL.md`（Skill writer、Memory writer）、`references/project-rules.md`、`references/tier-models.md`（Not configured here）。③ 没有任务描述的独立活儿：用户仍会说明要求，宿主据此加提问判档，出卡跟用户确认后才开工；纯执行遇到要判断的事退回宿主；设计类任务里生成图归设计出图档，用代码还原和做 HTML 或其他设计页面归高级档，改动在 `references/chat-workflow.md`、`references/tier-models.md`。④ `qoder-spec.md` 把「命令行引用」一条改为按 `run` 字段区分 `agent` 与 `cli` 两种派发；`references/agent-shapes.md`、`references/cross-reference.md`、`references/project-without-board.md`、`SKILL.md` 路由表、`README.md`、`README-EN.md` 中的档位数、小重拆和相关描述同步。
- 为何：用户 2026-11-28 重配全部档位：Claude 模型已在应用模型池里，直接按池内名字用，外部命令行降为备选路径；主对话自己判档并先跟用户确认，小重拆没有用处；写记忆和 skill 统一用调度档模型；用户不要「不同家族」这类建议出现在配置里。配套的 `~/.qoder-cn/tier-models.json` 已按新写法改好。
- 涉及：`SKILL.md`、`qoder-spec.md`、`references/tier-models.md`、`references/chat-workflow.md`、`references/agent-shapes.md`、`references/cross-reference.md`、`references/project-without-board.md`、`references/project-rules.md`、`README.md`、`README-EN.md`、`DEVLOG.md`（本条）。

## 2026-11-28 20:25 +08
- 改了什么：`SKILL.md` 在 § Git workflow 与 § Pull requests 之间新增一节「Privacy in committed content」：机器本地值（带用户名的绝对路径、设备序列号、IP、账号或会话号、令牌、密钥、手机号、邮箱）不进入提交，改放 git 忽略的 `local.md` 并提交 `local.example.md` 占位模板；提交前扫描暂存区、推送前扫描未推送提交；已进入远程历史的值需用户批准才改写历史；密钥类文件不提交、取消跟踪并提出轮换。
- 为何：用户 2026-11-28 要求涉及隐私的问题由 agent 主动发现并给出方案，不再等用户提醒。这次发现的问题是：手机序列号与 adb 绝对路径已进入远程历史，`settings.json` 含明文密钥却被跟踪。
- 涉及：`SKILL.md`（新增一节）、`DEVLOG.md`（本条）。

## 2026-11-28 13:30 +08
- 改了什么：`SKILL.md` § Git workflow 第一条就地改写，取代 2026-11-26 的例外：不另开工作树，更不在项目文件夹外面建；派单前由宿主自己把项目文件夹切到任务分支，并核对任务引用的设计依据已在该分支上，不让对话去切分支或换地方干活；项目文件夹里有不是宿主做的未提交改动、或分支对不上时，宿主停下来问用户，不绕开；只有用户在该对话里同意才可开工作树，且只能开在项目文件夹里，合并后删掉。两份说明页 Git 条同步。
- 为何：用户 2026-11-28 批评任务 353 派发：项目目录有他人未提交改动时，宿主没问就自作主张在项目外建了工作树，并让对话去那里干活；用户定下：派对话之前就该切好分支，有改动先问用户，工作树不许建在项目以外。
- 涉及：`SKILL.md`、`README.md`、`README-EN.md`、`DEVLOG.md`（本条）；`references/` 里没有提到工作树，不改；`qoder-spec.md` 与 `references/cross-reference.md` 不改；kind.txt 不变。

## 2026-11-28 13:15 +08
- 改了什么：① `SKILL.md` 在「Asking the user」之前新增一节「Suspended content」：规则、章节或记忆条目被标成「不生效」后一律不再遵循，视同不存在，也不得拿它当拒绝、推迟或提问的理由；标记只能由用户说「生效」来解除，解除时删掉标记行；agent 不得自行加标或去标；节末登记当前被停用的项。② `qoder-spec.md` § Dispatch window 开头加「不生效」标记行，白天晚上的派发窗口（含领任务前查时钟）暂停，直到用户说恢复。
- 为何：用户 2026-11-28 要求先把白天晚上的派发窗口标为不生效，并立下约定：所有标了不生效的内容都不再遵循，直到标记去掉。
- 涉及：`SKILL.md`（新增一节）、`qoder-spec.md`（§ Dispatch window 标记行）、`DEVLOG.md`（本条）；`references/cross-reference.md` 无标题改名，不改；两份说明页暂不动；kind.txt 不变。

## 2026-11-27 14:34 +08
- 改了什么：① `SKILL.md` § Pull requests 的回调一条改写：任务台的 `task.accepted` 事件不论经可选的推送回调送达，还是经 `pull_events` / `stride watch` 拉取获得，被唤醒的 agent 都立即合并该合并请求，再按项目自己的派发步骤走；「没有项目过滤」一句收窄为推送回调可能不带项目过滤（`project_id` 为空属正常），先核对任务是否属于当前项目的做法不变。② 两份说明页「合并请求不在 GitHub 上审」一条同步：中文页把「含回调」改为验收事件可推送送达也可拉取获得，英文页改为任务台 `task.accepted` 事件经推送或拉取到达时合并，其余文字不动。③ `references/project-without-board.md` 一级标题由「Project work without the 任务台」改为「Project work without the task board」，正文不动。
- 为何：任务台 S1 上线了持久的任务事件流水，验收事件除了可选的推送回调，也能由 agent 拉取或用后台命令盯着获得；原文只写推送回调，会误导新接入的 agent。③ 是本次更新前跑全量检查时查出的必修项：英文文件的标题里夹了中文。
- 涉及：`SKILL.md`（§ Pull requests 回调一条）、`README.md`、`README-EN.md`（合并请求一条）、`references/project-without-board.md`（一级标题）、`DEVLOG.md`（本条）；关联记录按文件名和 `##` 小节登记，一级标题不在其中、也无被引小节改名，`references/cross-reference.md` 不改；档位表、模型取值与 kind.txt 不变。

## 2026-11-26 05:26 +08
- 改了什么：`qoder-spec.md` § Model selection 里「子代理钉模型」一条就地从「未验证（2026-11-25）」改为「已验证（2026-11-26）」：机制是 Qoder 主目录 `agents/` 下的用户级代理文件，frontmatter 写 `name`、`description` 和 `model: <池内显示名>`，新文件重启应用后注册；写明证据——探针 `tier-judge-probe.md`（`model: Qwen-4.0-Max`）重启后注册、成功拉起并应答，其子代理任务记录里的 `resolvedModel` 经 `getModels` 对应显示名 Qwen-4.0-Max，而发起它的对话跑的是 Qwen-3.8-Flash，说明钉模型生效、不继承宿主模型；记下 `tools` 字段的解析坑：电脑端 `tools: []` 和命令行文档里的流式数组写法 `tools: [Read]` 都会解析成空工具集、拉起被拒，省略 `tools` 一行才继承默认工具集，所以命令行文档的数组写法不要抄进本应用的用户级代理文件；由此 `references/tier-models.md` § Switching models 第二条途径在 Qoder 上可用，判断和并行小块两种用法派发步骤都可以用，整件任务仍走新对话；探针文件留在 `agents/` 当回归探针，等用户说删再删。
- 为何：宿主 2026-11-26 应用重启后端到端验证了探针，任务记录可查。证据里的本机绝对路径、会话号、任务号和模型的本机 UUID 属于机器本地值，不进提交内容，正文只写占位路径和显示名。
- 涉及：`qoder-spec.md`（§ Model selection 一条）、`DEVLOG.md`（本条）；两份说明页里提到「钉模型没验证前不可用」的是通用规则、不涉及 Qoder 的状态，不改；`references/cross-reference.md` 里 qoder-spec 一行已涵盖对 § Switching models 的引用，无标题增改，不改；kind.txt 不变。

## 2026-11-26 04:57 +08
- 改了什么：① `references/tier-models.md` § Switching models 第二条途径的主语放宽：判断用法仍由主对话发起；并行小块用法可由主对话发起，也可由跑任务的对话为自己任务里的小块发起，结果回到发起它的那个对话；文件互不重叠、不互等产出这个条件改按「发起对话的工作区」表述；补两句——某块失败在它所属档位计一轮、计入兜底（只写在这里，兜底小节本来就按档计数，不重复）；任务对话的批结果随它的报告交给宿主，开新对话仍只归宿主（第一条途径）。② `references/external-worker.md` § Scope 在「不启动其他 agent」后补唯一的常设例外：为自己任务的小块可跑一批子代理，一块一个，各用简报为该块档位指定的模型，前提是文件不重叠、不互等产出，只限子代理、绝不开新对话或新会话；§ Output 补一条：跑过的批要在报告里逐块写明档位和结果，失败也写。③ `references/agent-shapes.md`：对照表并行小块一行改为宿主或持有任务的角色都可发起（后者只为自己任务的小块），结果回到发起者、任务角色的结果随报告交给宿主；「只有宿主派活」一条补一句：持有任务的角色可做这类调用，建角色、开会话、对用户说话仍归宿主。④ `references/delegate-new-chat.md` 上一轮补的半句里「there」指代不清，改为写明主对话或任务对话为自己任务都可、按那一节的第二条途径。⑤ 两份说明页档位条换模型那句补：任务对话也可拆自己任务的小块并行、结果随报告交回，某块失败在所属档位计一轮兜底，开新对话只有主对话能做。关联记录补外部执行者守则对换模型小节的引用。
- 为何：用户 2026-11-26 两张卡的裁定：并行小块不只主对话能用，跑任务的对话也可为自己任务的小块开子代理批，但开新对话仍只归宿主；并行小块失败在它所属档位计一轮，同用两轮兜底计数。
- 涉及：`references/tier-models.md`（§ Switching models）、`references/external-worker.md`（§ Scope、§ Output）、`references/agent-shapes.md`（§ Translation、§ Who does what）、`references/delegate-new-chat.md`（开头）、`references/cross-reference.md`（external-worker 行组与 tier-models 行组各一行）、`README.md`、`README-EN.md`（档位条）、`DEVLOG.md`（本条）；`references/chat-workflow.md` 无矛盾不改；无被引标题改名；七键与 C1–C4 不变；kind.txt 不变。

## 2026-11-26 04:54 +08
- 改了什么：① `references/tier-models.md` § Switching models 第二条途径（钉模型子代理）分成两种用法：原有的短平快判断（一次调用一个答案），加上新的「并行小块」——从一件活里切出的几个小块作为一批并发跑，一块一个子代理，各钉所属档位的生效模型（纯执行块用纯执行值、高级块用高级值）；因为子代理和主对话共用同一工作区，宿主只在各块改的文件互不重叠、谁也不等谁的产出时才开这一批。第一条途径补半句「整件任务从不交给子代理」；可用性门槛不变，应用规范未记钉模型机制已验证之前，判断走新对话、也不跑并行批。② `references/agent-shapes.md` § Translation 原第二条途径一行改标「判断」，新增「并行小块」一行：角色式应用里是同一轮向所需档位的角色各发一次短调用、一块一个，结果回到调度；文件互不重叠的条件照样适用，除非该应用规范写明每个角色会话各自在一份独立文件副本上工作。③ `references/delegate-new-chat.md` 开头「执行者是新对话、从不是子代理」后补半句「只有从活儿里切出的小块才可以按那里的规则以子代理批跑」，免得和新用法打架；关联记录相应一行同步。④ 两份说明页档位条换模型那句补上并行小块用法、文件不重叠前提和「未验证不跑并行批」，并补「整件任务不交子代理」。
- 为何：用户 2026-11-26 裁定：子代理除短判断外，也可并发跑互不相干的小块，但绝不跑整件任务；执行子代理用所属档位的模型，钉模型机制与可用性门槛同判断用法。子代理共用主对话工作区，所以「互不相干」写成一句可检验的条件：文件不重叠、不互等产出。
- 涉及：`references/tier-models.md`（§ Switching models）、`references/agent-shapes.md`（§ Translation）、`references/delegate-new-chat.md`（开头）、`references/cross-reference.md`（delegate-new-chat 对 § Switching models 一行的说明）、`README.md`、`README-EN.md`（档位条）、`DEVLOG.md`（本条）；`references/chat-workflow.md` 已核对无矛盾（它的执行按任务走新对话，第 2 步的小重拆分诊仍属判断用法），不改；无被引标题改名；七键与 C1–C4 不变；kind.txt 不变。

## 2026-11-26 03:15 +08
- 改了什么：① 在项目文件夹里做的独立对话工作一律记进该项目的 `.tasks/`，不论项目在不在任务台上：编号用 `S1`、`S2`…，拆分任务仍用 `T1`、`T2`…，靠前缀区分、不加新列；`S` 条目的行和任务文件记做法、档位、任务备注和验收摘要，小重拆写的验收脚本放在旁边 `.tasks/<id>-check.<ext>`、同样锁定；条目随这件活自己的分支和合并请求合入，分支命名照 Git 流程不变。项目之外的独立对话工作只留在对话里，小重拆写的脚本随会话产出走。`references/chat-workflow.md` § Steps 第 3 步照此改写，§ Which flow 补「没有任务台时任务在仓库 `.tasks/`」；`references/project-without-board.md` 开头补一句、§ Task store 补编号说明和「独立对话条目」一段，判定表里「有工具没登记」那格改为由拆分任务落在哪里记下用户的选择，冲突条件从「`.stride/` 与 `.tasks/` 并存」收窄为「项目在任务台上而 `.tasks/` 里有 `T` 行」，`S` 行可与任务台并存；`SKILL.md` 路由表无任务台那行补上独立对话条目。② `references/agent-shapes.md` 补一句：角色式应用怎么处理无关输入由各应用规范写明。③ 两份说明页工作流程条三处新内容末尾补上指向 `references/chat-workflow.md`、`references/agent-shapes.md`、`references/project-without-board.md` 的指针（照档位条、外部派单条的既有写法），并补 `S` 编号一句；关联记录补两个新文件之间的互相引用，说明页引用行注明为末尾指针。
- 为何：用户 2026-11-26 对上一轮五个待定点的裁定：项目里的一切都进 `.tasks/`（编号办法交落笔者定），项目外只留对话；有工具没登记出卡问一次、项目生效值不同各建角色、`.tasks/` 用英文值三点维持原样；角色式的无关输入交各应用规范，采纳。另有宿主查出的不一致：关联记录写着两份说明页引用三个新文件，说明页里却没有指针。
- 涉及：`references/chat-workflow.md`（§ Which flow、§ Steps 第 3 步）、`references/project-without-board.md`（开头、§ Detecting the board、§ Task store）、`references/agent-shapes.md`（开头规范依赖句）、`SKILL.md`（§ Rules, Skills and repos 路由表一行）、`README.md`、`README-EN.md`（工作流程条）、`references/cross-reference.md`、`DEVLOG.md`（本条）；无被引标题改名；七键与 C1–C4 不变；kind.txt 不变。

## 2026-11-26 03:02 +08
- 改了什么：① 新增 `references/project-without-board.md`，写没有任务台时项目工作的降级路径：按「本次能否用上任务台工具」×「项目是否已在任务台上」四格判定（都有走原流程；有工具没登记出卡问一次放任务台还是放仓库；登记了却连不上停下报告；都没有走本文件；仓库里 `.stride/` 与 `.tasks/` 并存算冲突，停下报告）；任务清单放项目仓库 `.tasks/`（`index.md` 一行一个任务：编号、标题、档位标记、状态、分支、检查脚本；`<id>.md` 放交接单、任务备注、派单记录和验收摘要），同 `.stride/` 一样留在主干，拆分落成一个合并请求，此后每次改动随该任务自己的分支合入；领取改为宿主按顺序取下一条待办，任务台验收改为脚本检查通过再加用户对话里认可，没有回调、认可后直接合并，证据不上传、在对话里展示并摘要进任务文件，反馈记进任务文件；档位、判档、派发前四项检查、按档计数兜底、设计不兜底、一任务一对话（或一角色会话）、Git 流程、提交标题带任务号、锁定脚本与累积回归一概不变。② 新增 `references/agent-shapes.md`，写对话式与角色式两种应用共用同一套七档：直接对接人的角色就是调度档；其余每个角色承担一个档位，职责＝该档职责、模型＝所服务项目该档的生效值、参与项目由调度指定，同档可并行多个角色；项目生效值不同就各建角色；建角色、改派、重钉模型都算一次派发，先跑四项检查；角色模型建时定死，换值靠新角色。附对照表：主对话→调度角色，新对话重派→该档角色的新会话或新角色，钉模型子代理→向该档角色问一次短问题，兜底→新的兜底角色会话，出图修改→出图角色保留原生成会话，新开对话告知→新建或指派角色告知。只有调度派活、计轮次、记派单、做验收记账、对用户说话和出卡；其他角色做完或停下上报，守外部执行者守则的范围与输出两节；记忆由高级档角色在调度交接后写、调度告知，skill 与规则落笔者不变。应用属于哪种形态、怎么建角色钉模型写在各应用自己的规范里，规范未记为已验证前不跑角色模式。③ `SKILL.md`：§ Workflow 开头补一句「两条流程在对话式应用里由对话承载、在角色式应用里由角色承载」并指向新文件；第 2 步补「没有任务台时任务放仓库」指针；路由表补两行，Layout 补两个文件名。`references/tier-models.md` § Switching models 末尾补一句角色式应用由角色承载两条途径。④ 两份说明页工作流程条补两种形态与无任务台路径；关联记录新增两个文件的行组，并补它们对档位规则、项目规则实践节和外部执行者守则的引用。
- 为何：用户 2026-11-26 把这两项的设计交给落笔者自定、用户审阅可推翻；角色式的依据是用户的原话：「对话式的就是［某款对话式应用］这种，可以无限建对话；角色式的 agent 是按角色拆分，每个角色给予职责和参与的项目，一般会有一个直接跟人对接的角色，它根据需求创建或指定需要的角色参与项目，每个角色会指定模型。」（应用名按共用文件不写具体应用名的规则隐去。）
- 涉及：`references/project-without-board.md`（新增）、`references/agent-shapes.md`（新增）、`SKILL.md`（§ Workflow 开头与第 2 步、§ Rules, Skills and repos 路由表、§ Layout）、`references/tier-models.md`（§ Switching models）、`references/cross-reference.md`、`README.md`、`README-EN.md`（工作流程条）、`DEVLOG.md`（本条）；无被引标题改名；七键与 C1–C4 不变；kind.txt 不变。

## 2026-11-26 02:49 +08
- 改了什么：① 工作流程分成两条、共用七个档位：需求真要先对齐、拆分的是项目工作，照旧走七步和任务台；能直接在对话里做的请求（在项目文件夹里外都算）是独立对话工作；拿不准属于哪条，只问一句——能不能作为一个任务、一次验收定论做完。`SKILL.md` § Workflow 开头改为两条流程的路由句，七步本身不动；路由表与 Layout 补新文件。② 新增 `references/chat-workflow.md`，写独立对话工作四步：宿主先按可验收性自判档位（不问、不出卡）；只有拿不准怎么做或归哪档时，才按换模型途径（新会话，或该应用已验证的钉模型子代理）转给小重拆档模型定做法和档位，定为纯执行的连同可锁定的验收脚本一起写；宿主把做法、档位和脚本记进任务备注，执行照此进行，备注和脚本都没定的判断停下上报；验收是有脚本就跑脚本、再加用户在对话里认可，合并走非项目那一行。档位配置、换模型、合并、提问卡片只给指针不重述。③ `references/tier-models.md`：「哪档适用」的独立活儿一条改为分层规则（宿主优先、拿不准转小重拆，纯执行结果带小重拆写的验收脚本）；小重拆档职责栏补上这项分诊职责；兜底小节独立活儿一段补一个分句——分诊写了脚本的，失败轮次按脚本判、同看板任务，没有脚本的仍按用户口头判失败计；「不在此配置」交互一条的档位来源改指分层规则和新文件。④ 两份说明页工作流程条补两条流程与共用档位，档位条补「拿不准才转小重拆、纯执行连脚本一起写、此后按脚本判」；关联记录新增新文件的行组，并补它对档位规则文件三个小节的引用。
- 为何：用户 2026-11-26 在当天档位提交之后的重构裁定：项目工作与独立对话工作分开，七档配置两边共用；独立对话工作「分层：宿主优先，拿不准才转」，小重拆定为纯执行时「连验收脚本一起写」，让两轮兜底计数有客观依据。
- 涉及：`SKILL.md`（§ Workflow 开头、§ Rules, Skills and repos 路由表、§ Layout）、`references/chat-workflow.md`（新增）、`references/tier-models.md`（§ Tier set 表小重拆行与「哪档适用」「不在此配置」、§ Fallback）、`references/cross-reference.md`、`README.md`、`README-EN.md`（工作流程条、档位条）、`DEVLOG.md`（本条）；无被引标题改名；七键与 C1–C4 不变；kind.txt 不变。

## 2026-11-26 02:36 +08
- 改了什么：把本任务里共用的那部分落到主干。① `SKILL.md` § Workflow 第 7 步「合并」补归档一步：合并之后，由主对话把执行该任务的对话归档；各应用怎么归档写在当前应用的专属规范里，共用正文不点名工具或应用。② 两份 README 的七步流程（功能介绍的端到端条与怎么用表的「从零开始」行）在「合并」后补一句：主对话随后归档执行该任务的对话；今天另一对话改过的档位条与 Git 条未动。③ 清理已退役的 `bot-workflow` 引用：`AGENTS.md`「不重复任务台流程与舰队 Git」一条保留任务台排除，后半改为「Git 与合并请求规范就是本 skill 自己的（`SKILL.md` § Git workflow、§ Pull requests）」；`SKILL.md` 描述末句删去「not bot-workflow」，其余描述与触发词不动。
- 为何：2026-11-26 交办：任务对话是用完即弃的执行者，任务在任务台到达终态、合并请求合并后，主对话归档该对话。同一改动先在应用基分支上完成并验收；共用内容按分支规则另经主干切出的分支进主干，应用专属的归档调用（工具、资源与操作名、会话 id 来源）只留在应用基分支的专属规范里，主干不建该文件。`bot-workflow` 已不存在，它原先指向的 Git 与合并请求规范现由本 skill 持有。
- 涉及：`SKILL.md`（描述、§ Workflow 第 7 步）、`README.md`、`README-EN.md`、`AGENTS.md`、`DEVLOG.md`（本条）；无被引标题改名，`references/cross-reference.md` 不改；kind.txt 不变。

## 2026-11-26 02:20 +08
- 改了什么：`SKILL.md` § Git workflow 第一条在原句上补例外：默认仍是只在一个项目文件夹里工作、不为任务或对话另开文件夹或 `git worktree`；只有派单时另一个对话或会话正占着该检出做自己的分支，宿主才为任务分支临时开一个专用 `git worktree`，不去切走那个检出；执行者只在这个工作树里干活，原检出不动，合并后由宿主 `git worktree remove` 删掉。两份说明页 Git 条里「不另开工作树」一句同步补上这个例外。
- 为何：用户 2026-11-26 裁定。起因是当天实际撞上的并行检出冲突：本话题派单时，共用检出被另一对话切到了它自己的任务分支，原规则下只能抢分支或停工。
- 涉及：`SKILL.md`（§ Git workflow 第一条）、`README.md`、`README-EN.md`（Git 条）、`DEVLOG.md`（本条）；无被引标题改名，`references/cross-reference.md` 不改；kind.txt 不变。

## 2026-11-26 02:17 +08
- 改了什么：`references/tier-models.md` 几处。① 「哪档适用」补一条：没有任务描述的活儿（独立对话、未标档的请求）由宿主自己按可验收性定档——对错能由锁定的验收脚本客观判定的归纯执行，需要判断、审美、还原或在几种可行方案间取舍的归高级；宿主自判，不问用户、不出卡。② 兜底小节补一条：没有验收脚本的独立活儿，用户在对话里口头判一次失败就在当前所跑档位计一轮，同档两轮即按同一条新会话重派路径升级兜底，同样先分代码／环境／规格三类、只有代码类计数；重派简报以用户判的两次失败（用户的原话和每轮做了什么）代替脚本输出；设计出图仍不兜底。③ 「不在此配置」清单里「交互工作不分档、执行算高级、验收是用户」一句与①矛盾，改为：交互与独立工作的验收仍是用户，档位由宿主按可验收性判定，用户口头判的失败计入兜底次数。④ 档位表职责栏最小改字：高级、纯执行两行补「或宿主按可验收性判为该档的活儿」，升级兜底一行改为「同一模型两轮失败（验收不过或用户口头判失败）后重派」，表结构不动；文件开头索引表兜底行同步改为「两轮失败（验收不过，或用户口头判失败）」。⑤ 两份说明页档位条在原有句子里补同样事实：独立活儿由宿主按可验收性自判档位、用户口头判失败计轮、重派简报改带用户判的两次失败。
- 为何：用户 2026-11-26 两条裁定（「按可验收性判定」宿主自判不出卡；「你口头判失败即计数」），以及由此带出的一处自洽修正；重派简报内容与职责栏改字两点由宿主定（用户仍可推翻）。
- 涉及：`references/tier-models.md`（§ Tier set 表与清单、§ Fallback、开头索引表）、`README.md`、`README-EN.md`（档位条）、`DEVLOG.md`（本条）；无被引标题改名，`references/cross-reference.md` 不改；七键与 C1–C4 不变；kind.txt 不变。

## 2026-11-26 02:15 +08
- 改了什么：① `SKILL.md` § Workflow 第 7 步「合并」补归档一步：合并之后，由主对话把执行该任务的对话归档；各应用怎么归档写在当前应用的专属规范里，共用正文不点名工具或应用。② `qoder-spec.md` § Stride tasks 第 4 步新增归档一条：任务的合并请求合并后，主对话用 `manage_app_setting` → `invoke chat.sessions/archive` 归档该任务对话，传入 `create_chat_session` 为它返回的 `sessionId`；只接受本地会话目录里的会话 id（`list_chat_sessions` 列出的那种），归档不是永久删除；合并仍只指向 `SKILL.md` § Pull requests。③ 同节第 3、4 步删去复述任务台看板流程的内容（任务对话从执行到提交全程负责、执行者协议、两轮失败与设计类不兜底的细节、看板写入分工、等 `task.accepted` 回调、合并后回第 1 步取下一条），改为指向 `stride-workbench` 执行者协议、看板流程与判断上报链的指针，只留 Qoder 专属部分：同一任务的后续消息发到同一会话、兜底重派按第 2 步开新对话并用兜底档模型、主对话借 supervise 回调盯到回合结束并自行核验。④ 两份 README 的七步流程（功能介绍的端到端条与怎么用表的「从零开始」行）在「合并」后补一句：主对话随后归档执行该任务的对话。⑤ 清理已退役的 `bot-workflow` 引用：`AGENTS.md`「不重复任务台流程（`stride-workbench`）与舰队 Git（`bot-workflow`）」一条保留任务台排除，后半改为「Git 与合并请求规范就是本 skill 自己的（`SKILL.md` § Git workflow、§ Pull requests）」；`SKILL.md` 描述末句「Not stride-workbench, not bot-workflow.」删去「not bot-workflow」，描述其余部分与触发词不动。
- 为何：2026-11-26 交办：任务对话是用完即弃的执行者，任务在任务台到达终态、合并请求合并后，主对话归档该对话；归档能力已于 2026-11-26 在当前应用上实测可用（不是永久删除）。看板流程归 `stride-workbench` 的派发参考，应用专属规范只写本应用独有的做法，不再复述。`bot-workflow` 已不存在，它原先指向的 Git 与合并请求规范现由本 skill 持有，不应再让 agent 去别处找。
- 涉及：`SKILL.md`、`qoder-spec.md`、`README.md`、`README-EN.md`、`AGENTS.md`、`DEVLOG.md`（本条）；无文件增删、无被引标题改名，`references/cross-reference.md` 里 `qoder-spec.md` 的引用行所列小节仍全部被引用，无需改；kind.txt 不变。应用专属规范只在应用基分支上，第一次所用的检出停在主干、没有该文件，所以本次在从基分支切出的检出里完成。

## 2026-11-25 19:05 +08
- 改了什么：终审收编。① 兜底节开头定稿为用户原裁定：纯执行和高级档都是两次验收不过就触发兜底，按档各计，纯执行改标高级后在高级档重新计两次，只有代码类失败计数。② 调度档推荐语理顺：Sonnet 5.5 是评审认定判断力最强的模型，须在当前应用池里，没有就由用户在卡上选、agent 不替换。③ 新开对话告知段末句改写：只能预填的应用，对话在用户发送后才开始，发送是应用流程的一步，不是在等批准。④ 换模型小节补：子代理能否、如何钉模型由各应用规范写明，规范记为已验证之前，第二条途径在该应用不可用，判断也走新对话；Qoder 专属规范记录现状——意图机制是 Qoder 主目录 `agents/` 下注明模型的用户级代理文件，探针文件已放、须保留供验证，注册待重启后复测，当前实测为会话内不可见，期间高级档判断走新对话。⑤ 全仓自洽修正：无关输入节「打开只预填、从不发送」与 Qoder 程序化建对话矛盾，改为只在该应用只能预填时才请用户发送；派新对话文件开头「子代理不能换模型」与换模型小节矛盾，改为执行者一律是新对话、不用子代理，并把「用户建对话、选模型、发送」限定在只能预填的应用；记忆落笔者去掉写死在共用正文里的某应用模型名，改指生效的高级档；成本政策里千问真空期「旗舰额度会话顶替 max 档」是旧档名、且等于规则改档位值，改为推荐、上卡经用户选定才生效；两份说明页「同步到默认分支」改为同步到所停分支（主干或基线分支），七步流程补「逐个领取」一步，档位条补按档各计与子代理途径的可用前提，英文说明页同步条移到与中文同一位置；关联记录补上新增引用；本日志 18:31 与 18:20 两条之间补空行。⑥ 成本政策整条删除「千问联动」（含⑤里刚改写的千问真空期推荐）：用户 2026-11-25 裁定该条从未由用户决定，源头是 11-24 会话把记忆条目误当裁定吸收；成本政策其余条目不动。
- 为何：今天十几轮改动叠在一个工作区，其中兜底计数句、调度推荐语残句、预填发送句与网页开发 skill 的定稿还原整节由调度对话越档手写，现由落笔档按行文规范收编；并按用户要求对全仓做最后一遍自洽审。
- 涉及：`references/tier-models.md`（档位表调度行、§ Fallback、§ Switching models）、`qoder-spec.md`（§ Model selection 补子代理一条）、`SKILL.md`（§ Unrelated input、§ Memory updates）、`references/delegate-new-chat.md`（开头、§ Agent-specific procedure）、`references/external-cli-dispatch.md`（§ Cost policy）、`references/cross-reference.md`、`README.md`、`README-EN.md`、`DEVLOG.md`（本条）；无文件增删、无被引标题改名；kind.txt 不变。

## 2026-11-25 18:44 +08
- 改了什么：① 出图不存在兜底：删去「出图两次不过就出卡问换哪个出图模型」整段，改为一句——设计类任务永不走兜底，迭代就是用户在同一出图会话里批注、按批注直接改，换不换出图模型只有用户能主动提出、不是规则触发的动作；档位表里设计出图与升级兜底两行的职责句同步补明；额度用尽小节里出图那半句改为「等重置，换模型或通道只在用户主动提出时」。② 额度用尽先分流：能直接充值的通道（Claude Code 走的按次预扣费通道、Cursor 预付额度）告诉用户由用户充值、充完续接原会话；只能等重置的通道才走原有的「五小时内等待续跑、超五小时三选一卡」。③ 新开对话两条：与当前对话无关的输入一律新开对话、不塞进现有对话（原「先弹卡问要不要重开」收窄为只在拿不准有没有联系时弹卡）；任何情况下新开对话都一句话告知用户在哪开、给哪个任务、用什么模型，只告知不等回执；外部命令行开新会话这件事本身也记进派单日志并告知。④ 验收与维护实践补两条：客观可测但反复失败源于实现难度（非脚本问题）的纯执行任务，可直接改标高级档处理、不必等满两轮，并告诉用户改标原因；编译／测试验证由独立新会话执行（干净上下文、与被验证的实现会话分开），主对话只收结果。⑤ 档位规则新增「换模型」小节：合法途径只有两条——开新对话重派（兜底、换档，成建制任务都走这条），或开指定模型的子代理（短平快的判断活儿）；工作流程第 3 步给指针。⑥ 工作流程共享部分新增「遇到需要判断的事」：纯执行对话遇到主观判断或交接未定的事停下上报、不猜，由主对话用高级档接手；调度遇到判断密集的问题不硬猜，先以子代理或新对话请高级档判，仍拿不准或涉及用户的偏好裁定才出卡问用户，顺序写死；第 4 步执行者停下上报一句指向此处；Qoder 专属规范里原有的实例句改为指针（原句把主对话标成「高级」，与调度档不符，一并改正）。
- 为何：用户 2026-11-25 晚间六条新裁定：出图失败是反馈循环不是模型问题；能充值的通道不该干等；新开对话必须让用户知情；两个缺口（可测但难的提前上调、隔离验证）按推荐成文；子代理成为第二条换模型途径；判断上报链从 Qoder 专属规范升到共享层。
- 涉及：`references/tier-models.md`（档位表两行、§ Fallback、新增 § Switching models 及索引行）、`references/external-cli-dispatch.md`（§ Codex CLI › Quota exhausted、§ Worker context 同话题一条）、`SKILL.md`（§ Workflow 第 3、4 步与新段、§ Unrelated input）、`references/project-rules.md`（§ 12 补两条）、`qoder-spec.md`（派发步骤 3）、`README.md`、`README-EN.md`（功能介绍工作流程条、维护实践条、档位条、外部命令行条、对话纪律条，常见改动档位行补换模型途径）、`references/cross-reference.md`（档位规则不再引用额度卡、补引项目规则实践节；新增对 § Switching models、§ Unrelated input、§ Workflow 判断段的引用）、`DEVLOG.md`（本条）；无文件增删、无被引标题改名；kind.txt 不变。

## 2026-11-25 18:31 +08
- 改了什么：落笔模型定稿并成文——记忆条目由高级档模型写（Qoder 即 Qwen-4.0-Max，flash 级不许写；原话纠正类可由当次对话引用原话落笔）；项目规则与 skill 文件由 Claude 家顶档走 claude 命令行落笔，检查门照跑、用户批准才生效；档位规则"不进配置"清单同步改为指向这三条。
- 为何：用户 2026-11-25 在重选卡上亲裁三题。
- 涉及：`SKILL.md`（§ Memory updates、§ Updating skills 各补一条）、`references/tier-models.md`、`references/project-rules.md`（新增 § 8.5）、`DEVLOG.md`（本条）；README 的 Rule/Skill 创建条已含"先分类等确认"，落笔模型属细则不另列。

## 2026-11-25 18:20 +08
- 改了什么：① 更正主干内容归属——项目的 `.stride/` 任务记录留在主干、正常跟踪；算用户自己配置的只是规则文字（按 agent 的段落、任务台流程细节），归基线分支（2026-11-25 澄清：用户说的「Stride 算我方配置」指规则文字，不指记录目录）。② `references/project-rules.md` 新增 § Acceptance and maintenance practices 八条：脚本只读+空实现自测、失败分三类且只有代码类计入兜底、回归套件累积合并前全跑、交互设计五批结单、重拆冻结已验收并出对比确认、记忆带范围日期且引用要写明、派单记录模型轮数兜底按月调档。③ `references/tier-models.md` 兜底小节的失败分流指针从任务台插件改指本节（任务台只管看板用法，实践规矩归工作流程）。④ `SKILL.md` § Git workflow 补分支保护机器检查一条（主干拒配置路径、基线非合并提交只配置路径、任务分支基点校验、PR 目标白名单、落后只报告），检查本身落在各项目 CI 与平台设置。⑤ 成本政策删除 2026-11-22 的预付款用途分配（审核档撤销后无归属；总则「只花在定向难题上」保留，未新增任何报账要求）。⑥ 全局档位表（仓库外，宿主目录）填入调度=Qwen-3.8-Flash，共七键齐全。
- 为何：用户对终核报告的七条答复：调度取值亲选 flash、`.stride` 留主干的澄清、七美元分配作废、验收维护实践归工作流程、机器检查成文。
- 涉及：`SKILL.md`、`references/project-rules.md`、`references/tier-models.md`、`references/external-cli-dispatch.md`、`README.md`、`README-EN.md`（功能介绍补维护实践与分支保护、更正主干归属句）、`DEVLOG.md`（本条）；cross-reference 无需改行（project-rules 与 tier-models 均为整文件引用，新增小节被覆盖）。

## 2026-11-25 18:10 +08
- 改了什么：① `references/tier-models.md`：拆解、小重拆、升级兜底三档推荐①写成「走 `claude` 命令行」形态，设计出图推荐①写成 codex 模型列表原样的 `gpt-6.2-sol`；高级档职责注记补「只有高级档换成不能读图的模型时，还原才需要单拆一档」；「哪档适用」补设计类任务内的分工——只有出图归设计出图档，批注改图留在原出图会话，还原、改还原代码与落到设备按任务的执行标记走高级或纯执行；§ Host 补「下一次开主对话时改正」与不设预检的理由（对话无法可靠判断自己跑在哪个模型上，硬查只会误报）；§ Fallback 补重派简报内容：交接单、两轮失败记录与验收输出、改动，不带旧对话。② `references/external-cli-dispatch.md`：机械步骤脚本化一条补「模型不手动重试失败的脚本；只是优先，不做校验」；§ Worker context 补：守则须在确认本 skill 已同步后再指向，按命令行给读取权限（Claude Code `--add-dir`；Codex 写入沙箱只限写不限读；Cursor 带 `--yolo` 可读绝对路径）；不得让执行者读整份 `SKILL.md`、应用 spec 或派单说明本身（宿主规则，读了会诱发它自己派单）；必读表补「验收取证」一行；记忆摘录只带事实，执行者需要的规则应搬进对应 skill，只在记忆里的标出待搬，不每次贴进简报。③ `references/external-worker.md`：补「不能问用户，宿主读你的输出」；简报带交接单时连同其开头的执行者规则一起遵守；项目守则里的项目事实、代码与发布规则照做，宿主专属部分跳过；核实不了的标「未核实」。④ 两份 README 档位条与外部命令行条补同样事实；`references/cross-reference.md` 外部派单行组补对 `SKILL.md` § Start of conversation 与 `stride-workbench` § Handoff and checks 的新引用。
- 为何：用户要求终核：通读当天全部外部 claude 会话的完整回答原文，找回宿主转述时截断丢掉的限定条件。以上各点出自当时 claude 的判断（外部执行者该不该带记忆与 skill、设计与交互要不要设档、调度要不要设档、首轮流程评审），用户未否决，其中守则单独成文、报告用中文、画像摘录可转发、自动记忆关、「定稿忠实还原」这类规程搬进 skill 由用户明确同意；用户否决或未选定的（调度取 Qwen-4.0-Max、审核档与跨厂商复核、项目守则加宿主专属标注一行、首次理解错需求就提前升级）未写入。
- 涉及：`references/tier-models.md`、`references/external-cli-dispatch.md`、`references/external-worker.md`、`README.md`、`README-EN.md`、`references/cross-reference.md`、`DEVLOG.md`（本条）；无文件增删、无被引标题改名；kind.txt 不变。

## 2026-11-25 17:59 +08
- 改了什么：① `references/external-cli-dispatch.md` § Worker context 新增「同一话题不切换对话」：同一话题的后续调用一律续接原会话（Claude Code `--resume <会话号>`，`--continue` 仅在该目录无其它运行时用；Codex `codex exec resume --last`；Cursor `--resume`／`--continue`，首次用前对照 `--help` 核实），只有话题结束、换话题或兜底换模型才开新会话；一个话题的结论在一个会话里一次成文，不拆到多个会话再拼；派单日志记会话号。原「每轮简报都附先前裁定清单、因为每次调用都从零开始」改写为「只投喂会话缺的」：续接时只发新消息和此后的新裁定，新会话才给完整简报（守则指针、必读、摘录、相关裁定编号清单），用户原话胜过宿主转述，有争议时让执行者读原始记录。§ Dispatch choices 末句改为同话题续接沿用三选、新话题新会话才重问；「role」改称 tier。§ Claude Code CLI 补两条：首次调用加 `--output-format json` 取会话号供续接；Claude Code 自带自动记忆保持关闭（用户裁定「关」），派单前确认，开着就报告并先问再改。② `references/external-worker.md` 开头改为：守则在新会话首行指向；宿主对同一话题续接同一会话，会话内先前裁定仍有效、后说的赢，守则不必重复；报告不讲文件名一句补「除非问的是存哪」。③ `references/tier-models.md`：调度档推荐①由「Qwen 4 Max」改回评审原定 Sonnet 5.5（判断力最强、不用 flash 档），池里没有就由用户在卡上选、agent 不替换；§ Values 新增「每个值都是用户亲选」——评审建议、旧稿、推荐①都不算用户批准；§ Layering 补「档位配置各应用特有」：各应用各存全局表与项目覆盖、只填自家池名、互不读取，键集合共用、值不共用；C1 缺键补齐改为走新项目问询第 2–4 步（先枚举池、问外部订阅，再出前三推荐卡）。④ `SKILL.md` § Language 补「讲内容不报文件名，只有讲存哪才提位置」；§ Git workflow 补项目主干纯净一条：只拉主干、agent 未配置的人拿到干净项目，主干只放项目文件与所有 agent 都能用的内容，主干项目守则只留不分 agent 的项目事实（含触发开场同步那句），按 agent 的段落与 Stride 内容算用户自己的配置放基线分支，基线落后正常、切任务分支前先合主干。⑤ 两份 README 功能条同步以上事实（Git 条、档位条、外部命令行条、语言条）；`references/cross-reference.md` 补 § Git workflow 对 § Branch discipline、§ Worker context 对 tier-models § Fallback 的引用。
- 为何：用户 2026-11-25 指示：外部 agent 调用规则加一条同话题不切换对话；并要求不依赖任何摘要、通读当天整场原始对话后对照修订。通读发现以下用户亲口定过、仓库却没写或写反的点：讲内容不许罗列文件名（用户当场纠正、宿主答应收进语言规范但未落）；「stride 内容算我方配置」与主干纯净立论（只在指针里带过，指过去的规范只管 skill 不管项目仓库）；「全局没有的先查可用模型、问外部订阅、再给前三推荐」（C1 只走了出卡一步）；「有一些为什么你都没问我就自己决定了」（档位值不许替用户填）；「模型档位配置是每个 agent 特有」与用户选的 A 方案（档名统一、值各家）；「之前调度怎么定义你就来个 max」（用户否了 Qwen-4.0-Max 当调度，此后未再选定）；Claude Code 自动记忆「关」。
- 涉及：`references/external-cli-dispatch.md`、`references/external-worker.md`、`references/tier-models.md`、`SKILL.md`、`README.md`、`README-EN.md`、`references/cross-reference.md`、`DEVLOG.md`（本条，并原地改 16:47 条「为何」里与新守则矛盾的「每次都是全新会话」）；无文件增删、无被引标题改名；kind.txt 不变。

## 2026-11-25 16:47 +08
- 改了什么：① 新建 `references/tier-models.md`：七档表（`host` 调度／`decompose` 拆解／`rework` 小重拆／`advanced` 高级／`pure` 纯执行／`design` 设计出图／`fallback` 升级兜底，各一句职责与推荐①）。调度＝主对话自身模型（派活、失败归因、判断该不该问用户、匹配历史记忆、触发重拆），只填当前应用池内显示名、不许命令行引用，开对话时选定、跑着的对话不换，与配置不一致提醒一次不拦截，云端／看板自动建的主对话由建会话方按它设模型，不设专门预检；拆解含验收脚本设计；高级含设计还原与改还原代码，职责注记该模型须能读图（不校验）；设计出图＝首版出图与批注改图（改图续接同一出图会话），触发判据为任务明写出图需求或看板标设计类。不进配置的只剩命令行运行的思考档与转发方式（照问）、记忆与规则落笔；交互类不设档（执行＝高级，验收＝人）。推荐拆解档与高级／纯执行取不同模型家族，不做校验。取值两种形态——池内显示名，或命令行引用 `{ "cli": …, "model": … }`；`pure` 是唯一可列表的键，按用户排序取第一个当前可用的、不比价。分层＝全局表⊕项目覆盖（只存差异、列表整体替换、缺覆盖按全局不问、全局缺键停下补齐不猜）；新项目问询（首次建 `<agent>/main` 时问「按全局吗」，否则枚举池→问外部订阅仅作参考→七题一卡逐档三选一附理由，可沿用推荐①，只落差异）；派发前校验 C1–C4（键集合、值有效且调度只能是显示名、覆盖只存差异、名字真实且无禁止模式，调度只查池内名）；升级兜底＝同一模型两次验收不过就开新对话换兜底模型重派，旧对话号记进任务笔记，重派简报要求新模型先解释前两次为何失败，升级前先按 `stride-workbench` 分代码／环境／规格失败；兜底不适用于出图：两次不过出卡问用户换哪个出图模型，codex 额度三选一卡对出图也不适用（等重置或用用户指定的出图通道）。② 新建 `references/external-worker.md` 外部执行者守则：只在指定分支提交不合并；没定的停下报告；结论出自本次亲读原件、状态断言出自本次亲跑检查；不写任何记忆（含自带命令行的）、不改 skill／规则／全局配置、不碰任务台、不拉起其它代理，简报点名的除外；项目守则里宿主专属的回复规则跳过；提交内容无机器值与密钥；报告用中文、讲内容不讲文件名。③ `references/external-cli-dispatch.md`：§ Dispatch choices 补半句——档位配置已定模型的岗位，模型项视为已定，思考档与转发方式照问；§ Branch discipline 补一条机械步骤优先固定脚本（开任务对话、切分支、提合并请求、无冲突合并），脚本失败或遇冲突才交主对话；新增 § Worker context（简报首行按绝对路径指向守则、派单日志记本 skill 提交号；按活儿类型的必读清单；记忆只以 2–5 条中性带日期的摘录进简报、与仓库文件冲突以文件为准、画像摘录可转发；每轮附先前裁定编号清单；回复由宿主读，看板、记忆与对用户的输出归宿主）；§ Codex CLI 额度三选一卡注明不适用于出图。④ `SKILL.md` § Workflow 第 3 步指针列出七键；§ Git workflow「检出停在 `<agent>/main`」补半句：首次建基础分支触发档位问询；§ Layout 的 `references/` 补两个新文件名。⑤ `qoder-spec.md` § Model selection 重写为 Qoder 实例：全局 `~/.qoder-cn/tier-models.json`、项目覆盖 `.qoder-customize/tier-models.json` 只存差异在 `qoder/main`、调度按池内显示名、池＝`getModels` 内置＋自定义显示名、显示名解析成 `modelKey`、命令行形态的值（含 codex 出图）走对应外部命令行并按 § Worker context 写简报；删去「缺文件就问」旧句；派发步骤 3 的「两轮检查失败由主对话接手」补明为换 `fallback` 模型开新对话（设计类除外）。
- 为何：用户工作流程评审会（2026-11-25，多轮辩论后的最终结论）定稿的档位→模型配置机制与外部执行者守则：Claude 系模型只走 Claude Code 命令行一条通道；把关由任务模型自查＋用户终验，不进档位；升级兜底一律换模型重派新对话，不做中途换模型；纯执行由用户自己挑选排序，不比价；外部执行者守则独立成文、新会话的简报只给必读与记忆摘录（同话题续接原会话见 17:59 条）；Cursor 侧本轮不做。
- 涉及：`references/tier-models.md`（新）、`references/external-worker.md`（新）、`references/external-cli-dispatch.md`、`SKILL.md`、`qoder-spec.md`、`references/cross-reference.md`（新增 tier-models.md 与 external-worker.md 行组，external-cli-dispatch 与 qoder-spec 的引用行补新小节）、`README.md`、`README-EN.md`（功能介绍的档位条与外部命令行条改写，工作流程的「审核」一步改称「验收」与 `SKILL.md` 第 6 步一致，常见改动补外部执行者守则一行；安装无变化）、`DEVLOG.md`（本条）；kind.txt 不变。

## 2026-11-25 16:09 +08
- 改了什么：① `references/external-cli-dispatch.md` 新增 § Branch discipline：派单前宿主对话在目标项目里从最新 `<agent>/main`（先确认已含 `origin/main`）切出任务分支，提示词写明分支名与限制（只在该分支提交、不合并、不推主干或 `<agent>/main`），验收后由宿主对话自己合并。② `SKILL.md` § Git workflow 补两条：新任务从更新后的基线分支另开分支，用户明确指示时一个任务分支可续载其他任务的后续批次（保留原名），任务分支上每条提交标题带各自任务号；辅助分支命名 `<agent>/task-<task id>-trunk-<hash4>`（摘取回主干）与 `sync/<agent>-main-trunk-<id>`（主干同步回基线）。③ `qoder-spec.md` 修正过时句：任务分支从 `qoder/main` 切出、带有 `tier-models.json`，只有从 `main` 切出的摘取分支缺它。④ `references/delegate-new-chat.md` Steps › Finish 的「提交推送先问」限定为 skill 仓库改动，项目任务提交与验收后合并按 § Pull requests 由 agent 自己合并。⑤ `AGENTS.md` 项目仓库条改为与 `SKILL.md` § Projects 一致：中文 README.md＋英文 README-EN.md 双向跳转＋中文 DEVLOG.md，删去「不加英文 README」。
- 为何：用户的工作流程评审会（2026-11-25）最终结论：把已在实践中执行但未成文的分支纪律写进规则、修正过时与互相矛盾的表述；README 对照与关联记录同步是 check-skill 门要求。
- 涉及：`references/external-cli-dispatch.md`、`SKILL.md`、`qoder-spec.md`、`references/delegate-new-chat.md`、`AGENTS.md`、`README.md`、`README-EN.md`（功能介绍的 Git 条与外部命令行条补同样事实；安装／怎么用／常见改动无变化未改）、`references/cross-reference.md`（无文件或被引标题增删改名；仅在 external-cli-dispatch.md 与 delegate-new-chat.md 的 Cites 行补上新引用的 `SKILL.md` 小节）、`DEVLOG.md`（本条）。辅助分支命名取自评审结论给的项目仓库实例，本 skill 仓库历史里无此类分支，未能在此核对；kind.txt 不变。

## 2026-11-25 06:25 +08
- 改了什么：`references/external-cli-dispatch.md` § Proxy env 节首新增默认规则：三个外部命令行联网默认走系统代理，除非用户明说直连；原有「保留宿主注入的代理环境变量」「代理应用本身必须开着」两条细则顺延其下。
- 为何：用户 2026-11-25 指示：使用这些网络要默认使用系统代理。
- 涉及：`references/external-cli-dispatch.md`、`DEVLOG.md`（本条）；无文件/被引标题增删，cross-reference 不变；README 功能条已概述代理保留，默认走系统代理属同一节细则不另列，无需改；kind.txt 不变。

## 2026-11-25 06:18 +08
- 改了什么：`references/external-cli-dispatch.md` § Model choice 扩为 § Dispatch choices — required ask：用户要求用 Cursor／Claude Code／Codex 命令行时，启动前一卡问齐三件事（已说定的不再问）——① 模型（列全可选，实时枚举）；② 思考档位（Cursor 编在模型键的 `-thinking-high`/`-high` 变体；Codex `-c model_reasoning_effort`，实测其 config.toml 默认 high；Claude Code `--effort low|medium|high|xhigh|max`，实测 --help）；③ 转发方式（原文转发：只把要转发的问题原样发过去；优化后转发：先理解再重写成简洁易懂的指令，不罗嗦，省磨损和输入费，要求与约束一条不丢、不加范围）。三项选择记入派单日志；续跑同会话不重新触发。文内 model-ask 措辞统一为 required-ask；两份 README 功能条与怎么用表同步（并补额度用尽规则概述）。
- 为何：用户 2026-11-25 指示：跑各家 agent cli 除了问模型还要问思考档位、问原文转发还是优化后转发；并澄清范围是用户要求用这些命令行的场景，不是任务台派单。
- 涉及：`references/external-cli-dispatch.md`、`README.md`、`README-EN.md`、`DEVLOG.md`（本条）；被引标题 § Model choice 改名，已 grep 全舰队与记忆无 § 级引用，cross-reference 按整文件记无需改；kind.txt 不变。

## 2026-11-25 03:30 +08
- 改了什么：`references/external-cli-dispatch.md` § Codex CLI 新增「额度用尽」条：运行因用量/额度上限停下时先读命令行提示的额度恢复时间——5 小时内：记下时间告知用户，等到点后用 `codex exec resume --last …` 续跑同一会话，不废弃任务、不另开新会话，该等待是计划内暂停、看门狗不按卡住探测；超过 5 小时：不干等，弹卡问用户三选一（改派 Cursor CLI／改派 Claude Code CLI／当前 agent 对话自己做完），改派其他命令行走新派单的模型必问规则。
- 为何：用户 2026-11-25 指示：codex 额度用尽了按照提示的时间之后再继续；补充：提示时间大于 5 小时再问我用 cursor 还是 claudecode 还是直接当前 agent 对话完成。
- 涉及：`references/external-cli-dispatch.md`、`DEVLOG.md`（本条）；无文件/被引标题增删，cross-reference 不变；README 功能条为概述不逐条列规则，无需改；kind.txt 不变。

## 2026-11-24 14:08 +08
- 改了什么：agent 面向文件标题与正文英文化（仅语言转换，零语义／规则改动，文件名不改）。`references/cross-reference.md` 标题「# 关联记录 / Cross-reference map」改为「# Cross-reference map」，表头「范围」译 Scope，行内 整篇／模板／指针 译 Whole file／Templates／Pointer，中文说明句译英文，被引用的中文 README 章节名加「」引号保留以便引用仍可解析；`references/project-rules.md` 的 读法 译 how-to-read（line）、验收单元 译 acceptance unit，禁止 作为关键词加反引号保留；`references/delegate-new-chat.md` 的 任务台 作为口头专名加「」引号、纯执行 作为档位令牌加反引号保留。引号内触发语、模板令牌（执行档位：纯执行 等）与样例模板内引用的外部中文章节名按规范原样保留。
- 为何：用户要求全舰队 agent 面向文件标题与正文英文化。
- 涉及：`references/cross-reference.md`、`references/project-rules.md`、`references/delegate-new-chat.md`、`DEVLOG.md`（本条）。`qoder-spec.md` 的同类修复在 qoder/main 侧另走分支 PR；README 两文件为人用页面不动；SKILL.md 标题本已英文未动；kind.txt 不变。

## 2026-11-24 14:02 +08
- 改了什么：`references/external-cli-dispatch.md` 新增 § Progress watchdog：外部命令行派单运行期间每半小时主动查一次进度；连续运行半小时未完成、无回调无通知就主动探一次（日志 mtime、进程是否还在、预期副作用是否出现），防进程被静默杀掉；静默日志不等于死亡，探明卡住走代理诊断。记忆条目整条撤销前的有效事实并入本文件：Claude Code 节补通道禁探测规则（用户配置的通道禁探针/压测/身份检测，403 报告由用户选），Codex 节补计费通道（用户的 OpenAI/ChatGPT auth），§ Cost policy 补订阅全貌（Premium $30/月、约 2026-12 退订、周池 4× Plus、$12 信用分配计划、千问真空期联动）。两份 README 功能条同步看门狗。
- 为何：用户 2026-11-24：流程进了工作流记忆就不用留了；跑命令行用别家 API 都可能被静默杀掉，必须每半小时查一次进度，半小时没做完没回调没通知就主动查。
- 涉及：`references/external-cli-dispatch.md`、`README.md`、`README-EN.md`、`DEVLOG.md`（本条）；记忆侧 reference-cursor-cli／reference-codex-cli／feedback-claude-code-proxy 三条目删除、索引与交叉链接改指本文件（config 仓库）；cross-reference 无文件/被引标题增删，不变；kind.txt 不变。

## 2026-11-24 13:52 +08
- 改了什么：`qoder-spec.md` § External CLI dispatch 收缩为指针＋Qoder 专属细节：三个命令行的完整派单流程（触发词、命令、模型必问、代理处理、成本策略）已迁到主干共享文件 `references/external-cli-dispatch.md`（PR #25），spec 只留「Qoder 向 shell 会话注入 `HTTP_PROXY`/`HTTPS_PROXY`（回环认证代理），外部命令行派单必须保留、npm/gradle/node-test 运行清除」这一宿主专属事实。`references/cross-reference.md` qoder-spec 行组 Cites 加共享文件指针。
- 为何：用户 2026-11-24 指示把三个命令行派单流程迁进本 skill 共享部分（选定共享参考文件落点），共享迁移合入后按「不复述」规矩把 spec 侧收缩为指针。
- 涉及：`qoder-spec.md`、`references/cross-reference.md`、`DEVLOG.md`（本条）；README 对为人用页面不描述 spec 细节，无需改；kind.txt 不变。

## 2026-11-24 13:41 +08
- 改了什么：新增共享参考文件 `references/external-cli-dispatch.md`：Cursor／Claude Code／Codex 三个外部命令行的派单流程从 qoder-spec.md（Qoder 基分支）迁到主干，所有代理共用；合并记忆中未迁的实测细节——Cursor 每次派单带 `--yolo`、多行提示词在首个换行处被静默截断（单行提示词＋指令文件＋`.ps1` 包装）、会话真实模型验证；Codex「用codex」触发词、`exec resume --last -i` 续跑（不认 `-s`/`-C`/`-m`，用 `-c` 覆盖）、Gradle 构建/测试检查必须 `-s danger-full-access`＋`--rerun-tasks`（`--add-dir` 两种路径形式实测无效）；代理环境变量保留与「代理应用本身必须开着」的诊断步骤写成宿主无关表述。未点名模型必须先弹卡列全部选项的规则随迁。SKILL.md 加路由行与 Layout 行；cross-reference.md 加新文件行组；两份 README 简介、功能条、怎么用表、常见改动表同步。
- 为何：用户 2026-11-24 指示把跑 codex、cursor、claudecode 的流程都迁进本 skill，选定落点为共享参考文件；配套给 jeffrey-agent-check-skill 的命名禁令加「外部命令行派单目标」豁免（另仓库分支）。qoder-spec 侧收缩为指针＋Qoder 注入代理细节，在 qoder/main 侧另走分支 PR。
- 涉及：`references/external-cli-dispatch.md`（新）、`SKILL.md`、`references/cross-reference.md`、`README.md`、`README-EN.md`、`DEVLOG.md`（本条）；kind.txt 不变。

## 2026-11-24 08:53 +08
- 改了什么：`qoder-spec.md` § External CLI dispatch 标题扩为 (Cursor, Claude Code, Codex)；新增 Codex 通道（`codex exec -s workspace-write -C <项目> "<prompt>"`，0.170.0 实测；必须保留 Qoder 注入的代理变量否则重连失败；出图走内置图像工具；模型目录 `codex debug models`、`-m` 传 slug）；Claude 补 `--model` 别名说明；新增「模型必问」规则：凡 CLI 派单用户未点名模型，启动前必须问题卡询问且列全可用选项（Cursor `agent models`／Codex `codex debug models`／Claude `--help` 别名＋全名），不许静默用默认。
- 为何：用户 2026-11-24 指示「以后所有使用 cli 调用其他 agent，如果没有说模型，都必须询问使用什么模型，询问需要把可用的选项都列出来」；Codex 通道与代理坑为 2026-11-23 任务 339 派单实测所得。
- 涉及：`qoder-spec.md`、`DEVLOG.md`。cross-reference 只按整文件记 qoder-spec，章节标题变化无需改；README 职责未变不同步；kind.txt 不变。

## 2026-11-22 23:35 +08
- 改了什么：`qoder-spec.md` 新增 § External CLI dispatch (Cursor and Claude Code)：固化两条触发语——「使用 cursor 跑 <模型> 执行 <任务>」走 Cursor CLI（`%LOCALAPPDATA%\cursor-agent\agent.cmd -p --trust … --model <key>`，cwd 设到目标项目；模型键先 `agent models` 查不许猜；未登录跑 `agent login` 只请用户点浏览器授权），「用 claude」走 Claude Code CLI（`claude -p`，npm 全局）。附 Cursor Premium 费用纪律：周池只烧 Grok/Composer 且每周清零、$12 第三方信用只用于定向硬会话不跑量。两条流程当日在本机实测通过（Cursor 已登录、composer-2.5 一次性执行 OK；claude 2.1.330 端到端 OK）。
- 为何：用户 2026-11-22 指示：能固定的流程固定进工作流程，此内容属当前 agent 专属；用户说触发语时代理直接执行，用户本人从不手敲命令。
- 涉及：`qoder-spec.md`、`DEVLOG.md`。README 为人用页面、skill 职责未变不同步；无 references／scripts／examples 增删，cross-reference 不变；kind.txt 不变。

## 2026-11-22 14:57 +08
- 改了什么：新增全局规则 § Installing external skills and plugins：安装任何外部 skill 或插件时，首次安装先查当前 Agent 怎么适配（读本应用规范、验证安装真的可用），把验证过的适配与安装流程写进记忆（一项一条）；之后安装同一项直接按记忆里的流程，不再重查，除非用户反馈有问题；反馈有问题就重新查适配，新流程安装成功后才更新对应记忆条目。两份 README 的简介、功能条、怎么用表、常见改动表同步。
- 为何：用户 2026-11-22 指示：所有外部 skill／插件安装时都要查一遍当前 agent 怎么适配并写进记忆，后续按记忆流程安装，反馈有问题再查、新流程安装成功后更新记忆。规则本体是持久行为指令，按记录边界规则进本 skill；记忆里存的是每个外部项的具体安装流程，安装时逐条写入。
- 涉及：`SKILL.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；无 references／scripts／examples 文件或标题增删，cross-reference 不变；kind.txt 不变。

## 2026-11-22 14:04 +08
- 改了什么：新增全局规则 § Design work：任务涉及页面／网站／界面的视觉设计（新建、重设计、换风格、观感评审）时，动手设计前先弹提问卡片问用户按哪个设计 skill 的原则执行——`frontend-design`（从题材长出独特身份，判断力主导）或 `taste-skill`（design-taste-frontend 流水线：发牌定令牌、一套系统、浏览器检查收尾）；项目 AGENTS.md 已写明用哪个、用户在需求里点名或本对话已选过即为准，不再问；整个任务只按选中的一套原则，不混用。两份 README 的简介、功能条、怎么用表、常见改动表同步。
- 为何：用户 2026-11-22 对比 frontend-design 与 taste-skill 原文后指示：安装 taste-skill，并在工作流程 skill 里加上做设计时询问按哪个 skill 的原则执行；随后补充：项目 AGENTS.md 已写明用哪个就不用问。两套原则在动效与版式自由度上直接冲突，必须先选边再动手。
- 涉及：`SKILL.md`、`README.md`、`README-EN.md`、`DEVLOG.md`；无 references／scripts／examples 文件或标题增删，cross-reference 不变；kind.txt 不变。

## 2026-11-22 01:10 +08
- 改了什么：`references/rule-vs-skill.md` 整文件并入检查技能 `references/content-boundaries.md`（决策标准表、启发式、两条核心判断、分类确认流程、规则创建流程 A–F、应用专属内容存放指针、归属判断五条测试＋试金石＋行动），本仓删除该文件。指针全部改指边界文件对应节：`SKILL.md` § Rules, Skills and repos 正文与路由行、§ Agent-specific spec index 归属判断指针、§ Layout 参考清单；`references/project-rules.md` 四处（分类前置门、多步工作流行、创建步骤第 1 步、模板表）；`references/delegate-new-chat.md` § Agent-specific procedure 存放规则指针；两份 README 功能条；`references/cross-reference.md` 删原文件组、project-rules 与 delegate-new-chat 组的被引/引用行改指边界文件。
- 为何：用户 2026-11-22：「有边界文件就不需要 rule vs skill 了吧，都写到一起就好了」——分类与归属判断本就是边界问题，单一文件承载，避免两处维护。
- 涉及：删除 `references/rule-vs-skill.md`；`SKILL.md`、`references/project-rules.md`、`references/delegate-new-chat.md`、`references/cross-reference.md`、两份 README、`DEVLOG.md`。检查技能侧吸收与配套另记。本会话改动仍在 cursor/main 检出工作树，推送时按应用归属落分支。

## 2026-11-22 01:03 +08
- 改了什么：跨 skill 复述清成指针。§ Rules, Skills and repos 分类段与 § Agent-specific spec index 归属段只留触发句＋指向边界文件；§ Git workflow 基分支条的存放句改指 check skill rule-norms § Which home；`references/project-rules.md` §1.0 分支存放段改双指针（归属家＋机制家）。
- 为何：用户 2026-11-22：不同 skill 里不要有同样的内容和同类内容；复述非必要不要复述；涉及对应 skill 的内容对话里会挂上该 skill，复述大多数情况下毫无意义。
- 涉及：`SKILL.md`、`references/project-rules.md`、`DEVLOG.md`；同步 main 与各代理基分支。check skill 侧同轮另记。

## 2026-11-22 00:50 +08
- 改了什么：`references/rule-vs-skill.md` § Decision criteria 就地补「技能还是规则模糊时的核心判断」两条（2026-11-22）：一看归属积累——该主题是否已有技能且里面已有很多条，有则就地迭代该技能，不另立平行规则；二看可步骤化——内容能否写成一步一步的执行步骤，能则技能（流程），不能、只是声明式约束则规则。
- 为何：用户审定记录边界草案时给出这两条核心判据。正典落在本文件（Rule vs Skill 决策标准的法定归属），检查技能 content-boundaries.md 只留指针。
- 涉及：`references/rule-vs-skill.md`、`DEVLOG.md`；无文件/标题增删，cross-reference 不变；README 只述「先分类再创建」不列判据明细，无需改。注意：本会话改动暂存在 cursor/main 检出的工作树（并行会话切换了分支），推送时按应用归属落到 qoder/main。

## 2026-11-22 00:44 +08
- 改了什么：三处纠正。§ Pull requests 撤掉两句长期偏好复述（合并内容逐条讲、已确认不再问），改指偏好页与 § Asking the user，只留机制；表里项目任务的合并方向从「进 main」纠正为「先合当前代理基分支、主干再经 cherry-pick 收 squash」，与 § Git workflow 对齐。§ Unrelated input 改为：跟本对话没有联系的新消息直接弹卡问要不要重开对话、由用户选，选了才按当前代理开对话规程预填；有联系继续本对话，拿不准按没有联系弹卡。两份 README 对应功能条同步。
- 为何：用户 2026-11-22：那两句更像记忆（偏好）不像 skill 机制；无关消息要的就是直接弹卡让用户选要不要重开；工作分支必须先合基分支再操作主干，主干上不应有任何专属文件。
- 涉及：`SKILL.md`、两份 README、`DEVLOG.md`；同步 main 与各代理基分支。另一会话的未提交改动原样保留、未随本次提交。

## 2026-11-22 00:22 +08
- 改了什么：删 qoder-spec 派发链第 5 步「Base branch」（Git 管理机制共用工作流已写清楚，各代理仅命名不同，spec 不再带名复述）；该步承载的「首回合同步快进基分支」细节通用化移入 `SKILL.md` § Start of conversation：同步按检出所停分支快进（主干或当前代理基分支，后者是项目／skill 仓的正常状态）、不在未提交改动或任务工作分支上快进、HEAD 校验改比对 origin／所停分支。
- 为何：用户 2026-11-22：qoder-spec 第 5 步没必要，删；怎么管 Git 直接在工作流程里就能写清楚，只有各 agent 命名不一样其他都一样。
- 涉及：`SKILL.md`、`DEVLOG.md`、`qoder-spec.md`（qoder/main）；同步 main 与各代理基分支。另一会话的未提交改动原样保留、未随本次提交。

## 2026-11-22 00:06 +08
- 改了什么：`references/rule-vs-skill.md` § Judging agent-specific content 三处澄清占位边界：共用判定补「`<agent>` 式占位（各应用填自己的名字）」；试金石从「完全不替换」改「除把占位填成自己的名字与路径外无需替换」；归属测试第 1 条明确算点名的是具体实例，占位形态本身是共用词汇。
- 为何：用户 2026-11-22 纠正暴露根因：旧试金石「原样照做、不替换任何内容」会把占位形态的共用机制判成专属，导致上一轮过度收敛。
- 涉及：`references/rule-vs-skill.md`、`DEVLOG.md`；同步 main 与各代理基分支。另一会话的未提交改动原样保留、未随本次提交。

## 2026-11-22 00:02 +08
- 改了什么：纠正上一轮过度收敛。分支机制本身是共用规则（用 `<agent>` 占位即可不带应用名写清楚），写回共用 homes：`SKILL.md` § Git workflow 恢复基分支机制条目（检出停基分支、不直接改主干／基分支、任务分支命名与合并请求方向、主干经 cherry-pick 收 squash、合并后回基分支并合入主干、trunk→基分支合并 --no-commit 恢复自有路径），补 `<hash4>` 定义、基分支只载自有文件、skill／plugin 仓同分支集；删上一轮「只标明存在」引言句。`references/project-rules.md` §1.0 分支存放段的机制指针改指 § Git workflow（共用规则、占位表述）；`references/rule-vs-skill.md` 归属测试第 1 条恢复 `<agent>/main` 占位示例。qoder-spec 第 5 步指针改指 § Git workflow。具体应用名与一致性条款仍保持删除。
- 为何：用户 2026-11-22 纠正：Git 机制不用写进 agent 特定内容，可以不带 agent 名写清楚规则；存放规范同理。上一轮把机制整体推去特定内容属过度收敛。
- 涉及：`SKILL.md`、`references/project-rules.md`、`references/rule-vs-skill.md`、`DEVLOG.md`、`qoder-spec.md`（qoder/main）。同一纠正同步 main 与各代理基分支。另一会话的未提交改动原样保留、未随本次提交。

## 2026-11-21 23:55 +08
- 改了什么：`SKILL.md` § Asking the user 就地补两条：提问卡必须自带上下文（主题＋一句背景＋问题本体，用户冷读卡，禁止裸问「用哪个机制？」；原只存于记忆 feedback-question-card-context，按「规则进 skill 不靠记忆」收编后删除该记忆条目）；不让用户重复（提问前先查本对话与记忆档案 user-decision-language-profile，已答过的不再问，开放决策合并成一轮卡片，只问真正归用户且未定的）。§ Memory updates 就地补一条：自动维护用户档案——用户级记忆新建 user-decision-language-profile（决策倾向＋语言体系的活档案），对话每出现新信号当回合就地更新并通告，不等用户开口；关于用户的事实进档案，agent 行为规则进对应 skill。另清除本文件第 3 行残留的孤立合并冲突标记 `<<<<<<< HEAD`（只有开头行，无配对，已随上次提交入库）。
- 为何：用户 2026-11-21：「通过记忆记住我的决策倾向、语言体系，每次检测到有可更新的就要更新进去，沟通要高效不要一个问题让我反复重复」。
- 涉及：`SKILL.md`、`DEVLOG.md`；用户级记忆（档案新建、索引更新、question-card-context 条目删除）；check skill `references/preferences.md` 工作风格节同步（该仓另记）。无文件/标题增删，cross-reference 不变。

## 2026-11-21 23:43 +08
- 改了什么：收敛代理基分支机制的越权写入。删除 `references/agent-branches.md`（分支表、工作分支命名、cherry-pick 传播、一致性条款，含具体应用名）；`SKILL.md` § Git workflow 恢复基分支机制引入前的原条目，只在引言加一句「存在 agent 特定内容」的标明（指向 `references/project-rules.md` §1.0 与 § Agent-specific spec index）；删 agent-branches 路由行与 Layout 行；spec 索引行改「当前代理基分支」无名字表述。`references/project-rules.md` §1.0 分支存放段去掉 `<agent>/main` 字面与 agent-branches 指针，改为「分支机制属 agent 特定内容，由当前代理的规格与项目自身规则承载」；`references/rule-vs-skill.md` 归属测试第 1 条去掉 `/main` 字面；`references/cross-reference.md` 旧分支名 `agent/<agent>`、`agent/qoder` 改通用表述。两份代理专属 spec 开头删去「本文件在哪个分支」的自我介绍句（专属文件不写分支位置，存放规范由 spec 索引承载）；qoder-spec 第 5 步对已删 agent-branches 的引用改指 project-rules §1.0。任务台 stride-workbench 共用 dispatch 流程经查无具体应用名，未改。
- 为何：用户 2026-11-21 直接指示：skill 全文禁止具体 agent 应用名（check skill `skill-authoring.md` § Agent-app names）；skill 对 agent 特定内容只承载「存放规范＋存在性标明」，具体内容由模型自己去当前代理的规格与项目规则里找；已有规范 homes 原地迭代，不新建重复文件；补充指示：agent 专属内容的文件不需要写文件在哪个分支。
- 涉及：`SKILL.md`、`references/project-rules.md`、`references/rule-vs-skill.md`、`references/cross-reference.md`、`DEVLOG.md`、`cursor-spec.md`（cursor/main）、`qoder-spec.md`（qoder/main）；删除 `references/agent-branches.md`。同一收敛同步 main 与各代理基分支。另一会话的未提交改动（提问卡上下文、档案自动维护）原样保留、未随本次提交。

## 2026-11-21 22:20 +08
- 改了什么：新增「自动判断内容归属」规则。`SKILL.md` § Agent-specific spec index 补一段：读或应用项目与 skill 内容时，自动把每段分为共用／本应用／其他应用，只应用共用＋本应用部分；路由行补归属判断意图。`references/rule-vs-skill.md` 新增 § Judging agent-specific content：五条归属测试（点名该应用、只有该应用能执行、放在该应用的法定归属处、携带只有该应用懂的标识值、指定模型相关的一律算——模型名/键、档位→模型映射、选模型规则、模型配置都归其所指应用），共用判定（应用无关措辞＋共用归属处＋任何应用可照做），拿不准时的试金石（别的应用能否原样照做），以及按判断行动（只应用共用＋本应用、新专属内容写进该应用归属处、发现错放报告并归位、分类真模糊时问用户）。判断标准由 agent 拟定，第五条按用户核对意见补入。
- 为何：用户 2026-11-21：工作流程里还要写需要让模型自动判断项目里和 skill 里属于当前 agent 的内容，判断标准先由 agent 拟定、写完核对；核对时补「指定模型相关的都算」。
- 涉及：`SKILL.md`、`references/rule-vs-skill.md`、`references/cross-reference.md`、两份 README（功能条与常见改动行）、`DEVLOG.md`。

## 2026-11-21 22:05 +08
- 改了什么：`qoder-spec.md` 成为 Qoder 派发执行细节的唯一承载（stride-workbench dispatch.md 对应正文已删）：§ Stride tasks 补看板流程指针；档位行位置由「描述第一行」修正为「最后一行」（与任务台规则一致）；补「交接单缺失由主对话先写」与看板写入分工（勾选、产出、结论归主对话；全部检查通过且无需判断时任务对话可自行提交）。§ Model selection 首次缺配置的提问卡补「列出当前可选模型、写入文件并提交 Git、之后直接读文件」。§ Opening and watching 补派发后一句话告知（任务、模型、sessionId）。
- 为何：用户 2026-11-21：怎么开对话、档位标记、模型选择、监测这些执行细节全部都是当前 agent 专属内容；共用部分只留概念与指针。
- 涉及：`qoder-spec.md`、`references/cross-reference.md`（Cites 行补看板流程指针）、`DEVLOG.md`；main 分支与 stride-workbench 另行提交。

## 2026-11-21 21:45 +08
- 改了什么：任务派发的执行细节全部定为应用专属内容，收进各应用分支的 spec 文件。共用部分：`references/delegate-new-chat.md` § Stride tasks: one chat per task 只留概念（一任务一对话、主对话领任务管看板写入、任务对话管执行检查提交、反馈回同一对话）＋指向当前应用 spec 的指针；`SKILL.md` 工作流程第 3 步明确开对话、档位标记、模型选择、监测连同领取时机与派发链都读应用 spec。`agent/qoder` 分支 `qoder-spec.md` 承载 Qoder 全部执行细节：派发链四步（档位标记读描述最后一行——修正原文「第一行」与任务台规则的矛盾、交接单前置、标记提示词、监测验证后等验收回调）、模型选择（`.qoder-customize/tier-models.json` 只放显示名、首次缺配置用提问卡列出可选模型问用户再写文件提交、getModels 解析 modelKey、工作区 UUID）、内置会话工具开对话与 supervise 监测。`agent/cursor` 分支 `cursor-spec.md` 补 Stride 任务链条（档位标记、交接单前置、标记提示词经 -PromptFile、-Tier 选模型、监测验证、任务对话归属），开头过时的 `/stride-dispatch` 命令指针改为指向看板流程与本 spec。
- 为何：用户 2026-11-21 三轮收敛：模型选择写到工作流程 skill；stride-workbench 的 dispatch 只写从任务台抓任务执行的看板流程；怎么开对话、档位标记、模型选择、监测这些执行细节全部都是当前 agent 专属内容。
- 涉及：`SKILL.md`、`references/delegate-new-chat.md`、`references/cross-reference.md`、两份 README（功能条与常见改动行）、`DEVLOG.md`；`agent/qoder` 分支 `qoder-spec.md`、`agent/cursor` 分支 `cursor-spec.md`。stride-workbench 侧 dispatch.md 删执行细节正文、只留看板流程与指针（该仓另行提交）。

## 2026-11-21 15:10 +08
- 改了什么：`references/project-rules.md` §1.1.1 新增「skill 已覆盖的内容不复述」原则：项目 AGENTS.md 只留项目专属与对 skill 规则的覆盖；skill 已有且无覆盖的删正文留指针；拿不准是否算覆盖时先问用户。
- 为何：用户 2026-11-21：「skill 里已有的且项目不需要覆盖的内容 AGENTS.md 还需要吗？」——不需要；「不确定要不要覆盖 skill 说法的可以提问」。起因是 AgentWorkbench AGENTS.md 全文审计瘦身（该仓另行提交）。
- 涉及：`references/project-rules.md`、`DEVLOG.md`；无文件/标题增删，cross-reference 无需改；README 对无项目规则细节表述，无需改。

## 2026-11-21 14:30 +08
- 改了什么：派发规则专属化。`SKILL.md` 删去「派发窗口」整节，工作流程第 3 步与 `references/delegate-new-chat.md` § Stride tasks 改为通用指针（派发链、领取时机、档位模型选择属应用专属，读当前应用的 spec；共用派发流程指 `stride-workbench` `references/dispatch.md`）；spec 索引行补分支位置。新建 `agent/qoder` 分支，根目录 `qoder-spec.md` 承载：派发窗口（agent 独立任务仅 22:00–08:00 派发；白天默认只派需用户完成、辅助或审核的任务；登录/授权只让用户做那一步，其余 agent 完成）、Stride 派发链四步、档位模型选择（`.qoder-customize/tier-models.json` 显示名经 getModels 解析 modelKey，机器本地键不进 Git）、内置会话工具开对话与 supervise 监测。`references/rule-vs-skill.md` § Where agent-specific content lives 的归属表移交 `jeffrey-agent-check-skill` `references/rule-norms.md` § Which home，本处只留指针。
- 为何：用户 2026-11-21：派发窗口写进工作流程；需人完成/辅助/审核的任务可白天派发；白天默认只派非 agent 独立完成的任务；登录授权后的事不整段交给用户；派发与模型选择相关内容属 Qoder 专属；归属规范归 check skill。
- 涉及：`SKILL.md`、`references/delegate-new-chat.md`、`references/rule-vs-skill.md`、`references/cross-reference.md`、两份 README、`DEVLOG.md`（本文件按新规范转中文并补记）；`agent/qoder` 分支 `qoder-spec.md`、`references/cross-reference.md`。main 与 agent/qoder 提交暂留本地待推。

## 2026-11-21 13:50 +08
- 改了什么：`SKILL.md` 新增「派发窗口」章节（工作流程第 3 步引用）：agent 能独立完成并通过的任务仅 22:00–08:00 派发；需用户完成、辅助或审核的任务白天也可派；在途任务照常收尾；建任务与记决策随时可以。`references/delegate-new-chat.md` 领任务第 1 步加时间窗检查。
- 为何：用户 2026-11-21：夜间派发规则写进工作流程，需人参与或审核的任务可白天派发。
- 涉及：`SKILL.md`、`references/delegate-new-chat.md`、`references/cross-reference.md`、两份 README；已推送（`94f5500`，含同日白天默认与最小人工步骤扩展）。

## 2026-11-20

- `SKILL.md` 新增 `## Research and evidence` 全局规则：任何调研或查证任务，无论内容类型（视频、文档、代码仓库等），结论必须来自 agent 亲自读过/看过的原文，并给出出处（文件与行、文档章节、时间戳）。第三方测评、评估、转述只作为找原文的线索，不作证据。原文拿不到就明说，并把结论标注为未验证，不以第三方说法顶替。由同日 SDK 反馈（读代码，不读测评）推广到所有调研。两份 README 同步（简介、功能条、怎么用行、常见改动行）。

## 2026-11-19

- 配套形态落地：新增 `kind.txt`（`演进`）与 `references/cross-reference.md`，Layout 表登记两者。两份 README 重写为现行必备形态（简介 → 安装 Agent 提示词 → 功能介绍 → 怎么用 → 常见改动）；旧 Install paths / Layout 块并入安装注记与面向 agent 的 Layout 表；早期 DEVLOG 条目中的具体应用名通用化。同日早些时候引入的飞书 Review 机制（review 页、`tag.txt`、`/skill-review` 行、`scripts/open-review.ps1`）随 #17 退役——规范移居 `jeffrey-agent-check-skill`，本仓不再保留任何相关文件。

- skill 分支规则去重：`references/rule-vs-skill.md` § Where agent-specific content lives 只保留分类答案（共用 skill 的专属部分放该 skill 仓库的应用分支，根目录一个 `<agent>-spec.md`），分支命名、`SKILL.md` 索引规则、更新时一致性检查指向 `jeffrey-agent-check-skill` `skill-authoring.md` § Agent-specific spec file（每次更新 skill 先对照当前应用的 spec；通用修复进默认分支，仅当前应用需要的修复进 `agent/<agent>` 分支的 `<agent>-spec.md`）。skill 相关细节只留在 `jeffrey-agent-check-skill`。

## 2026-11-17

- `## Pull requests` 非项目工作条就地改写：合并请求内容在对话里逐条告知，不报数量、不让用户去看 PR（用户不读 PR）。用户已在对话确认过的内容（如卡片答案）不再问、直接合并，事后一两句话报告；再问一遍被明确定为错误。表格行、README.md 与 README.zh.md 同步。

- 应用专属的开新对话流程移出本 skill。`scripts/open-new-chat.ps1` 与 `scripts/watch-new-chat.ps1` 从本仓删除：开对话与监测是单个应用专属，移居该应用的 `<agent>-spec.md`（本 skill 仓库该应用分支，两个脚本同分支；默认分支无 `scripts/`），默认分支只在 `references/delegate-new-chat.md` § Agent-specific procedure 保留契约（每对话只开一次；用户创建对话并确认后才交接与监测；按 opening time 找对话；转录安静属正常；粘贴文件兜底）。Steps 2–5 与 Stride 任务第 2 步相应重排。新增 `references/rule-vs-skill.md` § Where agent-specific content lives：共用部分只放所有应用都读的内容（skills、plugins、`AGENTS.md`）；每个应用一个配置仓库（无分支）；多应用共用 skill 的专属部分放该 skill 仓库应用分支的 `<agent>-spec.md`，由该应用的技能父仓库固定。`SKILL.md` 新增 `## Agent-specific spec index`（只写命名规则）；命名规则本体在 `jeffrey-agent-check-skill` § Agent-specific spec file。`<agent>-spec.md` 与两个脚本只存在于 `agent/<agent>` 分支（默认分支两者皆无；分支名用 `agent/<agent>` 而非 `<agent>`，因远端已有 `<agent>/...` 分支，git 不能并存）。曾先试把规则文件放在用户的应用配置目录，发现不会注入对话（新对话只能靠搜索找到），遂弃用。`SKILL.md` 路由行、两份 README、Layout 表同步。当时尚未推送。

- `SKILL.md` 新增 `## Git workflow`：只在项目主目录工作，不另开文件夹或工作树；不直接改默认分支；每件事先推已有未提交改动，再从最新默认分支开分支、PR、合并，切回并更新，删除已合并分支；只提交属于本件事的文件。属全局规则，故放这里而非任何项目的 `AGENTS.md`。两份 README 同步。

- 工作流程改为决策前置、最大化纯执行任务。第 1 步加决策清扫：拆分前列出执行原本要做的所有决策，属于用户的逐个问用户。第 2 步拆成尽量多的小纯执行任务与少量高级任务；每个任务带档位，每个纯执行任务带交接单与脚本检查，项目专属检查脚本在拆分后立即定（规则在 `stride-workbench` § Split into tasks 与 § Handoff and checks；工具在 `stride-toolbox` `references/task-checks.md`）。第 4 步：任务台标了纯执行的任务一律派新对话。第 5 步：脚本能判的检查由纯执行模型跑，高级模型只判其余。`references/delegate-new-chat.md`：新增 **When to delegate** 情形 3（已标记的任务台任务，不比交接单成本）；§ Stride tasks 从已存档位读标记而非派发时再定，并描述纯执行者协议。起因：某项目 18 个未完成任务全被切成高级，因为按功能切任务、拆分与派发之间没有计划步骤、档位只在派发时猜。两份 README 同步。

## 2026-11-16

- Stride 任务改为一任务一对话：主对话推进进度，是唯一开任务对话的对话，经 deeplink 开。提示词以标记开头，`【纯执行】`（无需思考）或 `【高级】`（其余），用户据此选模型。任务对话持有任务直到验收，反馈也在同一对话；合并与下一条 follow **Pull requests**（`task.accepted` webhook）。`references/delegate-new-chat.md` 新增 `## Stride tasks: one chat per task`；`SKILL.md` 工作流程第 3 步与路由行、两份 README 同步。

- `SKILL.md` 新增 `## Unrelated input`：一条对话做一件事或几件相关的事。与本对话已做内容明显无关的新消息不开做；agent 说明并用 `scripts/open-new-chat.ps1` 预填进新对话（用户发送）。拿不准就用卡片问；相关就继续。无小任务例外。首条消息永不算无关。两份 README 同步。

- `references/delegate-new-chat.md` § When to delegate 改为两种情形：无需思考的任务（明确编辑、无需先决策或计划、一次测试判对错）直接派新对话，不比交接单成本；其他纯执行仍只在交接单明显更省事时派。`SKILL.md` 工作流程第 4 步与两份 README 同口径。另修复 `README.md` 中一个弄坏 `references/` 路径的游离控制字符。

- 本 skill 不出现具体应用名与项目名：`project-rules.md` 改说「adapter file」/「agent-specific」，用 `<Project>` / `<Plugin>` 占位符代替真实项目与插件名。旧的应用名 adapter 示例改名 `examples/agent-adapter.md` 并重写为应用中立的。`SKILL.md`、两份 README、`delegate-new-chat.md` 与脚本注释改说「the current agent app」与 `<skills path>`。保留为标识符的：提示词 deeplink scheme、`watch-new-chat.ps1` 读的转录路径、推送句中的连字符命令 id。规则本体在 `jeffrey-agent-check-skill/references/skill-authoring.md` § Agent-app names（清单扩充；加入项目名）。下方更早条目已于 2026-11-19 通用化，历史文本不再点名应用。

- 「改原文，不追加」（`SKILL.md` `## Updating skills`）升为任何内容更新的全局规则，不限于 skill：先读原文；已有主题就地改；新主题加在合适章节，不默认追加到文末。`references/project-rules.md` §9 第 1、2 步对项目规则同口径。

- `references/project-rules.md` 新增 **§1.0 Placement principle**：项目仓库保持中立 `AGENTS.md` + `.agents/`（复数）+ 普通 `.md` 卫星文件；应用专属文件（该应用自己的目录或 adapter 文件、`.mdc`）只在该应用单独需要该内容时存在，且只放那部分。调研了各 agent 在 `.agents/` 下读什么：只有 `.agents/skills/<name>/SKILL.md` 跨应用共享，其余单应用。单数 `.agent` 是遗留路径。Layout D 改为 AGENTS + 中立卫星 + `.agents/skills/`（`.mdc` glob 卫星不再默认；Layout C 不推荐）。§8 迁移加第 0 步：扫描并分类既有应用专属文件；DoD 与 `SKILL.md` 路由行同步。README 未动。

- `## Updating skills` 明确：用户自己输入的推送命令（`/push-git`、`/cursor-config-push` 等）即视为同意推送，agent 不再问。两份 README 同步。

- `watch-new-chat.ps1` 只等 `turn_ended`：无空闲提示、无停滞超时，因为对话工作或等审批点击时转录会安静很多分钟。`delegate-new-chat.md` 第 5 步同口径；Worker rules（内联，无 agent 文件）取代已删的 `task-executor` agent 文件。参考文件曾被辅助脚本清空（当时未跟踪），已重写。

- `SKILL.md` 与两份 README 删去 `## Model selection`：子代理此处不能换模型，按种类选模型的表删除。工作流程第 4、5 步不再点名模型。开新对话流程改写为仅**纯执行**（**Workflow** 第 4 步指向它）；`delegate-new-chat.md` 不再依赖被删章节。**Start of conversation** 下的 Real case 行不再点名模型。

- 新增 `references/delegate-new-chat.md` 及 `scripts/open-new-chat.ps1`、`scripts/watch-new-chat.ps1`：某模型不能作为子代理启动时，把工作交给新对话。写交接单计划文件，deeplink 预填提示词，用户选模型并发送，agent 监测转录并亲自验证结果。`## Model selection` 末条与 Rules/Skills/repos 路由表指向它；Layout 与两份 README 同步。首次运行（Stride 命令迁移）发现转录分批写入：监测器改为以 `turn_ended` 行（`TURN_ENDED <status>`）结束，不靠安静时段猜。新增 ## When to delegate：仅当交接单成本明显低于自己做才派新对话；写交接单与做任务差不多工作量就自己做。另：等 10–20 秒再检查监测器，才下 deeplink 没反应的结论。

- `SKILL.md` 新增 `## Asking the user` 全局规则：是/否或少量可能答案的问题用提问卡片（`AskQuestion`）预设选项；开放式问题留作普通对话。`## Updating skills` 的推送询问改用卡片。两份 README 同步。

- `## Updating skills`：以「每次 skill 更新后问用户；用户同意后才提交推送」取代「同一轮推送」。缺仓库要先问再建。删「检查 README」段与尽量建仓库步骤；就地改与唯一正式检出规则保留。`AGENTS.md` 与两份 README 同步。
- 删 `## Not this skill`（用户：不需要）及两份 README 中对应的「不是任务台 skill」行。frontmatter `description` 仍写 "Not stride-workbench, not bot-workflow."。
- 删 `## Creating and writing a skill`；`## Projects` 只留项目规则。skill 形态、README 与配套文件、叫法、文件语言移交 `jeffrey-agent-check-skill`（`skill-authoring.md` § Spoken names、§ Language）。
- 叫法只存 YAML `description`：删 `SKILL.md` 的 `## Names` 节；`AGENTS.md` 与两份 README 改指 `description`。下方 2026-11-13 条目描述旧规则，作为历史保留。

- 接手即将退役的 `jeffrey-workflow-skill` 的内容。Rule 与 Skill 分类（「先分类并确认再创建」）移入 `SKILL.md` `## Rules, Skills and repos`，配 `references/rule-vs-skill.md`。项目规则（`references/project-rules.md`、`examples/agent-adapter.md`、`examples/project-rule-bootstrap.mdc`）与大仓库探索（`references/repo-exploration.md`）原样迁入，只改指针。删 `references/placeholder.md`。
- skill 配套文件要求（README 对、Review 页、`tag.txt`、`kind.txt`）不在此复述，归 `jeffrey-agent-check-skill`。`rule-vs-skill.md` 的 Skill「Structure」行改指那里，不再列文件。
- `SKILL.md` 新增 `## Global commands`：`/skill-review`（Skills 总览/体检）与 `/tokenreview`（token 用量）是全局命令，不属于任何 skill。
- 修 `## Not this skill` 表：把「Skills + Git CLI auth」送往 `jeffrey-workflow-skill` 的行描述了该 skill 并没有的内容；改把 skill 形态与 `/skill-review` 预检指向 `jeffrey-agent-check-skill`。
- frontmatter `description` 与两份 README 更新新触发词。
- `references/project-rules.md` 肯定/否定规范就地改写为用户本意的判据：优先肯定式；仅当肯定式范围过宽、需排除其中一部分时才写否定。配对要求不变。正式文本在 `jeffrey-agent-check-skill/references/skill-authoring.md` § Positive / negative norms，同步同样改写。

## 2026-11-15

- 对话开头同步：skill 只有在确认为已同步的最新版本后才读；跑过同步不算证明。真实事故：新对话的 VM 快照约旧 8 小时，skill 检出停在 `41dbd8f`，agent 把 Composer 2.5 当执行模型读，而 DeepSeek V4.1 Flash 1017 早已推到 `main`。就地扩展 `## Start of conversation`，加与任何项目脚本无关的通用检查：每个 skill 检出比对 `git rev-parse HEAD` 与 `origin/<default>`，确认 `<skills path>/<name>` 指向该检出，任一失败即视为旧文本，先修同步再读。早先措辞依赖项目同步脚本打印的成败信号；该信号不存在，全局 skill 不应依赖项目脚本，已删。同节「跑项目同步脚本」句曾点名某项目脚本；名字已去掉，改泛指项目或环境提供的同步脚本。涉及：`SKILL.md`、`README.md`、`README.zh.md`、`DEVLOG.md`。
- 模型选择：在 Cloud VM 实测，沙箱元数据 API 无法验证子代理模型。以高级模型启动的子代理读应用沙箱 socket：`GET /v1/meta-data/turn/model` 返回父对话模型（`deepseek-v41-flash-1017`），`GET /v1/meta-data/agent/id` 返回父对话 bc id，而 conversation-id 环境变量返回子代理自己的 bc id，错配极易误读。原因：父子共享一个沙箱（一个 pod、一个 socket）。就地扩展既有「子代理自报不作证据」条，点名此陷阱，并指向应用后台运行列表（按 bc id）作为可靠检查。两份 README 同步。
- 模型选择：执行改用 DeepSeek V4.1 Flash 1017（`deepseek-v41-flash-1017-high`），不再用 Composer 2.5，依用户 2026-11-15 决定。DeepSeek 更便宜（每百万 token $0.3 / $1.2 对 $0.5 / $2.5），明确推翻用户早先 PR #7 选 Composer 的决定。重写「为何」条、替换「留在 Composer」条、加努力档注记（`none`/`low`/`medium`/`high`/`max`；`high` 对应 Sonnet 默认）、图像输入注意改指 DeepSeek。两份 README 同步。
- 模型选择：DeepSeek V4.1 Flash 1017 重新成为可选 Cloud 子代理模型（子代理模型列表出现 `deepseek-v41-flash-1017-<effort>`；探针启动了 `deepseek-v41-flash-1017-high` 与无后缀 slug，均应答并跑了 Shell 工具调用）。Composer 2.5 仍为执行模型，因用户在 PR #7 选它（每周应用模型池而非预付额度），故早先「DeepSeek 不可用」注记就地更正而非回退。另记：子代理自报模型/努力档不作证据；可选性以 `model` slug 被接受为准。两份 README 同步。
- 模型选择：修改 skill（`SKILL.md`、`references/`、README、`AGENTS.md`、`DEVLOG.md`）归 Sonnet 5.5（高级模型），依用户。skill 约束每台机器每个 agent 与模型，错改的波及面远大于普通代码，对 Composer 不属纯执行。若发起修改的对话跑在其他模型（如 DeepSeek V4.1 Flash），派 Sonnet 子代理修改，不自己改。模型表执行行前加一行、表下加一条。两份 README 同步。
- 模型选择：执行改用 Composer 2.5（`composer-2.5`，非 Fast），不再用 DeepSeek，因当时 Cloud 子代理无法以 DeepSeek 启动。Composer 计入每周应用模型池；探针子代理以其启动正常。记录 Composer 图像输入未验证。两份 README 同步。
- `## Workflow`：拆任务无需用户确认（大方向已同意即可；错了就迭代）。加反馈环（记录、执行、再检查、再提交）；任务台反馈处理仍在 `stride-workbench` § Feedback。两份 README 同步。
- `SKILL.md` 新增 `## Workflow`：与用户对需求、拆任务、一次一条、执行（模型按 Model selection）、Sonnet 检查、提交审核、审核过后合并 PR。Model selection 表加 Sonnet 检查行。两份 README 同步。
- 措辞修正：`## Updating skills` 改指 `## Install paths` 说明检出位置（Cloud 在 `/agent/repos` 保留唯一真实检出，`<skills path>` 链接过去）；Layout 行登记对话开头同步。
- `SKILL.md` 新增 `## Start of conversation` 全局规则：Cloud VM 从旧快照启动（新 VM 缺当天合并的 PR，含本 skill 最新规则），故第一轮把要用到的检出快进到 GitHub 默认分支并重读变化。不在未提交工作或非默认分支上快进。Install paths 写明 Cloud 检出在 `/agent/repos/jeffrey-agent-workflow-skill`，`<skills path>/...` 链接过去。两份 README 同步。
- `SKILL.md` 新增 `## Pull requests` 全局规则：项目工作在任务台任务验收后由 agent 立即合并；非项目工作（skill、其他仓库、工作区）在用户对话里确认后由 agent 合并。无需单独合并指令。覆盖 `task.accepted` webhook：被唤醒的 agent 立即合并，并先核对被验收任务属于当前项目（webhook 无项目过滤，`project_id` 为空属正常）再合并。从 AgentWorkbench `AGENTS.md` 移来。两份 README 同步。

## 2026-11-14

- `SKILL.md` 新增 `## Model selection` 全局规则：Sonnet 5.5（高级模型）做非执行工作（设计、计划、架构、执行逻辑设计）；DeepSeek V4.1 Flash 1017（`deepseek-v41-flash-1017`）执行已批准计划。项目 `AGENTS.md` 与其他 skill 指向这里，不自带模型规则。两份 README 同步。
- 单副本规则：唯一副本是 `<skills path>/jeffrey-agent-workflow-skill` 的 git 检出。从 `SKILL.md`、`README.md`、`README.zh.md` 删除其他应用与 Bot 安装路径、`/agent/repos` 与项目钩子兜底。
- skill id 与 frontmatter `name` 从 `agent-workflow` 改名 `jeffrey-agent-workflow-skill`，与仓库名一致。调用命令改为 `/jeffrey-agent-workflow-skill`。所有应用与 Bot 的安装路径用同一文件夹名。叫法（工作流程 skill、工作流 skill、workflow skill）不变。
- 引用旧 id 的项目（`AGENTS.md` 中的 `<skills path>/agent-workflow`、`/agent-workflow`）须更新为新名。

## 2026-11-13

- 初始化私有 skill 仓库 `jeffrey-agent-workflow-skill`（skill id `agent-workflow`）。
- `SKILL.md` 承载用户提供的操作规则；其余正文 TBD，不臆造流程。
- 默认必载：每条对话第一轮挂载 `/agent-workflow`，不等点名。
- 每次 skill 更新：先读现行文本（就地改，不追加）；同一轮推送 GitHub。skill 活在 GitHub。每台机器同样：尚无仓库就在可能时创建；仅在实际创建失败时提醒用户。
- 叫法只存各 skill 自己的 `SKILL.md`（`## Names` + YAML `description`）。应用按 `description` 匹配。不把叫法抄进 `.mdc`。
- 创建 skill：先问用户叫法；英文 `README.md`（GitHub 默认）+ 中文 `README.zh.md`（一键跳转）；其余全英文；同一轮推送 GitHub。用户读中文 README；每次更新两份都刷新。
- 产品/项目仓库：中文 `README.md`（做什么）+ 中文 `DEVLOG.md`（做到哪）；其余全英文。每次更新两份都检查。

