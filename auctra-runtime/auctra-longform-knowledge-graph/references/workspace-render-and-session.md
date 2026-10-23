# Workspace render, templates, and sessions

Use after `auctra graph workspace refresh`. These commands do not edit projection facts or skip review.

## Refresh, inspect, render

```bash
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

Use Mermaid for relationship/causal panels. For the complete inspectable graph, render the built-in interactive HTML artifact:

```bash
auctra graph workspace render \
  --workspace <workspace-id> \
  --panel all \
  --format html \
  --audience author \
  --to <output.html> \
  --path . \
  --json
```

## Templates

Select a code-free workspace template without changing projection facts. `all` defaults to `builtin.overview`; a single panel defaults to its matching built-in template. Approved project templates may be selected by ID or exact ref:

```bash
auctra graph template list --path . --json
auctra graph template describe builtin.knowledge-boundary --path . --json
auctra graph workspace render --panel knowledge.boundary --template builtin.knowledge-boundary \
  --format html --to <output.html> --path . --json
```

## Sessions

Browser research state is never persisted implicitly. Exported session JSON must be validated and imported through the CLI before reuse; a projection digest mismatch requires an explicit rebase:

```bash
auctra graph workspace session inspect --from <session.json> --path . --json
auctra graph workspace session import --name <session-name> --from <session.json> --path . --json
auctra graph workspace session rebase --name <session-name> --confirm --path . --json
auctra graph workspace render --session <session-name> --format html --to <output.html> --path . --json
```
