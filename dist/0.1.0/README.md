# Grow as an Engineer v0.1.0

面向 Codex 的工程学习插件，帮助开发者在真实交付中理解需求、代码、测试和工程判断。

## 安装

### 从 GitHub 安装

仓库发布 `v0.1.0` 标签后，在终端运行：

```powershell
codex plugin marketplace add KunShengWang/grow-as-an-engineer --ref v0.1.0 --sparse dist/0.1.0
codex plugin add grow-as-an-engineer@grow-local
codex plugin list
```

重开 Codex 会话后即可调用 Skill。插件更新可运行：

```powershell
codex plugin marketplace upgrade grow-local
```

### 从本地发行包安装

下载并解压发行包，在包含 `.agents` 和 `grow-as-an-engineer` 的目录运行：

```powershell
codex plugin marketplace add (Get-Location).Path
codex plugin add grow-as-an-engineer@grow-local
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
