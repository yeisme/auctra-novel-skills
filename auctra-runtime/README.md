# Auctra Runtime Skills

本模块服务 Auctra 产品运行与项目运营，包括项目启动、国际化工作区路由、创作决策交接、市场研究、审稿编排、优化和剧作模式研究。

`auctra-longform-knowledge-graph` 负责长篇小说规划知识图谱的多 source/collection 导入、
十面板刷新、exact-digest Graph Kit 更新、缓存诊断、缺口候选与 source-first review 回写；
它不拥有小说正典，也不把项目 Overlay 或真实 fixture 发布到云端。

`auctra-novel-project-starter` 是新的交互式通用小说入口：先确认路径、标题、类型、现有状态和显式 locale，再通过 `workspace_recipe.v1` / `layout.v3` 按阶段物化目录。`auctra-chinese-project-starter` 在一个发布周期内作为中文兼容入口保留。

它只提供 Agent 工作流与交接约束，不拥有 Auctra CLI 源码、项目数据库或小说正典。所有持久化变更都应通过 Auctra 的公开 CLI/API 完成。

`auctra-creative-decision-handoff` 只消费用户已确认的 `CreativeDecisionBrief`：访谈期间读取 workspace/story/bible/review facts，确认后按显式请求进入 scratch、pending review 或带 accepted review source 的 memory decision。
