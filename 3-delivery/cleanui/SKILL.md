---
name: cleanui
description: "Design, build and improve functional product UI where people complete tasks. Use for admin tools, staff queues, dashboards, forms, onboarding, checkout, settings and editors. Covers responsive layout, mobile keyboards, data states, recovery and visual critique of working screens."
---

# Product interface design

Deliver the requested screen or change in the project's own stack. For a visual critique, deliver prioritized observations tied to the rendered state, with a specific change and a way to verify it. Report what a person can actually accomplish in the result.

1. **Start at the real entry point.** Identify the user, task, decision and consequence of failure. Read the project's UI instructions, tokens, components and previous design decisions. On an existing screen, capture the current journey and identify what users value before changing it. A focused fix can start with the failing state.
2. **Lay out the task.** Give the next action, needed evidence and recovery a clear reading order. Use a list for scanning, a table for comparison, a detail view for a decision. Match density to the task. Carry existing labels, routes, roles, filter state, accessibility and tracking through a redesign. Check what changes for a returning user or someone with fewer permissions.
3. **Design with actual content.** Use realistic, privacy-safe fixtures including long names, missing values, empty and partial results. Trace every plotted value to a measured field. When a series is unavailable, show a supported count or explain the gap. Use the brand's signature treatment once per view and reserve separate, distinguishable colors for series and status.
4. **Build the interaction.** Reuse semantic controls and the project's focus, navigation and validation patterns. Cover loading, content, empty, failure, retry and success where they occur. Keep unsaved work recoverable. Components reused in drawers, split panes or embedded views must respond to their container width. Match DOM, focus and visual order after reflow.
5. **Verify in context.** Exercise the actual journey, then inspect the rendered result. Compare a redesign with the original or approved prototype at the same viewport, state and data. Record the material differences in hierarchy, density and task visibility. Report visual review, interaction evidence and any pending owner decision separately.

Use [functional page patterns](references/task-flows.md) for queues, document review, onboarding, reporting or editors. For substantial visual work use the [shared review procedure](references/visual-refinement.md). For forms, dashboards, embedded surfaces or regressions use the matching cases in [project lessons](references/project-lessons.md). For native visual conventions consult [mobile patterns](references/mobile-patterns.md). Expo Router implementation belongs to `building-native-ui`, specific native views to `expo-native-platform-ui`. A requested palette, font or chart lookup belongs to `ui-design-system-search`.
