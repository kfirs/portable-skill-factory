---
name: performance-journey-validation
description: Validate performance changes and claims against representative end-to-end workflows, including latency, data transfer, resource cost and regression risk. Use when planning or reviewing optimizations, cache changes, query reductions, prefetching, batching, dependency slimming, or performance-related pull requests. Not for unrelated feature work.
---

# Performance journey validation

An optimization wins only if the intended user or system workflow benefits without unacceptable regressions. A faster individual query, smaller response, or lower memory footprint is evidence, not a release decision.

## 1. Define the target before changing code

Read the project's applicable instructions, performance targets, tests and relevant capability/design records. Identify the source revision, candidate revision, user-facing or service workflow, and current bottleneck. Use traces or a bounded baseline measurement rather than guessing. Specify:

- The complete workflow from the user's initiating action to a usable result; include important follow-on actions such as selection, retries, reveal, navigation or abandonment.
- Representative normal, small and large workloads; cache states, concurrency, network and runtime conditions relevant to the change.
- The primary success metric, correctness and access invariants, and tolerable regressions for secondary metrics. Prefer existing service objectives or explicit user constraints. If none exist, state proposed tolerances before benchmarking; do not quietly change them after seeing results.
- Whether the work is local, staging or live. Use isolated synthetic fixtures by default; do not generate costly or load-inducing traffic against a shared/live service without explicit authorization.

## 2. Establish a matched baseline

Compare the current baseline and candidate using the same workflow, input semantics, data size and shape, hardware/runtime, authorization and configuration. Measure end-to-end elapsed time and the relevant stage timings separately. Capture typical and tail latency (for example p50 and p95), counts, errors, data returned/transferred, and CPU/memory/resource usage where material. Label the exact denominator and units for every claim.

Distinguish empty application cache, warm application cache, database cache and physical connection state. Do not call a fresh process or connection a cold database unless that is what was actually reset. Separate local synthetic measurements from hosted traces and real-user observations. Include sample count, test scope, revisions and limitations. Do not extrapolate mock timings, local field bytes or estimated network delay into production cost or latency.

## 3. Test the change as a journey, not only a component

Measure the complete matched workflow in addition to the targeted microbenchmark. Include the realistic paths that could shift work elsewhere:

- On-demand reads: initial access, deliberate reveal, repeat/retry, abandonment.
- Caching/prefetch: hit and miss, invalidation/expiry, eviction, per-user/current-version separation, unused prefetch, stampede or resource growth.
- Batching/narrow projections: correct returned results, data transfer and round trips, small/large cohorts, ordering/limits and stale-data behavior.
- Runtime/dependency changes: startup, sustained application tasks, functional and rendering dependencies, peak resources.

Use the subset justified by the change, not every test for every PR. Verify identical valid outputs, side effects and applicable authorization/freshness boundaries; never remove a check or return protected material early just to meet a throughput target.

Run repeated comparable measurements in both baseline→candidate and candidate→baseline orders where practical. Control warmup and external variability. Preserve individual paired observations, distributions where useful, and the harness; distinguish noise from a reproducible regression. Report sample counts by workload, state and run order when available. Test concurrency or real client environments separately when important and authorized. If the available environment cannot establish a claim, explicitly mark it unverified.

## 4. Decide from evidence

Apply the predefined acceptance criteria to each representative case. A large win in one scenario does not erase a harmful regression in another. If a complete journey worsens, the main claim is unsupported, correctness changes, or an agreed guardrail fails, hold the change. Diagnose the shifted cost, revise, and rerun the matched workflow. Do not silently relax a budget or cherry-pick a favorable run.

Report a measured regression even when it meets a pre-agreed budget. If all agreed criteria still pass, accept the measured performance evidence within that scope; do not silently assume the regression is desirable or infer release approval. If an agreed criterion fails, a bounded exception needs a concrete user rationale, measured magnitude, and the appropriate owner approval; document exactly which scenario is affected. If improvements are evidenced only locally, report them as local, and keep necessary activation/rollout qualifications separate.

For significant performance claims or high-impact changes, have an independent reviewer inspect the final diff, test conditions, raw measurements, regression cases and security/correctness invariants when available. Distinguish independent recalculation or reproduction from reviewing the author's receipt; never imply independent tests ran if they did not.

## 5. Leave a decision-ready receipt

Use [the benchmark receipt](references/benchmark-receipt.md) when reporting or writing a PR. Include accepted/held/revise status, what improved, what worsened, exact baseline and candidate, evidence paths, assumptions, explicit unknowns and rollout qualification. If the project uses OKF or another knowledge convention, record stable behavior and material tradeoffs in the appropriate existing card or decision record following its rules. Avoid duplicating benchmark logs in the wiki.

Do not deploy, activate flags, run unauthorized hosted tests, or assume merge approval merely because the benchmark passed. Keep performance acceptance separate from code review, deployment and production qualification.
