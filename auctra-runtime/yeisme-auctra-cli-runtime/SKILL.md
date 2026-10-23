---
name: yeisme-auctra-cli-runtime
description: Use when changing, testing, reviewing, documenting, or designing the Auctra CLI-first text creation product runtime under cli/auctra, including pure-original story and screenplay canon, proof-slice candidate workflows, product workflows, CLI behavior, approved Service API projections, app-service boundaries, screenplay corpus intelligence, material/brief/review/export contracts, runtime providers, run evidence, and accepted-only Scaena handoffs; also the knowledge graph platform (graph source/lens/view/kit, propose/select/analyze, portable rebuild/verify recovery, safe static HTML views, promptrepo graph package consumers).
---

# Yeisme Auctra CLI Runtime

## 资源发现与版本

先确认当前安装版 help 支持 canonical 路径。作品用 `auctra work list --agent` 发现，从 `fact.work.N.id` 取真实 id，随后 `auctra work get <work-id> --agent` 或 `auctra work describe <work-id> --agent`。运行时用 `auctra runtime list --agent` 和 `runtime get/describe`；doctor 仍负责诊断。解析失败报告合同/版本差异，不猜人读表。补全用 `auctra completion install zsh --yes` 与 `auctra completion doctor zsh --agent`；安装不会修改 rc，文件存在与 shell 已加载分开判定。

Use this skill for `cli/auctra`, the local-first text creation product engine whose owned interactive surface is CLI and whose stable projections may support approved independent clients.

## Product Identity Lock

Auctra is a specialized text creation product engine, not a generic agent and not a provider router. CLI remains its owned direct user interface; product PRDs, workflow design, and client contract gaps are still in scope even when frontend implementation belongs to a separate approved client.

```text
External agent / script -> Auctra CLI or approved typed API -> shared app service -> evidence -> review -> version/export
```

Auctra owns materials, briefs, text runs, review items, versions, export manifests, and redaction. Codex, Claude, and Yeisme subagents are callers of `auctra`; they are not embedded providers inside Auctra.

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

- **Human review first:** generation creates pending review items. Legacy `review accept`/`review partial` and managed `work candidate accept` followed by `apply` are the human decision routes to accepted versions. No `--auto-accept`, unattended overwrite, or publish bypass.
- **Shared text engine:** novel chapters, Xiaohongshu notes, WeChat articles, short-video scripts, and screenplay scenes use one text unit / brief / run evidence / review / export core. Do not create independent per-kind generator stacks.
- **Local-first evidence:** daily work state, versions, review and run evidence stay under the user-level `~/.auctra/works/` registry. Project-local `.auctra/` is reserved for explicitly requested self-contained projects; machine directories materialize on demand.
- **Direct UI ownership:** CLI remains Auctra's direct interface. A versioned Service API is allowed only when an approved OpenSpec projects the same application operations to an independent client; Auctra still owns no Web UI, business BFF, scraper, platform login, provider SDK, or auto-publisher.
- **Structured asset boundary:** agents may write user prose files, but must mutate `.auctra/project.yaml`, `.auctra/profile/**`, `.auctra/runs/**`, `.auctra/review/**`, `.auctra/exports/**`, and SQLite rows only through Auctra commands or app services.
- **Accepted-only production handoff:** Auctra exports canonical accepted screenplay semantics and source provenance. It never manufactures Scaena `ShotIntent`, `ShotGenerationSpec`, generation bundles, provider jobs, or downstream acceptance.

## Runtime Provider Contract

Current source exposes `pi`, `codex`, `claude`, and `dsh`. Confirm the installed version with `auctra runtime list --agent` before selecting an ID. Provider readiness is separate from a successful live call; changing the protocol requires an Auctra OpenSpec change.

Runtime providers are projection adapters, not model SDK integrations:

- `pi` is the default real runtime priority.
- `codex`, `claude`, and `dsh` use fixed subprocess adapters. `auto` resolves the configured default and never silently changes runtime after failure.
- Historical `omp` examples are unavailable in the current public runtime directory; do not recommend them.
- `fixture` stays restricted to controlled tests and is absent from the public runtime directory.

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

## 作者本地与远程路径

### 本地

先用已安装 CLI 查询当前 work/unit 或绑定文件，再创建、绑定或登记候选。候选必须先展示正文与差异并进入 review；`generate`、`accept`、`apply`、saved version 和 `export` 是不同动作。working file 不是 saved version，accept 只记录作者决定，apply 才保存已审正文。

### 远程

远程客户端先使用 MCP `tools/list`、search 返回的 `input_schema`、authoring capabilities/resource，再调用 HTTP invoke/input/download。客户端无需安装 Auctra CLI，不传服务端绝对路径、target directory、shell 或 actor 字段；所有 ref 受 work scope 约束。长任务立即保存原 run ref，用 status 回查，不因断线重复提交。完整正文通过受控 resource/download 获取，生成状态未知时返回 pending/unknown，不伪造 receipt。

远程服务不可用时保留普通本地待审稿并标记未登记，不自动创建同名作品。远程能力尚未由 Auctra owner 实现时标记 `pending`/`capability_missing`，不把目标行为写成当前支持。

## 作者自然词

作者帮助优先说作品说明或世界观、文风、读者、时间线或前后衔接，以及地图、人物参考图或场景参考图。稳定的 schema、operation、ref、历史归档和正文对白保持原样。


For daily work in the current source build, start with `auctra work inspect --file ./chapter.md --json` for an already bound file or `auctra work inspect --work <work-ref> --json` for a managed work. A new idea can use `auctra work draft create --work <work-ref> --title "Trial scene" --json` without creating an accepted revision. Register an external Agent's prose with `auctra work candidate register --work <work-ref> --unit <unit-ref> --from ./candidate.md --idempotency-key <request-key> --json`. The managed Pi-profile example uses `auctra text brief create --work <work-ref> --unit <unit-ref> --body-file ./brief.md --idempotency-key <brief-key> --json` followed by `auctra candidate generate --work <work-ref> --unit <unit-ref> --brief <brief-ref> --runtime-profile pi --idempotency-key <generation-key> --json`. Both paths enter the same pending review queue. Export candidate body and diff with `auctra work candidate describe <candidate-ref> --work <work-ref> --to ./candidate-review.md --json` and `auctra work candidate diff <candidate-ref> --work <work-ref> --to ./candidate.diff --json`; present them to the author, then accept or reject. `auctra work candidate apply <candidate-ref> --work <work-ref> --json` writes exactly the saved reviewed body; a different `--from` body is refused. Recover uncertain generation with `auctra candidate status <run-ref> --work <work-ref> --json` before any new request.

Use refs and digests from the current command output, never copied sample IDs. `work candidate accept` records the author's decision; `apply` saves that exact reviewed body; `work version export <unit-ref> --work <work-ref> --to <new-file>` exports the saved accepted version for bound and hosted units. `work manuscript export` reads the mutable working copy; it is not a formal-version delivery. The older `work draft export` remains compatible. An empty hosted unit or a decision without successful apply is not delivered text. The legacy `text draft candidate apply` only saves an editing draft; submit and formal review still own Canon acceptance.

For personal daily use, verify the pinned CLI version and command help. Complete managed recovery uses `auctra backup recovery export --work <work-ref> --to ./work.recovery --secret-ref <secret-ref> --json` and `auctra backup restore --managed --to ./restored-writing --recovery-bundle ./work.recovery --secret-ref <secret-ref> --yes --json`. Use an existing user-authorized secret reference. Restore requires an absent destination and no conflicting work identity; retry the original interrupted restore, never change the original run identity. Text exports are not complete backups. Engineering proof, two cross-day author sessions, live runtime results, and published availability are separate.

For screenplay continuity, one episode has one canonical text unit. Scene references bind to its existing AST/source spans and revision/digest; edits require range revalidation. Reuse production-episode compile/validate/export and its review gate. Independent package parsing is sufficient local handoff evidence; consumer installation or media production is not a core gate.

Agent workflows use real commands with refs retained from the original request:

```bash
auctra work inspect --work "$work_ref" --unit "$unit_ref" --json
auctra work candidate list --work "$work_ref" --status pending --json
auctra candidate status "$run_ref" --work "$work_ref" --json
```

Show candidate text and diff before waiting for the author's decision. An instruction to generate is not approval to accept. Distinguish source support, installed-binary support (`auctra --help` and help), released support, live runtime evidence, and author usefulness. Keep unknown requests under their original identity; never silently replace runtime, key, or source. Fixture is simulation, not a fallback that proves live availability. Do not auto-initialize projects for reads or local rewrites; unspecified medium stays unspecified.

`--json` must emit one envelope. `--agent` must emit stable `key=value` facts. Diagnostics go to stderr. Tests must parse machine output directly, never default human summaries.

## Existing Novel Revisions

For legacy chapter projects, inspect the original unit and actual review queue first. `chapter recover` restores a missing editing baseline under the original identity with an explicit source digest and request key; verify local help before use. Recovery does not accept historical rejected text. `text document submit <unit-ref> --from <candidate-file> --expected-revision <actual-revision> --idempotency-key <request-key>` submits an external chapter candidate without saving it over the editing file. Keep the original key after an unknown result; query the existing review before creating a successor. Show the stored candidate and comparison, then wait for the author. Legacy chapter acceptance records a decision; do not claim it saved the candidate body. Read back the actual version after a separately authorized save.

Use the project's current authoring index and explicitly listed material refs. Historical materials may remain for audit and must not silently enter current generation context. Skill source examples never determine the work title, character ages, relationship ending or current project identity.

## Pure-Original Screenplay Path

For an explicitly requested self-contained original short-drama or manga-drama project, consume the router's `OriginalityDecision` and use Auctra initialization. Daily file edits and hosted trial drafts do not require this optional project path. Never hand-write `.auctra` state:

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


## Knowledge Graph Platform

Knowledge graph source/lens/view/kit commands and invariants: `references/graph-platform.md`. Load `$auctra-longform-knowledge-graph` for v2 graph work.

## Language Rule

Local project docs and OpenSpec artifacts default to Chinese. CLI help, errors, command run summaries, logs, and `--explain` reports default to English. Chinese remains valid product content for Xiaohongshu, WeChat, Douyin, manuscripts, source notes, fixtures, and quoted material.

## OpenSpec And Docs Ownership

Auctra implementation plans live under `cli/auctra/openspec/changes/auctra-<slug>/` or an existing active change such as `agent-cli-redesign`. Product, operator, runtime, command, and module docs live under `cli/auctra/docs/**`. Do not create root doc mirrors for Auctra implementation state.

## Validation

For output/review/runtime contract changes:

```bash
cd cli/auctra
go test -tags=nomsgpack ./internal/cli ./internal/cli/command ./internal/app ./internal/runtime
openspec validate --changes --strict --no-interactive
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

## If this fails

| Trigger | First fix | Still failing |
| --- | --- | --- |
| Agent wrote `.auctra/**` or SQLite by hand | Restore; use `auctra` commands | Structured assets are CLI-authored |
| Generated text treated as canon | Put it in review; only `review accept`/`partial` | No `--auto-accept` |
| Fixture runtime claimed as a real provider | Fail closed | Do not silently fall back |
| Screenplay CLI missing | Return `capability_missing` | Do not substitute novel/chapter analysis |
| Production handoff with pending review | Block export | Never send draft/candidate text to Scaena |
| Graph v2 commands missing | Load `$auctra-longform-knowledge-graph`; return `capability_missing` | Do not hand-write `.auctra/graph/**` |

## Storage and migration maintenance

Never reinitialize a migrated origin or hand-move its state. An origin path resolves through the migration registry to the single managed writer; legacy domain references remain stable. `auctra work migrate finalize <project-root> --json` is a read-only consolidation plan. Only explicit owner-authorized maintenance may use its current digest with `--plan-digest <digest> --confirm`; archive recovery is verified before identical input copies are removed. `reconcile` resumes interrupted consolidation. Keep the recovery archive and all author decisions; never treat candidate or version files as garbage because their bodies match.
