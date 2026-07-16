---
name: prepare-cws-release
description: Audit and prepare a Chrome Web Store release or update, including manifest readiness, permissions rationale, privacy alignment, store copy, screenshots, promotional assets, versioning, packaging, and manual QA. Use for CWS submission, store listing work, release readiness, extension publication, or post-review remediation.
---

# Prepare CWS Release

Produce a release packet that is technically valid, truthful, reviewable, and consistent with the product.

## Workflow

1. Read the manifest, package version, build scripts, privacy policy, store locale copy, product positioning, and current release assets.
2. Run the production build and package command appropriate to the repository.
3. Audit permissions and host access against actual features. Flag unused or overly broad entries.
4. Check listing consistency: name, descriptions, supported platforms, pricing claims, account requirements, privacy claims, and screenshots.
5. Verify required icon and promotional asset dimensions without modifying originals unless asked.
6. Create a release checklist with automated results and manual browser tests.
7. Identify reviewer-sensitive behavior: recording, tab capture, microphone use, identity, data transfer, email, analytics, and remote APIs.
8. Update `docs/product/launch-plan.md` with status, blockers, rollback, and post-release monitoring.

Use [references/cws-release-checklist.md](references/cws-release-checklist.md) as the release packet outline.

## Guardrails

- Never claim approval or policy compliance that has not been verified.
- Do not publish, upload, or change a live listing unless explicitly authorized.
- Treat privacy disclosures and permission explanations as product requirements.
