#!/usr/bin/env python3
"""Consistency checks for the evaluate-anything plugin (no dependencies).

- every skill and agent has frontmatter with a name and a description
- every `evaluate-anything:<name>` referenced anywhere resolves to a skill, agent or command
- every agent named in commands exists
- every skill/agent is either listed in THIRD_PARTY.md or marked as written here
- JSON manifests parse and agree on the plugin name
- no file contains an em dash

Run: python3 scripts/check.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = "evaluate-anything"
errors, warnings = [], []


def frontmatter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "\t", "-")):
            key, value = line.split(":", 1)
            fm[key.strip()] = value.strip().strip("'\"")
    return fm


skills = {p.parent.name: p for p in (ROOT / "skills").glob("*/SKILL.md")}
agents = {p.stem: p for p in (ROOT / "agents").glob("*.md")}
commands = {p.stem: p for p in (ROOT / "commands").glob("*.md")}

for kind, items in (("skill", skills), ("agent", agents), ("command", commands)):
    for name, path in items.items():
        fm = frontmatter(path)
        if not fm.get("description"):
            errors.append(f"{kind} {name}: missing description in frontmatter ({path.relative_to(ROOT)})")
        if kind != "command" and not fm.get("name"):
            errors.append(f"{kind} {name}: missing name in frontmatter")
        elif kind != "command" and fm.get("name") != name:
            warnings.append(f"{kind} {name}: frontmatter name '{fm.get('name')}' differs from file/folder name (upstream file kept unmodified)")

known = set(skills) | set(agents) | set(commands)
for path in list(skills.values()) + list(agents.values()) + list(commands.values()) + [ROOT / "README.md"]:
    for ref in re.findall(rf"{PLUGIN}:([a-z0-9-]+)", path.read_text(encoding="utf-8")):
        if ref not in known:
            errors.append(f"{path.relative_to(ROOT)}: unknown reference {PLUGIN}:{ref}")

for path in commands.values():
    for ref in re.findall(r"`([a-z]+(?:-[a-z]+)+)`", path.read_text(encoding="utf-8")):
        if ref in ("evaluation-stage-contract",):
            continue
        if ref.endswith(("-researcher", "-analyst", "-reviewer", "-definer", "-ideator", "-strategist", "-designer", "-auditor", "-judge")) and ref not in agents:
            errors.append(f"{path.relative_to(ROOT)}: agent `{ref}` does not exist")

third_party = (ROOT / "THIRD_PARTY.md").read_text(encoding="utf-8")
for name in list(skills) + list(agents):
    if f"| {name} |" not in third_party and f"`{name}`" not in third_party:
        errors.append(f"{name}: not listed in THIRD_PARTY.md (neither third-party nor 'written in this project')")

try:
    plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
    market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    if plugin.get("name") != PLUGIN or market["plugins"][0]["name"] != PLUGIN:
        errors.append("plugin name mismatch between plugin.json and marketplace.json")
except (OSError, ValueError, KeyError, IndexError) as exc:
    errors.append(f"manifest error: {exc}")

EM_DASH = chr(0x2014)
for path in ROOT.rglob("*"):
    if ".git" in path.parts or not path.is_file() or path.suffix.lower() == ".png":
        continue
    try:
        if EM_DASH in path.read_text(encoding="utf-8"):
            errors.append(f"{path.relative_to(ROOT)}: contains an em dash; use a hyphen or a colon")
    except UnicodeDecodeError:
        pass

for w in warnings:
    print(f"warning: {w}")
for e in errors:
    print(f"error: {e}")
print(f"{len(skills)} skills, {len(agents)} agents, {len(commands)} commands; {len(errors)} errors, {len(warnings)} warnings")
sys.exit(1 if errors else 0)
