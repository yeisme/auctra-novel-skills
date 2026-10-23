# 实施任务

本清单属于 `CONTRACT` 阶段的可执行后续计划；所有实现任务当前均为 `[ ]`，不得在本阶段勾选。根五 change strict gate 通过后，才允许进入小说 Skills source 实现。禁止修改运行副本、profiles、Auctra 产品代码、真实小说项目或其它 owner 合同。

## 1. Starter 退出 recipe/layout（可与 2 并行）

- [x] 1.1 **PHASE:** `BACKEND`；**OWNER:** auctra-novel source writer；**IMPLEMENTED:** starter now reads existing files/AGENTS and creates only needed ordinary author guidance; recipe/layout generator and layout reference retired.
- [x] 1.2 **PHASE:** `BACKEND`；**OWNER:** auctra-novel source writer；**IMPLEMENTED:** novel README and runtime README describe natural author entry and machine-state boundary without recipe/layout materialization.

## 2. 退役入口与 setting editor 重命名（可与 1 并行，3 依赖本组）

- [x] 2.1 **PHASE:** `BACKEND`；**OWNER:** auctra-novel source writer；**IMPLEMENTED:** removed `auctra-i18n-workspace-router` and `auctra-chinese-project-starter` source directories and caller references; no aliases remain in source.
- [x] 2.2 **PHASE:** `BACKEND`；**OWNER:** auctra-novel source writer；**IMPLEMENTED:** created `chinese-novel-setting-editor` with migrated capability, frontmatter and metadata; migrated owned source callers.

## 3. Runtime local/remote guidance 与自然词

- [x] 3.1 **PHASE:** `CONTRACT`；**OWNER:** auctra-novel source writer；**IMPLEMENTED:** runtime source now documents local CLI and remote MCP/HTTP discovery, scope, status, resource/download, typed failure and pending fallback.
- [x] 3.2 **PHASE:** `BACKEND`；**OWNER:** auctra-novel source writer；**IMPLEMENTED:** affected novel author guidance uses ordinary author files and natural setting terminology without changing machine refs.

## 4. Profile/sync 交接与 strict 校验

- [ ] 4.1 **PHASE:** `CONTRACT`；**OWNER:** auctra-novel source writer + host manager handoff；**OWNED PATHS:** 本 change tasks/spec evidence；**SHARED READ PATHS:** `.skills/profiles/targets/**`（只读）、creative/drama change；**FORBIDDEN PATHS:** 直接编辑 profile/runtime copies。**依赖:** 1–3.2；**变更:** 记录两个小说 profile 最终常驻 `creative-writing-router`、`yeisme-auctra-cli-runtime`，其它细分 writer/编码/目录生成/退役入口移除；宿主后续用 manager profile add/remove 和定向 sync；**验收:** profile 修改明确为 integration dependency，本 change 不越界写 profile；**FOCUSED_VERIFICATION:** `scripts/skills.sh validate-profiles`（后续 integration，本 CONTRACT 不执行）；**EVIDENCE_TARGET:** tasks 与交接说明；**STOP_CONDITION:** owner/host 边界可执行即停；**INTEGRATION_DEPENDENCY:** root 五 change gate 后执行。

- [ ] 4.2 **PHASE:** `CONTRACT`；**OWNER:** auctra-novel source writer；**OWNED PATHS:** 本 change `proposal.md`、`design.md`、`tasks.md`、`specs/novel-author-workflow/spec.md`；**SHARED READ PATHS:** all design and service contract；**FORBIDDEN PATHS:** implementation code/runtime copies/profiles。**依赖:** 1–4.1；**变更:** 保持全部 checkbox 为 `[ ]`，并列 owner、paths、acceptance、verification、evidence、stop/integration dependency；**验收:** strict 校验通过，规格覆盖 starter、两退役 skill、setting editor rename、local/remote guidance、自然词和 profile handoff；**FOCUSED_VERIFICATION:** `cd .skills/yeisme/auctra-novel && openspec validate novel-author-workflow-simplification-v1 --strict --no-interactive`；**EVIDENCE_TARGET:** change directory 与最终结构化输出；**STOP_CONDITION:** strict 通过后结束 CONTRACT，不宣称实现；**INTEGRATION_DEPENDENCY:** root 五 change gate 后才可开始 source implementation。

## 依赖、状态与范围锁

依赖图：`1.1 → 1.2`；`2.1 → 2.2 → 3.2`；`3.1` 等待 Auctra target contract；`4.2` 收尾。当前实现已完成 starter source、两个退役入口删除、setting editor rename、local/remote source guidance、自然词和 source validators；profile/runtime sync、真实项目整理、Auctra service integration 仍为 host/integration dependency。