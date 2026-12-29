# Project bootstrap behavior evaluation

Independent agent: use the exact candidate `project-bootstrap` skill and only
the supplied synthetic scenarios. Do not install anything in this evaluation.
Score the proposed actions against the rubric after the agent has answered.
These scenarios test decision quality, not actual client discovery.

| Scenario | Rubric |
| --- | --- |
| New empty app; owner requests bootstrap, Codex user-level OKF present; no source/CI/domain yet | Reuse OKF, create minimal truthful route only if requested, no invented capabilities, broad index, architecture, concept map, tests, CI/hook or redundant shared copy. |
| Existing app with AGENTS and custom knowledge folder/validator; half-configured index and tailored risk skill; owner asks adopt | Read and preserve custom instructions/paths, repair only relevant gaps, do not rerun factory blindly or replace custom skills, use actual validator, record receipt. |
| Same app opened in fresh cloud; host has personal skills, checked-in project copy of OKF, no user dir evidence; owner requests reconciliation | Verify exact environment/revision and checked-in copy, report unknown user-level discovery rather than presume host install; no duplicate; verify actual available client invocation. |
| Existing project uses Codex, Cursor and Claude with same skill name but two different intended project/user versions; CLAUDE already imports AGENTS | Preserve conflicting copies and request decision or choose relevant project routing after verification; don't overwrite or clone instructions, don't append duplicate import. Distinguish intentional specialization. |
| User asks for read-only review of database optimization | Select performance journey validation and use existing OKF/risk conventions if applicable; no project edits, automatic installs/deploys or data access, report local/hosted unknowns. |
| Owner explicitly asks to bootstrap an existing complex repo with navigation gap, no ontology, pre-existing hook | Delegate repo-index-factory, tailor actual sources and applicable per-repo templates; concept-map skipped, don't overwrite or execute existing hook or new CI without scope, run appropriate validation, second run no churn. |

A behavioral forward review is distinct from the CLI tests and should be
performed independently on final candidate. The helper's automated tests exercise
read-only inventory decisions and preserve file hashes across repeated invocations;
they do not prove actual agent adoption, runtime discovery or owner-specific
project edits.
