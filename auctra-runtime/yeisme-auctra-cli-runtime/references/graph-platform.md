## Knowledge Graph Platform (Source / Lens / View / Kit)

多 source/collection、十面板、结构指纹增量刷新、双层缓存、exact-digest 云端更新和
source-first gap completion 使用 `$auctra-longform-knowledge-graph`。该 Skill 必须先检查
`auctra graph --help`；v2 命令尚未安装时返回 `capability_missing`，不得手写
`.auctra/graph/**` 或把现有 v1 fixture-only install 冒充真实远端 package closure。

The graph platform composes four planes over one pinned source snapshot. Old `form new → asset build → review accept → kg/graph` keeps working as a built-in-lens alias; new flows use the graph commands:

```bash
# Source: register and pin data sources (markdown table, csv, tsv, json, jsonl, auctra refs)
auctra graph source add --id people --from sources/people.csv --json
auctra graph source refresh people --json          # keeps old snapshot digests

# Lens/View/Kit: built-in catalogs plus project/cloud packages, review-gated
auctra graph lens list --json
auctra graph lens new --from packages/trade-routes.yaml --json        # pending review until accept
auctra graph lens install --ref <promptrepo-ref> --from <fixture> --json
auctra graph view new --from packages/routes-view.yaml --json         # HTML policy validated at import
auctra graph kit install --from kits/network.yaml --json              # atomic exact-ref validation

# Multi-lens dry proposals, read-only analysis, portable recovery
auctra graph propose --source people --lenses character.relationship.v1,faction.loyalty.v1 --json
auctra graph propose select <proposal-id> --lens <lens-id> --json     # builds ONE candidate, still needs review accept
auctra graph analyze --lens character.relationship.v1 --question "谁孤立？" --json
auctra graph rebuild --dry-run --json
auctra graph verify --json
```

Invariants:

- **Review first, twice over:** package installs stay `imported_pending_review` until `review accept` activates them; propose is fully dry; select builds one candidate KGAsset that still needs `kg_asset_candidate` acceptance. Package accept and asset accept are independent decisions.
- **Fail-closed codes:** `SOURCE_STALE` (source changed after pin), `PROPOSAL_NOT_SELECTED` (selecting an unknown/already-selected candidate), `PACKAGE_SNAPSHOT_UNAVAILABLE` (kit ref missing or digest drift, zero partial registration), `GRAPH_REBUILD_MISMATCH` (dual projection differs; live DB always retained), `GRAPH_PACKAGE_BIND_DIVERTED` (graph packages never create writing template bindings).
- **Body-free surfaces:** source bodies, lens definitions, view templates, and kit manifests never serialize into CLI envelopes or the registry; only refs, digests, and counts.
- **Safe static HTML:** views use `html/template` contextual escaping with no script, inline events, remote assets, or file includes; reader audience filters secret edges before template execution; output is self-contained with a restrictive CSP and lands only at an explicit `--to` path.
- **Portable recovery:** `.auctra/graph/**` (manifest, sources, packages, snapshots, decisions) is dual-written on acceptance — files land before the DB transaction, so disk failure means action failure, never false success. Secret-ish node attributes are redacted; secret edges keep structure but drop free text. Capsa syncs these files while ignoring the SQLite cache; `graph verify` records `ok/partial/unavailable/mismatch` evidence rows.
- **Cloud packages:** promptrepo categories `graph_source_adapter|graph_lens|graph_view|graph_kit` surface via `auctra prompt-context catalog search --graph`; `install --ref` admits rights/trust/maturity before any registration; package bodies stay with the owner snapshot contract (v1 file fixtures, provider_calls=0).

Implementation owners: `internal/graphsource`, `internal/graphlens`, `internal/graphview`, `internal/graphkit`, `internal/graphportability`, `internal/knowledgegraph` (lens extraction with legacy extractor fallback for markdown alias flows), `internal/store` graph_* tables (additive only, no DROP/rename), `internal/cli/command/graph_*.go`. Operator guide: `cli/auctra/docs/graph-platform.md`.

