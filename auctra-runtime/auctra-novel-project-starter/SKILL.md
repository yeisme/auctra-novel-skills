---
name: auctra-novel-project-starter
description: Use when starting or onboarding an Auctra novel project while keeping ordinary author files and machine state separate.
---

# Auctra 小说项目启动器

为小说建立清晰的作者入口，不把目录模板当成作品状态。它只负责阅读现状、说明继续方法，并把结构化状态交给 Auctra。

## 交互合同

1. 先读取项目现有文件、已有 `AGENTS.md` 和 Auctra 当前状态；缺少 `.auctra` 不等于作品或历史不存在。
2. 只为当前实际要写的正文、资料、大纲或人物内容创建普通目录，不预建正文/人物/世界/剧情/资料空骨架。
3. 在已有或新建的普通 `AGENTS.md` 写明：当前文件在哪里、先读什么、正式稿/待审稿/历史怎样区别、如何继续。
4. 普通 Markdown、README 和作者说明可由 Agent 维护；机器状态、候选、审稿、版本和导出只能通过 Auctra CLI/API 修改。
5. 启动输出应给出当前文件、第一阅读顺序、canonical owner、review gate 和下一条真实命令。目录存在不等于内容已接受。

## 工作流

1. 读取已有项目和 owner 状态，保留未知目录与历史资料原位，不主动迁移或重命名。
2. 根据用户这次要写的内容创建最小普通目录；没有实际内容时不创建空目录。
3. 更新普通 `AGENTS.md`，区分正式稿、待审稿、历史归档与机器状态。
4. 新稿或候选需要持久化时，先用 Auctra 的 discovery/bind/draft/candidate 命令取得当前 work/unit ref，再进入 review；不要手写 `.auctra/**`、SQLite 或 receipt。
5. 小说启动是作者入口，不代替章节写作、审稿或保存；按需交给最窄的创作 skill。

## 边界

- 不生成 `workspace_recipe.v1`、`layout.v3`、layout manifest、必填 frontmatter 或完整空目录骨架。
- 不运行 layout plan/apply/ensure 作为写作前置；旧 layout 文件只作为历史证据，不决定作者文件位置。
- 不把 `.auctra` 缺失解释为内容不存在，不把普通目录存在解释为 canonical 完成。
- 不直接编辑 `.auctra/**`、数据库、review decision、version 或 export metadata。

## 验证

```bash
python3 scripts/validate_skills.py
```
