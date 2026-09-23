# Graph Kit v2 Contract Reference

Read this reference when the installed Auctra CLI exposes the long-form graph workspace surface, or when reviewing its design and implementation.

## Contract Family

| Schema | Responsibility |
| --- | --- |
| `auctra.graph_lens.v2` | Multi-source/collection mappings to entities, assertions, series, tables, and findings |
| `auctra.graph_view.v2` | Multi-panel bindings, output formats, audience policy, and layout strategy |
| `auctra.graph_kit.v2` | Exact-ref closure over adapters, lenses, views, validators, fixtures, compatibility, and maturity |
| `auctra.graph_projection.v2` | Metadata, entities, assertions, series, tables, findings, panels, lineage, and extensions |
| `auctra.graph_project_overlay.v1` | Private source-slot bindings, aliases, required panels, kit pin, and layout ref |
| `auctra.graph_layout_overlay.v1` | Stable panel/item positions and ordering only |
| `auctra.graph_workspace_template.v1` | Code-free task projection: exact identity, bilingual copy, layout, filters, visual tokens, controls, Inspector, temporal bindings, and maturity |
| `auctra.graph_workspace_session.v1` | Portable research state: viewport, filters, positions, locks, selection sets, bookmarks, comparison, annotations, and time cursor |

Every semantic item keeps `planning_state`, `canon_state`, evidence refs, and source lineage. Allowed planning states are `confirmed|planned|risk|unknown`; allowed canon states are `candidate|accepted|rejected|stale`.

## Ten Panels

```text
cast.relationship
volume.architecture
power.resource_backlash
faction.cohort
regret.accountability
foreshadow.payoff
knowledge.boundary
continuity.state
rule.obligation
source.coverage_gap
```

All panels support JSON. Relationship/causal panels may support Mermaid. The complete set renders to one self-contained interactive HTML knowledge graph using the pinned embedded Cytoscape.js runtime. The HTML exposes actual nodes/edges, panel and state filters, search, drag/zoom, panel-aware layouts, neighborhood focus, item inspection, lineage/evidence and local PNG export; dense views default to reduced label noise, and `knowledge.boundary` uses character-to-forbidden-knowledge columns. UI chrome is adaptive i18n with Chinese/English/Auto switching; project labels, evidence, IDs, kinds, enum values, and commands remain verbatim. It performs no remote resource load or network request.
All panels support JSON. Relationship/causal panels may support Mermaid. The complete set renders to one self-contained interactive HTML knowledge graph using the pinned embedded Cytoscape.js runtime. The HTML exposes actual nodes/edges, panel and state filters, search, drag/zoom, panel-aware layouts, neighborhood focus, item inspection, lineage/evidence and local PNG export; dense views default to reduced label noise, and `knowledge.boundary` uses character-to-forbidden-knowledge columns. UI chrome is adaptive i18n with Chinese/English/Auto switching; project labels, evidence, IDs, kinds, enum values, and commands remain verbatim. It performs no remote resource load or network request.

Interaction polish is tracked separately in `auctra-knowledge-graph-interaction-polish-v1`. The intended UX is map-style navigation, direct node dragging, single-click focus with soft dimming, progressive semantic overview, a collapsible relation tray, a resizable Inspector dock, and safe inline SVG icons. Relation aliases are display-only; raw enums remain in the projection and session. This proposal does not change `auctra.graph_projection.v2`, canonical facts, or semantic digest.

## Incremental Build

1. Resolve exact Kit closure and private Overlay.
2. Compute byte and normalized structural fingerprints per bound selector.
3. Follow source slot → dataset shard → panel dependencies.
4. Reuse unchanged content-addressed shards.
5. Assemble one complete projection.
6. Validate refs, IDs, state separation, evidence, bounds, required panels, and audience policy.
7. Promote the current pointer atomically only after every validation passes.
8. Commit fingerprints/meta only after the projection and cache write succeed.

Partial work may be retained as diagnostic evidence, never as current. Last-known-good may support rollback/diagnosis but must not be served as current after any source fingerprint changes.

## Cache And Update Policy

- User CAS: immutable remote package bytes, exact ref + digest.
- Project cache: source fingerprints, normalized datasets, shards, panels, and last-known-good; query index uses SQLite/GORM.
- Portable `.auctra/graph/**`: refs, pins, snapshots, reviews, accepted patch receipts; never direct agent edits.
- Cache key: Kit + Overlay + compiler + selected source + audience policy + view/panel + layout digests + renderer runtime digest + template catalog digest + initial template ID + optional session digest.
- Template activation or rollback invalidates related render cache entries only; semantic cache and projection digest remain stable.
- No automatic deletion in v2; explicit prune removes only unreferenced entries.
- Repositories: official plus explicitly configured sources only.
- Update check: on demand, default 24-hour TTL, plus manual sync.
- Update activation: exact digest download → policy validation → pending package review → review accept → atomic pin switch → refresh.
- Offline: exact cache hit may run; exact cache miss fails `PACKAGE_SNAPSHOT_UNAVAILABLE`; never use latest as fallback.

## Legacy Multi-Collection Mapping

```text
metadata/summary/legend -> projection metadata/extensions
characters              -> entities
relations               -> assertions
volumes                 -> ordered table/series
power_ladder            -> resource/backlash series
wolf_riders             -> cohort table
regret_curve             -> accountability series/table
foreshadowing            -> foreshadow/payoff ledger
x/y                      -> layout overlay
source_files             -> source-slot suggestions, not implicit bindings
```

Round-trip means semantic preservation, deterministic normalized ordering, and stable digest. It does not require byte-identical JSON.

## Gap And Writeback Contract

A gap finding contains a stable ID, affected panel, severity, source/evidence refs, missing/contradictory facts, and next action. A proposal additionally contains target source ref, selector, base digest, candidate patch, semantic diff, and revalidation scope.

- Planning ledgers and chapter cards may be proposed.
- Chapter prose remains outside this workflow.
- Stable heading/table/block anchors may be patched after review acceptance.
- Free prose receives a patch only.
- Changed base digest fails `GRAPH_SOURCE_PATCH_CONFLICT`.
- Ambiguous selector fails `GRAPH_TARGET_SELECTOR_AMBIGUOUS`.
- Successful writeback always triggers source refresh.

## Expected Failure Codes

```text
capability_missing
GRAPH_SOURCE_STALE
PACKAGE_SNAPSHOT_UNAVAILABLE
PACKAGE_DIGEST_MISMATCH
KIT_INCOMPATIBLE
GRAPH_PROJECTION_INVALID
GRAPH_REFRESH_BLOCKED
GRAPH_SOURCE_PATCH_CONFLICT
GRAPH_TARGET_SELECTOR_AMBIGUOUS
GRAPH_ROUNDTRIP_MISMATCH
VIEW_POLICY_BLOCKED
```

Failures use the shared Auctra output envelope, keep diagnostics on stderr, and never serialize source/package bodies or supplied values.
