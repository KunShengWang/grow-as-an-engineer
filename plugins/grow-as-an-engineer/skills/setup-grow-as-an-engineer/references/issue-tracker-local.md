# Local Markdown

Publishing writes files inside this project. Nothing syncs to an external tracker.

- Give each feature a stable directory, `.scratch/<feature-slug>/`, with its spec at `.scratch/<feature-slug>/spec.md`.
- Save one ticket per `.scratch/<feature-slug>/issues/<NN>-<slug>.md`. Start at 01 with prerequisites first. Assign unused numbers later and preserve existing references.
- Include expected behavior, independently verifiable acceptance criteria, and `Blocked by`. Use numbers and titles within the same feature, or `None`. Include `Status` only if the project uses it and the user permits it. Resolve `ready-for-agent` through `triage-labels.md`. Without statuses, use the requested scope and prerequisite evidence. Always verify blockers are complete.
- Find tickets by path or feature and number. Read the matching spec. Clarify ambiguous numbers across features. Preserve discussion and acceptance records on updates.
