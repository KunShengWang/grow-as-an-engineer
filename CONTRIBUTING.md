# 维护与贡献

本文件记录仓库的提交格式、验证方式和发行维护约定。修改 Skill 时请说明它解决了什么实际问题，以及怎样验证改动。

## 本地安装

尚未发布到 GitHub 时，在本地源码仓库根目录或解压后含 `.agents` 的发行目录执行。Git 和本地来源共用 `grow-local`，只选一种。已从旧版 `dist/0.1.0` 安装的用户可继续使用原目录。

```powershell
codex plugin marketplace add (Get-Location).Path
codex plugin add grow-as-an-engineer@grow-local
```

**更新本地安装**　先更新原目录中的发行文件，再执行 `codex plugin add grow-as-an-engineer@grow-local`。本地路径不会通过 Git 市场更新命令拉取新文件。若目录已变，按下方步骤切换来源。

**卸载**　可在桌面端插件详情中卸载，或执行第一条命令。需要一并移除来源时再执行第二条。保留来源可用 `codex plugin add grow-as-an-engineer@grow-local` 恢复。移除来源后用 `codex plugin marketplace list` 确认。个人技能和项目中的工程记录不需要删除。

```powershell
codex plugin remove grow-as-an-engineer@grow-local
codex plugin marketplace remove grow-local
```

**回退或切换来源**　先确认旧发行包可用或目标标签包含根市场清单，记下当前来源和版本。卸载并移除原来源后，按本地步骤添加旧包，或在 GitHub 添加市场命令末尾加 `--ref <已发布的标签>`，再安装插件。固定标签会停留在该版本。恢复跟随默认分支时重新添加不带 `--ref` 的来源。若更新失败，先检查版本和来源，保留仍可用的安装。

## 目录约定

- `.agents/plugins/marketplace.json` 负责发现插件。
- `plugins/grow-as-an-engineer/` 是 Codex 安装时复制的目录。清单位于 `.codex-plugin/`，每个入口独占 `skills/<名称>/`，第三方许可证在 `licenses/`。
- `scripts/` 用于构建和校验，`tests/` 用于可复现的安装和升级测试。
- `docs/README-release.md` 是下载包内的使用说明。构建结果和个人记录不入库。

## 提交信息

提交采用 Conventional Commits 结构：

```text
<type>(<scope>): <简短说明>
```

标题使用小写英文类型和作用域，说明可使用简体中文。保持一项提交聚焦一个主要变化，不在标题末尾加句号。需要额外背景时放在正文。

常用类型：

- `feat` 新增用户可见能力
- `fix` 修复错误或不正确的行为
- `docs` 更新说明和维护文档
- `test` 增补或修正测试、评估场景与证据
- `refactor` 重构且不改变预期行为
- `build` 调整发行包构建
- `ci` 调整持续集成
- `chore` 维护性变更

示例：

```text
docs(readme): 补充中文安装与使用说明
test(evaluation): 记录 T02 同名插件来源验证
fix(tdd): 明确数据库失败分支的预期行为
```

若提交会破坏现有调用或插件安装方式，在正文或页脚明确标记 `BREAKING CHANGE:`。

## 验证

修改 Skill 前先识别对应的真实失败场景和成功标准。修改后保留旧评估记录，并针对该失败场景复测。不要把插件入口被发现等同于模型已成功调用。

需要 Python 3.11、Git 和 Codex CLI。在仓库根目录用 PowerShell 运行以下命令。每次构建使用新的输出目录。

```powershell
python scripts/package.py .scratch/package-check
python scripts/verify.py .scratch/package-check
python scripts/verify.py plugins/grow-as-an-engineer
python tests/lifecycle.py
python tests/git_marketplace.py
```

插件的唯一源码位于 [plugins/grow-as-an-engineer/](plugins/grow-as-an-engineer/)。仓库市场和独立发行包使用相同的目录结构。修改 Skill 后更新构建脚本中的文件清单，运行校验以防遗漏资料或混入无关文件。发布时更新插件清单版本、版本记录、发行说明和生命周期测试中的预期版本。请勿提交生成的 dist 目录、原始对话、个人工程记录或项目草稿。

两个生命周期测试均使用临时 CODEX_HOME。第一个验证本地安装和用户文件保护。第二个把 Git 地址映射到临时仓库，通过 CLI 和 app-server 验证原地升级、重复升级、按标签回退与卸载。强制刷新后应看到新版的 13 个入口，普通读取有时仍返回旧缓存。发布后还需从真实远端验证。

### 验证范围

Windows 和 Codex CLI 0.146.0 已通过上述测试。当前会话自动刷新、同名 Skill 的模型级选择、完整需求访谈及真实项目从需求到复盘的连续流程仍需实测。复测时请使用脱敏样例，描述输入、预期、实际结果和局限。

## 来源和版权

改编或复用第三方 Skill 时保留来源、版权声明和适用许可证。直接复用的上游材料应保持原文，修改改编版本时记录范围并重新运行相关评估。不要在未确认授权和脱敏前发布公司、客户或个人资料。

项目自研材料采用 MIT License，见根目录 `LICENSE`。该许可不覆盖第三方材料，各自的上游版权和许可证声明继续适用。发布真实案例前，先确认内容已获公开授权并完成必要脱敏。
