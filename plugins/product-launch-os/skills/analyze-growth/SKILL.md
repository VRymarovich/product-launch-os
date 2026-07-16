---
name: analyze-growth
description: Analyze product growth through acquisition, activation, engagement, retention, monetization, referral, and experiment design. Use for funnel analysis, analytics plans, KPI definitions, growth reviews, prioritizing experiments, diagnosing conversion problems, or deciding what to measure next.
---

# Analyze Growth

Find the highest-leverage constraint in the product funnel and design measurable experiments.

## Workflow

1. Read `docs/product/metrics.md`, product events, analytics integrations, entitlements, acquisition surfaces, onboarding, and `docs/product/roadmap.md`.
2. Define the funnel in user behaviors, with clear event names and identity boundaries.
3. Audit data quality before interpretation: missing events, duplicates, anonymous/authenticated joins, time windows, and denominators.
4. Locate the largest meaningful drop or uncertainty across acquisition, activation, engagement, retention, monetization, and referral.
5. Segment by source, platform, cohort, use case, account state, and product version where possible.
6. Generate experiments tied to a causal hypothesis and one primary metric.
7. Rank experiments by impact, confidence, effort, speed of learning, and downside.
8. Define guardrail metrics and stop conditions.
9. Update `docs/product/metrics.md` and `docs/product/roadmap.md`.

Read [references/growth-review.md](references/growth-review.md) for the review template.

## Guardrails

- Never infer causality from a single aggregate correlation.
- Do not report metrics without a time window and denominator.
- Prefer retention and repeated value over raw installs or page views.
