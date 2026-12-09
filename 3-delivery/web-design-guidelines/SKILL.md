---
name: web-design-guidelines
description: "Audit web UI source code against Vercel Web Interface Guidelines. Use for accessibility reviews of forms, semantic HTML, keyboard navigation, focus, touch targets and reduced motion. Deliver findings by file and line."
---

# Web interface audit

Deliver prioritized findings with file and line, user impact and the smallest correction. Use the files requested or the relevant changed UI files. Identify the reviewed scope, guideline revision when available, and any unverified behavior.

Fetch the current [Vercel guidelines](https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md) and apply the relevant rules to the actual code. If the fetch fails, report the missing guideline coverage. Independently verifiable local defects can still be reported as such.

Reproduce interaction findings in the real route where feasible. Check labels, focus order and return, error recovery, touch targets, contrast, reduced motion and content overflow where relevant. For mobile keyboards, nested dialogs, embedded previews or print, consult the matching [project lessons](../cleanui/references/project-lessons.md). Distinguish source findings from browser or assistive-technology observations. State outstanding checks before claiming compliance.
