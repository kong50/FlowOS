---
name: Architecture Review & ADR
description: Evaluate architecture options against quality attributes and record consequential technical decisions.
metadata:
  author: flowos-team

---

# Architecture Review & ADR

## Inputs
System context, requirements, constraints, traffic/load expectations, deployment environment, existing stack and candidate options.

## Workflow
1. Map system boundaries, actors, data flows and trust boundaries.
2. Identify quality attributes: availability, latency, security, privacy, cost, operability and changeability.
3. Compare options against explicit criteria and operational consequences.
4. Examine failure modes, migration path, rollback, observability and ownership.
5. Record decision, rejected alternatives, consequences and revisit triggers.
6. Define proof-of-concept tests and measurable acceptance thresholds.

## Deliverables
Context diagram description, option matrix, risk register, Architecture Decision Record and verification checklist.

## Quality gates
Avoid vendor claims without evidence. Include security and data-retention implications. Distinguish current architecture from proposed target state.
