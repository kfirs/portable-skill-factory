# Project knowledge

Use `$okf-capabilities` for project behavior questions, implementation, and PR
review. If your client does not load skills, follow this section directly.
Start at the project's capability index (for example,
`agents-output/capabilities/index.md`); set this path to the actual location
when adopting the template. Open the closest card and verify it against the
current code or tests. Follow a linked decision for historical rationale.
Distinguish current code from a deployment or record you have not checked.

For implementation, inspect the whole diff, including new files not already
linked from the wiki. In the same PR, update the affected card when behavior
changes; use local templates and refresh evidence and routing as needed.
Record accepted durable decisions and link them to affected cards. Do not
rewrite cards for a behavior-preserving refactor with valid references.
For read-only work, report stale cards without editing.

Run the project's wiki validator if available. A changed-file check is advisory,
not proof that all behavior changes are documented. In the PR summary, list
the changed cards and actual validation results, or give a specific no-change
reason. Report any check you could not run.
