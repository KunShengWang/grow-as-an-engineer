# Grow as an Engineer

[English](README.md) · **简体中文**

**让 AI 帮你更快地交付，也让你从每次开发中学到工程经验。**

Grow as an Engineer 提供 [Orca 提示词侧栏](#安装到-orca)，同时也是一个包含 14 个 Skill 的 Codex 插件。接手陌生项目时，它帮你看懂一次操作在代码里是怎么完成的。实现需求时，它会在关键处解释为什么这样设计、遇到了什么问题、哪些测试证明了修复有效。

[快速开始](#快速开始) · [选择合适的 Skill](#选择合适的-skill) · [更新与卸载](#更新与卸载)

## 为什么做这个项目

以前自己写代码，遇到 bug 得先猜原因、找证据、改代码，再跑测试。几次猜错之后，慢慢就知道下次该先查哪里。

现在把需求交给 AI，过一会儿就能拿到改好的代码和一行“测试通过”。交付快了，中间最值得学的部分却很容易变成黑盒。等到同事问起“为什么这样设计”，或者下一个需求稍有变化，自己还是不知道从哪里入手。

我想保留 AI 带来的效率，也想把这些学习机会留下来。所以这个项目让 Codex **在关键判断出现时讲清楚原因**，把值得回看的证据写进 `engineering-notes.md`。项目里已有旧版的 `工程实践记录.md` 时，会继续使用原文件。你可以继续推进开发，等有空再复盘。

## 一次修复，能学到什么？

假设用户反馈，连续点两次「收藏」，第二次提示保存失败。重新打开应用，文章却还在收藏夹里。

**动手前，先弄清第二次点击的含义。** 如果按钮表示“切换收藏状态”，第二次应该取消收藏。如果接口表示“确保已收藏”，第二次就该算成功。这个业务决定会改变代码，也会改变测试。

**开发中，解释哪条证据改变了判断。** 假设我们选了“确保已收藏”。在这个例子里，数据库为了避免重复记录，第二次没有插入新行。代码却把“新增了几行”当成了“收藏是否成功”。

> 可以用两个测试区分这两种情况。连续收藏两次，两次都应成功，重新打开数据库后仍只有一条记录。再让数据库打开失败，这次必须返回失败。第二个测试能防止我们把所有错误都当成“已经收藏”。

**下次遇到类似问题，你有了一个可以先问的问题。** 比如用户重复订阅时，成功的标准是“这次新增了一条订阅”，还是“用户最终处于已订阅状态”？

这就是我们希望从一次修复中留下的经验。

## 快速开始

### 安装到 Orca

1. 打开「插件 → 安装插件 → Git URL」，粘贴 `https://github.com/KunShengWang/grow-as-an-engineer`。Orca 默认选择最新版本标签。需要固定本版时在地址末尾加 `#v0.3.0`。
2. 核对并启用 **Grow as an Engineer**。也可以解压 [Orca 安装包](https://github.com/KunShengWang/grow-as-an-engineer/releases/download/v0.3.0/grow-as-an-engineer-orca-v0.3.0.zip)，在「本地文件夹」选择直接包含 `orca-plugin.json` 的目录。
3. 在侧栏打开 **Grow as an Engineer**，搜索并选中任务，点击 **Copy prompt**，粘贴到助手对话并补充你的需求。剪贴板受限时，面板会选中文本，按 Ctrl+C 或 Cmd+C 复制即可。

**Any agent** 提供通用提示词。**Codex skill** 会附上完整调用名，需要在运行 Codex 的环境里另行[安装 Codex 插件](#安装到-codex)。Orca 1.4.322 [尚未开放原生技能注册](https://github.com/stablyai/orca/blob/v1.4.322/docs/reference/plugin-manifest.md)，因此面板不会向 Skills 列表添加技能，也不运行 Git 钩子或自动发送命令。它不申请宿主权限。在 Orca 插件管理中单独更新或移除面板。

### 安装到 Codex

**桌面端**　在「插件」中添加自定义市场 `KunShengWang/grow-as-an-engineer`，找到来源为 `grow-local` 的 **Grow as an Engineer** 并安装。如果你的版本没有添加市场的入口，可以用下面的终端命令。

**CLI**　在终端运行以下两条命令。桌面端和 CLI 共用同一个 `CODEX_HOME` 时，安装一次即可。

```powershell
codex plugin marketplace add KunShengWang/grow-as-an-engineer
codex plugin add grow-as-an-engineer@grow-local
```

如果你之前用 `--ref` 固定了版本，请按[切换版本指南](CONTRIBUTING.md#switch-versions)更新。另见[本地安装指南](CONTRIBUTING.md#local-installation)。

### 在自己的项目里试一次

打开你正在做的项目，把下面的“收藏”换成一个你想看懂的功能。

```text
$grow-as-an-engineer:build-understanding
带我走一遍用户点击「收藏」后，到数据保存、页面更新的完整过程。
结合项目里的代码，指出哪些地方还需要运行验证。先别改代码。
```

从 v0.1.2 起，`build-understanding` 会沿着一个例子，讲清楚每一步的结果如何影响下一步。哪一步没跟上，可以直接追问。

> 第二次点击时，数据库新增了零行。怎么判断文章已经收藏过，还是这次写入失败了？

如果已经有明确的任务，可以直接开始开发。

```text
$grow-as-an-engineer:implement-with-learning
按 spec.md 修复重复收藏误报失败的问题。请在关键判断出现时解释原因，
把能复查的证据留在工程实践记录里。
```

之后即使换了对话，也可以拿记录复盘。

```text
$grow-as-an-engineer:build-understanding
根据工程记录和相关测试，复盘这次误判是怎么定位的。
如果第二次点击改成取消收藏，原来的哪些判断和测试就不成立了？
```

## 选择合适的 Skill

14 个 Skill 可以单独使用。拿不准从哪里开始，就用 `$grow-as-an-engineer:ask-wsk` 描述你手上的材料和目标。它只给建议，由你决定下一步。

| 我现在想做什么 | 可以用 |
| --- | --- |
| 选下一步，或配置项目的工单与文档约定 | [ask-wsk](plugins/grow-as-an-engineer/skills/ask-wsk/SKILL.md) · [setup-grow-as-an-engineer](plugins/grow-as-an-engineer/skills/setup-grow-as-an-engineer/SKILL.md) |
| 看懂陌生系统、代码改动，或复盘一次访谈与开发 | [build-understanding](plugins/grow-as-an-engineer/skills/build-understanding/SKILL.md) |
| 通过追问厘清需求，把共识写成规格，再拆成可验证的任务 | [grilling](plugins/grow-as-an-engineer/skills/grilling/SKILL.md) · [to-spec](plugins/grow-as-an-engineer/skills/to-spec/SKILL.md) · [to-tickets](plugins/grow-as-an-engineer/skills/to-tickets/SKILL.md) |
| 完成一个任务，沿途理解关键判断，保留改动供自己提交 | [implement-with-learning](plugins/grow-as-an-engineer/skills/implement-with-learning/SKILL.md) |
| 提交或推送前，核对暂存内容、待推送提交和排除项 | [review-before-delivery](plugins/grow-as-an-engineer/skills/review-before-delivery/SKILL.md) |
| 单独讨论模块设计、用测试驱动实现，或评审代码和需求是否一致 | [codebase-design](plugins/grow-as-an-engineer/skills/codebase-design/SKILL.md) · [tdd](plugins/grow-as-an-engineer/skills/tdd/SKILL.md) · [code-review](plugins/grow-as-an-engineer/skills/code-review/SKILL.md) |
| 解释一次工程取舍，或把复杂回答讲得更简明 | [explain-engineering](plugins/grow-as-an-engineer/skills/explain-engineering/SKILL.md) · [answer-clearly](plugins/grow-as-an-engineer/skills/answer-clearly/SKILL.md) |
| 把反复奏效的工作方法做成自己的 Skill | [develop-skill](plugins/grow-as-an-engineer/skills/develop-skill/SKILL.md) |

### 提交前先看范围

```text
$grow-as-an-engineer:review-before-delivery
只预览。哪些改动会进入本次提交？推送到 origin/main 时还会带上哪些旧提交？
```

同一文件里，只有已暂存的部分会进入新提交。预览会单列未暂存的改动和未跟踪的文件。执行需要 Git、`python3` 和三个受信任的[插件钩子](plugins/grow-as-an-engineer/hooks/hooks.json)。未信任时仅使用预览。

**信任前请注意**，即使没有进行审阅，Bash 钩子也会拦截匹配的 Codex 直接提交和推送命令。它仅覆盖匹配的调用。要执行操作，请在同一对话下一条消息中单独回复报告指定的确认短语。30 分钟后或仓库状态变化后需要重新审阅。

## 更新与卸载

如果安装时跟随 GitHub 默认分支，运行 `codex plugin marketplace upgrade grow-local` 更新。用 `codex plugin list` 查看版本。已有对话可能保留旧指令，先刷新插件列表，仍未生效时再新建对话。

卸载时运行 `codex plugin remove grow-as-an-engineer@grow-local`。如果也不再需要这个市场，再运行 `codex plugin marketplace remove grow-local`。

技能说明使用英文，你可以继续用中文提问。v0.2.0 已在 macOS 隔离环境验证安装、升级、回退和卸载，并确认 Codex 能发现全部 14 个技能。此前的 Windows 验证针对 v0.1.1。桌面端当前对话自动刷新、与同名插件共存时的模型选择和真实项目全流程仍待验证。参见[贡献与验证指南](CONTRIBUTING.md)。

## 站在巨人的肩膀上看世界

- [Matt Pocock Skills 1.3.2](https://github.com/mattpocock/skills/tree/26fa27ad68141638ee4bc87a99b37dbca79a13da) 让我们看到，好的 Skill 可以教给 AI 一种工程方法，同时让开发者决定何时使用它。我们原样保留了 `codebase-design`，改编了需求访谈、规格、拆票、TDD 和评审等工具，并在实现任务时加入讲解与记录。
- [Superpowers 7.1.0](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) 启发了我们验证 Skill 的方式。先找一个真实失败场景，改完后再看相同问题是否重现。

插件已包含所需材料，无需另装这两个项目。自研内容采用 [MIT 许可](LICENSE)。第三方归属见各 Skill 目录的 `THIRD_PARTY_NOTICES.txt` 和[上游许可证](plugins/grow-as-an-engineer/licenses/)。
