---
name: worktree-planner-session
description: Use when the user asks to "create a worktree and an OpenCode session" for an issue, or to "trigger implementation-planner in a new session" ("worktree 및 opencode session 만들어줘", "implementation planner 트리거"). Creates a per-issue git worktree plus an independent OpenCode session seeded with an implementation-planner handoff that stops at the first decision question.
---

# Worktree + implementation-planner session

Only for starting work on a specific issue. Discussing how to split an issue needs no worktree.

1. Confirm the issue (number/URL) and that local `main` (or the repo's base) is up to date with the remote;
   do not pull or reset without being asked.
2. Create the worktree with Code Mode `tools.opencode.worktree_create({ name: "issue-<N>-<slug>" })`
   (lands in `~/.local/share/opencode/worktree/<hash>/<name>`, new local branch from current HEAD). Do not push the branch.
3. Create a new independent OpenCode session in that directory (find the session-create tool with
   `search("session create")` in Code Mode; not a subagent). Title: `#<N> 구현 계획: <short title>`.
   Use the user's default agent/model (reviewBot: `orchestrator` / `claude-agent/opus#medium`).
4. First prompt (Korean, self-contained):
   - `<user_request>` with the user's words verbatim.
   - "worktree와 세션은 이미 준비됨, 새로 만들지 말 것"; load `implementation-planner` for issue <N>.
   - Files to read (AGENTS.md, design/plan.md, relevant design docs, issue body, related code).
   - Already-decided premises and explicit exclusions (other issues' scope).
   - Constraints: no code, commit, push, GitHub writes, or real PR runs; first reply = big picture +
     recommendation + one decision question, then wait.
5. Verify the session received the prompt and started running. Report: session ID, title, branch (base commit),
   worktree path. Nothing else.
