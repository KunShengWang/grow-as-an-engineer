# 从真实试用提炼出的 Skill 开发方法

2026-12-12 · [开发工作流](../skills/develop-skill/SKILL.md) · [验收场景](../evaluations/v0.5.md)

## 先写清使用者要获得什么

动笔前用几句短话明确分工。检查每句是否能帮我们决定该保留还是删除某项行为。下面是为 develop-skill 自己写的定位。

- 用户决定要改善的工作和当前授权范围，AI 帮助把目标转成可检查的结果。
- AI 负责找出最早的行为偏差，用户决定哪些体验值得保留。
- AI 负责做最小修改并复测，用户无需重复提供已经明确的条件。
- AI 说明哪些结果已实际验证、哪些还不确定，实际使用反馈决定后续迭代。

如果只有一句“更智能”，换成“谁在什么情况下，能多做什么或少做什么”。比如，读完一份概览，用户可以直接离开，也可以点名一个环节自行追问。这样就能判断逐题等待是否合适。

## 从失败回到根因

| 真实观察 | 可迁移的做法 | 防止旧问题复发 |
| --- | --- | --- |
| v0.1 通过安装路径读到了愿景和测试答案 | 分离运行包、开发记录与用户材料。 | 测试时检查工作目录、上级约定和预加载信息。 |
| v0.2 把用户解释动机的案例讲成了主要课程 | 分开记录对象、期望效果与起点。 | 换掉案例，原来的目标仍应说得通。 |
| v0.3 教学提问逐渐变成产品决策 | 规定什么是有效产出，谁决定进入下一阶段。 | 多测几轮，插入一个偏好，看会不会擅自写成需求。 |
| v0.4 每个知识点都要通过提问验证 | 检查规则组合对用户造成的总负担。 | 让用户只读一次就停，检查是否拿到了核心价值。 |
| v0.5 试用时，工作区说明再次带入私有项目背景 | 发现旧问题重现时，先核对环境是否变化。 | 缩小工作区指引的适用范围，丢弃受影响的试用结果，换新会话重测。 |

## 什么时候该停

定位清楚、目标用例通过、重要旧行为保持，就停止添加规则。没有新证据时，记录不确定性。以后如果要求变了，旧测试也要跟着改。例如 v0.4 的“每节课练一次”在 v0.5 只应出现在用户主动要求练习的场景。

## 一次复用取舍 · define-problem v0.2

目标从先让用户练习，改为由 AI 主导需求分析、展示关键依据。保留一个独立入口。上游的访谈节奏和停止点不同，[grilling 的说明](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/docs/productivity/grilling.md)也记录了技能间调用可能没有实际加载。因此把需要的机制改写在包内，避免要求用户同时安装外部技能。

| 参考版本 | 采用的行为 | 舍弃或改动的原因 |
| --- | --- | --- |
| [Matt Pocock · grilling](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/skills/productivity/grilling/SKILL.md) | 按依赖分轮，回答改变后续分支，AI 查事实并推荐 | 一次问完整轮可能造成负担。只合并彼此独立且容易回答的关键问题。 |
| [Superpowers · brainstorming](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md) | 先查背景，动机不明时开放询问，分开用户决定和 AI 提案 | 只取澄清部分。交付问题定义后，设计、提交和计划留给用户另行发起。 |
| [domain-modeling](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/skills/engineering/domain-modeling/SKILL.md) 与 [triage 的交接说明](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/skills/engineering/triage/AGENT-BRIEF.md) | 边界案例、可观察的期望行为与范围 | 术语表、架构决策记录、发工单不属于本次输出。 |

本地版本与上表提交一致。两份 MIT 许可随[运行包](../skills/define-problem/THIRD_PARTY_NOTICES.txt)保留。评估需求澄清时，分别核对已确认的目标、事实依据、建议和仍待确认的条件。

## 思路出处

- Matt Pocock 的 [SCOPE](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/SCOPE.md) 强调真实失败与职责范围，[writing-for-agents](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/skills/productivity/writing-for-agents/SKILL.md) 讨论完成条件、按需加载与删减，[teach 成效判据](https://github.com/mattpocock/skills/blob/26fa27ad68141638ee4bc87a99b37dbca79a13da/docs/productivity/teach.md) 用可观察的结果描述技能是否有效。
- Superpowers 的 [writing-skills](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-skills/SKILL.md) 把复现、改动、验证与精简应用于技能编写。这里保留对真实行为的测试，选择与当前风险相称的用例。
- [OpenAI 技能指南](https://learn.chatgpt.com/docs/build-skills) 与 [Agent Skills 规范](https://agentskills.io/specification) 用于核对安装、元数据与目录约定。
