# Kanban

**Keyword:** `kanban` · **Docs:** https://mermaid.js.org/syntax/kanban.html

Group work items by workflow stage and optionally display ownership, urgency and ticket links.

## When to use / When not to use

- Show the current distribution of work across stages.
- Use Gantt for dependencies and dates, or a flowchart for rules governing transitions.

## Minimal example

```mermaid
kanban
  queue[To do]
    export[Export invoices]
  review[In review]
    audit[Check totals]
```

## Syntax

### Columns and cards

After `kanban`, align all column declarations. Indent each card one level
under its column. Dedent for the next column.

| Form | Meaning |
| --- | --- |
| `queue[To do]` | Column ID and displayed heading. |
| `export[Export invoices]` | Indented card ID and displayed description. |
| `Todo` or `[In progress]` | Column shorthand shown in the official full example. |
| `[Check totals]` | Indented card without an explicit ID in that example. |

Prefer explicit, unique IDs for both columns and tasks.

### Card metadata

Append `@{ ... }` directly after the closing bracket. Use colon-separated
keys and values, with commas between pairs. Include only the fields needed.

```text
audit[Check totals]@{ ticket: FIN-42, assigned: 'Alex Chen', priority: 'High' }
```

| Key | Value |
| --- | --- |
| `assigned` | Assignee, e.g. `alex` or `'Alex Chen'`. |
| `ticket` | Issue identifier, e.g. `FIN-42`. |
| `priority` | `'Very High'`, `'High'`, `'Low'` or `'Very Low'`. |

## Configuration

| Key | Default | Effect |
| --- | --- | --- |
| `config.kanban.ticketBaseUrl` | Not specified | Replace `#TICKET#` with each card's `ticket` value and link the ticket to that URL. |

Prepend this YAML to the diagram:

```yaml
---
config:
  kanban:
    ticketBaseUrl: 'https://issues.example.org/browse/#TICKET#'
---
```

## Gotchas

- A card aligned with the headings can become a column. Brackets alone do not distinguish them.
- Do not repeat IDs, even across columns. The official example repeats one ID despite the uniqueness rule.
- Preserve priority spelling and case. `Medium` is not in the documented set.
- Quote the URL and keep both `#` characters around `TICKET`.

## Complete example

```mermaid
kanban
  backlog[Backlog]
    csv[Export invoice CSV]@{ ticket: FIN-41, priority: 'Low' }
  building[In progress]
    tax[Correct tax rounding]@{ assigned: 'Alex Chen', ticket: FIN-42, priority: 'Very High' }
  checking[Review]
    totals[Verify monthly totals]@{ assigned: 'Sam', priority: 'High' }
  released[Done]
    docs[Publish billing guide]
```
