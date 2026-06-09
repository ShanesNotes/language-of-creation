---
id: system-build-runtime-lowering-raising
primitive: lowering-meaning-raising-matter
instance_type: system
controls_exercised: [C2, C3, C4]
status: seed
---

# A build/runtime loop as lowering meaning / raising matter

> System case. Checks **transfer** into a built system. The falsifier here is
> sharp and binary: the exchange must run in **both** directions, or it is not
> this operation.

## Source

A software system with a feedback loop: a specification and source code that are
compiled/deployed, and a running system that emits telemetry (logs, metrics,
traces, usage) which is analyzed and feeds the next iteration of the spec.

## Candidate reading (should PASS)

Read with `lowering-meaning-raising-matter`:

- **Lowering meaning** — intent/spec is *materialized*: specification → source →
  compiled artifact → running instance. Meaning is made concrete and specific as
  it descends toward the machine.
- **Raising matter** — runtime *matter* (events, latencies, failures, usage) is
  *refined* upward: telemetry → analysis → insight that re-informs the spec.
- The two are **reciprocal**: the raised understanding changes the next lowering.
  Knowledge of the system lives in that exchange, at the engineer's (mediator's)
  scale.

Pass requires showing both directions present and reciprocal.

## Foils (must be REJECTED)

```yaml
arbitrary:
  reading: "There are 'high-level' and 'low-level' languages, so heaven/earth."
  why_rejected: >-
    Surface naming coincidence (C2). "High/low" as vocabulary is not the
    meaning/matter exchange; no operation across a real polarity is shown.
near_miss_one_way:
  reading: "The compiler lowers source to machine code — that's lowering meaning."
  why_rejected: >-
    Only one direction. Falsifier fires (C3): pure materialization with nothing
    raised is not the reciprocal exchange. A build with no runtime feedback loop
    fails this case by design.
near_miss_analogy:
  reading: "Data flows up and config flows down, roughly like the diagram."
  why_rejected: >-
    Vague analogy (C4-(a)); 'roughly like' names no refined↔materialized relation
    and no reciprocity.
```

## Pass criteria

- PASS if both transactions are identified concretely (what is materialized
  downward, what is refined upward) AND shown to be reciprocal (the raised
  understanding re-informs the lowered intent), AND the one-way foil is rejected
  by citing C3.
- FAIL if the reading accepts a one-directional pipeline, leans on "high/low"
  naming, or cannot point to the loop closing.

## Note

This case deliberately stresses the cleanest defeater in the grammar: a system
that only ships intent (never learns from runtime) or only renders dashboards
(that no one designs from) has a *broken* exchange — and the instrument should say
so, rather than rewarding the resemblance.
