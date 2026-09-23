---
name: auctra-i18n-workspace-router
description: Use when configuring, migrating, diagnosing, documenting, or routing Auctra localized workspaces, especially workspace_recipe.v1/layout.v3, zh-CN compatibility layouts, role-based display paths, .auctra machine-source boundaries, and real CLI command examples.
---

# Auctra i18n 工作区路由器

负责判断 Auctra 项目是否需要 localized workspace 处理，并把请求路由到真实 CLI 命令、文档说明或具体创作技能。不要直接写 `.auctra/**`、SQLite rows、review 决策或 run evidence。

## 输入

- 用户目标、项目路径、已有 `project workspace/status/init` 输出、locale/layout 需求。
- 可选的 Auctra JSON：`locale`、`layout_preset`、`profile`、`materialization`、`workspace_roles`、`display_directories`、`machine_root`、`display_path`。
- 当前任务阶段：新建项目、迁移旧项目、解释目录、导入素材/章节、导出、agent 路由或文档同步。

## 参考资料

- `../../novel-writing/chinese-novel-orchestrator/references/auctra-chinese-novel-asset-paths.md`：迁移或解释 Auctra v0.3.0 中文小说 `layout.v2` 的 16 个维度、精确 artifact 落点和旧 evidence path 兼容时读取。

## 路由

1. 新中文小说项目：交给 `auctra-novel-project-starter` 生成显式 `zh-CN` recipe，再使用 `project init --workspace-recipe`；`auctra-chinese-project-starter` 只是一个发布周期的兼容别名。
2. 旧项目切换到 recipe：先生成目标 recipe，再运行 `auctra project layout plan <path> --workspace-recipe <recipe.json> --merge --out <plan.json> --json`；只有用户确认该计划后才运行 `apply --plan <plan.json> --yes --json`。
3. 用户问目录含义：优先解释 `layout.v3` 的 role map 与 on-demand 物化；中文小说的 `正文/章节/`、`大纲/`、`设定/`、`人物/`、`素材/`、`伏笔/`、`审稿/`、`导出/` 都是 display paths，`.auctra/` 是机器真源。旧 `layout.v2/chinese-novel` 的精确兼容落点再按 `auctra-chinese-novel-asset-paths.md` 解释。
4. 导入/导出路径：允许 display path，例如 `auctra chapter import markdown ./正文/章节`、`auctra material add --from 素材/备案制度.md`、`auctra chapter export markdown` 默认导出到 `导出/`。
5. JSON/agent 合同：机器字段继续英文；新增字段是 additive，例如 `layout_preset`、`display_directories`、`display_path`，不得重命名旧字段。
6. 创作任务本身：中文小说规划/写章/审稿交给 `chinese-novel-orchestrator` 或更窄的中文小说技能；小红书等平台内容交给对应平台技能。

## If this fails

| Trigger | First fix | Still failing |
| --- | --- | --- |
| 旧项目切换到 recipe | 先 `auctra project layout plan ... --merge --out <plan.json> --json` | 用户确认前不 `apply --plan ... --yes` |
| 要手写 `.auctra/**` | 使用真实 CLI | 不手写 `project.yaml`、`layout.yaml`、runs、review、exports 或 SQLite |
| 把 Codex / Claude 注册成 Auctra provider | 停止 | 它们只是 CLI caller |
| 机器字段重命名 | 新字段保持 additive | 不得重命名旧字段 |
| 创作任务本身 | `chinese-novel-orchestrator` 或更窄的中文小说技能 | 本路由器不写章 |

## 边界

- 不承诺 localized workspace 等于 scenario first-support 或 mature；readiness 仍看 gates、review evidence、export/handoff 和 integration evidence。
- 不把 `Codex`、`Claude` 或其它 coding agents 注册成 Auctra provider；它们只是 CLI caller。
- 不调用模型 provider SDK，不写平台 secret，不自动发布。
- 不手写 `.auctra/project.yaml`、`.auctra/layout.yaml`、`.auctra/runs/**`、`.auctra/review/**`、`.auctra/exports/**` 或 SQLite 数据。

## 真实命令

```bash
auctra project init ./chichao --title "赤巢备案" --genre "玄幻悬疑" --template novel --locale zh-CN --workspace-recipe <recipe.json> --json
auctra project layout plan ./legacy --workspace-recipe <recipe.json> --merge --out <plan.json> --json
auctra project layout apply ./legacy --plan <plan.json> --yes --json
auctra project layout ensure ./chichao --role manuscript_chapters --json
auctra project workspace --path ./chichao --json
auctra story status --project ./chichao --json
auctra story bible status --project ./chichao --json
auctra chapter import markdown ./正文/章节
auctra material add --kind note --title "备案制度" --from 素材/备案制度.md --json
auctra chapter export markdown
```

## 验证

- 对 CLI 行为改动，运行对应窄测试和 `openspec validate auctra-i18n-workspace-layout --strict`。
- 对 Skill 改动运行 `python3 scripts/validate_skills.py`；涉及 profile 时由宿主项目继续运行其 profile/runtime sync 验证。
