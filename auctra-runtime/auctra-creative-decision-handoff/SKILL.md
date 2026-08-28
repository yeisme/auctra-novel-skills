---
name: auctra-creative-decision-handoff
description: Use when a confirmed creative.decision-brief.v0.1 must read Auctra project facts or be explicitly handed to Auctra scratch, pending review, or accepted decision memory without letting the interview mutate canonical text.
---

# Auctra 创作决策交接

Auctra 是文本、Story World、review、version 和 accepted decision 的 canonical owner。本 Skill 只消费已确认的 `creative.decision-brief.v0.1`，生成 `creative.owner-handoff.v0.1`，并把只读检查与显式 mutation 分开。

## 输入

- 已确认 brief 及其 `source_digest`。
- Auctra project path，可选 unit/chapter/scene ref。
- 用户当前请求是读取事实、创建 proof slice、送入 pending review，还是记录已经接受的 decision。

缺 brief confirmation、project path、source digest 或所需 owner ref 时返回 `needs_input`。不要从聊天记忆伪造 accepted source。

## 只读阶段

按任务只运行需要的命令：

```bash
auctra project workspace --path <project-path> --json
auctra story status --project <project-path> --json
auctra story bible status --project <project-path> --json
auctra review list --status pending --json
auctra text brief <unit-id> --json
```

如果当前 Auctra CLI 不包含所需命令，返回 `needs_contract`。不得读取 `.auctra` 私有文件、SQLite rows 或人类输出替代 JSON projection。

## 显式交接

### Proof slice

需要试写、人物声音或结构验证时，先创建 scratch；用户另行提供候选正文文件后再 add/validate/present/select：

```bash
auctra scratch create --kind generic_text --title "<proof-title>" --ttl 24h --json
auctra scratch candidate add <scratch-ref> --candidate <candidate-ref> --body-file <candidate.md> --expected-revision <revision> --json
auctra scratch validate <scratch-ref> --candidate <candidate-ref> --profile novel_naturalness_v1 --with-naturalness --expected-revision <revision> --json
auctra scratch present <scratch-ref> --json
auctra scratch select <scratch-ref> --candidate <candidate-ref> --expected-revision <revision> --json
```

访谈 Skill 不生成候选正文；写作由下游 writer 完成。`select` 不等于 accepted。

### Pending review

只有用户在看过 selected candidate 后明确要求送审，才允许：

```bash
auctra scratch promote <scratch-ref> --candidate <candidate-ref> --project <project-path> --unit <unit-ref> --expected-revision <revision> --json
```

`promote` 只创建 pending review，不自动 accept 或覆盖 canonical text。

### Accepted decision memory

只有 decision 已经拥有 Auctra `review_decision:<id>` source ref 时，才允许：

```bash
auctra memory capture-decision --source-ref review_decision:<id> --title "<decision-title>" --body "<accepted-decision-summary>" --json
```

不得用临时 brief、selected candidate 或聊天 transcript 冒充 accepted decision source。

## 输出与边界

返回 `creative.owner-handoff.v0.1`，列出真实 `allowed_actions`、`next_command`、是否 mutation 及确认要求。

- 默认只读，所有 mutation 都需要用户当前明确请求。
- 不自动 accept/reject/partial，不修改 Story Bible，不生成 canonical revision，不导出或发布。
- 不保存 raw prompt、候选正文、provider payload、credential、私有路径或完整思维链。

