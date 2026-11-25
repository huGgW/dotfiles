# ch-dropwizard walkthrough reference

Read this when the subject is a `channel-io/ch-dropwizard` PR or commit range.
The repository's own documents own the rules. This file tells you where to look
and what reviewers of this codebase repeatedly needed from a walkthrough.

## Layer map for the structure flow

Draw the structure flow using these layers. Read
`docs/ssot/billing-edition27/README.md` and its `architecture.md` in the
checked-out repository for the binding rules. Do not restate them from memory.

```text
Resource (resources/admin|billing|general|open|operator|partner)
  · Job (e.g. resources/admin/billing/edition27/BillingJobsResource)
  · Listener / consumer
      → Process          execution order of one business operation
      → Behavior         public business entry point
      → InternalBehavior single-model lookup, lock, lifecycle, persistence
      → DAO              (daos/)
      → external systems (PG/Stripe, events, sockets, other services)
```

Call priority is `Process → Behavior → model InternalBehavior → DAO`. Resources
and external callers do not reach InternalBehavior directly. Model writes belong
to the owning InternalBehavior. When the diff deviates from this (a Process or
Behavior writing through a DAO, or a new class whose name does not match its
layer), surface it in "읽는 순서" or in the closing questions. Do not file it as
a finding.

Billing code for AI Edition / BM Next 27 lives under
`behaviors/billing/edition27/<area>/` (usage, limit, invoice, settlement,
subscription, quotation, migration, trial, credit, pricing, ...). Legacy BM
code lives elsewhere and does not automatically follow BM27 policy.

## Policy sources and their roles

Keep each source in its own role. Do not let one substitute for another.

| Source | Role in the walkthrough | Notes |
|---|---|---|
| Code at the pinned head (and `upstream/exp` for merged state) | What the system actually does | The only source for "current behavior" |
| `channel-io/team-core-be-app` `main`: `domain/billing/README.md`, `ssot/edition2027/`, ADRs, `research/edition2027/open-agendas.md` | Policy intent and design rationale | Pin the commit. Mark items as agreed, proposed, or open |
| `../architects/bmnext/` (local checkout) | Locally agreed targets for usage, deduction, compensation, pricing | Its `AGENTS.md` "Current Source Authority" defines precedence. Local agreements are not overridden by code or docs automatically |
| Channel Talk threads, Notion | Only when the user supplies them | Separate an initial proposal from the later agreement |
| User's stated decisions in this conversation | Requirements to trace against | Do not reopen them |

Grade each policy row as `정본 명시` (cite doc@sha and section), `정본 미기재`
(you read the doc and the rule is absent), or `접근 불가` (you could not read
it). `정본 미기재` is a question about intent, not a defect.

## Domain lenses reviewers asked about

Use these to decide which conditional sections to include and which closing
questions to ask. They are not a checklist to fill.

- **Usage, limit, deduction:** section/tier boundaries, rounding direction,
  `null` versus `0` limits, soft-limit preservation, the order credits are
  consumed, how on-demand accumulates, and whether a new calculator diverges
  from the existing `BillFeatureUnitPrice*` calculation shape.
- **Money conservation:** negative items (discounts), penalty/refund allocation
  across card, points, and balance, and contract currency.
- **Idempotency and unknown outcomes:** fixed request/event IDs, outcome-unknown
  handling (for example skipping limit checks after an unknown result was a
  user-confirmed policy in one PR), retry ordering, and whether a re-send is
  blocked until cancellation completes.
- **State meaning:** Invoice versus InvoiceItem status, Invoice `completed`
  versus card `pending`, which fields persist across `pending → processing`
  (for example `scheduledOn`), and whether the normal path is synchronous with
  a separate background recovery path.
- **Atomicity of refunds and settlement:** whether point, balance, and card
  refund move as one step, and what state remains after each failure point.
- **Other entry paths:** Admin actions, quotations (upsell, coterminous),
  installment or migration plans, scheduled jobs. When a requirement says
  "block everywhere", list each path with where it is handled.
- **Legacy versus edition27 API boundary:** a legacy API failing in an
  edition27 state is not by itself a defect, because callers may switch to the
  edition27 API after the transition. Check the actual caller contract.
- **Existing mechanisms:** before calling something "new policy" or "missing",
  check for an existing mechanism (for example refund Invoice plus balance
  credit for negative amounts) and its callers.

## Practical notes

- Local `exp` can lag the PR base. Compare against the PR's `baseRefOid` and
  merge base, not the local branch name.
- PRs may target a feature branch instead of `exp`. Confirm the base before
  computing the diff.
- MemDB-dependent tests run only in CI. A walkthrough runs no tests. State
  "테스트 미실행" in 근거·한계.
- The checkout directory may contain untracked IDE or local config files
  (`.classpath`, `.project`, `local_exp.yml`). Exclude them from the subject.
