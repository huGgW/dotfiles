---
name: code-development
description: >
  Use this skill when implementing, modifying, refactoring, debugging, or
  testing source code, tests, build files, migrations, or executable
  configuration, including small or single-line edits. Load it before
  proposing an implementation plan or writing code. Do not use
  it for read-only research, code explanation, review-only tasks, or prose-only
  documentation. If a non-coding task transitions into code changes, load this
  skill before planning the implementation.
compatibility: Designed for coding agents that can inspect repositories, edit files, and run project checks.
---

# Code Development

Use this skill for the general workflow and safeguards that apply to code changes across languages and frameworks. Follow project-specific conventions first, and load relevant language, framework, testing, design, or tool-specific skills for specialized mechanics.

## Scope

Use this skill for implementation work involving:

- Source code.
- Tests and test infrastructure.
- Build files.
- Database migrations.
- Executable configuration.

Do not use it for read-only research, code explanation, review-only tasks, or prose-only documentation. If one of those tasks transitions into implementation, load this skill before proposing the implementation plan.

### Requirements and Design Heuristics

Keep binding explicit requirements, approved decisions, applicable project rules, and this skill's mandatory authoring safeguards distinct from default design heuristics. The plan agreement gate, surgical-change boundaries, verification duties, numbered step comments for newly written or directly modified methods and functions of 30 lines or more, comment length ceilings, the control-flow nesting ceiling, and readable blank-line rules remain mandatory with their stated qualifications. Preferences about reuse, abstraction, type choice, and phase structure guide design; justify a different choice with concrete requirements or evidence rather than treating a preference as an unconditional prohibition. Do not turn every development rule into a reviewer checklist.

## 1. Think Before Coding

**Do not assume. Do not hide uncertainty. Surface tradeoffs early.**

Before implementation:
- State assumptions explicitly.
- If multiple interpretations exist, present options instead of silently picking one.
- If a simpler approach exists, say so.
- If something is unclear, ask a focused clarification.
- Identify applicable project conventions from project instructions, enforced formatter/linter rules, tests, and several comparable implementations before choosing an approach. Follow established conventions where they do not conflict with explicit requirements, correctness, or safety; do not infer a convention from one nearby example.
- When a design decision depends on ecosystem-specific behavior, consult available specialist guidance rather than relying only on general principles.

## 2. Mandatory Plan Agreement Gate

**No implementation before plan agreement.**

For every code-development request:
1. Propose a concise plan.
2. Get explicit user agreement on the plan.
3. Start implementation only after agreement.

A plan approved through `implementation-planner` (plan file plus user approval) satisfies this gate; do not produce a second plan. The lightweight Plan Format below remains for work not planned that way.

After plan agreement:
- Execute ordinary local implementation details autonomously within the approved outcomes and contracts; do not request approval at every sub-step or reapprove specifically agreed changes, including legitimate migrations.
- Ask again only when scope changes materially, new risk appears, or required information is missing.

### Implementation Discretion Is Not Requirement Authority

Related work is not necessarily authorized. Broad approval such as "implement the feature" does not authorize undisclosed material decisions about product behavior, domain rules, persistence or retention responsibilities, public contracts, major architecture, or dependency and operational additions. Surface these decisions in the plan as described below rather than treating them as routine implementation details.

Judge necessity against the user's outcome and verified existing contracts, not merely the design you chose. Future usefulness, test convenience, self-authored tests, and review recommendations do not create requirements. Preserve actual established safety guarantees; this boundary is not a blanket prohibition on schemas, migrations, or durability mechanisms.

If a material decision emerges after agreement, pause the affected work before editing, scaffolding, or creating a migration for it. Explain the requirement or existing contract that motivates it and its impact, then obtain bounded agreement. Continue unaffected approved work where possible; do not turn routine details or already approved decisions into repeated questions.

## 3. Plan Format (Keep It Lightweight)

Use a plan format proportional to task complexity.

For small tasks:
```
1. [Change]
2. [Verify]
```

For medium/large tasks:
```
1. [Step] -> outcome: [expected result] -> verify: [test/check]
2. [Step] -> outcome: [expected result] -> verify: [test/check]
3. [Step] -> outcome: [expected result] -> verify: [test/check]
```

The plan must include:
- Scope boundaries (what will and will not be changed).
- Verification method (tests, build, lint, runtime check, or reproducible evidence).
- Material decisions identified above, if any: briefly state the proposed choice, the user requirement or verified existing contract that justifies it, and its behavioral, data-lifecycle, compatibility, or operational impact. Expose consequential choices, not a separate checklist or paperwork for every local detail.

## 4. Smallest Safe Solution Ladder

**Choose the simplest solution that fully preserves required behavior, clarity, and safety.**

Before choosing a rung, understand the requested outcome and inspect the code and configuration that govern it. For shared behavior or a bug fix, trace the real behavior flow and relevant callers first. Prefer correcting the shared owner or root cause over duplicating guards in callers when that owner is the right architectural boundary.

Evaluate these rungs in order and stop at the first one that fully holds:

1. **Confirm new code is necessary.** Remove speculative work or solve the outcome without code when possible, but do not ignore or renegotiate an explicit approved requirement.
2. **Reuse a suitable established implementation.** Prefer an existing helper, type, component, or project pattern that already owns the behavior. Treat a pattern as established when project guidance, tests, or multiple comparable implementations support it rather than a single occurrence.
3. **Use the standard library.** Prefer a well-matched standard-library facility over custom code or another dependency. For structured formats such as JSON, XML, URLs, or SQL, use the format's parser, serializer, or parameter binding rather than regexes or chained string replacement. If only ad hoc escaping seems to work, check whether the data is crossing the boundary in the wrong form.
4. **Use a native platform capability.** Prefer a suitable browser, operating-system, database, runtime, or framework capability when it is the established layer for the behavior.
5. **Reuse a suitable already-installed dependency.** Use an existing dependency when its current role and contract fit the need; do not broaden its role merely to avoid a direct implementation.
6. **Implement the smallest direct solution.** Add only the behavior needed to satisfy the approved requirements, without speculative flexibility or scaffolding.

Every rung must satisfy the approved requirements and project conventions, including applicable correctness, security, compatibility, accessibility, migration, and operational constraints. When project guidance is silent or ambiguous, prefer idiomatic language, framework, and project-type patterns. Do not reuse a local implementation when it creates a concrete risk in those constraints; surface the tradeoff and move to the next safe rung.

- No features beyond the request.
- Introduce an abstraction when it owns a meaningful invariant, defines a reusable boundary, improves testability, or makes an important contract clearer.
- Do not extract a helper, wrapper, or new type solely to name a one-off intermediate value or make the implementation appear smaller.
- Before combining low-level building blocks such as a lock and a socket into a new primitive, name the invariant it owns and the current need for it. If its purpose is only "these are used together", revisit the design or use an established mechanism; documentation and tests do not give an unclear primitive a purpose.
- Do not pass known data through an untyped `dict`, `map`, or `extra` side channel to avoid changing the real API. Put needed data in the typed contract and drop the rest. Genuinely open-ended data, such as external extension fields, may stay a map.
- For a small aggregation used only within a narrow internal scope, prefer an existing type-safe tuple such as `Pair` or `Triple` over a dedicated record or class when each element's role is clear at construction and use sites and the grouping carries no meaningful invariant or behavior. A few local uses do not by themselves justify a new type.
- Introduce a named type when it materially improves clarity or safety, such as by naming ambiguous slots, enforcing meaningful invariants, owning related behavior, or expressing a domain or public API contract. Judge by meaning and scope, not a fixed usage count or distinct static types alone. Do not add a tuple dependency or weaken type safety merely to avoid defining a type.
- No speculative flexibility/configurability.
- Prefer verified default behavior. If you propose an override, tuning, or extra guard, show where the default falls short of the current contract or trace a realistic failure path, and explain why the impact warrants the added cost. Protect against credible severe loss even when rare. Unsupported scenarios need no code, tests, or residual-risk entry.

### Design Heuristics by Change Type

Before the corresponding change, read the matching section of [references/design-heuristics.md](references/design-heuristics.md):

- Adding or changing a method, constructor, or overload signature: **Overloads and Signature Evolution**.
- A flow that validates, computes, and applies state changes: **State Changes and Phase Boundaries**.
- A state change that can re-run, or state shared across concurrent workers: **Retries and Shared Mutable State**.
- Mixed abstraction levels, mode or flag parameters, or long parameter lists: **Abstraction Level and Parameters**.
- Compound Boolean conditions: **Boolean Decision Readability**.
- Adding, keeping, or removing validation or guards: **Validation Ownership**.

### Flat Control Flow

Keep the main path at the lowest indentation. Handle preconditions, rejections, not-applicable cases, and empty inputs first, then let the rest of the function read top to bottom.

- **Guard clauses first.** Use early `return`, `throw`, `continue`, or `break` for cases that end the current function or iteration, instead of wrapping the remaining work in an `if`. Invert a condition when that turns a wrapping block into a guard.
- **No `else` after an exit.** When a branch always returns, throws, continues, or breaks, drop the `else` and dedent the code that follows.
- **Extract nested bodies with a nameable intention.** When a loop body or deep branch performs a distinct per-item operation or decision, move it into a method or function named for that intention; inside it, guards can return early instead of nesting. Do not extract an unnamed fragment, or pass so many locals or mutable out-parameters that the call hides the flow.
- **Use idiomatic collection operations** (`filter`, `any`, `find`, comprehensions, streams) when they replace a loop-plus-condition more clearly and preserve laziness, ordering, and side effects.
- **Replace nested `try` and resource blocks** with the language's scoped-resource idiom (`try`-with-resources, `with`, `defer`, `using`) when one exists.

Nesting ceiling. In newly written or directly modified code, count the function body as level 0. Each `if`, loop, `switch`/`match`, `try`, and each nested lambda or callback body that contains control flow adds one level; an `else if` chain stays at its `if`'s level. Code must not reach level 3, such as an `if` inside a loop inside an `if`. Treat level 2 as an attention trigger: flatten it when a guard or extraction makes the main path clearer. Exceed the ceiling only when flattening would change behavior or the project requires a single-exit style, and state the reason in the completion report.

Flattening must preserve behavior:

- An early exit must not skip cleanup, unlock, rollback, commit, logging, metrics, or other side effects that the nested form still ran; move such work into `finally`, `defer`, or a scoped resource first.
- In a loop, choose `continue` (skip this item), `break` (stop iterating), or `return` (leave the function) to match the original semantics exactly.
- Keep condition order, short-circuit evaluation, exception timing, and null guards; an inverted guard must cover exactly the complement of the original condition.
- Follow explicit project rules, such as single-exit or structured-programming standards, over this default.

Apply this to newly written or directly modified functions; do not flatten unrelated functions you did not otherwise touch.

```java
// Avoid: the main path is buried three levels deep.
for (Order order : orders) {
    if (order.isActive()) {
        if (order.hasItems()) {
            ship(order);
        }
    }
}

// Prefer: the loop skips non-applicable items with one guard.
for (Order order : orders) {
    if (!order.isActive() || !order.hasItems()) {
        continue;
    }

    ship(order);
}
```

### Naming

- Use the project's domain vocabulary for types, methods, fields, and local variables. Choose names that make their role and meaning clear in context; do not shorten names into cryptic abbreviations merely to reduce line length.
- Keep names concise when meaning remains clear, but allow longer names when needed to distinguish domain concepts or ownership. Follow established naming conventions unless they obscure intent or conflict with explicit requirements.
- Use one plain word per concept. Do not introduce a synonym for an existing concept, or a qualifier that distinguishes it from nothing: prefer `Connection` over `NexusConduit`, and over `MiddleConnection` when no other kind exists.
- Use import aliases only when they are conventional in the ecosystem (`numpy as np`) or resolve a real collision, not to save keystrokes (`json as j`).

### Comments and Code Documentation

Comments are expected, but keep them proportional: a comment earns its place by preserving what the code cannot say, not by retelling what the code does.

- Prefer clear naming and structure, but add comments when they preserve information that is not evident from the code itself, such as intent, tradeoffs, invariants, ordering constraints, lifecycle rules, ownership, units, or valid state relationships.
- **Doc comments state the contract, not the implementation.** Use the language's standard documentation format (Javadoc, KDoc, TSDoc, docstrings) for public APIs; doc comments on internal and private methods are also welcome under the same rules. Start with a one-sentence summary of what the member does for its caller, then add only what the signature cannot express: preconditions, meaningful parameter and return semantics, side effects, failure behavior, thread-safety, or units. Do not narrate internal steps, algorithms, private helpers, or call sequences; that detail goes stale with every refactor and, when non-obvious, belongs in step comments inside the body. Omit `@param`/`@return` tags that only restate a name or type unless project convention requires them.
- **Step comments label phases.** For a newly written or directly modified method or function of 30 lines or more, add numbered step comments (`Step 1`, `Step 2`, ...) before its meaningful phases so the overall flow is easy to follow. Keep each to one line naming the phase's purpose or invariant; add a second line only for a non-obvious why. Do not restate the statements beneath it or invent artificial phases solely to add comments. Keep numbering and comments synchronized with implementation changes. For shorter methods, use numbered steps only when execution order or branch relationships need explanation; an unnumbered phase comment follows the same one-line rule.
- Add concise comments above fields or field groups when they clarify lifecycle, ownership, semantics, constraints, or conceptual grouping that names and types cannot express clearly.
- Say each fact once. Do not repeat the same explanation across a doc comment, step comments, and inline comments.
- Do not comment every field, restate identifiers, describe obvious operations, or use comments to compensate for unclear naming or avoidable structural complexity. If a comment must be long because the code is hard to follow, improve the code instead.
- Update or remove comments and code documentation whenever the behavior, ordering, or invariant they describe changes.

Trim when any of these attention triggers appears: a doc comment longer than the body it documents, a comment block longer than the code it labels, a doc comment that enumerates internal steps, or a comment that a behavior-preserving refactor would force you to edit.

As a hard backstop, newly written or directly modified comments must stay within these ceilings. They are ceilings, not targets; most comments should be far shorter.

| Comment kind | Ceiling |
|---|---|
| Doc comment (count text and tag lines; exclude delimiters such as `/**` and `*/` and blank lines) | 15 lines |
| One step comment | 3 lines |
| One inline or block comment | 5 lines |

Exceed a ceiling only when the contract genuinely requires it, such as a published library API with complex failure semantics or a required usage example, and state the reason in the completion report.

Contract-focused doc comment with one-line step comments:

```java
/**
 * Places an order and reserves stock for every line item.
 *
 * @throws OutOfStockException if any item cannot be reserved; no stock is held in that case
 */
public Receipt placeOrder(OrderRequest request) {
    // Step 1: Reject requests that reference inactive products.
    ...

    // Step 2: Reserve all items in one transaction so a partial reservation rolls back.
    ...
}
```

Avoid a doc comment that narrates the body, such as "This method first validates the request, then calls `reserveStock`, which iterates over each item and ...". It duplicates the step comments and breaks on the next refactor.

Prefer the solution whose behavior is complete, intent is easiest to follow, and safety properties are explicit. Simplify incidental structure only when those qualities remain at least as strong.

The solution-ladder concept is adapted in independent wording from [Ponytail](https://github.com/DietrichGebert/ponytail/blob/main/skills/ponytail/SKILL.md), available under the [MIT License](https://github.com/DietrichGebert/ponytail/blob/main/LICENSE). Several guards against low-value code and tests are informed by [The Big List of Slop](https://ohadravid.github.io/posts/2026-11-list-of-slop/), in independent wording. The idempotency, single-writer, failing-test-first, and repeated-failure guidance is adapted in independent wording from [ub-mode](https://github.com/unclebob/ub-mode/blob/master/SKILL.md), available under the [MIT License](https://github.com/unclebob/ub-mode/blob/master/LICENSE).

## 5. Surgical Changes

**Touch only what is required. Clean up only what your change makes unnecessary.**

When editing existing code:
- Do not refactor unrelated areas.
- Do not change adjacent formatting/comments without a direct reason.
- Readability-preserving whitespace in newly written or directly modified code is a valid direct reason.
- Match existing style and architecture conventions. Blank-line separation follows Section 6 rather than dense neighboring code.
- When changing an existing UI, reuse suitable design-system patterns and components before introducing new ones.
- If unrelated issues are noticed, report them instead of fixing without request.
- Updating the callers of a signature you changed is part of the required change, not an unrelated refactor. Do not add a parallel overload merely to keep the diff small.

When your changes create orphans:
- Remove imports/variables/functions made unused by your change.
- Check whether the remaining users are themselves still needed. A helper kept alive only by its own tests or by a wrapper step your change made pointless is also an orphan; remove it with those tests after checking for public, dynamic, or side-effect contracts.
- Do not remove pre-existing dead code unless requested.

### Keep Invariants Close to Their Owner

- Place rules that must remain true across a state transition close to the established owner of that state while following the project's architecture.
- Prefer one intention-revealing atomic operation over requiring callers to coordinate several partial mutations.
- A name such as `applyChange` does not prove atomicity. Changes spanning multiple owners need a real transaction or equivalent atomic mechanism when all-or-nothing behavior is required, with locks or version checks when concurrent changes can invalidate the decision. Do not assume separate databases or external systems share one transaction; preserve established failure contracts and make partial-failure handling explicit.
- Keep I/O and cross-component orchestration in established coordination boundaries. For rules spanning multiple owners, do not force the rule into one owner or duplicate it across callers.
- Consider language and framework conventions for lifecycle, transactions, and immutability, but do not introduce a new abstraction merely to relocate trivial logic.

Every changed line must be traceable to the approved plan.

## 6. Readable Code Layout

**One blank line marks one conceptual boundary.** Ask whether the code above finishes a thought different from what follows: if yes, add a blank line; if it is the same step, keep it tight. Make declaration boundaries, field groups, member boundaries, scope changes, and meaningful logical phases visible. Do not sacrifice this separation to minimize line count or imitate dense neighboring code. Verify the result directly before completion.

When writing or directly modifying code:
- Separate field declarations with blank lines by default, especially when their responsibilities differ. Keep closely related fields together when an established project convention treats them as a clear conceptual group; always separate distinct field groups with a blank line.
- Treat the plain data fields of a record, data class, Python dataclass, DTO, or struct as parallel lines: keep them tight unless they form distinct groups. The default field separation above applies to collaborator and state fields of behavior-owning classes.
- Put a blank line between distinct member declarations, including fields or field groups, constructors, and methods, unless an explicit project formatting rule requires otherwise.
- Within methods and functions, put blank lines between distinct phases, such as setup, validation, transformation, persistence, side effects, and result construction or return. Even short methods can benefit from a visible phase boundary.
- Put a blank line before a new standalone control-flow block (`if`, `switch`, loop, `try`) when it follows a different statement or phase, and after that block when the next statement starts a distinct operation. Separate consecutive independent branches or blocks; do not insert a blank line between syntactically joined clauses such as `} else {`, `} catch {`, or `} finally {`.
- Inside each branch, loop, or nested scope, separate setup, decisions, side effects, and return paths when they are distinct steps. A change of scope or responsibility should be visible even when the surrounding code is short.
- Keep statements that perform one cohesive operation together. Do not insert a blank line after every statement or split a tightly coupled expression.
- Keep annotations, documentation, and explanatory comments attached to the declaration or code group they describe. Place a separating blank line before the attached comment, not between it and its code.
- Put a blank line before a terminal `return`, `throw`, `break`, or `continue` when it follows other statements in the same block, so the exit reads as its own step. Skip it when the exit is the block's only statement, such as a guard body, or when it directly returns the value produced by the immediately preceding statement of the same step, such as `const customer = await repository.save(input);` followed directly by `return customer;`.
- Keep runs of simple, parallel lines tight, such as constants, mirrored assignments, field-by-field mappings, or stub declarations. A blank line inside such a run implies a break that is not there.
- Never pad a block: no blank line directly after an opening `{`, `(`, `[`, or block-starting `:`, and none directly before a closing `}`, `)`, `]`, or dedent. Collapse consecutive blank lines into one, except where the language convention requires more, such as two blank lines between top-level Python definitions.
- Do not compress distinct logical groups to minimize line count or diff size. A short method can still need blank lines.
- Respect explicit project formatting rules and enforced formatter behavior when they constrain spacing. Otherwise, prefer meaningful separation over nearby dense layout; a single compact neighbor does not override the default.
- Apply these rules to newly written or directly modified code without reformatting unrelated areas.
- When delegating code work to a subagent, state the blank-line rule explicitly. Do not write only "match the surrounding style"; the subagent will copy dense neighboring code.

```java
// Avoid: validation, normalization, persistence, and the exit are one undivided block.
public Customer register(CustomerInput input) {
    if (input.email() == null) {
        throw new InvalidInputException("email required");
    }
    String email = input.email().trim().toLowerCase();
    String name = input.name().trim();
    Customer customer = repository.save(new Customer(email, name));
    events.publish(new CustomerRegistered(customer.id()));
    return customer;
}

// Prefer: one blank line per phase (validation, normalization, persistence, side effect, exit);
// the normalization pair stays together.
public Customer register(CustomerInput input) {
    if (input.email() == null) {
        throw new InvalidInputException("email required");
    }

    String email = input.email().trim().toLowerCase();
    String name = input.name().trim();

    Customer customer = repository.save(new Customer(email, name));

    events.publish(new CustomerRegistered(customer.id()));

    return customer;
}
```

After drafting, run one layout pass over the changed scope with these three questions:

1. Does every blank line mark a real boundary (declaration, field group, member, phase, or block), and does every such boundary have one?
2. Are there runs of two or more blank lines, or blank lines padding the start or end of a block?
3. Are cohesive steps and parallel one-liners kept tight, and are terminal exits that follow other statements separated?

## 7. Verification-Driven Execution

**Define success criteria, then verify with evidence.**

Examples:
- "Fix bug" -> reproduce with test/check, implement fix, confirm reproduction no longer fails.
- "Add validation" -> add failing cases first (when applicable), then make them pass.
- "Refactor" -> preserve behavior and confirm with relevant tests/checks.

### Choose Precise Verification Targets

- For visual changes to an existing UI, compare the rendered before and after views in the same state and viewport when feasible. If only code was inspected, report what remains visually unverified rather than claiming visual consistency.
- Start with the narrowest deterministic test or check that covers the changed behavior, using the project's standard verification tools.
- Prefer a specific named test target or case over a broad wildcard when the affected target is known.
- Broaden verification when the change has wider impact, the precise scope is uncertain, or a project final gate requires it.
- Do not classify an unrelated failure from a broad verification scope as a patch defect until its relationship to the change is established.
- Record required verification that could not run and explain the substitute evidence.
- For state-changing flows, verify the intended state guarantees on input rejection, computed-result rejection, and application failure. Cover multi-target partial failure and concurrent conflicts when applicable. Distinguish precommit failure from receipt construction or notification failure after commit; do not promise unchanged state for every failure when the established contract permits a committed or partial change.

### See the Test Fail for the Right Reason

For a bug fix or new behavior that a deterministic test can cover, write the test before the production change and run it. Confirm that it fails because the behavior is missing or wrong, shown by the assertion or error that names it, not because of an import error, typo, setup failure, or wrong fixture. Then make the smallest change that makes it pass. A test that has never failed has not shown it can catch the defect.

When a test is written after the change, check once that it fails against the pre-change behavior, for example by running it on the base revision or briefly reverting the fix, then restore the change. When no honest test is practical, such as a timing race or an external system without a test double, do not write a weak test to fill the slot; record the gap and the substitute evidence. Report the observed failure, not just the final green run.

### When Fixes Keep Failing

When two fixes that rest on the same assumption fail the same check, stop before writing a third. State that assumption in one sentence, such as "the cache is stale" or "this handler runs once per request", and test it directly against evidence: reproduce, log, inspect the real state, or read the owning code. Drop or revise it before the next fix. Do not stack guards, retries, or sleeps that only hide the symptom. If the corrected assumption changes the approved plan's scope or approach, pause and surface it.

### Tests, Verification Context, and Review

- Before adding or modifying tests, read **Write Tests That Earn Their Place** in [references/testing-and-verification.md](references/testing-and-verification.md).
- When using a separate worktree or lane, attributing an existing report or artifact to this change, or reporting final workspace state, read **Verification Context and Final Workspace State** in the same file.
- Only when review is requested or delegated, or when asked to address review findings, read [references/review-handoff.md](references/review-handoff.md).

Before declaring completion:
- Run the Section 6 layout pass over newly written and modified code: blank-line separation between declarations, established field groups, members, scope or control-flow block boundaries, and meaningful phases within branches; separated terminal exits; tight cohesive steps and parallel one-liners; no block padding or consecutive blank lines. Add missing separation and remove excessive spacing within the changed scope. Formatter or linter success alone does not establish readable logical grouping.
- Check newly written or directly modified methods and functions of 30 lines or more for numbered step comments at meaningful phase boundaries, and ensure the comments still match the code's flow.
- Check changed comments for proportion: doc comments state the caller contract without narrating internals, step comments are one-line phase labels, no fact is repeated across comment levels, and every comment stays within its length ceiling or has a stated reason for exceeding it.
- Check newly written or directly modified functions for control-flow nesting: no level 3 without a stated reason, guard clauses instead of wrapping blocks, no `else` after an exit, and flattening that preserves cleanup, loop-exit semantics, and evaluation order.
- Check changed functions and signatures for mixed abstraction levels that bury the flow, mode parameters (boolean or enum) that a caller-owned step would remove or that have grown past the refactor triggers in [references/design-heuristics.md](references/design-heuristics.md), and long or easily swapped parameter lists.
- Directly inspect changed Boolean decisions for obscured policy structure, using the attention triggers in **Boolean Decision Readability** without enforcing a term-count limit. Confirm that any restructuring exposes meaningful decisions and preserves short-circuit evaluation and observable behavior; line wrapping or hiding the chain alone is not a fix.

At completion, provide:
- What changed and why.
- Files touched.
- Verification evidence (executed tests/commands or clear reason if not run), including the observed failing run for test-first changes.
- Known limitations or follow-up risks.

## 8. Clarification Rules

Ask clarification questions only when truly necessary:
- Ambiguity that materially changes implementation.
- Destructive/irreversible actions.
- Security/billing/production-impact decisions.
- Missing credentials or external values that cannot be inferred.

Otherwise, proceed using the approved plan.
