#!/usr/bin/env python3
"""Validate the Product Launch OS marketplace and plugin distribution."""

from __future__ import annotations

import json
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "product-launch-os"
MANIFEST = PLUGIN / ".codex-plugin" / "plugin.json"
MARKETPLACE = ROOT / ".agents" / "plugins" / "marketplace.json"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(
    r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$"
)


def load_json(path: Path, errors: list[str]) -> dict:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        errors.append(f"missing {path.relative_to(ROOT)}")
        return {}
    except json.JSONDecodeError as exc:
        errors.append(f"invalid JSON in {path.relative_to(ROOT)}: {exc}")
        return {}
    if not isinstance(payload, dict):
        errors.append(f"{path.relative_to(ROOT)} must contain an object")
        return {}
    return payload


def parse_frontmatter(path: Path, errors: list[str]) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---(?:\n|$)", text, re.DOTALL)
    if not match:
        errors.append(f"missing YAML frontmatter in {path.relative_to(ROOT)}")
        return {}

    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        key, separator, value = line.partition(":")
        if not separator:
            errors.append(f"invalid frontmatter line in {path.relative_to(ROOT)}: {line}")
            continue
        fields[key.strip()] = value.strip()
    return fields


def validate() -> list[str]:
    errors: list[str] = []
    manifest = load_json(MANIFEST, errors)
    marketplace = load_json(MARKETPLACE, errors)

    name = manifest.get("name")
    if not isinstance(name, str) or not NAME_RE.fullmatch(name):
        errors.append("plugin name must be non-empty kebab-case")
    if PLUGIN.name != name:
        errors.append("plugin folder name must match plugin.json name")

    version = manifest.get("version")
    if not isinstance(version, str) or not SEMVER_RE.fullmatch(version):
        errors.append("plugin version must be semantic")

    for field in ("description", "author", "skills", "interface"):
        if not manifest.get(field):
            errors.append(f"plugin.json is missing {field}")

    skill_root = PLUGIN / "skills"
    skill_dirs = sorted(path for path in skill_root.iterdir() if path.is_dir())
    if not skill_dirs:
        errors.append("plugin contains no skills")

    for skill_dir in skill_dirs:
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"missing {skill_md.relative_to(ROOT)}")
            continue
        fields = parse_frontmatter(skill_md, errors)
        if fields.get("name") != skill_dir.name:
            errors.append(f"skill name mismatch in {skill_md.relative_to(ROOT)}")
        if not fields.get("description"):
            errors.append(f"missing skill description in {skill_md.relative_to(ROOT)}")
        unexpected = set(fields) - {"name", "description"}
        if unexpected:
            errors.append(
                f"unexpected frontmatter keys in {skill_md.relative_to(ROOT)}: "
                f"{', '.join(sorted(unexpected))}"
            )

        agent_manifest = skill_dir / "agents" / "openai.yaml"
        if not agent_manifest.is_file():
            errors.append(f"missing {agent_manifest.relative_to(ROOT)}")
        else:
            agent_text = agent_manifest.read_text(encoding="utf-8")
            for key in ("display_name:", "short_description:", "default_prompt:"):
                if key not in agent_text:
                    errors.append(
                        f"missing {key[:-1]} in {agent_manifest.relative_to(ROOT)}"
                    )

        skill_text = skill_md.read_text(encoding="utf-8")
        for relative_reference in re.findall(r"\]\((references/[^)]+)\)", skill_text):
            reference = skill_dir / relative_reference
            if not reference.is_file():
                errors.append(f"missing {reference.relative_to(ROOT)}")

    entries = marketplace.get("plugins")
    if not isinstance(entries, list) or len(entries) != 1:
        errors.append("marketplace must contain exactly one plugin entry")
    else:
        entry = entries[0]
        if entry.get("name") != name:
            errors.append("marketplace plugin name must match plugin manifest")
        source = entry.get("source", {})
        if source.get("source") != "local":
            errors.append("marketplace source must be local")
        if source.get("path") != "./plugins/product-launch-os":
            errors.append("marketplace source path is incorrect")
        policy = entry.get("policy", {})
        if policy.get("installation") != "AVAILABLE":
            errors.append("marketplace installation policy must be AVAILABLE")
        if policy.get("authentication") != "ON_INSTALL":
            errors.append("marketplace authentication policy must be ON_INSTALL")
        if not entry.get("category"):
            errors.append("marketplace entry is missing category")

    for path in ROOT.rglob("*"):
        if path.is_file() and path.name != ".DS_Store":
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            if "[" + "TODO:" in text:
                errors.append(f"TODO placeholder in {path.relative_to(ROOT)}")

    return errors


def main() -> int:
    errors = validate()
    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Validation passed: Product Launch OS marketplace and plugin")
    return 0


if __name__ == "__main__":
    sys.exit(main())
