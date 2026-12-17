# GitHub Issues

Target `<owner>/<repo>` through the configured GitHub integration or `gh`. Pass `--repo <owner>/<repo>` explicitly and verify ownership with `gh repo view <owner>/<repo> --json nameWithOwner`. Check fork versus upstream.

- Read with `gh issue view <number> --repo <owner>/<repo> --json number,title,body,labels,comments`. Check related specs, parents, and blockers.
- Once authorized to publish, create one issue per spec and ticket. Link tickets to the parent spec and use the actual label mapped to `ready-for-agent`. Without native sub-issues, include `Part of #<parent>` in the body.
- Prefer native blocked-by relationships. If unsupported, write `Blocked by: #<n>, #<n>` in the body. Verify all blockers are complete before starting. Publishing children doesn't close the parent.
