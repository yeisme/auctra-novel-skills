# Auctra Runtime Skills

本模块服务 Auctra 产品运行与项目运营，包括项目启动、创作决策交接、市场研究、审稿编排、优化和剧作模式研究。

`auctra-novel-project-starter` 是小说启动唯一入口：先读取现有项目、作者文件、普通 `AGENTS.md` 和当前 owner 状态，只为实际要写的内容创建普通目录，并记录继续方法。它不生成 recipe、layout manifest 或空目录骨架。

它只提供 Agent 工作流与交接约束，不拥有 Auctra CLI 源码、项目数据库或小说正典。所有机器状态、候选、审稿、版本和导出变更都应通过 Auctra 的公开 CLI/API 完成；普通 Markdown、README 和作者说明可由 Agent 直接维护。

`auctra-creative-decision-handoff` 只消费用户已确认的 `CreativeDecisionBrief`：访谈期间读取 workspace/story/作品说明/review facts，确认后按显式请求进入 scratch、pending review 或带 accepted review source 的 memory decision。
