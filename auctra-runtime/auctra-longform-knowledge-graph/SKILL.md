---
name: auctra-longform-knowledge-graph
description: Use when creating, importing, refreshing, inspecting, rendering, updating, caching, or completing an Auctra long-form novel planning knowledge graph, including multi-panel Graph Kit v2, exact-digest cloud templates, source-first gap proposals, and private project overlays; do not use for codebase graphs, enterprise RAG, or direct chapter prose writing.
---

# Auctra Long-form Knowledge Graph

Operate a long-form novel planning graph through Auctra without creating a second canon or leaking project material into a remote template repository.

## Inputs And Outputs

Useful inputs:

- Auctra project path.
- Author-owned Markdown/JSON/CSV planning sources.
- Optional legacy planning-graph JSON.
- Optional exact Graph Kit ref from an official or explicitly configured repository.
- Requested panel, audience, output format, or gap-completion target.

Outputs are Auctra-owned projections, review items, source patch receipts, and explicit JSON/Mermaid/self-contained HTML exports. Planning candidates never become accepted story facts without review.

## Availability Gate

First inspect the installed command tree:

```bash
auctra graph --help
```

If `graph workspace`, `graph kit update`, or `graph cache` is missing, report `capability_missing` and point to the owning Auctra OpenSpec change. You may still perform a read-only source/gap inventory, but do not hand-write `.auctra/graph/**`, SQLite rows, package pins, cache metadata, review decisions, or fake command evidence.

For the v2 schemas, ten-panel matrix, cache keys, stale policy, cloud admission, legacy mapping, and errors, read [references/graph-kit-v2-contract.md](references/graph-kit-v2-contract.md).

## Invariants

- Keep `planning_state` separate from `canon_state`; `confirmed` planning is not accepted canon.
- Treat author sources as the semantic source of truth. Graph projections and caches are derived.
- Any bound-source change makes the current workspace stale. Reads must refresh first and fail closed if refresh fails.
- Keep the project Overlay, source refs, source bodies, projections, fixtures, candidates, and evidence local by default.
- Remote repositories may distribute only immutable generic packages referenced by exact address and digest.
- Package install/update and generated graph/source patches require independent review; neither may auto-accept the other.
- Gap completion may propose planning ledgers and chapter cards. Direct chapter prose writing belongs to the normal novel-writing and review workflow.
- Stable anchored Markdown sections/tables may be patched after acceptance; free prose receives a reviewable patch only.
- Never expose source/package bodies, raw prompts, provider payloads, secrets, or chain-of-thought in stdout, events, logs, cache evidence, or fixtures.

## Workflow

### 1. Inspect Project State

Use current Auctra facts before interpreting prose:

```bash
auctra project workspace --path . --json
auctra story status --project . --json
auctra review list --status pending --path . --json
auctra graph verify --path . --json
```

Resolve branch/scope before compiling. A short pilot and a long mainline may share premises while retaining separate current state, chapter ranges, payoffs, and accepted facts.

### 2. Initialize Or Import Through Auctra

For a legacy graph, generate a review-gated candidate first. The legacy file
and accepted story facts remain unchanged until the review is accepted:

```bash
auctra graph workspace migrate legacy \
  --from <legacy-planning-graph.json> \
  --pilot-workspace pilot \
  --mainline-workspace long-mainline \
  --path . --json
auctra review show <migration-review-item-id> --path . --json
auctra review accept <migration-review-item-id> --path . --json
```

The immediate `workspace import` command below remains a compatibility
surface; it is not a substitute for the migration review.

When the v2 surface exists:

```bash
# current v2 surface
auctra graph workspace init \
  --kit <exact-graph-kit-ref> \
  --path . \
  --json

auctra graph workspace import \
  --from <legacy-planning-graph.json> \
  --path . \
  --json

auctra graph source add \
  --id <source-id> --kind json --from <source-path> \
  --path . --json
auctra graph workspace source bind \
  --slot <source-slot> \
  --source <source-id> \
  --selector-type json_pointer \
  --selector-path / \
  --path . \
  --json
```

Do not infer source bindings from arbitrary `source_files` values without a user-visible Auctra command. Import legacy coordinates into the layout Overlay, not semantic entities.

### 3. Refresh, Inspect, And Render

```bash
# current v2 surface
auctra graph workspace refresh --path . --json
auctra graph workspace status --path . --json
auctra graph workspace diff --path . --json

auctra graph workspace render \
  --panel <panel-id> \
  --format json \
  --to <output.json> \
  --path . \
  --json
```

Use Mermaid for relationship/causal panels and self-contained HTML for the complete dashboard. Do not substitute a GUI, remote graph database, or network-loaded HTML asset.

### 4. Complete Gaps Through Review

List evidence-backed findings first:

```bash
# current v2 surface
auctra graph workspace gap list --path . --json
auctra graph workspace gap show <finding-id> --path . --json
```

Generate only the requested planning or chapter-card candidate:

```bash
auctra graph workspace gap propose <finding-id> \
  --candidate-kind planning_ledger \
  --source <source-id> \
  --selector <stable-selector> \
  --candidate-file <bounded-candidate.json> \
  --path . \
  --json
```

Review the target selector, base digest, evidence refs, affected panels, branch, and semantic diff. After the v2 proposal command creates a real review item, accept only through the current Auctra review surface:

```bash
auctra review accept <review-item-id> --path . --json
```

After an accepted source patch, refresh again. Never edit the derived graph or cache to simulate source completion.

### 5. Check And Apply Cloud Updates

Update checks are on-demand with a default 24-hour TTL; no daemon or background auto-upgrade:

```bash
# current v2 surface
auctra graph kit update check --kit <kit-id> --path . --json
auctra graph kit update preview \
  --ref <exact-graph-kit-ref> \
  --path . \
  --json
auctra graph kit update apply \
  --ref <exact-graph-kit-ref> \
  --path . \
  --json
auctra graph kit rollback --kit <kit-id> --path . --json
```

`update preview` is refs/digests only. `update apply` creates a pending package revision. Activate it only after package review; `graph kit rollback` uses the same validated atomic switch. Offline execution may use the exact cached snapshot; cache miss or digest drift must fail without falling back to latest.

### 6. Diagnose Cache Without Deleting Evidence

```bash
# current v2 surface
auctra graph cache status --path . --json
auctra graph cache doctor --path . --json
auctra graph cache prune --unreferenced --path . --json
```

Prune only unreferenced entries. Preserve project pins, current, last-known-good, reviews, runs, and rollback references.

## Validation

- Legacy fixture import/export is semantically lossless; unknown fields survive in extensions.
- All required panels have source lineage and deterministic normalized digests.
- Editing one source selector rebuilds only dependent shards/panels.
- A failed refresh blocks every current read and leaves the previous current pointer unchanged.
- Package closure, rights/trust/maturity/compatibility and exact digests are verified before registration.
- Accepted anchored patches update source first and trigger a rebuild; stale base or ambiguous target fails closed.
- HTML is self-contained and contains no script, inline event, remote asset, or source/package body leak.
- Integration evidence is redacted and stored under the Auctra subproject's `temp/integration-test-runs/<run-id>/`.

## Boundaries

- Codebase architecture graphs belong to code intelligence or Understand Anything workflows.
- Enterprise document retrieval, entity libraries, vector search, and RAG belong to Inferrum/enterprise knowledge owners.
- Promptrepo and Template Registry own addresses, immutable releases, CAS, install/audit, and distribution; Auctra owns domain compilation, review, cache, and source writeback.
- Do not publish a project Overlay or real fixture merely because the generic Kit is publishable.
