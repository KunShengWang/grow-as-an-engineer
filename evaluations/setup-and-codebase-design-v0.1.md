# 引入项目初始化和模块设计 · v0.1

2026-12-16。使用者选择需求和任务放在哪里、确认项目约定。初始化技能负责发现已有规则、补齐必要指引并核对结果。用户也可以直接使用 Matt 的模块设计方法，无需初始化。这里仅引入两个运行包，不运行初始化或修改宿主项目。

## 修改前的验收场景

- 空白本地项目只用 Markdown。初始化后能从项目说明找到需求、每个任务的独立文件、依赖与状态、领域术语及决策位置。无需 Git 远端，不创建示例需求、空词汇表或工单。
- 已有 AGENTS.md、自定义标签、业务术语表和旧版项目设置。再次运行无变化则不写；改跟踪器时只合并相关内容，保留无关笔记，不迁移历史任务。
- 多个 Git 远端、不同的团队约定或外部平台没有访问权限。只问尚未确定的选择，分清本地配置与远端核验；预览不写文件，不能因配置创建标签或发布工单。
- 上游 to-spec 与 to-tickets 使用 ready-for-agent。即便项目不使用 triage 也能从入口获得映射。原版条件性跳过标签时这项可能遗漏。
- codebase-design 的四个上游文件与原版逐字节一致，设计与深化说明可读。检查两份许可证、运行包相对链接、手动与自动调用元数据以及两个插件共存时的发现结果。

## 上游与边界

源自 [mattpocock/skills 1.3.2](https://github.com/mattpocock/skills/tree/26fa27ad68141638ee4bc87a99b37dbca79a13da/skills/engineering)，MIT。setup-matt-pocock-skills 改为 setup-grow-as-an-engineer，保留按项目探查、确认和增量写入。codebase-design 保留原版，两个目录各附上游完整许可。

后续打包 to-spec、to-tickets、code-review 时，其缺少配置时的手动提示应指向 setup-grow-as-an-engineer。tdd 需要讨论接口时沿用 codebase-design。现阶段不修改外部插件。

## 本轮核验

两个包通过官方 quick_validate。运行包引用、界面策略、两份 MIT 许可已检查。codebase-design 的 SKILL.md、DEEPENING.md、DESIGN-IT-TWICE.md 和 agents/openai.yaml 与上游四份文件逐字节一致。

临时工作区的 Codex skills/list 同时识别两个本地包和带 mattpocock-skills 前缀的上游入口。只验证了技能发现，没有安装或打包发布。

本地 Markdown 样例按模板手工构造，用脚本在临时目录验证四个文件、三个入口引用、原有说明、自定义就绪标签、任务依赖和重复生成时内容一致。多远端、预览、切换平台与无法验证连接的分支仅做指令走查。未在独立会话执行初始化，未连接或改动真实远端。
