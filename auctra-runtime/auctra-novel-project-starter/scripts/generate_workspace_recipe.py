#!/usr/bin/env python3
import argparse
import json
from pathlib import Path


def recipe(locale: str) -> dict:
    if locale not in {"en-US", "zh-CN"}:
        raise ValueError("locale must be en-US or zh-CN")
    zh = locale == "zh-CN"

    def pick(en: str, cn: str) -> str:
        return cn if zh else en

    rows = [
        ("manuscript", "manuscript_root", "manuscript", "正文", True),
        ("chapters", "manuscript_chapters", "manuscript/chapters", "正文/章节", False),
        ("outline", "planning_outline", "outline", "大纲", False),
        ("volume_arcs", "planning_volume_arc", "outline/volumes", "大纲/分卷", False),
        ("chapter_tables", "planning_chapter_table", "outline/chapter-tables", "大纲/章节表", False),
        ("scene_cards", "planning_scene_card", "outline/scene-cards", "大纲/场景卡", False),
        ("pacing", "planning_pacing", "outline/pacing", "大纲/节奏", False),
        ("briefs", "planning_brief", "outline/briefs", "大纲/简报", False),
        ("worldbuilding", "story_bible_world", "worldbuilding", "设定", False),
        ("world_overview", "story_bible_world_overview", "worldbuilding/overview", "设定/世界观", False),
        ("locations", "story_bible_location", "worldbuilding/locations", "设定/地形", False),
        ("timeline", "story_bible_timeline", "worldbuilding/timeline", "设定/时间线", False),
        ("factions", "story_bible_faction", "worldbuilding/factions", "设定/势力", False),
        ("rules", "story_bible_rule", "worldbuilding/rules", "设定/规则", False),
        ("history", "story_bible_history", "worldbuilding/history", "设定/历史", False),
        ("visual_anchors", "story_bible_visual", "worldbuilding/visual-anchors", "设定/视觉锚点", False),
        ("style", "story_bible_style", "worldbuilding/style", "设定/风格", False),
        ("characters", "story_bible_characters", "characters", "人物", False),
        ("character_profiles", "story_bible_character_profile", "characters/profiles", "人物/档案", False),
        ("relationships", "story_bible_relationship", "characters/relationships", "人物/关系", False),
        ("character_arcs", "planning_character_arc", "characters/arcs", "人物/弧线", False),
        ("foreshadowing", "craft_obligations", "foreshadowing", "伏笔", False),
        ("materials", "materials", "materials", "素材", True),
        ("reviews", "review_exports", "reviews", "审稿", True),
        ("exports", "exports", "exports", "导出", True),
    ]
    directories = [
        {"key": key, "display_name": Path(pick(en, cn)).name, "display_path": pick(en, cn), "machine_role": role, "materialize": materialize}
        for key, role, en, cn, materialize in rows
    ]
    return {
        "schema_version": "workspace_recipe.v1",
        "profile": "novel",
        "locale": locale,
        "materialization": "on_demand",
        "directories": directories,
        "workspace_roles": [row[1] for row in rows],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--locale", default="en-US", choices=["en-US", "zh-CN"])
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(recipe(args.locale), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
