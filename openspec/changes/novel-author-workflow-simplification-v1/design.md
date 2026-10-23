# 设计：小说作者入口、运行指导与名称迁移

## Context

小说源当前仍描述 `workspace_recipe.v1`、`layout.v3`、按 role 物化目录，并保留中文兼容 starter 与 i18n router。计划已明确：目录策略与业务能力脱钩，普通作者内容目录由 Agent 直接维护，Auctra 只负责机器状态；作者不需要为写作先生成 recipe 或整套骨架。

## Decisions

### 1. Starter 只记录真实作者入口

`auctra-novel-project-starter` 继续是小说启动唯一入口，但改为：

1. 读取已有项目、文件和当前 `AGENTS.md`；不因缺少 `.auctra` 解释为内容不存在。
2. 只为当前实际要写的内容创建目录；不预建正文/人物/世界/剧情/资料空骨架。
3. 在已有或新建的普通 `AGENTS.md` 说明当前文件在哪里、先读什么、正式稿/待审稿/历史怎样区分、怎样继续。
4. 机器状态、候选、审稿、版本和 export 仍只能通过 Auctra CLI/API 修改；普通 Markdown、README 和作者说明可由 Agent 直接维护。

Starter 不再持有 recipe generator、必填表单、frontmatter、动态状态镜像或 layout ensure/apply 指导。旧 recipe/layout 文件可作为历史证据保留，但不再决定写作位置。

### 2. 退役与重命名

删除职责的 `auctra-i18n-workspace-router` 与 `auctra-chinese-project-starter` 从 source 和所有 profile/caller 中移除，不留 alias。`chinese-novel-project-bible-keeper` 改名为 `chinese-novel-setting-editor`，使用同一内容 owner 身份的新目录与 frontmatter name；所有 source reference、display name、openai metadata 和 profile 迁移在实现阶段以精确扫描完成。迁移保留世界规则、读者要求、文风、时间线和知识边界能力，但只按需调用，不在 profile 常驻。

### 3. Runtime local/remote 指导

`yeisme-auctra-cli-runtime` 增加两条显式路径：

- **本地：** 从 `auctra work inspect` 或现有 work 查询开始；新稿可建 hosted draft；外部 Agent 候选注册后展示 candidate/diff，作者明确 accept 后才 apply，保存版本和 export 分开。
- **远程：** 先用 MCP `tools/list`、search `input_schema`、capabilities/resource 或 HTTP invoke；所有 ref 必须带 work scope，长任务通过 status 回查，完整内容使用受控 resource/download。客户端不安装 CLI，不传服务器路径、target directory、shell 或 actor 字段。

生成 ≠ 采纳；accept ≠ apply；working file ≠ saved version。服务不可用时保留普通本地待审稿并标未登记，不伪造回执、不另建同名作品。具体 action schema、scope、长任务和输入/下载由 Auctra owner contract 提供，本 change 只写消费指导。

### 4. 常驻 profile 合同与边界

小说 profile 的目标常驻只有 `creative-writing-router`、`yeisme-auctra-cli-runtime`；非创作 owner 约束可保留，细分 writer、编码、目录生成和 retired entry 不常驻。profile 文件属于宿主 manager；本 change 只交付迁移任务和验证入口，不直接编辑 profile/runtime copies。

### 5. 验证与迁移顺序

先稳定 source rename/starter/runtime 文档，再以精确引用扫描确认所有 caller，最后由宿主执行 profile remove/add 和定向 sync。验证包括 `python3 scripts/validate_skills.py`、旧名扫描、`openspec validate novel-author-workflow-simplification-v1 --strict --no-interactive`；不执行产品代码、真实项目整理、runtime sync 或服务旅程。
