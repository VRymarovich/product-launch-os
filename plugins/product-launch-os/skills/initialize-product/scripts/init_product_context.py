#!/usr/bin/env python3
"""Create missing Product Launch OS context files in a repository."""

from __future__ import annotations

import argparse
from pathlib import Path
import shutil


EXPECTED_TEMPLATES = {
    "audience.md",
    "brand.md",
    "brief.md",
    "competitors.md",
    "content-plan.md",
    "decisions.md",
    "launch-plan.md",
    "metrics.md",
    "positioning.md",
    "roadmap.md",
    "sales.md",
    "seo-strategy.md",
}


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create missing Product Launch OS context files."
    )
    parser.add_argument("repo_root", type=Path, help="Existing repository directory")
    args = parser.parse_args()

    repo_root = args.repo_root.expanduser().resolve()
    if not repo_root.is_dir():
        parser.error(f"repository directory does not exist: {repo_root}")

    templates = Path(__file__).resolve().parent.parent / "assets" / "product-context"
    template_files = {
        source.name: source for source in templates.glob("*.md") if source.is_file()
    }
    available_templates = set(template_files)
    if available_templates != EXPECTED_TEMPLATES:
        missing = sorted(EXPECTED_TEMPLATES - available_templates)
        unexpected = sorted(available_templates - EXPECTED_TEMPLATES)
        details = []
        if missing:
            details.append(f"missing: {', '.join(missing)}")
        if unexpected:
            details.append(f"unexpected: {', '.join(unexpected)}")
        parser.error(f"invalid product-context template set ({'; '.join(details)})")

    destination = repo_root / "docs" / "product"
    destination.mkdir(parents=True, exist_ok=True)

    created = 0
    skipped = 0
    for name in sorted(EXPECTED_TEMPLATES):
        target = destination / name
        if target.exists():
            skipped += 1
            continue
        shutil.copyfile(template_files[name], target)
        created += 1

    print(f"Product context: {destination}")
    print(f"Created: {created}; skipped: {skipped}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
