---
name: chinese-novel-orchestrator
description: Use when planning, drafting, continuing, revising, decomposing, or adapting Chinese narrative fiction across short stories, novellas, long-form serials, series, reader contract, project bible, scene cards, continuity, Auctra review flow, and cross-media handoff.
---

# 中文小说总编排

运行完整中文小说与叙事作品工作流。它负责分派最小合适技能、控制项目状态和交付顺序，覆盖短篇、中篇、长篇、系列文、小说拆解、主题拆分和全媒介改编，不把所有创作决策都塞进一个提示词。

## 输入

- 小说目标、已有材料、Auctra 项目状态、目标篇幅/媒介、读者定位、更新时间和交付格式。
- 用户需要的阶段：立项、篇幅选择、规划、写章、续写、拆解、主题拆分、改编、修订、候选稿对比、review、导出或校验。
- Auctra 项目内任务还需要 locale/layout profile、phase、artifact、workspace role 与 gate 状态；新的 `zh-CN` recipe 项目应优先使用 display paths，如 `正文/章节/`、`素材/`、`导出/`。

## 输出

- 端到端工作计划和当前阶段交付物。
- 篇幅形态、拆解目标、改编媒介、应加载的子技能、需要读取的参考、Auctra 命令建议和 handoff。
- 完成报告：产物、验证、阻塞、待确认和下一步。
- Auctra 优化闭环：写前上下文包、写后台账建议、审稿缺陷登记、反馈归因和下一轮修订队列。

## 参考资料

只在任务需要对应细节时读取，避免把所有模板一次性加载进上下文。完整索引见 [reference-index.md](references/reference-index.md)。

高频入口：worker 交付 `chinese-novel-worker-output-spec.md`；篇幅 `chinese-novel-length-form-matrix.md`；拆解 `chinese-novel-analysis-decomposition.md`；改编 `chinese-novel-adaptation-matrix.md`；章节验收 `chinese-novel-chapter-review-gate.md`；修订门禁 `chinese-novel-revision-gates.md`。类型与场景库按题材再打开对应文件。

## 工作流

1. 判断任务类型：原创写作、续写修订、篇幅转换、作品拆解、主题拆分、章节验收、连载运营、媒介改编或导出校验。
2. 判断承载形态：微型、短篇、中篇、长篇、系列文、连载、短剧、长剧、电影、音频、漫画、游戏或短视频系列。
3. 按最小范围分派子技能；篇幅先交给 `chinese-novel-length-form-architect`，拆解先交给 `chinese-novel-analysis-decomposer`，写前上下文整理交给 `chinese-novel-context-pack-builder`，写后台账 delta 交给 `chinese-novel-state-ledger-updater`，Auctra review queue 或 review decision handoff 交给 `auctra-novel-review-orchestrator`，Auctra 多轮反馈和规则优化交给 `auctra-novel-optimization-loop`，候选稿/旧版/章节卡对比交给 `chinese-novel-draft-comparator`，章节验收交给 `chinese-novel-chapter-reviewer`，连载运营交给 `chinese-novel-serial-operations-editor`，改编先交给 `chinese-novel-adaptation-architect`，社媒引流交给 `chinese-novel-content-spinoff-architect`。
4. 写章、续写或审稿前，先用 `chinese-novel-context-pack-builder` 形成最小上下文包；不要让章节写手临时重搜全部项目资料。
5. 需要持久化时使用 Auctra 命令，候选稿先进入 review；候选稿被 accept/partial 前，写后台账只能作为建议。
6. 正文或修订完成后，用 `chinese-novel-state-ledger-updater` 提取 continuity_delta、foreshadowing_delta、event_index_entry 和 chapter_summary。
7. 审稿、用户否定或 repeated defect 出现时，用 `auctra-novel-optimization-loop` 生成 revision_queue、next_context_patch 和 rule_proposals。
8. 原创正文要求冲突、转折、角色差异对白、感官细节、阶段回报和结尾钩子；分析/改编要求事实边界、交接包和下一步 owner。
9. 完成前校验连续性、留存、禁写规则、字数/媒介限制和 handoff。
10. Auctra localized workspace 或新小说项目启动先交给 `auctra-novel-project-starter`；中文兼容入口可经过 `auctra-chinese-project-starter`，再进入小说 planning/write/review。

## 质量门槛

- 除非已运行 Auctra 命令或得到人工审稿，不声称 Auctra 审稿已完成。
- 默认服务中文叙事作品，不自动转成英文小说写作。
- 不把短篇、中篇、长篇、剧本、短剧、电影、漫画、音频和游戏剧情混用同一套结构。
- 输出必须可交给具体 worker 继续执行。

## Auctra 轻集成

- 普通一次性写稿不强制进入 Auctra。
- 当用户在 Auctra 项目内工作、需要保存素材、审稿或导出时，优先建议 `auctra material`、`auctra text`、`auctra review list`、`auctra review accept|reject|partial`、`auctra text export` 的真实命令。
- 中文小说 Auctra 项目先由 `auctra-novel-project-starter` 生成 `zh-CN` recipe，再运行 `auctra project init ./chichao --title "赤巢备案" --genre "玄幻悬疑" --template novel --locale zh-CN --workspace-recipe <recipe.json> --json`；之后按阶段 `layout ensure`，并使用 `auctra scenario doctor --json`、`auctra gate check --before chapter_write --json`、`auctra material add --from 素材/备案制度.md --json`、`auctra chapter import markdown ./正文/章节`。
- 输出 Auctra 下一步时标明 phase、artifact、gate 和 display_path；不要把 `display_path` 当作 `.auctra/` 机器路径。
- Auctra v0.3.0 项目状态默认使用 `auctra project workspace --path <path> --json`、`auctra story status --project <path> --json` 和 `auctra story bible status --project <path> --json`；`project next` 只作 legacy 兼容，不再写入新工作流。
- Auctra 项目内的 pending review、候选稿对比、缺陷矩阵、accept/reject/partial 建议不要由总编排直接完成，先交给 `auctra-novel-review-orchestrator`。
- Auctra 项目内多轮优化默认采用：`chinese-novel-context-pack-builder` -> `chinese-novel-chapter-writer` -> `auctra-novel-review-orchestrator` -> `chinese-novel-state-ledger-updater` -> `auctra-novel-optimization-loop`，中间所有持久化状态变更都走 Auctra CLI。
- 自然度循环按 loop policy 推进：`auctra chapter naturalness` 的 depth schedule 与 repair round 上限（0..3，三轮硬上限）只能用显式命令推进（`--advance-audit` 下钻、`--allow-next-round` 开新轮），不自主连跑；`natural-writing-editor` 的叙述层诊断结论经 `--findings-file`（`auctra.naturalness_findings.v1`）回传后才进入修复。
- 句级 guard（`auctra chapter naturalness guard add|list|rebind|remove`）命中的 read-only 单元仍接受完整审计但不得改写；总编排和任何 worker 都不改 guard 句，相关修改只能走 `patch-check`/`patch-apply` fail-closed 路径。
- 对白活人感仍归 `screenplay-scene-writer`（含 references/dialogue-live-test）；`natural-writing-editor` 只做叙述层终稿，不越界重写对白。

- 角色化 voice 编排：项目绑定角色策略后，按场景类型分派约束——narration（叙述基线）、scene（动作/紧张段节奏）、dialogue（对白层），由章节写手用 `auctra voice brief --json --role <r>` 取各自约束；角色切换时机是创作决策，总编排不自动切换角色。
- 修订分诊用 `auctra chapter draft diff` 的 `role_groups` 分组视图定位问题层，再把对应层交给正确 worker；定位到 role 不等于授权绕过 guard 句。

## If this fails

| Trigger | First fix | Still failing |
| --- | --- | --- |
| 任务类型或篇幅不清 | 先交给 length-form / analysis worker，只问一个最小问题 | 不混用短篇/长篇/剧本结构 |
| 写章缺少上下文包 | `chinese-novel-context-pack-builder` | 不让章节写手重搜全部资料 |
| 候选稿未 accept | 交给 `auctra-novel-review-orchestrator` | 不手写 `.auctra/**` 或声称审稿完成 |
| 连续性/repeated defect | `chinese-novel-state-ledger-updater` 再 `auctra-novel-optimization-loop` | 不跳过 gate 直接扩写 |
| 自然度 loop 未显式推进 | 只用 `--advance-audit` / `--allow-next-round` | 不自主连跑，不改 guard 句 |
| 登录/发布/刷量请求 | 停止并报告边界 | 不伪造平台结果 |

## 边界

- 不伪造用户经历、数据、采访、截图、平台反馈或真实发布结果。
- 不执行登录、发布、私信、采集、刷量、规避平台风控或自动化互动。
- 不把完整思维链、原始提示词、供应商载荷、隐藏系统提示或私密工具参数写入稿件、证据、日志或结构化资产。
- 需要持久化 Auctra 项目状态时使用 Auctra CLI，不手写 `.auctra/**`、SQLite rows、review 决策或 run evidence。

## 验证

- 章节长度可用 `python3 novel-writing/chinese-novel-orchestrator/scripts/check_chinese_chapter_wordcount.py <chapter.md> 3000` 检查。
- 检查是否读取了任务所需 reference，而不是全量加载。
- 确认所有 blocking 风险都有下一步处理者。
