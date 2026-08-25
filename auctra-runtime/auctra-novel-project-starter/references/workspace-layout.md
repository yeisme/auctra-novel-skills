# 小说工作区角色

初始化只物化 base roles。规划、人物、设定和正文目录由当前阶段的 Skill 通过 `auctra project layout ensure` 按需创建。

| machine role | en-US | zh-CN | base |
| --- | --- | --- | --- |
| `manuscript_root` | `manuscript/` | `正文/` | yes |
| `manuscript_chapters` | `manuscript/chapters/` | `正文/章节/` | no |
| `planning_outline` | `outline/` | `大纲/` | no |
| `planning_volume_arc` | `outline/volumes/` | `大纲/分卷/` | no |
| `planning_chapter_table` | `outline/chapter-tables/` | `大纲/章节表/` | no |
| `planning_scene_card` | `outline/scene-cards/` | `大纲/场景卡/` | no |
| `planning_pacing` | `outline/pacing/` | `大纲/节奏/` | no |
| `planning_brief` | `outline/briefs/` | `大纲/简报/` | no |
| `story_bible_world` | `worldbuilding/` | `设定/` | no |
| `story_bible_world_overview` | `worldbuilding/overview/` | `设定/世界观/` | no |
| `story_bible_location` | `worldbuilding/locations/` | `设定/地形/` | no |
| `story_bible_timeline` | `worldbuilding/timeline/` | `设定/时间线/` | no |
| `story_bible_faction` | `worldbuilding/factions/` | `设定/势力/` | no |
| `story_bible_rule` | `worldbuilding/rules/` | `设定/规则/` | no |
| `story_bible_history` | `worldbuilding/history/` | `设定/历史/` | no |
| `story_bible_visual` | `worldbuilding/visual-anchors/` | `设定/视觉锚点/` | no |
| `story_bible_style` | `worldbuilding/style/` | `设定/风格/` | no |
| `story_bible_characters` | `characters/` | `人物/` | no |
| `story_bible_character_profile` | `characters/profiles/` | `人物/档案/` | no |
| `story_bible_relationship` | `characters/relationships/` | `人物/关系/` | no |
| `planning_character_arc` | `characters/arcs/` | `人物/弧线/` | no |
| `craft_obligations` | `foreshadowing/` | `伏笔/` | no |
| `materials` | `materials/` | `素材/` | yes |
| `review_exports` | `reviews/` | `审稿/` | yes |
| `exports` | `exports/` | `导出/` | yes |

小说 recipe 不包含 `screenplay_root`、`screenplay_episodes` 或 `screenplay_scenes`。旧 `layout.v2/chinese-novel` 项目仍可读取，但新项目优先使用此 `workspace_recipe.v1` 生成 `layout.v3`。
