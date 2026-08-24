# Sloop Top 20 Essential Modules
## Prioritized by Technical Impact & Branding Strength

---

## Selection Criteria

Each module rated on:
1. **Technical Necessity** (1-10) — Required for core functionality
2. **Metaphor Clarity** (1-10) — Name communicates purpose intuitively
3. **Branding Power** (1-10) — Memorable, differentiating, emotionally resonant
4. **Composability** (1-10) — Enables other modules, minimal dependencies

**Selection Threshold**: Total score ≥ 32/40

---

## The Top 20

### Tier 1: Foundation (Must-Have Core)

#### 1. **sloop-anchor**
*Content-addressed references; immutable pointers for forward-only navigation*

- **Technical**: 10/10 — Foundational to entire append-only model
- **Metaphor**: 10/10 — "Anchor" = stable reference point (perfect nautical fit)
- **Branding**: 10/10 — Iconic, instantly communicates stability
- **Composability**: 10/10 — Every module depends on stable references
- **TOTAL**: 40/40 ⭐

**Why #1**: The entire Sloop philosophy (forward-only, content-addressed) lives here. Without anchors, nothing else works.

---

#### 2. **sloop-sideband**
*Metadata channel; intent and context alongside data*

- **Technical**: 10/10 — Enables proactive conflict avoidance
- **Metaphor**: 9/10 — Signal theory term, clear to engineers
- **Branding**: 9/10 — Unique differentiator vs Git/OT
- **Composability**: 9/10 — Powers waterline, orthoflow, valve decisions
- **TOTAL**: 37/40 ⭐

**Why #2**: The "secret sauce" — intent signaling that prevents conflicts before they happen. Core to MIMO coordination metaphor.

---

#### 3. **sloop-waterline**
*Capacity allocation; water-filling optimization*

- **Technical**: 9/10 — Implements core resource distribution algorithm
- **Metaphor**: 10/10 — "Fill to the waterline" = visual, intuitive
- **Branding**: 10/10 — Ties to "57 knots" nautical theme, memorable
- **Composability**: 8/10 — Uses gauge, sideband; powers scheduling
- **TOTAL**: 37/40 ⭐

**Why #3**: The optimization engine. Water-filling from Shannon theory applied to compute allocation = technical + marketing gold.

---

#### 4. **sloop-pulse**
*Heartbeat coordination; regular cadence signals*

- **Technical**: 9/10 — Liveness detection, timing foundation
- **Metaphor**: 10/10 — Universal (biological + musical resonance)
- **Branding**: 9/10 — "Feel the pulse" = alive, rhythmic
- **Composability**: 8/10 — Drives phaselock, clock, cadence
- **TOTAL**: 36/40 ⭐

**Why #4**: Simple, powerful, universal. Every distributed system needs heartbeats; "pulse" makes it human.

---

#### 5. **sloop-phaselock**
*Synchronization; lock onto reference frequency*

- **Technical**: 10/10 — Core timing sync (HLC implementation)
- **Metaphor**: 8/10 — Radio/PLL term, clear to technical audience
- **Branding**: 8/10 — "Phase-lock your workflow" = strong tagline
- **Composability**: 9/10 — Foundation for sync, clock, align
- **TOTAL**: 35/40 ⭐

**Why #5**: The synchronization primitive. Borrowed from signal processing, maps perfectly to distributed time.

---

### Tier 2: Coordination (High-Value Features)

#### 6. **sloop-valve**
*Flow control; circuit breakers and backpressure*

- **Technical**: 9/10 — Essential for stability under load
- **Metaphor**: 10/10 — Physical valve = control flow (perfect analogy)
- **Branding**: 8/10 — "Turn the valve" = actionable, visual
- **Composability**: 7/10 — Defensive layer, protects other modules
- **TOTAL**: 34/40 ⭐

**Why #6**: Safety mechanism. Prevents cascade failures, maps to intuitive physical control.

---

#### 7. **sloop-beacon**
*Reference markers; shared pointers to canonical state*

- **Technical**: 8/10 — Navigation primitive for distributed state
- **Metaphor**: 10/10 — Lighthouse/beacon = guidance (nautical strength)
- **Branding**: 9/10 — "Follow the beacon" = clarity, direction
- **Composability**: 7/10 — Works with anchor, reference, promote
- **TOTAL**: 34/40 ⭐

**Why #7**: Complements anchor with dynamic navigation. Nautical metaphor reinforces Sloop identity.

---

#### 8. **sloop-orthoflow**
*Interference management; orthogonal work spaces*

- **Technical**: 9/10 — Core conflict avoidance (lane partitioning)
- **Metaphor**: 7/10 — "Ortho" = orthogonal (technical but learnable)
- **Branding**: 8/10 — Unique term, signals sophistication
- **Composability**: 9/10 — Enables lane, partition, isolate
- **TOTAL**: 33/40 ⭐

**Why #8**: The MIMO magic — orthogonal channels = zero interference. Technical term with high explanatory power.

---

#### 9. **sloop-chorus**
*Consensus building; many voices converge to one output*

- **Technical**: 8/10 — Quorum/voting abstraction
- **Metaphor**: 10/10 — Musical harmony = beautiful consensus metaphor
- **Branding**: 9/10 — "Sing in chorus" = collaborative, unified
- **Composability**: 6/10 — Higher-level pattern, depends on quorum
- **TOTAL**: 33/40 ⭐

**Why #9**: Consensus with poetry. Transforms dry "quorum" into harmonious collaboration.

---

#### 10. **sloop-weather**
*Condition tuning; exploration/exploitation dial*

- **Technical**: 8/10 — Adaptive parameter tuning (Beaufort scale)
- **Metaphor**: 9/10 — "Sail in good weather" = adaptive wisdom
- **Branding**: 10/10 — "57 knots" callback, nautical strength
- **Composability**: 6/10 — Meta-controller, tunes other modules
- **TOTAL**: 33/40 ⭐

**Why #10**: Embodies "operate below the storm" philosophy. Ties entire brand to nautical mastery.

---

### Tier 3: Infrastructure (Essential Plumbing)

#### 11. **sloop-clock**
*Temporal ordering; HLC/vector clock implementations*

- **Technical**: 10/10 — Foundation for all ordering
- **Metaphor**: 7/10 — Literal, but clear
- **Branding**: 6/10 — Generic name, low differentiation
- **Composability**: 10/10 — Everything depends on time
- **TOTAL**: 33/40 ⭐

**Why #11**: Unglamorous but critical. Hybrid Logical Clocks = causality without perfect sync.

---

#### 12. **sloop-trace**
*Execution tracking; follow operation paths*

- **Technical**: 9/10 — Observability foundation (OpenTelemetry)
- **Metaphor**: 8/10 — "Follow the trace" = detective work
- **Branding**: 7/10 — Common term, but essential for debugging
- **Composability**: 8/10 — Enables witness, inspect, gauge
- **TOTAL**: 32/40 ⭐

**Why #12**: Observability is non-negotiable. Traces connect all operations into narratives.

---

#### 13. **sloop-lease**
*Short-term reservations; time-bound resource access*

- **Technical**: 9/10 — Prevents stale writes (fencing tokens)
- **Metaphor**: 8/10 — "Lease a room" = temporary ownership
- **Branding**: 7/10 — Clear but not exciting
- **Composability**: 8/10 — Powers lock, fence, reserve patterns
- **TOTAL**: 32/40 ⭐

**Why #13**: Solves the "two tenants" problem in distributed locking. Fencing tokens = correctness.

---

#### 14. **sloop-stream**
*Continuous flow; unbounded data sequences*

- **Technical**: 9/10 — Durable log abstraction (NATS/Kafka)
- **Metaphor**: 7/10 — Flow metaphor, but generic
- **Branding**: 7/10 — Common term in streaming space
- **Composability**: 9/10 — Foundation for journal, replay, publish
- **TOTAL**: 32/40 ⭐

**Why #14**: The durable backbone. All events flow through streams for replay/audit.

---

#### 15. **sloop-envelope**
*Message framing; wrap data with metadata/context*

- **Technical**: 8/10 — Protocol abstraction layer
- **Metaphor**: 8/10 — "Envelope carries letter" = clear packaging
- **Branding**: 7/10 — Familiar but not distinctive
- **Composability**: 9/10 — Every message uses envelopes
- **TOTAL**: 32/40 ⭐

**Why #15**: The protocol wrapper. Sideband data + main data = envelope format.

---

### Tier 4: Advanced Coordination

#### 16. **sloop-lighthouse**
*Navigation beacons; orientation and status signals*

- **Technical**: 7/10 — Status broadcast, less critical than beacon
- **Metaphor**: 10/10 — Iconic nautical imagery
- **Branding**: 9/10 — "See the lighthouse" = safe harbor
- **Composability**: 6/10 — Observability aid, not foundational
- **TOTAL**: 32/40 ⭐

**Why #16**: Strongest nautical metaphor. Less technical necessity, high brand value.

---

#### 17. **sloop-unison**
*Convergence; many contributors, one result*

- **Technical**: 7/10 — CRDT convergence abstraction
- **Metaphor**: 9/10 — Musical unity, powerful imagery
- **Branding**: 9/10 — "Work in unison" = teamwork
- **Composability**: 7/10 — Higher-level pattern over sync
- **TOTAL**: 32/40 ⭐

**Why #17**: Marketing poetry meets technical reality. CRDT = automatic unison.

---

#### 18. **sloop-witness**
*Observation; record what happened*

- **Technical**: 8/10 — Event logging, audit trail
- **Metaphor**: 8/10 — Legal/testimony connotation = trust
- **Branding**: 8/10 — "Witness to truth" = verifiable
- **Composability**: 8/10 — Works with trace, journal, replay
- **TOTAL**: 32/40 ⭐

**Why #18**: Tamper-evident logging. "Witness" = legal-grade observability.

---

#### 19. **sloop-gauge**
*Measurement utilities; track performance metrics*

- **Technical**: 8/10 — Metrics collection (Prometheus-style)
- **Metaphor**: 7/10 — Nautical instrument (depth gauge, wind gauge)
- **Branding**: 7/10 — Clear but utilitarian
- **Composability**: 10/10 — Every module needs metrics
- **TOTAL**: 32/40 ⭐

**Why #19**: The instrumentation layer. Waterline decisions need gauge data.

---

#### 20. **sloop-helm**
*Steering control; direct overall flow*

- **Technical**: 7/10 — High-level orchestration
- **Metaphor**: 9/10 — Ship's wheel = command & control
- **Branding**: 9/10 — "Take the helm" = leadership
- **Composability**: 7/10 — Coordinates rudder, steer, navigate
- **TOTAL**: 32/40 ⭐

**Why #20**: Nautical command center. Less critical technically, high brand resonance.

---

## Honorable Mentions (Just Missed Top 20)

### 21. **sloop-cadence** (31/40)
*Timing control; rhythmic coordination patterns*
- Strong rhythm metaphor, but `pulse` already covers timing

### 22. **sloop-converge** (31/40)
*Merge strategies; CRDT-style conflict-free joining*
- Core CRDT abstraction, but `unison` captures same spirit

### 23. **sloop-throttle** (31/40)
*Rate limiting; control flow speed*
- Essential flow control, but `valve` is more versatile

### 24. **sloop-relay** (31/40)
*Handoff protocol; pass work cleanly*
- Agent coordination, but less foundational than `lease`

### 25. **sloop-zephyr** (30/40)
*Gentle flow; steady lightweight progress*
- Beautiful metaphor, but functionality overlaps `pulse`/`flow`

---

## Module Interaction Map

### Core Dependencies (→ depends on)
```
sloop-anchor (foundation)
  → sloop-clock (for timestamped refs)
  → sloop-envelope (for transport)

sloop-sideband
  → sloop-envelope (wraps intent)
  → sloop-stream (publishes to)

sloop-waterline
  → sloop-gauge (reads metrics)
  → sloop-sideband (consumes intent)
  → sloop-lease (allocates via)

sloop-phaselock
  → sloop-clock (implements via)
  → sloop-pulse (driven by)

sloop-orthoflow
  → sloop-sideband (detects via)
  → sloop-lease (enforces via)

sloop-valve
  → sloop-gauge (monitors via)
  → sloop-pulse (triggers on)
```

### Composition Patterns
```
// Navigation Stack
beacon → lighthouse → helm → anchor

// Synchronization Stack
pulse → phaselock → clock → stream

// Optimization Stack
gauge → sideband → waterline → orthoflow

// Observability Stack
trace → witness → gauge
```

---

## Quick Start Recommendations

### Minimal Viable Sloop (5 modules)
For proof-of-concept or learning:
1. `sloop-anchor` — References
2. `sloop-pulse` — Liveness
3. `sloop-stream` — Durability
4. `sloop-envelope` — Messaging
5. `sloop-valve` — Safety

### Production Ready (12 modules)
Add coordination and optimization:
6. `sloop-sideband` — Intent signaling
7. `sloop-waterline` — Resource allocation
8. `sloop-phaselock` — Synchronization
9. `sloop-clock` — Temporal ordering
10. `sloop-orthoflow` — Conflict avoidance
11. `sloop-trace` — Observability
12. `sloop-lease` — Resource locking

### Enterprise Suite (All 20)
Full feature set with branding strength:
13. `sloop-beacon` — Navigation
14. `sloop-chorus` — Consensus
15. `sloop-weather` — Adaptive tuning
16. `sloop-lighthouse` — Status broadcast
17. `sloop-unison` — CRDT abstraction
18. `sloop-witness` — Audit logging
19. `sloop-gauge` — Metrics
20. `sloop-helm` — Orchestration

---

## Branding Power by Category

### Strongest Nautical Metaphors (Brand Identity)
1. **anchor** (10/10) — Foundational icon
2. **lighthouse** (10/10) — Safe harbor imagery
3. **beacon** (10/10) — Guiding light
4. **waterline** (10/10) — Visual, intuitive
5. **helm** (9/10) — Command & control

### Strongest Technical Terms (Engineer Appeal)
1. **phaselock** (10/10) — Signal processing precision
2. **orthoflow** (9/10) — MIMO orthogonality
3. **sideband** (9/10) — Metadata channel
4. **waterline** (9/10) — Shannon water-filling
5. **clock** (10/10) — HLC foundation

### Strongest Marketing Terms (Executive Appeal)
1. **unison** (9/10) — Harmony, teamwork
2. **chorus** (9/10) — Collaborative convergence
3. **weather** (10/10) — "57 knots" wisdom
4. **pulse** (9/10) — Alive, rhythmic
5. **witness** (8/10) — Trust, verifiability

---

## Implementation Priority Order

### Phase 1: Foundation (Week 1-2)
```
1. sloop-anchor
2. sloop-clock
3. sloop-envelope
4. sloop-pulse
```

### Phase 2: Transport (Week 3-4)
```
5. sloop-stream
6. sloop-sideband
7. sloop-phaselock
```

### Phase 3: Coordination (Week 5-6)
```
8. sloop-lease
9. sloop-orthoflow
10. sloop-valve
```

### Phase 4: Optimization (Week 7-8)
```
11. sloop-gauge
12. sloop-waterline
13. sloop-weather
```

### Phase 5: Advanced Features (Week 9-10)
```
14. sloop-beacon
15. sloop-chorus
16. sloop-trace
17. sloop-witness
```

### Phase 6: Polish (Week 11-12)
```
18. sloop-lighthouse
19. sloop-unison
20. sloop-helm
```

---

## Marketing Messaging by Module

### For Developers
- **anchor**: "Content-addressed refs: Git's object model without the merge pain"
- **sideband**: "Broadcast intent before edits — conflicts vanish"
- **waterline**: "Shannon's water-filling for your compute budget"
- **phaselock**: "HLC synchronization: causality without clock sync"

### For Architects
- **orthoflow**: "Partition work into orthogonal lanes — zero interference by design"
- **valve**: "Circuit breakers at every layer — fail safe, not silent"
- **chorus**: "Quorum consensus with musical grace"
- **stream**: "Kafka/NATS abstraction — replay any decision"

### For Executives
- **weather**: "Operate at 57 knots: optimal speed, zero turbulence"
- **unison**: "Many contributors, one result — automatically"
- **witness**: "Tamper-evident audit trail for every operation"
- **lighthouse**: "Navigate complexity with confidence"

---

## The Sloop Core Philosophy (Restated)

These 20 modules embody:

1. **Forward, Never Back** — `anchor`, `beacon`, `promote` (implied)
2. **Signal Over Noise** — `sideband`, `orthoflow`, `filter` (implied)
3. **Calm Speed** — `waterline`, `weather`, `valve`
4. **Light Scaffolding** — `envelope`, `stream`, `clock`
5. **Earned Trust** — `chorus`, `lease`, `witness`
6. **Observable Rhythms** — `pulse`, `trace`, `gauge`

**Tagline**: *"Where signals meet seamanship — coordination optimized for the age of agents"*

---

## Final Recommendation

**Start with Core 5**:
- `anchor`, `pulse`, `stream`, `envelope`, `valve`

**Add Coordination Layer** (next 5):
- `sideband`, `phaselock`, `clock`, `orthoflow`, `waterline`

**Polish with Brand Power** (final 10):
- `beacon`, `lighthouse`, `helm`, `chorus`, `weather`, `unison`, `trace`, `witness`, `gauge`, `lease`

This gives:
- **Technical completeness** (all critical paths covered)
- **Brand coherence** (nautical + signal themes unified)
- **Progressive complexity** (easy learning curve)
- **Marketing hooks** ("57 knots", "phase-lock", "waterline")

**Build in this order. Ship the story with the code.**
