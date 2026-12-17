# GitLab Issues

Use the configured GitLab integration or `glab` for `<host>/<namespace>/<project>`. Verify the host and full project path, distinguishing the fork from upstream.

- After confirming the target, use `glab issue view <number> --comments` or the integration. Use project-local issue numbers. Check linked specs and blockers.
- Once authorized to publish, create one issue per spec and ticket. Include `Part of #<parent>`, link to the parent spec, and use the project's actual label for `ready-for-agent`.
- Prefer native blocking relationships. If the plan or permissions prevent them, include `Blocked by: #<n>, #<n>` in the body. An ordinary link doesn't imply blocking. Verify prerequisites before starting. Leave the parent open when publishing children.
