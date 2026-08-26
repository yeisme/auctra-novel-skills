#!/usr/bin/env python3
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
SKILL_FILES = sorted(ROOT.glob("*/*/SKILL.md"))
REQUIRED_METADATA = ("display_name:", "short_description:", "default_prompt:")
errors: list[str] = []

for skill_file in SKILL_FILES:
    skill_dir = skill_file.parent
    text = skill_file.read_text(encoding="utf-8")
    name = re.search(r"^name:\s*([^\n]+)$", text, re.MULTILINE)
    description = re.search(r"^description:\s*([^\n]+)$", text, re.MULTILINE)
    if not name or name.group(1).strip() != skill_dir.name:
        errors.append(f"{skill_file}: frontmatter name must equal {skill_dir.name}")
    if not description or not description.group(1).strip():
        errors.append(f"{skill_file}: missing description")
    metadata = skill_dir / "agents" / "openai.yaml"
    if not metadata.is_file():
        errors.append(f"{skill_dir}: missing agents/openai.yaml")
    else:
        metadata_text = metadata.read_text(encoding="utf-8")
        for field in REQUIRED_METADATA:
            if field not in metadata_text:
                errors.append(f"{metadata}: missing {field[:-1]}")

if len(SKILL_FILES) != 49:
    errors.append(f"expected 49 Skills, found {len(SKILL_FILES)}")

runtime_skill = (
    ROOT
    / "auctra-runtime"
    / "yeisme-auctra-cli-runtime"
    / "SKILL.md"
)
runtime_text = runtime_skill.read_text(encoding="utf-8")
for required in (
    "## Pure-Original Screenplay Path",
    "auctra scratch validate",
    "auctra review accept",
    "auctra production handoff inspect --path",
    "auctra production handoff export --path",
):
    if required not in runtime_text:
        errors.append(f"{runtime_skill}: missing {required}")
if "production handoff inspect --project" in runtime_text:
    errors.append(f"{runtime_skill}: uses invalid production handoff --project flag")

recipe_script = (
    ROOT
    / "auctra-runtime"
    / "auctra-novel-project-starter"
    / "scripts"
    / "generate_workspace_recipe.py"
)
required_roles = {
    "manuscript_root",
    "manuscript_chapters",
    "planning_outline",
    "planning_volume_arc",
    "planning_chapter_table",
    "planning_scene_card",
    "planning_pacing",
    "planning_brief",
    "story_bible_world",
    "story_bible_timeline",
    "story_bible_characters",
    "story_bible_character_profile",
    "story_bible_relationship",
    "planning_character_arc",
    "craft_obligations",
    "materials",
    "review_exports",
    "exports",
}
for locale in ("en-US", "zh-CN"):
    with tempfile.TemporaryDirectory() as temp_dir:
        output = Path(temp_dir) / "recipe.json"
        result = subprocess.run(
            [sys.executable, str(recipe_script), "--locale", locale, "--output", str(output)],
            check=False,
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            errors.append(f"novel recipe generation failed for {locale}: {result.stderr.strip()}")
            continue
        payload = json.loads(output.read_text(encoding="utf-8"))
        roles = set(payload.get("workspace_roles", []))
        if payload.get("schema_version") != "workspace_recipe.v1":
            errors.append(f"novel recipe {locale}: invalid schema_version")
        if payload.get("profile") != "novel" or payload.get("locale") != locale:
            errors.append(f"novel recipe {locale}: profile/locale mismatch")
        if payload.get("materialization") != "on_demand":
            errors.append(f"novel recipe {locale}: materialization must be on_demand")
        missing_roles = sorted(required_roles - roles)
        if missing_roles:
            errors.append(f"novel recipe {locale}: missing roles {missing_roles}")
        if roles & {"screenplay_root", "screenplay_episodes", "screenplay_scenes"}:
            errors.append(f"novel recipe {locale}: contains screenplay roles")

if errors:
    print("FAIL: Auctra Novel Skills validation failed")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print(f"PASS: validated {len(SKILL_FILES)} Auctra Novel Skills")
