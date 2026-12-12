# Web interface audit

Deliver prioritized findings with file and line, user impact and the smallest correction. Use the files requested or the relevant changed UI files. Identify the reviewed scope, guideline revision when available, and any unverified behavior.

Read the [bundled Vercel guidelines](vercel-web-guidelines.md) and apply the relevant rules to the actual code. Record the snapshot revision in the review. The pinned source and checksum are in the [source record](web-design-guidelines.upstream). Use a newer published revision when the user explicitly requests a current-rules comparison.

Reproduce interaction findings in the real route where feasible. Check labels, focus order and return, error recovery, touch targets, contrast, reduced motion and content overflow where relevant. For mobile keyboards, nested dialogs, embedded previews or print, consult the matching [project lessons](project-lessons.md). For an attention or cognitive accessibility review, also use the [interruption and recovery checks](attention-and-specificity.md). Distinguish source findings from browser or assistive-technology observations. State outstanding checks before claiming compliance.
