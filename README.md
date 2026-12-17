# Grow as an Engineer

面向 Codex 的工程学习 Skills。让 AI 协助完成真实开发任务的同时，也帮助开发者理解需求、代码、测试和关键工程判断。

> 当前以简体中文维护。项目自研内容和入口说明以中文为主。直接复用或紧贴上游结构的 Skill 暂时保留原文与术语，翻译时会单独回归。英文版计划作为并列文档维护，不覆盖中文内容。

## 为什么做这个项目

AI 可以明显加快功能交付，但开发者可能说不清需求如何变成代码、系统怎样运行、测试证明了什么，以及关键决策为什么成立。

Grow as an Engineer 希望把理解和复盘放回真实交付中。它不规定必须走完一套教学流程，也不替用户决定需求或方案。每个 Skill 都可以单独调用，组合顺序由当前任务和用户选择。

## 安装

### 从 GitHub 安装 v0.1.0

Codex CLI 支持从 GitHub 仓库添加 marketplace，也支持通过 `--ref` 固定版本和通过 `--sparse` 选择子目录。仓库创建并发布 `v0.1.0` 标签后，可执行以下命令：

```powershell
codex plugin marketplace add KunShengWang/grow-as-an-engineer --ref v0.1.0 --sparse dist/0.1.0
codex plugin add grow-as-an-engineer@grow-local
codex plugin list
```

添加后重开 Codex 会话，再用限定名调用入口，例如 `$grow-as-an-engineer:build-understanding`。插件名称和安装状态可用 `codex plugin list` 查看。命令细节见 [Codex 插件安装文档](https://developers.openai.com/plugins/build/plugins)。

### 从本地发行包安装

下载发行包并解压，进入同时包含 `.agents` 和 `grow-as-an-engineer` 的 `dist/0.1.0` 目录，然后执行：

```powershell
codex plugin marketplace add (Get-Location).Path
codex plugin add grow-as-an-engineer@grow-local
codex plugin list
```

也可以在源码仓库根目录使用发行包路径：

```powershell
codex plugin marketplace add (Resolve-Path '.\dist\0.1.0').Path
codex plugin add grow-as-an-engineer@grow-local
```

## 基本工作方式

工作流只是常见组合，Skill 无需按顺序全部调用。

1. **先看懂场景。** 用 `build-understanding` 理解需求、现有系统、运行过程或代码改动。已有材料也可以直接用它复盘。
2. **厘清取舍。** 用 `grilling` 逐轮确认关键决策。需要正式问题定义时可用 `to-spec` 整理共识。
3. **拆出可验证任务。** 用 `to-tickets` 检查任务范围、依赖和独立验收方式。
4. **实现并验证。** 用 `implement-with-learning` 推进指定任务，按需结合 `tdd` 和 `code-review`。用户保留需求、取舍、保存和发布的决定权。
5. **讲解与复盘。** 用 `explain-engineering` 理解开发中的关键判断。之后可用 `build-understanding` 根据工程记录复盘，也可用 `answer-clearly` 要求更精简的表达。

不知道下一步该做什么时，使用 `ask-wsk` 获取建议。它只推荐后续请求，不会自行执行被推荐的 Skill。

调用方式示例：

```text
$grow-as-an-engineer:build-understanding
请帮我看懂收藏功能从点击到保存的过程，并指出哪些事实需要从代码确认。
```

如只想讨论或看草稿，可明确说“只在对话中讨论，不写入文件”。

## Skills 一览

每个入口都可以独立调用。需要组合时，可在同一请求中列出想使用的入口和范围。

| Skill | 适用场景 |
| --- | --- |
| `ask-wsk` | 不确定下一步时，结合目标和进度推荐一个入口 |
| `setup-grow-as-an-engineer` | 预览或配置本地项目约定、任务状态和领域文档 |
| `build-understanding` | 理解需求、系统、流程、代码、运行现象或复盘一次工作 |
| `grilling` | 通过分轮追问澄清业务或方案中的关键取舍 |
| `to-spec` | 将已达成的共识整理为可验收规格 |
| `to-tickets` | 检查任务切分、依赖和验收，按授权保存 |
| `codebase-design` | 使用深模块、接口和 seam 等概念讨论代码结构 |
| `tdd` | 按测试驱动开发流程实现或修复功能 |
| `implement-with-learning` | 实现指定任务，验证并评审，同时解释重要工程判断 |
| `code-review` | 分别检查规范和需求符合性，输出发现与证据 |
| `explain-engineering` | 在开发、调试和评审中解释关键判断并维护工程记录 |
| `answer-clearly` | 精简回答、调整表达方式或遵循指定输出格式 |
| `develop-skill` | 从真实失败场景评估、编写、试用和改进 Skill |

`define-problem` 保留在源码和历史评估材料中，未包含在 v0.1.0 插件包的 13 个入口内。

## 参考与致谢

本项目参考了成熟的工作方法，也保留上游作者的归属和许可证信息。目标是基于实际使用需求进行适配，不把参考项目的功能或流程描述为本项目独创。

- [Matt Pocock Skills 1.3.2](https://github.com/mattpocock/skills/tree/26fa27ad68141638ee4bc87a99b37dbca79a13da) 提供了需求访谈、任务拆分、TDD 和代码评审等方法。部分入口改编自 Matt 的 Skill，`codebase-design` 及其配套资料按上游版本原样保留。对应说明见各 Skill 目录中的 `THIRD_PARTY_NOTICES.txt`。
- [Superpowers 7.1.0](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) 启发了基于真实失败场景验证 Skill 的方法和部分插件目录设计。本项目没有安装 Superpowers 的 hooks 或调度流程。
- 上游 MIT 许可证副本位于 `licenses/`。各改编 Skill 的版权和来源说明随对应目录分发。

## 验证状态

v0.1.0 是本地候选版本。已在 Windows 上使用 Codex CLI 0.146.0 验证安装和 13 个入口发现。当前验收记录也保留了尚未完成的部分：

- T02 的两套插件共存、同名入口和来源路径辨认通过。隔离环境中的实际模型调用探测因缺少认证返回 HTTP 401，未验证模型响应。
- T12 的安装、升级、卸载和恢复流程通过。一次真实项目从需求到复盘的连续端到端演练仍待完成。

详细结果和可复查证据位于 [`evaluations/v0.1.0/`](evaluations/v0.1.0/)。

## 本地验证与维护

需要 Python 3.11 和 Codex CLI。源码构建到一个新的临时目录，再对比发行包：

```powershell
python tools/package.py .scratch/package-check
python tools/verify.py .scratch/package-check
python tools/verify.py dist/0.1.0
```

生命周期测试会在隔离的 `CODEX_HOME` 中验证本地插件安装与恢复：

```powershell
python evaluations/v0.1.0/lifecycle.py
```

维护规则、评估范围和提交信息格式见 [AGENTS.md](AGENTS.md) 与 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 目录结构

- `skills/` 存放插件源码和 Skill 运行材料。
- `dist/0.1.0/` 存放可安装的 v0.1.0 marketplace 和插件副本。
- `evaluations/` 存放回归场景和验收记录。
- `tools/` 存放发行包构建和校验工具。
- `research/` 存放设计研究和项目复盘材料。

## 更新与卸载

从 GitHub 安装的版本可以用 marketplace upgrade 刷新来源。更新后重开会话并检查插件版本：

```powershell
codex plugin marketplace upgrade grow-local
codex plugin list
```

卸载时先移除插件。如果这个 marketplace 仅用于 Grow as an Engineer，且没有其他插件依赖它，再移除 marketplace：

```powershell
codex plugin remove grow-as-an-engineer@grow-local
codex plugin marketplace remove grow-local
```

## 许可证状态

项目自研内容采用 [MIT License](LICENSE)。第三方材料仍按各自目录中的版权声明、`THIRD_PARTY_NOTICES.txt` 和 `licenses/` 中的上游许可证使用。
