---
name: stitch-design-taste
description: "Extract an existing interface or codebase into a Stitch DESIGN.md. Document observed design tokens, color roles, typography, components, responsive behavior and justified exceptions for future screens."
---

# Document an existing visual system for Stitch

Deliver a project-owned `DESIGN.md` for the designer or agent creating the next screen. Inspect existing design documentation before updating it and preserve intentional project overrides.

1. Identify the source screens, code, tokens and available exports. If working in Stitch, use its available project, canvas/screen and asset-reading tools. Record which screens and states informed the extraction. Local code and supplied screenshots can support a local handoff.
2. Describe the intended experience, reading order and information density. Extract palette **roles**, type hierarchy, spacing, surfaces, component states and responsive layout. Read exact values from tokens or source styles. Mark visual estimates and gaps that require another state.
3. Describe how to extend the system with a new screen, including an example component, focus/error behavior, motion and its static alternative. Include project-specific constraints, original brand assets and mode overrides where they exist. Distinguish a reusable convention from a one-off treatment.
4. Compare the description against a second representative screen when available. Check both variable content and the smallest supported width. Resolve discrepancies or record the reason for an exception.

The bundled [example](DESIGN.md) illustrates an opinionated visual vocabulary. Follow the source project for all design choices. Google's [Stitch design-md workflow](https://github.com/google-labs-code/stitch-skills/tree/7a82e1be1659aa5c1f3d99fdb5b4b34f4664e71a/plugins/stitch-utilities/skills/design-md) describes the supported retrieval paths.
