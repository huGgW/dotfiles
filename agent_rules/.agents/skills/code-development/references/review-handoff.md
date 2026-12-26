# Review Handoff and Review Findings

Read this only when review is requested or delegated, or when asked or authorized to address review findings.

## Conditional Review Handoff

Only when review is requested or delegated, prepare a compact handoff using the reviewer's existing input fields:

- `repository_root`, `subject`, and `scope`: identify the repository, exact review target and comparison basis, and included and excluded paths or components.
- `authoritative_context`: record binding acceptance criteria, active approved decisions, applicable project rules, and ownership, public API, migration, and excluded-scope constraints. Mark superseded decisions as inactive. Keep implementer rationale and unverified claims separately labeled and non-binding; include only important alternative choices and reasons, not reasoning history.
- `required_lenses`: carry the caller's required risk lenses and propose any additional risk-relevant lens explicitly rather than silently broadening review.
- `expected_subject_identity`: include observed refs, commit IDs, or a reproducible working-tree basis when target drift matters; never invent hashes or evidence.
- `prior_findings`: on re-review, retain stable finding IDs and map each disposition, fix, and regression check to those IDs and the current subject.

Include verification commands, results, and gaps as labeled evidence, separate from binding requirements; identify unexecuted checks and unverified implementer claims. Keep the handoff proportional to scope. This skill does not require review: review timing, independence requirements, and acceptance remain caller-owned. Loading both skills does not establish independent review.

## Responding to Review Findings

Use this procedure only when asked or authorized to address findings; an advisory report is not permission to edit.

1. Verify each finding against the current code and binding context. Record an evidence-backed disposition: accept, dispute, defer, or escalate; do not treat reviewer recommendations or implementer claims as proven facts. Use `escalate` when the reviewer is likely wrong but the evidence lives only where it cannot read it (conversation, team convention); the user decides. Wanting to contest a finding is not evidence, and do not add comments or context only to satisfy a reviewer.
2. Fix accepted findings within the approved plan. If no approved plan covers the fixes, propose one and obtain agreement before implementation; seek renewed agreement for material scope or risk changes. Do not fix disputed or deferred findings without authorization.
3. Record the change and verification evidence, or the dispute or deferral reason, under the original stable ID. If re-review is requested, pass these dispositions and ID-to-fix/test mappings in `prior_findings` with the current subject and verification gaps.

Do not start automatic repair or re-review loops, claim an approval verdict, or infer caller acceptance from finding resolution.
