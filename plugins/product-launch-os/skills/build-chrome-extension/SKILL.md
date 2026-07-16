---
name: build-chrome-extension
description: Implement, review, or plan Chrome extension product work with Manifest V3, permissions, service workers, content scripts, offscreen documents, messaging, storage, security, and release constraints. Use for Chrome extension features, architecture changes, bug fixes, permission changes, browser compatibility, or extension build verification.
---

# Build Chrome Extension

Make extension changes without breaking browser lifecycle, permission trust, or store reviewability.

## Workflow

1. Read repository `AGENTS.md` files, manifest files, package scripts, architecture docs, and the relevant product brief.
2. Map the change to extension surfaces: popup, content script, service worker, offscreen document, extension page, backend, or website.
3. Trace messaging, storage ownership, permissions, and lifecycle boundaries before editing.
4. Keep permissions minimal and explain every new permission or host match.
5. Preserve Manifest V3 constraints: service workers are ephemeral; content scripts run in page contexts; offscreen documents should have narrow responsibilities.
6. Implement the smallest coherent change and update architecture documentation when message flows or ownership change.
7. Verify with the repository's real build, typecheck, lint, and targeted manual extension flow.
8. Report store-review impact, privacy impact, migration needs, and remaining manual checks.

Read [references/extension-review.md](references/extension-review.md) before permission, offscreen, messaging, or release-sensitive changes.

## Guardrails

- Never move secrets into extension code.
- Avoid remote executable code.
- Do not add broad host permissions for convenience.
- Do not assume a long-lived service worker or reliable global memory.
