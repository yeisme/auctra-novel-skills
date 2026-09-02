---
name: yeisme-auctra-cli-runtime
description: Use when changing, testing, reviewing, documenting, or designing the Auctra CLI-first text creation product runtime under cli/auctra, including pure-original story and screenplay canon, proof-slice candidate workflows, product workflows, CLI behavior, approved Service API projections, app-service boundaries, screenplay corpus intelligence, material/brief/review/export contracts, runtime providers, run evidence, and accepted-only Scaena handoffs; also the knowledge graph platform (graph source/lens/view/kit, propose/select/analyze, portable rebuild/verify recovery, safe static HTML views, promptrepo graph package consumers).
---

# Yeisme Auctra CLI Runtime

Use this skill for `cli/auctra`, the local-first text creation product engine whose owned interactive surface is CLI and whose stable projections may support approved independent clients.

## Product Identity Lock

Auctra is a specialized text creation product engine, not a generic agent and not a provider router. CLI remains its owned direct user interface; product PRDs, workflow design, and client contract gaps are still in scope even when frontend implementation belongs to a separate approved client.

```text
External agent / script -> Auctra CLI or approved typed API -> shared app service -> evidence -> review -> version/export
```

Auctra owns materials, briefs, text runs, review items, versions, export manifests, and redaction. Codex, Claude, Ordo, and Yeisme subagents are callers of `auctra`; they are not embedded providers inside Auctra.

## Boundary

- CLI entrypoint: `cli/auctra/cmd/auctra`.
- Command parsing and mode wiring: `internal/cli` and `internal/cli/command`.
- Shared output projections/renderers: `internal/presenter`; CLI output changes must follow `ai-native-cli-output-contract`.
- App workflows: `internal/app`.
- Project identity and `.auctra/project.yaml`: `internal/project`.
- Text units, briefs, generators, templates, versions, and exports: `internal/content` and `internal/manuscript`.
- Materials and links: `internal/material`.
- Corpus import, segmentation, evidence, recipe, project link, and screenplay overlays: `internal/corpus`.
- Review queue, decisions, and adoption: `internal/review`.
- Approved operation catalog and client-safe projections: `internal/operation`; do not create network-only business logic.
- Runtime provider contract and runtime selection: `internal/runtime`.
- Persistent index: `internal/store` with SQLite/GORM.

## Non-Negotiable Invariants

- **Human review first:** generation creates pending review items. Only `review accept` or `review partial` may create accepted versions. No `--auto-accept`, unattended overwrite, or publish bypass.
- **Shared text engine:** novel chapters, Xiaohongshu notes, WeChat articles, short-video scripts, and screenplay scenes use one text unit / brief / run evidence / review / export core. Do not create independent per-kind generator stacks.
- **Local-first evidence:** project state, materials, drafts, versions, run receipts, review decisions, and export manifests stay under `.auctra/` by default.
- **Direct UI ownership:** CLI remains Auctra's direct interface. A versioned Service API is allowed only when an approved OpenSpec projects the same application operations to an independent client; Auctra still owns no Web UI, business BFF, scraper, platform login, provider SDK, or auto-publisher.
- **Structured asset boundary:** agents may write user prose files, but must mutate `.auctra/project.yaml`, `.auctra/profile/**`, `.auctra/runs/**`, `.auctra/review/**`, `.auctra/exports/**`, and SQLite rows only through Auctra commands or app services.
- **Accepted-only production handoff:** Auctra exports canonical accepted screenplay semantics and source provenance. It never manufactures Scaena `ShotIntent`, `ShotGenerationSpec`, generation bundles, provider jobs, or downstream acceptance.

## Runtime Provider Contract

Provider IDs are closed for current work: `pi`, `omp`, and `fixture`. Adding a provider or changing provider semantics requires an Auctra OpenSpec change.

Runtime providers are projection adapters, not model SDK integrations:

- `pi` is the default real runtime priority.
- `omp` is explicit through `--runtime omp` or `AUCTRA_RUNTIME=omp`.
- `fixture` is the only deterministic offline test/demo path.

Provider implementations must consume a versioned text projection such as `auctra.provider.text_projection.v1`. Do not import provider SDKs, save provider secrets, parse human-readable provider output, or silently fall back to fixture while claiming a requested provider succeeded.

Run evidence must keep redaction enabled. Secrets, auth headers, raw prompts, hidden prompts, provider payloads, private tool arguments, and chain-of-thought must not appear in CLI output, receipts, fixtures, golden files, or docs.

## Screenplay Corpus Intelligence

For multi-sample Chinese screenplay, short-drama, DOCX/Markdown conversion, symbol restoration, Pattern Lens, recipe, or blind-eval work, load `$auctra-screenplay-pattern-research`.

Preserve these invariants:

- Source Markdown stays immutable; parsing, repair, symbol display, and review live in additive overlays.
- `△/▲` and other source markers are preserved. Studio icons are presentation only and always have text/accessibility labels.
- Calibration, holdout, and exploratory access is enforced by the application policy, not by a hidden UI button. Holdout cannot enter parser, runtime, recipe, cache, embedding, or generation tuning.
- `short_drama_screenplay`, `screenplay-zh-short-drama-v1`, and `dramatic-pattern-v1` are additive contracts. Do not repurpose `novel`, `chapter`, `satisfaction-v1`, or stable Fountain enum values.
- Pattern claims require accepted source spans, positive/negative evidence, permission, split provenance, and review. Recipe constraints must be abstract and cannot carry sample dialogue, names, or unique plot expressions.
- Corpus, pattern, or recipe refs cannot become Scaena inputs. Only a human-accepted Auctra screenplay can produce the production handoff.

If the installed CLI/help lacks the approved screenplay audit/profile/review/eval operation, return `capability_missing` and use `openspec/changes/auctra-screenplay-corpus-intelligence-v1/` as the implementation owner. Do not substitute legacy chapter or satisfaction analysis.

## Agent-Facing CLI Contract

Agent workflows must use real commands with `--json` or `--agent`:

```bash
auctra material add --kind note --title "咖啡店观察" --from ./notes/cafe.md --json
auctra text new xhs_note --title "这家咖啡店为什么适合一个人待一下午" --platform xiaohongshu --json
auctra text generate note_001 --runtime pi --agent
auctra review list --status pending --json
auctra text export note_001 --format markdown --to ./dist --json
```

`--json` must emit one envelope. `--agent` must emit stable `key=value` facts. Diagnostics go to stderr. Tests must parse machine output directly, never default human summaries.

## Pure-Original Screenplay Path

For an original short-drama or manga-drama project, consume the router's `OriginalityDecision` and initialize a screenplay workspace through Auctra rather than hand-writing `.auctra` state:

```bash
auctra project init <project-path> \
  --title "<title>" \
  --template screenplay \
  --locale zh-CN \
  --json
```

For new or substantially rewritten series above five episodes, use a three-episode proof slice. Create one core scene per representative episode and at least two strategy candidates; validate and present them before selection:

```bash
auctra scratch create \
  --kind screenplay_scene \
  --title "第1集核心场" \
  --ttl 24h \
  --json

auctra scratch candidate add <scratch-ref> \
  --candidate candidate:a \
  --body-file <candidate-a.md> \
  --json

auctra scratch validate <scratch-ref> \
  --candidate candidate:a \
  --profile screenplay_p0.v2 \
  --require-evidence \
  --json

auctra scratch present <scratch-ref> --candidate candidate:a --json
auctra scratch select <scratch-ref> --candidate candidate:a --json
```

Selection is not canonical acceptance. Promote only the selected candidate, then accept the generated review item:

```bash
auctra scratch promote <scratch-ref> \
  --candidate candidate:a \
  --project <project-path> \
  --unit <screenplay-unit-id> \
  --json

auctra review accept <review-item-id> \
  --path <project-path> \
  --json
```

Use the installed `screenplay contract-check`, `context-compile`, `quality-check`, and `rewrite-propose` operations when their help contracts match the requested task. Story, character, dialogue, causality, or hook defects create a successor candidate and a new review receipt; they never overwrite an accepted screenplay revision.

`pure_original` allows genre conventions and abstract craft dimensions, but not renaming, face/color swaps, synonym rewrites, copied character functions, unique scene sequences, signature dialogue, or identifiable style/persona instructions. Preserve `originality_decision_ref`, source/rights refs, differentiation constraints, and similarity findings in evidence-safe typed refs; never store protected source text or raw prompts in run evidence.

## Scaena Production Handoff Contract

Use the production handoff commands only after canonical screenplay review is complete:

```bash
auctra production handoff inspect --path <path> --target scaena --json
auctra production handoff export --path <path> --target scaena --to <file> --json
auctra production handoff diff --path <path> --from <handoff-id> --json
auctra production handoff apply-receipt --path <path> --from <receipt-file> --json
```

`auctra.production_handoff.v1` is the additive producer contract. Preserve:

- `schema`, `handoff_id`, stable `source_project_ref`, `source_revision`, and canonical `canon_digest`;
- accepted units and scenes only; draft/candidate/rejected text must not enter the package;
- deterministic scene order and stable scene/action/dialogue span refs;
- scene heading semantics (`int_ext`, location, `time_of_day`), action spans, dialogue spans, continuity facts, constraints, accepted visual refs, review summary, and evidence refs;
- digest stability across timestamps and filesystem locations when accepted creative state is unchanged.

Readiness is fail closed. Pending review, blocking findings, unresolved refs, missing accepted versions, or stale source revision block export. `apply-receipt` validates the handoff id and digest and must not persist partial mappings on mismatch.

Scaena is the consumer and execution owner. Auctra must not call Scaena, mutate `.scaena`, choose a video model, or infer shot-generation parameters. A downstream import receipt may map Auctra refs to Scaena refs, but it does not retroactively change Auctra acceptance.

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

## Language Rule

Local project docs and OpenSpec artifacts default to Chinese. CLI help, errors, command run summaries, logs, and `--explain` reports default to English. Chinese remains valid product content for Xiaohongshu, WeChat, Douyin, manuscripts, source notes, fixtures, and quoted material.

## OpenSpec And Docs Ownership

Auctra implementation plans live under `cli/auctra/openspec/changes/auctra-<slug>/` or an existing active change such as `agent-cli-redesign`. Product, operator, runtime, command, and module docs live under `cli/auctra/docs/**`. Do not create root doc mirrors for Auctra implementation state.

## Validation

For output/review/runtime contract changes:

```bash
cd cli/auctra
go test -tags=nomsgpack ./internal/cli ./internal/cli/command ./internal/app ./internal/runtime
openspec validate agent-cli-redesign --strict
```

For the Scaena production handoff contract:

```bash
cd cli/auctra
go test -tags=nomsgpack ./internal/content ./internal/productionhandoff ./internal/app -count=1
openspec validate auctra-shot-production-handoff-v1 --strict
```

For screenplay corpus intelligence design or implementation:

```bash
cd cli/auctra
go test ./internal/corpus ./internal/content ./internal/review ./internal/operation -count=1
openspec validate auctra-screenplay-corpus-intelligence-v1 --strict
```

For knowledge graph platform changes (source/lens/view/kit/propose/analyze/recovery):

```bash
cd cli/auctra
go test ./internal/graphsource ./internal/graphlens ./internal/graphview ./internal/graphkit ./internal/graphportability ./internal/knowledgegraph ./internal/store -count=1
go test ./internal/cli -run 'Graph' -count=1
```

For broader code or command behavior changes:

```bash
cd cli/auctra
go test -tags=nomsgpack ./...
task build
```

If runtime, evidence, fixture demo, or main creation flows change, also run:

```bash
cd cli/auctra
task fixture-demo
task test:integration
```
