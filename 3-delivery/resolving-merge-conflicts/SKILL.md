---
name: resolving-merge-conflicts
description: "Resolve conflicts during an active Git merge or rebase. Trace both sides’ intent, preserve unrelated edits and verify the result before continuing."
metadata:
  type: component
  domain: 3-delivery
---

# Resolving Merge Conflicts

## Workflow

1. Inspect `git status`, unmerged paths, staged changes and the operation in progress. Record unrelated edits and preserve them.
2. Recover the base and both intentions using history, index stages, tests and the relevant PR or issue. During rebase, identify the replayed commit explicitly before choosing a side.
3. Reconcile each hunk against the intended behaviour. Escalate an irreconcilable product choice and continue with independent files. Avoid wholesale side selection and never discard local work or abort without authority.
4. Check conflict markers, run the affected checks and review the diff. Stage only resolved paths in scope. Verify the unmerged list and staged diff, including changes already staged by Git.
5. Continue the merge or rebase when authorised and the index contains only intended changes. Repeat checks for later conflicts. Report resolved paths, test results and whether the operation finished or still needs a decision. Do not push without authority.
