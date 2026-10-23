# novel-author-workflow Specification

## Purpose

为中文小说 Skills 提供不依赖 recipe/layout 的自然作者入口，退役无职责 starter/router，重命名 setting editor，并为本地/远程 Auctra authoring 提供诚实的运行指导。

## ADDED Requirements

### Requirement: 小说 starter MUST 以现有内容为起点

`auctra-novel-project-starter` MUST first read the existing project, files and author guidance. It MAY create only directories needed for the content the author is actually writing and MUST record current entry, first reads, draft/review/history distinction and continuation method in an ordinary `AGENTS.md`.

#### Scenario: 新项目只写第一章

- **WHEN** 作者请求开始第一章且没有固定目录
- **THEN** starter SHALL create only the needed author directory/file guidance
- **AND** MUST NOT generate `workspace_recipe.v1`, `layout.v3`, required frontmatter, dynamic state mirrors or an empty full skeleton
- **AND** machine state SHALL remain Auctra-owned

### Requirement: 退役入口 MUST 从源调用关系移除

`auctra-i18n-workspace-router` and `auctra-chinese-project-starter` MUST be removed from source callers and MUST NOT remain as compatibility aliases. `chinese-novel-project-bible-keeper` MUST be renamed to `chinese-novel-setting-editor`, including directory, frontmatter/name, display metadata and source references.

#### Scenario: 旧名精确扫描

- **WHEN** source implementation completes
- **THEN** owned source callers SHALL contain no retired names or bible-keeper alias
- **AND** the new setting editor SHALL still preserve world rules, reader terms, style, timeline and knowledge-boundary capability on demand

### Requirement: 小说 authoring guidance MUST distinguish local and remote paths

Runtime guidance MUST document local CLI and remote MCP/HTTP as two explicit paths. Remote clients MUST use discovered schemas/capabilities, work-scoped refs, status/resource lookup and controlled input/download; they MUST NOT require installing Auctra CLI or supplying server filesystem paths. Generation, accept, apply, saved version and export/download MUST remain distinct.

#### Scenario: 服务不可用

- **WHEN** remote service cannot be reached or does not expose the required capability
- **THEN** guidance SHALL preserve an ordinary local pending draft and mark the remote result unregistered
- **AND** MUST NOT fabricate receipts or create a same-named work

### Requirement: 作者可见术语 SHOULD 使用自然词

Author-facing guidance SHOULD use 作品说明/世界观、文风、读者、时间线/前后衔接 and actual map/character-reference/scene-reference meanings instead of internal bible terminology. Machine schema/operation/ref names, historical archives and story dialogue MUST remain unchanged.

#### Scenario: 机器字段与作者说明并存

- **WHEN** a source file contains both author guidance and machine contract fields
- **THEN** only author-facing prose SHALL be normalized
- **AND** machine identifiers and historical evidence SHALL remain stable
