# Product Launch OS

Product Launch OS is a Codex plugin that packages reusable workflows for taking a software product from idea through implementation, distribution, brand, SEO, content, launch, sales, and growth.

The plugin contains methodology only. Keep product-specific facts in the target repository, preferably under `docs/product/`.

## Included skills

- `manage-product-lifecycle`
- `initialize-product`
- `validate-product-idea`
- `build-chrome-extension`
- `prepare-cws-release`
- `create-brand-system`
- `plan-seo`
- `create-content-plan`
- `plan-product-launch`
- `create-sales-materials`
- `analyze-growth`

## Start in a repository

Invoke:

```text
Use $initialize-product to create or refresh the product context for this repository.
```

Then ask:

```text
Use $manage-product-lifecycle to assess the project and recommend the next highest-value workflow.
```

The initializer accepts an existing repository directory and creates missing files under
`docs/product/` without replacing existing files:

```bash
python3 skills/initialize-product/scripts/init_product_context.py /path/to/repository
```

## Distribution

The folder is a complete plugin because it contains `.codex-plugin/plugin.json`. It can be:

- kept in a monorepo under `plugins/product-launch-os`;
- moved into its own GitHub repository;
- added to a Codex plugin marketplace repository;
- installed locally while developing and validating the workflows.

Do not publish project documents, secrets, analytics exports, customer data, or private brand assets as part of this plugin.

## Install

From the GitHub marketplace repository:

```bash
codex plugin marketplace add VRymarovich/product-launch-os
codex plugin add product-launch-os@product-launch-os
```

Restart the ChatGPT desktop app and use a new task after installation.

## Example product shapes

- [Chrome extension](examples/chrome-extension.md)
- [SaaS product](examples/saas-product.md)
- [Small web product](examples/small-web-product.md)
