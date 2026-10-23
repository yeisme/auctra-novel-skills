#!/usr/bin/env python3
"""Validate novel Skills by resolving source contracts, not collection counts."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RETIRED_NAMES = (
    "auctra-i18n-workspace-router",
    "auctra-chinese-project-starter",
    "chinese-novel-project-bible-keeper",
)
REQUIRED_METADATA = ("display_name", "short_description", "default_prompt")
errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def frontmatter_value(text: str, key: str) -> str | None:
    match = re.search(rf"(?m)^{re.escape(key)}:\s*(.+?)\s*$", text)
    return match.group(1).strip("\"'") if match else None


def metadata_value(text: str, key: str) -> str | None:
    match = re.search(rf"(?m)^\s*{re.escape(key)}:\s*(.+?)\s*$", text)
    return match.group(1).strip("\"'") if match else None


def local_links(path: Path, text: str) -> list[Path]:
    links: list[Path] = []
    for target in re.findall(r"\[[^]]+\]\(([^)#]+)", text):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        links.append((path.parent / target).resolve())
    return links


skill_files = sorted(ROOT.rglob("SKILL.md"))
if not skill_files:
    fail("no novel Skills found")

for skill_file in skill_files:
    skill_dir = skill_file.parent
    text = skill_file.read_text(encoding="utf-8")
    name = frontmatter_value(text, "name")
    if name != skill_dir.name:
        fail(f"{skill_file}: frontmatter name must equal {skill_dir.name}")
    if not frontmatter_value(text, "description"):
        fail(f"{skill_file}: missing description")
    metadata = skill_dir / "agents" / "openai.yaml"
    if not metadata.is_file():
        fail(f"{skill_dir}: missing agents/openai.yaml")
    else:
        metadata_text = metadata.read_text(encoding="utf-8")
        for field in REQUIRED_METADATA:
            if not metadata_value(metadata_text, field):
                fail(f"{metadata}: missing or empty {field}")
    for link in local_links(skill_file, text):
        if not link.is_file():
            fail(f"{skill_file}: unresolved local reference {link}")

starter = ROOT / "auctra-runtime" / "auctra-novel-project-starter"
starter_text = (starter / "SKILL.md").read_text(encoding="utf-8") if (starter / "SKILL.md").is_file() else ""
starter_metadata = starter / "agents" / "openai.yaml"
for heading in ("## 交互合同", "## 工作流", "## 边界", "## 验证"):
    if heading not in starter_text:
        fail(f"{starter}: missing section {heading}")
for marker in ("作者入口", "机器状态", "不生成 `workspace_recipe.v1`", "不运行 layout plan/apply/ensure"):
    if marker not in starter_text:
        fail(f"{starter}: missing starter contract marker {marker}")
if starter_metadata.is_file():
    prompt = metadata_value(starter_metadata.read_text(encoding="utf-8"), "default_prompt") or ""
    if any(marker in prompt.lower() for marker in ("再生成 recipe", "生成完整 recipe", "按阶段物化", "展示 layout 计划")):
        fail(f"{starter_metadata}: metadata still exposes retired recipe/layout workflow")

runtime = ROOT / "auctra-runtime" / "yeisme-auctra-cli-runtime" / "SKILL.md"
if not runtime.is_file():
    fail(f"{runtime}: missing runtime contract")
else:
    runtime_text = runtime.read_text(encoding="utf-8")
    for marker in ("作者本地与远程路径", "本地", "远程", "status", "resource", "download"):
        if marker not in runtime_text:
            fail(f"{runtime}: missing local/remote marker {marker}")

orchestrator = ROOT / "novel-writing" / "chinese-novel-orchestrator" / "SKILL.md"
asset_paths = orchestrator.parent / "references" / "auctra-chinese-novel-asset-paths.md"
workflow = orchestrator.parent / "references" / "auctra-chinese-novel-project-workflow.md"
for path in (orchestrator, asset_paths, workflow):
    if not path.is_file():
        fail(f"missing active novel contract: {path}")
for path in (orchestrator, asset_paths, workflow):
    if path.is_file():
        text = path.read_text(encoding="utf-8")
        for marker in ("workspace_recipe", "workspace-recipe", "layout.v3", "project layout", "--layout", "--workspace-recipe"):
            if marker in text:
                fail(f"{path}: active source still exposes retired layout/recipe marker {marker}")

active_files = [
    path for path in ROOT.rglob("*")
    if path.is_file() and "openspec" not in path.parts and "scripts" not in path.parts
]
for path in active_files:
    text = path.read_text(encoding="utf-8", errors="ignore")
    for retired in RETIRED_NAMES:
        if retired in text:
            fail(f"{path}: retired source name {retired}")

if errors:
    print("FAIL: Auctra Novel Skills validation failed")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print(f"PASS: validated {len(skill_files)} Auctra Novel Skills structurally")
