# Auctra 中文小说资产落点

本参考同时覆盖新 `workspace_recipe.v1 -> layout.v3` 与旧 `zh-CN/chinese-novel layout.v2`。新项目的章节根是 `正文/章节/`；旧 preset 仍使用 `章节/`。机器状态、review、version、run evidence 和 export manifest 始终由 Auctra 写入 `.auctra/**`。

## 三层目录

```text
正文/
└── 章节/
大纲/
├── 分卷/
├── 章节表/
├── 场景卡/
├── 节奏/
└── 简报/
设定/
├── 世界观/
├── 地形/
├── 时间线/
├── 势力/
├── 规则/
├── 历史/
├── 视觉锚点/
└── 风格/
人物/
├── 档案/
├── 关系/
└── 弧线/
素材/
伏笔/
审稿/
导出/
```

## 精确落点

| artifact | display path |
| --- | --- |
| 正文章节 | `正文/章节/ch_<NNN>.md`（layout.v3）；`章节/ch_<NNN>.md`（legacy layout.v2） |
| 分卷弧线 | `大纲/分卷/卷<NN>.md` |
| 逐章表 | `大纲/章节表/ch_<NNN>.md` 或卷级章节表 |
| 场景卡 | `大纲/场景卡/ch_<NNN>_scene_<NN>.md` |
| 节奏、hook、连载排程 | `大纲/节奏/<主题>.md` |
| CraftBrief / 写前上下文 | `大纲/简报/<主题>.md` |
| 项目圣经、世界总纲 | `设定/世界观/<主题>.md` |
| 地点、路线、距离 | `设定/地形/<地点>.md` |
| 时代基线、事件轴、连续性台账 | `设定/时间线/<时代或卷>.md` |
| 组织、阵营、派系 | `设定/势力/<势力>.md` |
| 世界机制、禁写、敏感边界 | `设定/规则/<规则>.md` |
| 前史、触发事件、责任证据 | `设定/历史/<事件>.md` |
| 地图、角色视觉 brief、Eikona 参考 | `设定/视觉锚点/<实体>.md` |
| 题材契约、读者契约、文风圣经、视角规则 | `设定/风格/<方面>.md` |
| 人物卡、个人知识边界、当前状态 | `人物/档案/<角色>.md` |
| 关系图、关系线、群体知识矩阵 | `人物/关系/<关系>.md` |
| 人物成长曲线 | `人物/弧线/<角色或群像>.md` |
| 伏笔义务与回收台账 | `伏笔/<台账>.md` |
| review 报告 | `审稿/<报告>.md` |
| 外部研究或失效旧稿 | `素材/<主题>.md` 或 `素材/历史版本/` |

连续性属于 `设定/时间线/`，知识边界属于 `人物/关系/` 或具体人物档案；不要继续把它们当成伏笔。创作简报属于剧情输入，不是外部素材。

## layout.v3 命令

```bash
auctra project layout plan <path> --workspace-recipe <recipe.json> --merge --out <plan.json> --json
auctra project layout apply <path> --plan <plan.json> --yes --json
auctra project layout ensure <path> --role planning_scene_card --json
auctra project layout ensure <path> --role manuscript_chapters --json
auctra project workspace --path <path> --json
auctra story status --project <path> --json
auctra story bible status --project <path> --json
```

旧 preset 仍可使用 `--locale zh-CN --layout chinese-novel` 读取或迁移。`auctra project next` 从 v0.3.0 起是 legacy；新 Skill 和文档不得把它作为默认入口。

## 旧项目兼容

Auctra v0.3.0 的 novel `story status` 仍可能把 `项目/视角规则.md`、`项目/读者契约.md`、`项目/风格圣经.md`、`项目/禁写规则.md`、`项目/敏感规则.md`、`伏笔/连续性台账.md` 和 `伏笔/知识边界.md` 报为 evidence path。迁移正典后：

1. 优先保留这些旧 evidence path 为指向新正典的相对符号链接，不维护第二份内容。
2. 运行 `auctra story status --project <path> --json`，确认 hard/advisory check 没有从 passed 回退为 missing。
3. 若目标文件系统不支持符号链接，暂留旧文件并报告 `path_override_missing`，不要复制后让两份内容同时可编辑。

pending review、accepted canon 和 display 文件是不同状态。目录迁移不得自动 accept/reject/partial，也不得把候选事实写入连续性正典。

v0.3.0 旧项目还应交叉检查：

```bash
auctra project workspace --path <path> --json
auctra review list --status pending --path <path> --json
```

若 workspace 报 `review_pending`，但 pending queue 为 0，标记 `state_projection_mismatch`；不要把单元投影当成可 decision 的 review item，也不要据此更新项目文档为“已有待审稿”。
