# Auctra 中文小说作者文件落点

本参考只说明作者实际维护的普通文件如何按内容自然落点；不要求生成 recipe、layout、manifest 或完整目录骨架。Auctra 负责 `.auctra/**` 机器状态、review、version、run evidence 和 export manifest；作者文件与机器状态保持边界。

## 按内容建立作者目录

只创建本次任务需要的目录或文件，先读取现有项目与 `AGENTS.md`，不要为了目录完整而预建空骨架：

```text
正文/章节/       章节候选或作者维护的正文文件
大纲/             分卷、章节表、场景卡、节奏和写前简报
设定/             世界观、地形、时间线、势力、规则、历史、视觉锚点和风格
人物/             人物档案、关系和弧线
素材/             外部研究或失效旧稿
伏笔/             伏笔义务与回收台账
审稿/             作者可读的 review 报告
导出/             用户明确要求的导出副本
```

## 作者可见落点

文件名由作者按当前项目约定决定；以下是自然建议，不是固定 layout 或机器路径：

| 内容 | 建议作者位置 |
| --- | --- |
| 正文章节 | `正文/章节/` |
| 分卷、逐章表、场景卡、节奏、写前简报 | `大纲/` 下对应主题文件 |
| 项目圣经、世界规则、时间线、风格 | `设定/` 下对应主题文件 |
| 人物卡、关系图、人物弧线 | `人物/` 下对应主题文件 |
| 伏笔义务与回收台账 | `伏笔/` |
| review 报告 | `审稿/` |
| 外部研究或失效旧稿 | `素材/` |

作者文件可为 Markdown 或项目既有格式；先尊重现有路径，不复制同一事实到第二份可编辑文件。`display_path` 只是作者可见路径，不等于 `.auctra/` 机器路径。

## 机器状态边界

使用 Auctra 的 discovery/bind/draft/candidate、review、version 和 export 命令取得或更新 work/unit/ref；不要手写 `.auctra/**`、SQLite、receipt 或 export manifest。候选、待审和已采纳状态不能由目录存在推断。

历史项目若仍有旧目录或旧文件，只有在迁移、追溯或比较任务中读取；不要把历史路径当作新项目默认入口，也不要自动移动、复制、accept 或 reject。

## 常用状态查询

```bash
auctra project status --json
auctra project workspace --path <path> --json
auctra story status --project <path> --json
auctra story bible status --project <path> --json
auctra review list --status pending --path <path> --json
```

旧项目兼容由 Auctra owner 按实际状态处理；本参考不提供旧 layout 命令或固定路径迁移 recipe。
