---
name: auctra-novel-project-starter
description: Use when creating, onboarding, localizing, or migrating an Auctra novel workspace with a novel-specific directory recipe, default English paths, explicit zh-CN paths, phased directory materialization, gates, review, and export boundaries.
---

# Auctra 小说项目启动器

为长篇或短篇小说创建与 screenplay 分离的工作区。默认 `en-US`；仅在用户显式选择 `zh-CN` 时使用中文目录。目录映射见 [references/workspace-layout.md](references/workspace-layout.md)。

## 交互合同

1. 先确认项目路径、标题、小说类型、是否已有 Auctra 项目和显式 locale；不得根据标题、正文语言或当前目录猜 locale。
2. 新项目先向用户展示将采用的 profile、base roles 和首个阶段角色，再执行 init。
3. 已有项目先读取 `project status` 与 `project workspace`，生成 migration plan 并报告冲突；只有用户明确批准该次迁移后才运行 `apply --yes`。
4. 每次只物化当前任务需要的 role，并在回复中给出 `display_path`、gate、review 状态和下一条真实命令。

## 工作流

1. 使用 bundled script 在操作系统临时目录生成 `workspace_recipe.v1`；不要让用户或 Agent 手写 recipe。
2. 创建项目：

```bash
auctra project init <project-path> --title "<title>" --template novel --locale en-US --workspace-recipe <recipe.json> --json
```

3. 只在进入对应阶段时物化目录：

```bash
auctra project layout ensure <project-path> --role planning_outline --json
auctra project layout ensure <project-path> --role planning_scene_card --json
auctra project layout ensure <project-path> --role manuscript_chapters --json
```

4. 在写章前运行 scenario/gate，candidate 必须进入 review：

```bash
auctra scenario doctor --path <project-path> --json
auctra gate check --path <project-path> --before chapter_write --json
auctra review list --path <project-path> --status pending --json
```

5. 旧中文入口 `auctra-chinese-project-starter` 在兼容期内固定转到本 Skill 的 `zh-CN` recipe。

6. 迁移旧项目时把 plan 写入临时文件；冲突、大小写折叠冲突或 stale plan 一律停止：

```bash
auctra project layout plan <project-path> --workspace-recipe <recipe.json> --merge --out <plan.json> --json
auctra project layout apply <project-path> --plan <plan.json> --yes --json
```

## 边界

- 不使用 screenplay/episodes/scenes roles。
- 不手写 `.auctra/**`、SQLite、review decision 或 export metadata。
- 不预创建分卷、章节表、场景卡等全部维度；由对应写作 Skill 按需确保。
- locale 不得自动猜测，迁移冲突不得覆盖。
- `layout ensure` 成功只表示目录已准备好，不等于 artifact 完成、gate 通过或内容已接受。

## 验证

```bash
python3 scripts/generate_workspace_recipe.py --locale en-US --output <recipe.json>
python3 scripts/generate_workspace_recipe.py --locale zh-CN --output <recipe.json>
python3 scripts/validate_skills.py
```
