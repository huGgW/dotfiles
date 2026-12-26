# Testing and Verification Context

Read **Write Tests That Earn Their Place** before adding or modifying tests. Read **Verification Context and Final Workspace State** when using a separate worktree or lane, attributing an existing report or artifact to the change, or reporting final workspace state.

## Write Tests That Earn Their Place

Before adding a test, name the realistic defect that would make it fail. A test without one adds maintenance cost and false confidence.

- Assert observable behavior and contracts. Avoid tests that mirror the implementation line by line, so a behavior-preserving refactor breaks them.
- Avoid arbitrary negatives such as `sum(1, 2) != 5`; assert the expected result instead. Keep negative tests that protect a real guarantee, such as a rejected payment never being charged or a secret never appearing in output.
- Test logs, metrics, and call counts when they are a contract, such as audit records, alerting metrics, or exactly-once effects, not merely because a line emits them.
- Do not duplicate coverage that another test already provides at the appropriate level. Coverage is duplicate only when the same defect would already fail another test. Keep a test for each entry path, input format, and failure path the change adds or alters, even when they share logic.

These criteria apply to tests you write or directly modify. Report questionable existing tests instead of deleting them without approval, except for tests orphaned by the approved change. Do not delete or weaken a test because it fails.

## Verification Context and Final Workspace State

- Identify the current checkout and working directory, and confirm supported verification commands from project configuration or documented tooling before running them. Report the commands actually run and their results separately from planned or unavailable checks.
- Before attributing an existing report or artifact to the current change, check its provenance using available run, path, revision, or timestamp metadata. A shared `latest` result or another lane's output is not evidence for this checkout without that connection; when provenance is unclear, rerun the focused check or report the gap.
- Before using a separate worktree or lane, establish the intended final state of the original and integration checkout from the existing request or approved plan. Ask only when missing or ambiguous information materially affects integration or authorization; preserve existing explicit approval gates without adding duplicate confirmation. At completion, distinguish verified lane changes from integrated changes; explicitly report an unsynced original checkout. Do not automatically reset, overwrite, or synchronize it in ways that discard user work or exceed the caller's authorization.
- Keep this lightweight: prefer cheap existing metadata, not routine new hashes, manifests, audit logs, or per-command state tracking. Add stronger evidence only when requirements or risk warrant it; this does not weaken another workflow's required state-identity checks.
