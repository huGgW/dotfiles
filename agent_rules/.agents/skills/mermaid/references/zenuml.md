# ZenUML

**Keyword:** `zenuml` · **Docs:** <https://mermaid.js.org/syntax/zenuml.html>

Trace interactions using method calls, nested scopes and explicit replies.

## When to use / When not to use

- Use for a call stack with branching, exceptions or object construction.
- Prefer `sequenceDiagram` for hosts without the ZenUML plugin or for explicit activation bars and actor menus.

## Minimal example

```mermaid
zenuml
    title Cache lookup
    Client->Cache: Read key
    Cache->Client: Value
```

## Syntax

### Participants and titles

Write `title` followed by free text. First appearance determines participant order.
To fix that order, put one identifier per line before any messages. Use `ID as Label`
to give an identifier a display name; keep using the ID in messages.

```mermaid
zenuml
    @Actor Reader
    S as Search
    @Database Index
    Reader->S: Find reviews
    S->Index: Query
```

Prefix a declaration with an annotator to replace the rectangle with a symbol.
The documentation's annotator chart lists these spellings:

| Group | Annotators |
| --- | --- |
| UML | `@Actor`, `@Boundary`, `@Control`, `@Database`, `@Entity` |
| AWS | `@CloudWatch`, `@CloudFront`, `@Cognito`, `@DynamoDB`, `@EBS`, `@EC2`, `@ECS`, `@EFS` |
| AWS | `@ElastiCache`, `@ElasticBeantalk`, `@ElasticFileSystem`, `@Glacier`, `@IAM`, `@Kinesis`, `@Lambda`, `@LightSail` |
| AWS | `@RDS`, `@Redshift`, `@S3`, `@SNS`, `@SQS`, `@Sagemaker`, `@VPC` |
| Azure | `@AzureActiveDirectory`, `@AzureBackup`, `@AzureCDN`, `@AzureDataFactory`, `@AzureDevOps`, `@AzureFunction`, `@AzureSQL`, `@CosmosDB`, `@LogicApps`, `@VirtualMachine` |
| Google Cloud | `@BigTable`, `@BigQuery`, `@CloudCDN`, `@CloudDNS`, `@CloudInterconnect`, `@CloudLoadBalancing`, `@CloudSQL`, `@CloudStorage` |
| Google Cloud | `@DataLab`, `@DataProc`, `@GoogleIAM`, `@GoogleSecurity`, `@GoogleVPC`, `@PubSub`, `@SecurityScanner`, `@StackDriver`, `@VisionAPI` |

### Messages and nesting

| Intent | Form | Meaning |
| --- | --- | --- |
| Synchronous | `Store.read` or `Store.read(key, version)` | Caller waits for completion |
| Explicit caller | `App->Store.read(key)` | App makes the blocking call |
| Asynchronous | `App->Bus: Updated` | Emit without waiting |
| Creation | `new Entry` or `new Entry(key, value)` | Construct an object |
| Reply | `value = Store.read(key)` | Capture the result, optionally with a type |

Follow a synchronous call or a creation with `{ ... }` to show work done inside it.
The receiver becomes the caller of nested methods. Async messages can appear inside.

```mermaid
zenuml
    App->Store.write(key, value) {
        new Entry(key, value)
        Index.refresh(key)
        Store->Bus: Updated
    }
```

### Replies

Choose one of three forms: assign a call result, `return` from a call body, or
place `@return` (alias `@reply`) immediately above an async message to name both
endpoints. The last form can show an early response to a higher-level caller.

```mermaid
zenuml
    Client->Catalog.lookup(id) {
        Item item = Cache.read(id)
        if(missing) {
            Store.fetch(id) {
                @return
                Catalog->Client: Pending
            }
        }
        return item
    }
```

### Comments and fragments

`//` lines above a message or fragment become visible descriptions and support
Markdown such as `**required**`. Comments elsewhere, including above participant
declarations, are ignored.

| Fragment | Write | Body |
| --- | --- | --- |
| Repeat | `while(condition) { ... }` | Also `for`, `forEach`, `foreach`, `loop` in place of `while` |
| Alternative | `if(test) { ... } else if(other) { ... } else { ... }` | One path per condition; fallback last |
| Optional | `opt { ... }` | A sequence that may be omitted |
| Concurrent | `par { ... }` | Put parallel statements on separate lines |
| Exception / break | `try { ... } catch { ... } finally { ... }` | Normal path, interruption handler, cleanup |

```mermaid
zenuml
    // Read **all** available pages
    while(hasMore) {
        page = Feed.next()
        if(empty) {
            Feed->View: No results
        } else if(stale) {
            Feed->View: Refresh needed
        } else {
            Feed->View: Display page
        }
    }
    opt {
        View->Metrics: Report latency
    }
```

## Configuration

| Key | Default | Effect |
| --- | --- | --- |
| None documented | — | The syntax page specifies plugin registration, not diagram-specific frontmatter. |

For a custom host, load Mermaid and the external plugin before rendering.
The documentation uses this module setup (replace the placeholders):

```text
import mermaid from '<CDN_URL>/mermaid@<MERMAID_VERSION>/dist/mermaid.esm.min.mjs';
import zenuml from '<CDN_URL>/@mermaid-js/mermaid-zenuml@1/dist/mermaid-zenuml.esm.min.mjs';
await mermaid.registerExternalDiagrams([zenuml]);
```

## Gotchas

- ZenUML is not bundled with Mermaid. Confirm the target host registers `@mermaid-js/mermaid-zenuml`.
- Do not mix native sequence syntax into this language: use braces, not `end`;
  `A->B: event` is asynchronous, whereas `A->B.method()` is synchronous.
- Use `//`, not `%%`, and do not put private notes above calls: they can render.

## Complete example

```mermaid
zenuml
    title Export a report
    @Actor Analyst
    Reports
    @Database Archive
    Analyst->Reports.export(id) {
        try {
            rows = Archive.read(id)
            new Report(rows)
            par {
                Reports->Mailbox: Send download link
                Reports->Audit: Record export
            }
        } catch {
            Reports->Analyst: Export failed
        } finally {
            Archive.close()
        }
    }
```
