# Auctra Novel Skills

Auctra 与中文长篇小说生产的独立开源 Skills 仓库。它把 Auctra 运行指导、小说创作矩阵、人物建模和视觉交接从通用 Yeisme Skills 集合中分离出来。

## 模块

- [`auctra-runtime/`](auctra-runtime/README.md)：Auctra 运行指导、项目启动、创作决策交接、市场研究、审稿编排和优化。
- [`novel-writing/`](novel-writing/README.md)：从写前简报、分卷、大纲、场景卡到章节写作、审稿、连续性、修订和连载运营。
- [`character-modeling/`](character-modeling/README.md)：人物认知、动机、身份、关系、具身、社会知识、群体组织和戏剧压力建模。
- [`auctra-visual/`](auctra-visual/README.md)：Auctra 专属 Eikona 视觉路由、引用约束和资产交接。

## 项目启动入口

- `auctra-novel-project-starter`：读取现有项目，只为实际写作内容创建普通目录，并在 `AGENTS.md` 记录当前文件、第一阅读顺序、正式稿/待审稿/历史区别和继续方法。
- `chinese-novel-setting-editor`：按需维护世界规则、作品说明、读者要求、文风、时间线、前后衔接和知识边界。

普通作者内容和说明由 Agent 直接维护；Auctra 负责机器状态、候选、审稿、版本和导出。这里没有“入口的入口”，不要求生成 recipe、layout 或完整空骨架。旧资料可作为历史证据保留，但不决定当前作者文件位置。

## 验证

```bash
python3 scripts/validate_skills.py
```

## 作为 Yeisme 源模块安装

主 `yeisme-agent` 工作区将本仓库作为 `.skills/yeisme/auctra-novel/` 源模块挂载。profile 与运行副本由宿主 manager 管理，本源不手工维护生成副本。

## 边界

本仓库不包含 Auctra CLI 实现、小说正文、项目正典或运行状态。这些内容由对应项目持有：

- Auctra CLI: `https://github.com/yeisme/auctra`
- Novel project: `https://github.com/yeisme/chichao-beian`

## License

本仓库采用 [MIT License](LICENSE)。
