# 变更提案：小说作者工作流简化

## Why

Auctra 小说 Skills 当前把 recipe/layout、localized workspace 和中文 starter 暴露为作者入口，并保留多个常驻细分 writer。批准的改造要求作者直接从现有项目和实际文件开始，目录由 Agent 按当前内容创建，机器状态仍由 Auctra 管理；小说作者只面对写作、规划、审稿、修订、整理五个动作，专业方法按需加载。

## What Changes

- 将 `auctra-novel-project-starter` 改为“读现有项目→按实际写作内容创建目录→在已有 AGENTS.md 记录入口和继续方法”的 starter；不再生成 `workspace_recipe.v1`、frontmatter、动态状态镜像或空目录骨架。
- 从小说源与调用引用中退役 `auctra-i18n-workspace-router`、`auctra-chinese-project-starter`；不留旧 skill alias；starter 归 `auctra-novel-project-starter`。
- 将 `chinese-novel-project-bible-keeper` 重命名为 `chinese-novel-setting-editor`，迁移 `SKILL.md`、`agents/openai.yaml`、display name、references/profile 调用和方法说明；按需维护世界观/作品说明、文风、读者、时间线与前后衔接。
- 更新 `yeisme-auctra-cli-runtime` 的 local/remote authoring guidance：本地使用已有 CLI；远程使用发现 schema、MCP/HTTP、状态回查和资源下载，客户端不要求安装 CLI 或访问服务端路径。生成、accept、apply、saved version/export 保持分离。
- 把小说 profile 收敛合同写清为 `creative-writing-router` 与 `yeisme-auctra-cli-runtime` 常驻，其余专业 Skill 按需；具体 profile/runtime 同步不在本 change 直接执行。
- 保留既有正文、候选、审稿、版本和服务 owner；本 change 不修改 Auctra 产品代码、作品正文、运行副本或 profile 文件。

## Non-Goals

- 不实现 Auctra CLI、MCP/HTTP 服务、授权、长任务或文件传输。
- 不整理真实小说项目、不移动正文、不生成 recipe/layout、不修改 `.agents/skills` 或 `.claude/skills`。
- 不删除其它专业小说 Skill 的能力；只退出默认常驻并按需调用。
- 不把 setting editor 变成新的持久化状态库或第二套 canon。

## Success Criteria

1. starter、runtime guidance、名称迁移和引用交接均有可执行任务。
2. 两个退役 skill 无源调用者；bible keeper 新名覆盖 source metadata 与 profile 迁移目标。
3. recipe/layout 不再成为作者写作前置；普通作者目录与 AGENTS 说明由 Agent 维护，机器状态仍走 CLI。
4. 所有任务在本 change 初始阶段未勾选，严格校验通过才进入实现阶段。
