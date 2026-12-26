---
name: pr-merge-cleanup
description: Use when the user asks to merge a finished PR and clean up ("머지하고 정리하자 워크트리", "로컬 브랜치 삭제(-D), 원격 브랜치 삭제", "pull해서 최신화"). Squash-merges a verified PR, removes its worktree, deletes branches, and fast-forwards main — each step only when explicitly requested.
---

# PR merge + cleanup

Do only the steps the user named. Report remaining items (branches, pull) and ask instead of chaining.

1. Merge (if asked): check PR state `MERGEABLE`/`CLEAN`, required CI (if any) and that local verification
   passed. `gh pr merge <N> --squash --match-head-commit <sha>`. Read back `state=MERGED`, merge commit.
2. Worktree (if asked): `git status` in the worktree; list uncommitted/untracked files and unpushed commits;
   compare branch tree with the merge commit. If the session lives in the worktree, move it first
   (`tools.opencode.session.move`) to the main checkout. Remove with `tools.opencode.worktree_remove`; use
   `force` only for files the task itself created (e.g. `BACKPRESSURE.md`) and say they are unrecoverable.
3. Local branch (if asked): squash merge means `git branch -D <branch>`.
4. Remote branch (if asked): confirm no open PR uses it and it points at the merged head, then
   `git push origin --delete <branch>` (or `--force-with-lease` style check); verify it 404s.
5. Pull (if asked): `git pull --ff-only` on main; confirm `main == origin/main` and clean tree.
6. Mention issues not auto-closed (e.g. commit said `Refs #N`) and leftover stale branches/sessions.
