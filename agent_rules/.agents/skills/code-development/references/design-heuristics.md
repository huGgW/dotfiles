# Design Heuristics

Read the section that matches the change. These are default design heuristics, not binding rules, unless `SKILL.md` marks a rule as mandatory; justify a different choice with concrete requirements or evidence.

- **Overloads and Signature Evolution**: adding or changing a method, constructor, or overload, or adding an input to an existing signature.
- **State Changes and Phase Boundaries**: a method that validates, computes, and applies state changes, or extracting helpers from such a flow.
- **Retries and Shared Mutable State**: a state change that can re-run (queue, webhook, client retry, rerun job, crash resume) or state shared across threads, coroutines, tasks, or processes.
- **Abstraction Level and Parameters**: a function that mixes flow coordination with low-level mechanics, mode or flag parameters, or long parameter lists.
- **Boolean Decision Readability**: compound conditions with four or more terms, mixed `&&`/`||`, or nested negation.
- **Validation Ownership**: adding, keeping, or removing validation or guards.

## Overloads and Signature Evolution

Overloads are a convenience with a lasting cost: every one adds call-selection rules, documentation, tests, and compatibility surface. Add one only when it pays for that cost.

- Add an overload when it serves a current caller need or a verified existing contract, performs the same conceptual operation with a consistent contract (defaults, failure policy, side effects), and delegates to one shared implementation. Name an omitted default clearly. A delegating default overload is legitimate in languages without default arguments; where the language offers default or named arguments, follow its idiom.
- Do not pre-build type or option combinations for hypothetical callers. Use a distinct name when behavior, policy, or side effects differ. Avoid signatures that need casts, `null` disambiguation, or subtle resolution rules (boxing, varargs, overlapping lambda shapes) to select the intended method.
- There is no numeric overload limit and no blanket ban on same-arity overloads; judge meaning and call-site clarity.

When a change adds an input to an existing method or constructor, decide in this order before adding an overload:

1. If the method already takes a request, command, or options object that owns this input, add the field there.
2. If every caller can be updated in the same change (same repository or module, deployed together), change the signature and update the callers. Do not keep the old signature "for backward compatibility" without a consumer that needs it.
3. Keep a compatibility overload only when a verified contract requires it: external or separately deployed consumers, a published library or SDK, binary or serialized compatibility, or an approved staged migration. The old signature delegates to the new one, and the plan states the contract that requires it and whether the old form is deprecated.
4. If you cannot verify whether the signature is a public contract, treat that as a material public-contract decision: surface it in the plan instead of silently adding an overload.

When the same method keeps gaining inputs, propose reconsidering its input structure in the plan rather than growing an overload chain; do not introduce a builder or options object mechanically when one parameter change suffices.

## State Changes and Phase Boundaries

- A method may coordinate multiple phases when they serve one cohesive intention. Before changing state, identify failure points, the first mutation, and the state that remains after each possible failure.
- Where appropriate, prefer input validation -> compute -> validate result -> apply -> return. Compute a pure change proposal before applying it when that makes rejection paths and state guarantees clearer; do not force this structure onto flows whose established contracts require another order.
- Extract helpers for a distinct intention, useful test boundary, entangled intermediate values, meaningful responsibility, separating a low-level mechanic from the flow it buries, or flattening control flow that would otherwise exceed the nesting ceiling in `SKILL.md` (Flat Control Flow), not merely line count. Keep cohesive short flows direct; do not create tiny helpers solely to label each phase.
- A state-changing command may return a receipt or result. Make mutation explicit in its name and contract; do not hide state changes inside query-like functions.

## Retries and Shared Mutable State

- **Idempotent when re-run is realistic.** When a state change can run again for the same intent, such as a queue redelivery, webhook retry, client retry, rerun job, or resume after a crash midway, make the second run end in the same state as the first. Prefer the established mechanism: a natural or supplied idempotency key, upsert or conditional write, a check-and-act inside one transaction, or a recorded applied step. Do not add idempotency machinery to one-shot in-process calls that cannot repeat. A new table, retention rule, or key contract for it is a material decision for the plan.
- **Separate before serializing.** Before sharing mutable state across threads, coroutines, tasks, or processes, check whether each can own its own copy or partition and combine results at the end. When the state must be shared, give it one writer and enforce that in structure, such as an owning goroutine or actor, a single consumer per partition, a database constraint, or the project's established lock, rather than by naming, comments, or caller discipline.


## Abstraction Level and Parameters

- **One level of abstraction per function.** A function that coordinates a flow should read as a sequence of steps at the same level. When it also spells out a low-level mechanic, such as parsing, query or string assembly, date or byte arithmetic, or collection bookkeeping, and that mechanic buries the flow, move it into a function named for what it produces. Keep a short mechanic inline when it is already clear and its best name would only restate the code.
- **Ask first whether the function should take the choice at all.** When callers already know which behavior they want and the behaviors differ in side effects or required inputs, let the function do the shared part, for example return the rendered value, and let each caller perform its own step. Keep the choice inside only when it is a genuine option of one operation or several callers would otherwise duplicate the dispatch.
- **Refactor mode parameters when they grow, not up front.** One or two boolean options on a function are fine, especially when call sites name them through named or keyword arguments or a well-named local. Refactor when they start to obscure the function: three or more flags, combinations that are invalid or untested, a mode that turns the body into largely separate code paths with different side effects, or call sites passing several bare literals (`export(report, true, false, true)`) that readers must look up. These triggers apply to any mode parameter, not only booleans: an enum that splits the body into separate paths has the same cost. Then prefer moving the differing step to callers, separate functions named for each behavior, an enum for named modes of one behavior, or an existing options or request type. A boolean that is data, such as `setEnabled(boolean enabled)`, is not a flag.
- **Short, unambiguous parameter lists.** Treat four or more parameters, or two adjacent parameters of the same type whose order is not obvious (`transfer(String from, String to)`), as attention triggers, not prohibitions. Group values that travel together into an existing request or value type that owns them, introduce one only when it names a real concept, or use named arguments where the language idiom supports them. Do not create a parameter object only to lower the count.

Apply both parameter rules through the signature-evolution order above: update in-repository callers, and keep a verified public contract unless its change is surfaced as a material decision.

## Boolean Decision Readability

- Treat four or more condition terms, mixed `&&`/`||`, or nested negation as attention triggers, not numeric prohibitions. Judge whether distinct policies, exceptions, or state checks obscure the decision structure; when they do, restructure by meaning rather than merely wrapping lines.
- Prefer intent-revealing local predicates or a domain helper at a meaningful boundary. Naming a meaningful local predicate is allowed; extracting a helper still needs a distinct intention or contract beyond naming a one-off value. Do not hide the entire tangled expression behind a helper, use generic names, split every term, or introduce classes, frameworks, or speculative abstractions.
- Preserve observable short-circuit behavior, side effects, exceptions, and null guards: retain evaluation order, count, and skipped evaluations for side effects, potentially throwing expressions or getters, and guarded access. Eager grouping into local predicates is allowed only when verified pure, total (cannot throw), and safe under the original guards. Do not eagerly precompute unsafe terms or replace lazy conditions with arrays that eagerly evaluate them; use guarded branches or lazy helpers where needed.
- Keep clear homogeneous enum/value comparisons and simple ranges direct when their meaning is already evident. Use membership checks only when an established idiomatic equivalent preserves semantics; do not add a dependency for this purpose.

## Validation Ownership

- Follow one invariant, one owner, one check. One invariant is enforced at one
  ownership point. A second check for the same condition needs a named bypass
  path, not "just in case". Extra guards hide the real owner and force
  coordinated edits when the rule changes.
- Identify the current boundary and the invariants the changed code must uphold.
  Validate actual untrusted inputs where they enter the system or where a new
  trust boundary requires it; keep each check close to the owner of that
  invariant rather than scattering equivalent guards through callers.
- Trust verified upstream guarantees instead of rechecking them:
  - Values read from a DAO/repository within constraints already enforced by
    schema, persistence contract, or a checked persistence operation are assumed
    valid for those conditions. Do not revalidate the same condition downstream.
  - Facts guaranteed by a verified upstream contract (enforced type or checked
    constructor/factory, entry-boundary validation, tests proving rejection,
    and no bypass caller) must not be rechecked downstream for the same condition.
  - Verify the guarantee in implementation and tests or an explicit enforced
    contract, not from a method name or an assumption that callers behave well.
    A suggestive name such as `Validated*` without checks proves nothing.
- Retain or add validation only with a named bypass path: a second caller or
  entry point, retry queue, older producer, nullable or legacy schema, or an
  upstream layer that can fail to uphold the guarantee. Cover that path with a
  focused test. Avoid defensive checks for states the verified contract makes
  impossible.
- Do not recheck a postcondition that the immediately preceding operation already
  guarantees, such as asserting that a key exists right after inserting it. When a
  meaningful invariant must travel across boundaries, prefer a parsed or checked
  type that carries it over repeated validation; do not add a type for a trivial
  local fact.
- Distinguish request applicability from invariant protection: a valid request
  may still produce an invalid next state through computation, overflow, or
  concurrent changes. Let the state owner enforce its transition invariants
  without repeating input facts already guaranteed upstream.
- Allow repeated checks only when each check owns a distinct threat: security
  and authorization boundaries, untrusted parsing, money and state integrity,
  or a post-commit external effect with its own failure contract. Name the
  distinct threat in a comment or plan when keeping such checks.

