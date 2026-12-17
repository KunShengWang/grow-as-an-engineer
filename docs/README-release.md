# Grow as an Engineer v0.1.0

面向 Codex 的工程学习插件，帮助开发者在真实交付中理解需求、代码、测试和工程判断。

## 本地安装

解压后进入同时包含 `.agents` 和 `plugins` 的目录，在 PowerShell 运行以下命令。请保留这个目录，以便 Codex 继续读取市场来源。

```powershell
codex plugin marketplace add (Get-Location).Path
codex plugin add grow-as-an-engineer@grow-local
codex plugin list
```

在 Codex 中输入 `$grow-as-an-engineer:ask-wsk` 查看入口。桌面端与 CLI 使用同一个 CODEX_HOME 时只需安装一次。若列表未更新，先刷新，再尝试新对话。

## 更新与卸载

更新本地目录后，重新运行 `codex plugin add grow-as-an-engineer@grow-local`。换目录或切换到 GitHub 来源前，先移除旧插件和市场。

```powershell
codex plugin remove grow-as-an-engineer@grow-local
codex plugin marketplace remove grow-local
```

## 基本工作流

Skills 可以单独使用，也可以按任务组合，不要求依次调用所有入口。

1. `build-understanding` 帮助理解需求、系统行为、代码路径和改动。
2. `grilling` 与 `to-spec` 用于澄清关键决策并整理验收规格。
3. `to-tickets` 检查任务切分、依赖和验收方式。
4. `implement-with-learning` 推进指定实现，按需组合 `tdd` 和 `code-review`。
5. `explain-engineering` 解释实现中的工程判断，`build-understanding` 可用于事后复盘。

例如：

```text
$grow-as-an-engineer:build-understanding
请帮我看懂收藏功能从点击到保存的过程，并指出哪些事实需要从代码确认。
```

## 13 个入口

`ask-wsk`、`setup-grow-as-an-engineer`、`build-understanding`、`grilling`、`to-spec`、`to-tickets`、`codebase-design`、`tdd`、`implement-with-learning`、`code-review`、`explain-engineering`、`answer-clearly`、`develop-skill`。

## 来源与许可

项目自研内容采用 MIT License。部分 Skill 改编自 Matt Pocock Skills，部分设计参考 Superpowers。上游版权和许可证声明随相应 Skill 和插件发行。

## 验证状态

v0.1.0 已在 Windows 上验证插件安装和 13 个入口发现。与 Matt 原版插件共存及同名 Skill 来源辨认已通过。隔离环境中的模型调用因缺少认证而未能验证，真实项目完整端到端演练仍待完成。
