---
name: manage-product-lifecycle
description: Coordinate a software product across discovery, implementation, brand, distribution, SEO, content, launch, sales, and growth. Use when the user asks what to do next, requests a product roadmap or full-project assessment, wants several product disciplines coordinated, or invokes Product Launch OS without naming a narrower workflow.
---

# Manage Product Lifecycle

Treat product work as a connected system. Preserve alignment between what is built, what is promised, how it is distributed, and how success is measured.

## Workflow

1. Locate the product context, preferring `docs/product/`. If it is missing, invoke or follow `initialize-product`.
2. Inspect the repository, product documents, open work, release state, website, distribution assets, and available metrics.
3. Classify the current bottleneck:
   - unclear problem or audience → `validate-product-idea`
   - Chrome extension implementation or architecture → `build-chrome-extension`
   - other implementation work → use the repository's native implementation workflow
   - store submission or update → `prepare-cws-release`
   - inconsistent identity or messaging → `create-brand-system`
   - discoverability or organic acquisition → `plan-seo`
   - editorial execution → `create-content-plan`
   - coordinated release → `plan-product-launch`
   - conversion or outreach → `create-sales-materials`
   - funnel measurement or experimentation → `analyze-growth`
4. Rank candidate work by expected impact, evidence strength, urgency, effort, and reversibility.
5. Select one primary workflow. Use additional workflows only when they are true dependencies.
6. Update `docs/product/roadmap.md` and `docs/product/decisions.md` when priorities materially change.

## Operating rules

- Separate repository evidence, user-provided facts, assumptions, and unknowns.
- Do not manufacture customer research, rankings, revenue, conversion rates, or store status.
- Prefer the smallest experiment or deliverable that resolves the current uncertainty.
- Keep project-specific facts outside the plugin.
- Read [references/lifecycle-map.md](references/lifecycle-map.md) when assessing the whole product.

## Output

Lead with the current bottleneck, recommended workflow, and concrete next deliverable. Include dependencies, evidence gaps, success criteria, and files that should be updated.
