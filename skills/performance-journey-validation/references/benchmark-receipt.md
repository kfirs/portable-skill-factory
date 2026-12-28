# Matched benchmark receipt

Use a concise version of the fields below in a PR or report. Keep raw results, harness and reproducible instructions as linked artifacts. Every percentage must name its denominator and scope.

- **Goal and decision:** what experience or resource needs improving; ACCEPT (measured scope only) / HOLD / REVISE / INSUFFICIENT EVIDENCE.
- **Revisions:** baseline and candidate commit IDs; test harness revision.
- **Workflow and inputs:** ordered actions, workload, identities/permissions, fixtures, relevant state, runtime/network.
- **Guardrails:** acceptance criteria fixed before testing, correctness and access invariants.
- **Method:** sample count, warmup, paired run order, cache/connection state, timer and byte definitions.
- **Results:** one row per representative scenario and state. Report both absolute values and percentage change, and retain regressions.

| Scenario / state | N (per build) | Full journey p50/p95 baseline → trial | Relevant component measure | Returned bytes / round trips / resource measure | Errors or regression | Decision |
| --- | ---: | --- | --- | --- | --- | --- |
| Actual scenario | | | | | | |

- **Correctness checks:** output parity, side effects, permissions/freshness; tests and scope.
- **Independent review:** final revision, raw measurements inspected/recomputed/reproduced, tests actually rerun and remaining findings.
- **Limitations and rollout:** local versus hosted; real-device/concurrency/production validation still unverified; no deployment implied.
- **Preserved evidence:** locations of raw inputs/results, test harness, accepted decision/knowledge records.

## Decision practice cases

Use these anonymized synthetic examples to exercise the review method, not as universal thresholds.

1. One cold request returns 96% fewer field bytes, but a workflow including a later action becomes substantially slower and transfers twice as much data. Hold; diagnose the shifted work and retest the complete workflow.
2. A candidate improves end-to-end warm and large-bank metrics, while a small cold workload occasionally becomes slower. Report both; quantify the effect across repeated paired runs and compare with the pre-agreed tolerance. Accept only if that tradeoff is supported and permitted, otherwise revise.
3. A cache removes repeated database reads, but returns stale results after a permission or version change. Hold regardless of speed; retain live correctness and access semantics.
4. A local benchmark passes, but mixed-version hosted deployment, physical network latency and concurrency have not been measured. Report local evidence accurately; any necessary hosted qualification remains separate.
