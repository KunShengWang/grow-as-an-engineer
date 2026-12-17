# 维护与贡献

本文件记录仓库的提交格式、验证方式和发行维护约定。修改 Skill 时也要遵守仓库根目录的 `AGENTS.md` 与 `VISION.md`。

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

在 Windows PowerShell 中可运行：

```powershell
python tools/package.py .scratch/package-check
python tools/verify.py .scratch/package-check
python tools/verify.py dist/0.1.0
python evaluations/v0.1.0/lifecycle.py
```

`package.py` 只创建新的输出目录。当前构建工具的插件版本仍固定为 `0.1.0`。增加发行版本前，需要先让版本号成为构建参数，并为新版建立独立发行目录，再执行源码与发行包比对。

## 来源和版权

改编或复用第三方 Skill 时保留来源、版权声明和适用许可证。直接复用的上游材料应保持原文，修改改编版本时记录范围并重新运行相关评估。不要在未确认授权和脱敏前发布公司、客户或个人资料。

项目自研材料采用 MIT License，见根目录 `LICENSE`。该许可不覆盖第三方材料，各自的上游版权和许可证声明继续适用。发布真实案例前，先确认内容已获公开授权并完成必要脱敏。
