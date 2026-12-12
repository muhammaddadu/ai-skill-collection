---
name: diagnosing-bugs
description: "Reproduce a bug, flaky behaviour or performance regression and trace its cause. Verify a requested fix against the original symptom. Use incident-postmortem for retrospective analysis."
metadata:
  type: component
  domain: 3-delivery
---

# Diagnosing Bugs

Match the task. A diagnosis request ends with evidence, limits and the next useful test. Apply fixes only when in scope. Distinguish a reported symptom, a reproduced failure and a confirmed cause.

**Protect the evidence.** Redact credentials, cookies, customer data and identifiers before sharing commands, logs, HAR excerpts or screenshots. Show whether a required variable is present without printing its value. Keep secrets out of scripts and captures. Work with read-only evidence in production. Use synthetic or sanitised fixtures for local reproduction. Never replay customer actions, live provider calls or queue messages to get a repeatable failure.

When exploring the codebase, read the project's agent/context docs (`AGENTS.md` / `CLAUDE.md` / `CONTEXT.md` / `GLOSSARY.md`, if present) to get a clear mental model of the relevant modules, and check ADRs in the area you're touching.

## Outputs

**Artifact:** a root-cause diagnosis with evidence — the red-capable repro command and its output, the confirmed hypothesis, the fix, and a regression test (or a documented finding that no correct test seam exists)
**Format:** code fix + test in the target repo; diagnosis stated in the commit/PR message
**Location:** target repo (regression test at the correct seam; instrumentation removed)
**Audience:** reviewers and the next person to debug this area

## The iron rule — root cause before fix

**Never patch a symptom.** A fix may only be written once you can state the root cause and the evidence for it (the confirmed hypothesis from Phase 4). If a change makes the loop go green but you cannot explain *why* the bug happened, you have hidden the bug, not fixed it — revert the change and keep diagnosing. Fix at the source, not at the layer where the symptom surfaces. This holds especially when the issue "seems simple" or you're under time pressure — simple bugs have root causes too, and systematic is faster than thrashing.

## Phase 1 — Build a feedback loop

Choose a repeatable signal for the exact symptom. Inspect the relevant code and existing evidence to find the cheapest faithful reproduction.

### Ways to construct one — try them in roughly this order

1. **Failing test** at whatever seam reaches the bug — unit, integration, e2e.
2. **Curl / HTTP script** against a running dev server.
3. **CLI invocation** with a fixture input, diffing stdout against a known-good snapshot.
4. **Headless browser script** (Playwright / Puppeteer) — drives the UI, asserts on DOM/console/network.
5. **Replay a captured trace.** Use a minimal sanitised fixture in isolation with outbound side effects disabled.
6. **Throwaway harness.** Spin up a minimal subset of the system (one service, mocked deps) that exercises the bug code path with a single function call.
7. **Property / fuzz loop.** If the bug is "sometimes wrong output", run 1000 random inputs and look for the failure mode.
8. **Bisection harness.** If the bug appeared between two known states (commit, dataset, version), automate "boot at state X, check, repeat" so you can `git bisect run` it.
9. **Differential loop.** Run the same input through old-version vs new-version (or two configs) and diff outputs.
10. **HITL bash script.** Last resort. If a human must click, drive _them_ with `scripts/hitl-loop.template.sh` so the loop is still structured. Captured output feeds back to you.



### Tighten the loop

Treat the loop as a product. Once you have _a_ loop, **tighten** it:

- Can I make it faster? (Cache setup, skip unrelated init, narrow the test scope.)
- Can I make the signal sharper? (Assert on the specific symptom, not "didn't crash".)
- Can I make it more deterministic? (Pin time, seed RNG, isolate filesystem, freeze network.)

A 30-second flaky loop is barely better than no loop; a 2-second deterministic one is tight — a debugging superpower.

### Non-deterministic bugs

Measure failures per attempt and record seed, timing and conditions. Use bounded retries in an isolated environment. Compare the same workload before and after the fix.

### When direct reproduction is unavailable

Continue with logs, history and safe local tests. Report what each establishes, label hypotheses and identify the smallest missing observation. Seek additional access only if necessary. Never claim a production fix from a simulation alone.

### Completion criterion — a tight loop that goes red

Phase 1 is done when the loop is **tight** and **red-capable**: you can name **one command** — a script path, a test invocation, a curl — that you have **already run at least once** (report a redacted invocation and the relevant output), and that is:

- [ ] **Red-capable** — it drives the actual bug code path and asserts the **user's exact symptom**, so it can go red on this bug and green once fixed. Not "runs without erroring" — it must be able to _catch this specific bug_.
- [ ] **Deterministic** — same verdict every run (flaky bugs: a pinned, high reproduction rate, per above).
- [ ] **Fast** — seconds, not minutes.
- [ ] **Agent-runnable** — you can run it unattended; a human in the loop only via `scripts/hitl-loop.template.sh`.

If the original environment remains inaccessible, retain that limitation in the final report.

## Phase 2 — Reproduce + minimise

Run the loop. Watch it go red — the bug appears.

Confirm:

- [ ] The loop produces the failure mode the **user** described — not a different failure that happens to be nearby. Wrong bug = wrong fix.
- [ ] The failure is reproducible across multiple runs (or, for non-deterministic bugs, reproducible at a high enough rate to debug against).
- [ ] You have captured the exact symptom (error message, wrong output, slow timing) so later phases can verify the fix actually addresses it.

### Minimise

Once it's red, shrink the repro to the **smallest scenario that still goes red**. Cut inputs, callers, config, data, and steps **one at a time**, re-running the loop after each cut — keep only what's load-bearing for the failure.

Why bother: a minimal repro shrinks the hypothesis space in Phase 3 (fewer moving parts left to suspect) and becomes the clean regression test in Phase 5.

Done when **every remaining element is load-bearing** — removing any one of them makes the loop go green.

Keep a copy of the original scenario for the final check.

## Phase 3 — Hypothesise

Generate **3–5 ranked hypotheses** before testing any of them. Single-hypothesis generation anchors on the first plausible idea.

Each hypothesis must be **falsifiable**: state the prediction it makes.

> Format: "If <X> is the cause, then <changing Y> will make the bug disappear / <changing Z> will make it worse."

If you cannot state the prediction, the hypothesis is a vibe — discard or sharpen it.

**Show the ranked list to the user before testing.** They often have domain knowledge that re-ranks instantly ("we just deployed a change to #3"), or know hypotheses they've already ruled out. Cheap checkpoint, big time saver. Don't block on it — proceed with your ranking if the user is AFK.

If repeated fixes fail, revisit the assumed system boundary and trace where the bad state first appears before trying another patch.

## Phase 4 — Instrument

Each probe must map to a specific prediction from Phase 3. **Change one variable at a time.**

Tool preference:

1. **Debugger / REPL inspection** if the env supports it. One breakpoint beats ten logs.
2. **Targeted logs** at the boundaries that distinguish hypotheses.
3. Never "log everything and grep".

**Tag every debug log** with a unique prefix, e.g. `[DEBUG-a4f2]`. Cleanup at the end becomes a single grep. Untagged logs survive; tagged logs die.

**Perf branch.** For performance regressions, logs are usually wrong. Instead: establish a baseline measurement (timing harness, `performance.now()`, profiler, query plan), then bisect. Measure first, fix second.

## Phase 5 — Fix + regression test

The iron rule applies here: you may only write the fix once the root cause is confirmed by evidence — a fix that addresses the symptom rather than the cause is a failure, even if the loop goes green.

Write the regression test **before the fix** — but only if there is a **correct seam** for it.

A correct seam is one where the test exercises the **real bug pattern** as it occurs at the call site. If the only available seam is too shallow (single-caller test when the bug needs multiple callers, unit test that can't replicate the chain that triggered the bug), a regression test there gives false confidence.

**If no correct seam exists, that itself is the finding.** Note it. The codebase architecture is preventing the bug from being locked down. Flag this for the next phase.

If a correct seam exists:

1. Turn the minimised repro into a failing test at that seam.
2. Watch it fail for the expected reason. If forcing a failure, diff the temporary change against a clean fixture and restore it before verifying the fix.
3. Apply the fix — at the root cause, not the symptom.
4. Watch it pass.
5. Re-run the Phase 1 feedback loop against the original (un-minimised) scenario.

## Phase 6 — Cleanup + post-mortem

Required before declaring done:

- [ ] Original repro no longer reproduces (re-run the Phase 1 loop)
- [ ] Regression test passes (or absence of seam is documented)
- [ ] All `[DEBUG-...]` instrumentation removed (`grep` the prefix)
- [ ] Throwaway prototypes deleted (or moved to a clearly-marked debug location)
- [ ] The hypothesis that turned out correct is stated in the commit / PR message — so the next debugger learns

**Then ask: what would have prevented this bug?** If the answer involves architectural change (no good test seam, tangled callers, hidden coupling), recommend an architecture-improvement follow-up with the specifics — and record the decision via `adr` if one is taken. Make the recommendation **after** the fix is in, not before — you have more information now than when you started.
