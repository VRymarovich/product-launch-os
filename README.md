# Product Launch OS

Product Launch OS is a Codex plugin marketplace for taking software products from idea validation
through implementation, brand, distribution, SEO, content, launch, sales, and growth.

The plugin packages reusable methodology as agent skills. Product-specific facts stay in the
target repository under `docs/product/`.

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

## Install from GitHub

Add this repository as a Codex marketplace and install the plugin:

```bash
codex plugin marketplace add VRymarovich/product-launch-os
codex plugin add product-launch-os@product-launch-os
```

Restart the ChatGPT desktop app, start a new Codex task, and invoke:

```text
Use $initialize-product to create or refresh the product context for this repository.
```

Then ask:

```text
Use $manage-product-lifecycle to assess the product and choose the next highest-value workflow.
```

For a local checkout, replace `VRymarovich/product-launch-os` with the repository path:

```bash
codex plugin marketplace add /absolute/path/to/product-launch-os
```

## Validate

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

## Repository layout

```text
.agents/plugins/marketplace.json  Marketplace catalog
plugins/product-launch-os/        Plugin package
scripts/validate.py               Distribution validation
tests/                            Initializer tests
```

See [the plugin README](plugins/product-launch-os/README.md) for workflow details and examples.
The packaging format follows the
[official Codex plugin guidance](https://learn.chatgpt.com/docs/build-plugins).

## License

MIT
