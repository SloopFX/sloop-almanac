# Name Themes (Neutral A–Z Set)
Analysis of each proposed neutral/action-oriented module name in `sloop-module-names-az-neutral.md` with theme tags and short rationale. Notes column highlights potential confusion or naming risk, including your specific feedback.

Theme keys:
- Synchronization — State alignment, ordering
- Flow — Streams, pipelines, lifecycle
- Scheduling — Priority, windows, rate
- Routing — Paths, sharding, partitioning
- Resources — Allocation, capacity, backpressure
- Reliability — Retries, failover, graceful ops
- Observability — Metrics, logs, traces, analysis
- Identity — IDs, auth, versioning
- Optimization — Tuning, cost, utility
- Data — Transforms, schemas, materialization
- Policy — Preconditions, enforcement, safety

---

### A
- sloop-align — Synchronization — Bring views into agreement
- sloop-amplify — Optimization — Boost weight/priority of valuable work
- sloop-aggregate — Data — Combine partial results
- sloop-allocate — Resources — Assign capacity by demand/priority
- sloop-analyze — Observability — Evaluate metrics/logs for decisions

### B
- sloop-boost — Optimization — Accelerate selected lanes
- sloop-buffer — Resources — Absorb bursts; smooth flow
- sloop-balance — Resources — Distribute load evenly
- sloop-batch — Flow — Group operations for efficiency
- sloop-benchmark — Observability — Measure performance vs. targets

### C
- sloop-calibrate — Optimization — Auto‑tune parameters from live data
- sloop-cache — Data — Materialize hot data near compute
- sloop-converge — Synchronization — Drive replicas to one state
- sloop-compress — Data — Reduce payload size
- sloop-connect — Routing — Establish/reuse reliable links

### D
- sloop-dispatch — Routing — Send tasks to executors
- sloop-dedupe — Reliability — Remove duplicates safely
- sloop-defer — Scheduling — Delay/retry with policies
- sloop-diff — Data — Compute minimal changes
- sloop-drain — Reliability — Graceful shutdown of in‑flight work

### E
- sloop-encode — Data — Efficient serialization
- sloop-equalize — Optimization — Normalize quality across lanes
- sloop-estimate — Observability — Predict cost/latency
- sloop-enrich — Data — Augment events with derived fields
- sloop-enforce — Policy — Apply constraints and checks

### F
- sloop-factor — Optimization — Expose tunable knobs/axes
- sloop-flow — Flow — Orchestrate streams/pipelines
- sloop-filter — Policy — Admit only relevant signals/events
- sloop-fuse — Flow — Combine signals/streams safely
- sloop-fallback — Reliability — Degrade gracefully under stress

### G
- sloop-gradient — Optimization — Steer along improvement direction
- sloop-gain — Optimization — Control‑loop amplification
- sloop-gate — Policy — Preconditions and admission control
- sloop-group — Data — Cohort related items for processing
- sloop-guard — Policy — Protect sensitive operations/resources

### H
- sloop-hash — Identity — Content addressing; immutable IDs
  - Note: may read as “noise” to some; also visually close to `sloop-host`. Alternatives: `sloop-id`, `sloop-digest`.
- sloop-heartbeat — Synchronization — Liveness/health beacons
- sloop-hysteresis — Reliability — Stabilize flapping with thresholds
- sloop-handshake — Routing — Session/protocol agreement
- sloop-harden — Policy — Strengthen configs; reduce risk

### I
- sloop-index — Data — Fast lookups over symbols/refs
- sloop-ingest — Flow — Reliable intake of external streams
- sloop-isolate — Routing — Separate lanes to avoid interference
- sloop-inspect — Observability — Debug/trace internal state
- sloop-init — Reliability — Consistent initialization

### J
- sloop-join — Data — Join streams/sets by keys/time
- sloop-jitter — Observability — Measure/mitigate timing variance
- sloop-journal — Reliability — Durable append‑only log
- sloop-jobs — Scheduling — Define and manage work items
- sloop-jump — Flow — Seek/fast‑forward to target state

### K
- sloop-kernel — Data — Core primitives/inner loops
- sloop-keying — Policy — Mode selection; “music key” metaphor works for operational modes
  - Note: positive connotation; conveys setting the mode/scale across agents.
- sloop-keepalive — Reliability — Maintain active connections
- sloop-keep — Policy — Retention rules for data/policy
- sloop-kickstart — Reliability — Bootstrap initial state

### L
- sloop-limit — Resources — Rate/volume ceilings
- sloop-level — Resources — Normalize resource usage
- sloop-latch — Synchronization — One‑shot barrier for phase changes
- sloop-log — Observability — Append events for audit/replay
- sloop-locate — Routing — Discover services/resources

### M
- sloop-merge — Synchronization — Safe combination of states
- sloop-monitor — Observability — Metrics/alerts monitoring
- sloop-materialize — Data — On‑demand concrete artifacts
- sloop-map — Data — Record transforms/mapping
- sloop-metrics — Observability — Measurement collection/exposure

### N
- sloop-normalize — Data — Canonical formats/values
- sloop-notify — Flow — Publish state changes
- sloop-nudge — Scheduling — Gentle adjustments to priority/route
- sloop-namespace — Policy — Scoped grouping/isolation
- sloop-negotiate — Policy — Resolve competing intents

### O
- sloop-optimize — Optimization — Improve objective under constraints
- sloop-orchestrate — Flow — Coordinate steps/dependencies
- sloop-observe — Observability — Traces/logs/metrics collection
- sloop-offload — Resources — Shift work to better executors
- sloop-order — Synchronization — Enforce sequencing

### P
- sloop-pipeline — Flow — Staged processing graphs
- sloop-prioritize — Scheduling — Rank work by utility/urgency
- sloop-partition — Routing — Shard to reduce contention
- sloop-publish — Flow — Emit events to subscribers
- sloop-preempt — Scheduling — Reclaim resources for priority work

### Q
- sloop-queue — Flow — Ordered buffering/delivery
- sloop-quorum — Synchronization — Agreement helpers for consensus
- sloop-quota — Resources — Tenant/lane caps
- sloop-query — Data — Indexed lookups/search
- sloop-quarantine — Policy — Isolate suspect inputs/actors

### R
- sloop-route — Routing — Direct work to destinations
- sloop-resolve — Synchronization — Deterministic reconciliation
- sloop-retry — Reliability — Jitter/backoff retries
- sloop-reconcile — Synchronization — Two‑way merge for final consistency
- sloop-replay — Reliability — Deterministic re‑execution from logs

### S
- sloop-sync — Synchronization — Align distributed state (CRDT aware)
  - Note: rhymes with “sink”; alternatives: `sloop-synchronize`, `sloop-cohere`, `sloop-stitch` (added).
- sloop-stream — Flow — Continuous, replayable event flow
- sloop-schedule — Scheduling — Execution windows/priorities
- sloop-stitch — Data — Group changes into atomic units
- sloop-snapshot — Data — Point‑in‑time capture

### T
- sloop-throttle — Resources — Backpressure/rate limiting
- sloop-trace — Observability — End‑to‑end correlation
- sloop-timeout — Reliability — Bound latencies; fail fast
- sloop-transact — Data — Atomic operation groups
- sloop-translate — Data — Protocol/encoding conversion

### U
- sloop-unify — Synchronization — Single coherent view
- sloop-update — Flow — Incremental application of change
- sloop-unlock — Reliability — Safe resource release
- sloop-upsert — Data — Idempotent insert/update
- sloop-uplink — Flow — Upstream control/results channel

### V
- sloop-verify — Policy — Validate inputs/results/contracts
- sloop-version — Identity — Track and compare revisions
- sloop-direction — Routing — Orientation metadata; avoids “embedding vector” conflation
  - Note: deliberately replaces `vector` to reduce confusion with embeddings.
- sloop-view — Data — Project state into consumable shapes
- sloop-vitals — Observability — Health/SLO probes

### W
- sloop-window — Data — Aggregation windows (time/count)
- sloop-watch — Observability — Reactive state observers
- sloop-witness — Observability — Tamper‑evident audit records
- sloop-warmup — Reliability — Prime caches/JIT before load
- sloop-weigh — Optimization — Estimate value vs. cost

### X
- sloop-xform — Data — Transform structures/codecs
- sloop-xmit — Flow — Transmit with delivery guarantees
- sloop-xor — Data — Differential merge/compare
- sloop-xid — Identity — Correlation IDs for tracing
- sloop-xref — Data — Cross‑references/links

### Y
- sloop-yield — Scheduling — Cooperative fairness
- sloop-yardstick — Observability — Benchmarks/SLO checks
- sloop-yank — Data — Fast retrieval
- sloop-yoke — Flow — Couple related tasks/resources
- sloop-yarn — Observability — Narrative summaries of events

### Z
- sloop-zip — Data — Compression/packing
  - Note: technically correct but stylistically weak; alternatives: `sloop-compress` (C), `sloop-pack` (P).
- sloop-zero — Reliability — Reset to baseline
- sloop-zone — Policy — Scoped boundaries/isolation
- sloop-zen — Optimization — Stability‑biased mode
- sloop-zeta — Optimization — Tunable gain factor in controllers

