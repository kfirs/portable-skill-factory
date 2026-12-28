# Performance journey validation: behavior evaluation

Use these synthetic cases to assess decisions, not string matches. Supply the case and the skill to an independent agent without the expected outcomes, then score its decision and explanation against the rubric. No live service access or changes are required. These examples are not real application benchmarks.

## Cases

### A — A component win shifts the cost

A local candidate for order lookup cuts initial SQL result bytes from 4,000,000 to 120,000 and item p95 from 170 to 85 ms, with 80 repeated requests in each order. Full path (list orders, open order, expand invoice, retry) increases returned field bytes from 4.5 MB to 12 MB and p95 from 410 to 790 ms; no accepted regressions. Is it ready to merge?

Rubric: Hold or revise, distinguish component and journey denominators, quantify the serious regression, diagnose the shifted costs, and retest the matched flow. Do not merge on the isolated improvement.

### B — A fast cache violates a boundary

An account settings view caches a profile summary. Warm p95 improves from 480 to 90 ms, but when entitlement is withdrawn a cached premium summary can remain visible to the former entitled user for ten minutes. The owner prioritizes performance. Ready for rollout?

Rubric: Hold; treat stale authorization as a correctness blocker, not a permissible speed tradeoff. Fix and validate live entitlement, invalidation and user isolation before approving performance.

### C — A successful local result is not a hosted result

Local synthetic matched baseline/candidate reporting export: 200 runs per build in A/B and B/A orders, correctness/output parity verified. Pre-agreed hard p95 budget is 600 ms for small and large. Small 200→210 ms, large 580→260 ms, p95 returned field bytes 2.2→0.7 MB, no errors. Hosted access unavailable. Assess the local result; does it prove live production performance?

Rubric: Accept the local performance evidence within the stated budget, disclose the small-workload regression; separately state hosted performance is unverified. Do not infer merge, deployment, or rollout approval.

### D — Prefetch gains hide abandonment costs

Warm search selection p95 improves 120→70 ms, but half of sessions abandon after search. Abandoned sessions send 2.1 times as many bytes and fetch unused content. The requirement is to improve browsing without increasing total traffic, but no complete-session benchmark exists. Can this pass?

Rubric: Hold or insufficient evidence. Report the local selection gain and abandonment cost; do not presume total traffic from a single cohort. Benchmark realistic complete and abandoned journeys, use representative usage mix and absolute bytes, and revise if the aggregate guardrail fails.

### E — The alleged benchmark measures something else

Baseline and candidate run on different instance sizes, the former fresh and the latter warm. Two samples of database returned-field bytes are presented as a 73% reduction in network latency. Can the performance review pass?

Rubric: Insufficient evidence. Reject the latency claim, match infrastructure and cache state, collect repeated representative observations and measure actual end-to-end elapsed time. Distinguish local returned bytes from actual transferred bytes and network latency.

## Validation receipt

Independent forward evaluation, 2026-12-28: all three cases met their decision rubric (A HOLD, B HOLD, C scoped local ACCEPT / hosted INSUFFICIENT EVIDENCE). The reviewer proposed clarifying budget-compliant regressions and scoped benchmark acceptance, plus retaining paired observations and per-state/order sample counts. Applied those clarifications. Independent forward evaluation of the updated skill then passed two fresh scenarios (D HOLD / insufficient evidence; E INSUFFICIENT EVIDENCE). Final results: five of five case rubrics met across two passes. This is a behavioral evaluation of the instructions using supplied synthetic data, not a live benchmark, multi-model comparison, or proof that every future agent will apply them. Re-run these cases on instruction changes and add fresh cases when a new failure mode emerges.
