# 需求与任务 · GitHub Issues

目标仓库为 `<owner>/<repo>`。通过项目配置的 GitHub 集成或 `gh` 工作。使用 CLI 时显式指定 `--repo <owner>/<repo>`，用 `gh repo view <owner>/<repo> --json nameWithOwner` 核实归属，避免在 fork 的上游误发。

- 读取工单可用 `gh issue view <number> --repo <owner>/<repo> --json number,title,body,labels,comments`。同时检查关联需求、父工单和阻塞关系。
- 获得发布授权后，每份需求和每个任务分别建立 Issue。任务关联父需求，用项目中与 `ready-for-agent` 对应的实际标签。无原生子工单支持时在正文标记 `Part of #<parent>`。
- 依赖优先使用 GitHub 的原生 blocked-by 关系。工具或仓库不支持时，在任务正文写 `Blocked by: #<n>, #<n>`。核实每个阻塞项已完成再开始。发布任务本身不关闭父工单。
