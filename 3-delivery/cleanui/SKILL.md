---
name: cleanui
description: "Build, redesign or critique functional UI for dashboards, queues, onboarding, forms, checkout, settings and editors. Improve generic AI layouts, focus and ADHD-friendly task recovery. Use for product mockups, screenshot implementation, standalone accessibility audits, design catalogue search and DESIGN.md extraction."
---

# Product interface design

Use British English for new copy unless the brief or target locale requires another variety. Preserve approved wording, proper names and exact product labels.

## When the requested output is narrower

Use the matching procedure within this skill. Stop when the user has the requested deliverable.

| Request | Procedure |
|---|---|
| Deliver screen mockups as images | [Generate and inspect reference images](references/mockups.md) |
| Implement a supplied screenshot or prototype | [Extract the reference, build and compare](references/reference-to-code.md) |
| Audit web source for accessibility and interaction issues | [Review the guidelines and reproduce findings](references/accessibility-audit.md) |
| Find palette, typography, chart or platform options | [Search the local catalog](references/catalog.md) |
| Document an existing system as DESIGN.md | [Extract tokens and component behavior](references/document-system.md) |

For a generic dashboard, cluttered form or ADHD-friendly redesign, identify the next decision and test how someone resumes after interruption. Use the [attention and anti-slop review](references/attention-and-specificity.md) for these requests.

## Build or redesign the page

Deliver the requested screen or change in the project's own stack. For a visual critique, deliver prioritized observations tied to the rendered state, with a specific change and a way to verify it. Report what a person can actually accomplish in the result.

1. **Start at the real entry point.** Identify the user, task, decision and consequence of failure. Read the project's UI instructions, tokens, components and previous design decisions. On an existing screen, capture the current journey and identify what users value before changing it. A focused fix can start with the failing state.
2. **Lay out the task.** Identify what the person was doing immediately before this screen and what happens after their decision. Use that sequence to place the evidence and next action. Give the next action, needed evidence and recovery a clear reading order. Use a list for scanning, a table for comparison, a detail view for a decision. Match density to the task. Carry existing labels, routes, roles, filter state, accessibility and tracking through a redesign. Check what changes for a returning user or someone with fewer permissions.
3. **Design with actual content.** Use realistic, privacy-safe fixtures including long names, missing values, empty and partial results. Trace every plotted value to a measured field. When a series is unavailable, show a supported count or explain the gap. Use the brand's signature treatment once per view and reserve separate, distinguishable colors for series and status.
4. **Build the interaction.** In a shadcn project, inspect components.json, aliases, installed primitives and existing wrappers before choosing a component. Consult the project’s CLI info output when available. Check whether the installed base supports the example’s composition API. Reuse semantic controls and the project's focus, navigation and validation patterns. Cover loading, content, empty, failure, retry and success where they occur. Keep unsaved work recoverable. Components reused in drawers, split panes or embedded views must respond to their container width. Match DOM, focus and visual order after reflow.
5. **Verify in context.** Exercise the actual journey, then inspect the rendered result. Compare a redesign with the original or approved prototype at the same viewport, state and data. Record the material differences in hierarchy, density and task visibility. Report visual review, interaction evidence and any pending owner decision separately.

Use [functional page patterns](references/task-flows.md) for queues, document review, onboarding, reporting or editors. For substantial visual work use the [shared review procedure](references/visual-refinement.md). For forms, dashboards, embedded surfaces or regressions use the matching cases in [project lessons](references/project-lessons.md). For native visual conventions consult [mobile patterns](references/mobile-patterns.md). Expo Router implementation belongs to `building-native-ui`, specific native views to `expo-native-platform-ui`.
