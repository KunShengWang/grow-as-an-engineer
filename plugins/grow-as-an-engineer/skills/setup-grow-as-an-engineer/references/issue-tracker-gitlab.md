# 需求与任务 · GitLab Issues

目标项目为 `<host>/<namespace>/<project>`。通过项目配置的 GitLab 集成或 `glab` 工作，核实主机和完整项目路径，避免在 fork 的上游误发。

- 在确认目标后，用 `glab issue view <number> --comments` 或相应集成查看工单，核对关联需求与阻塞项。编号采用目标项目内的 Issue 编号。
- 获得发布授权后，每份需求和每个任务分别建立 Issue。任务标注 `Part of #<parent>` 并关联父需求，使用项目中与 `ready-for-agent` 对应的实际标签。
- 优先使用平台的原生阻塞关系。若当前套餐或权限不支持，保留正文 `Blocked by: #<n>, #<n>`。一般关联不等于阻塞。前置任务完成后再执行，不因发布子任务而关闭父工单。
