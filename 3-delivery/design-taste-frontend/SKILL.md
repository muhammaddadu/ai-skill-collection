---
name: design-taste-frontend
description: "Design, implement or critique marketing websites, landing pages and portfolios. Replace generic AI styling with distinctive brand-led composition, copy and motion. Includes mockups, implementation from an approved reference, accessibility and ADHD-friendly reading flow."
---

# Marketing sites and portfolios

Use British English for new copy unless the brief or target locale requires another variety. Preserve approved wording, proper names and exact product labels.

## When the requested output is narrower

Use the matching procedure within this skill. Stop when the user has the requested deliverable.

| Request | Procedure |
|---|---|
| Deliver screen mockups as images | [Generate and inspect reference images](../cleanui/references/mockups.md) |
| Implement a supplied screenshot or prototype | [Extract the reference, build and compare](../cleanui/references/reference-to-code.md) |
| Audit web source for accessibility and interaction issues | [Review the guidelines and reproduce findings](../cleanui/references/accessibility-audit.md) |
| Find palette, typography, chart or platform options | [Search the local catalog](../cleanui/references/catalog.md) |
| Document an existing system as DESIGN.md | [Extract tokens and component behavior](../cleanui/references/document-system.md) |

For a page that feels generic or AI-generated, test what still identifies the offer when the logo is covered. Give the strongest real evidence a layout suited to its content. Use the [attention and anti-slop review](../cleanui/references/attention-and-specificity.md) for these requests.

## Build or redesign the page

Deliver a working page in the existing project, with its primary journey exercised and its visual direction demonstrated in the browser. A campaign audience deciding whether to enquire needs a different composition from a customer completing the enquiry form.

Use [visitor decisions](references/visitor-decisions.md) for service enquiries, commerce and portfolios.

1. Identify the visitor, their decision, the page's promise, the supporting evidence and the action they can take. Inspect approved copy, assets, local brand guidance, analytics hooks and the current page. On redesigns record the visual signatures and working conversion path to preserve. Treat logo, portrait, content, routes, consent and form contracts as existing constraints.
2. When direction is open, compare genuinely different treatments of the same content, including an evolution of the current design. Anchor a choice in what this particular subject looks or feels like. Use [art direction and motion](references/art-direction.md) for a requested style. Once the user has selected a direction, carry it across breakpoints.
3. Establish the reading order in one representative viewport. Give the strongest evidence room, use a consistent type and spacing system, and place actions where a visitor has enough information to decide. Use only supported claims, testimonials, logos and product screenshots. Omit empty proof sections. Reuse approved assets and identify concept imagery.
4. Build with semantic elements and real destinations. Use the existing stack and design system. Confirm a dependency is present before importing it. Give media intrinsic dimensions and reserve space for third-party widgets. Preserve the page's useful content, form order and focus while images load or motion is disabled.
5. Run the [visual refinement procedure](../cleanui/references/visual-refinement.md) and the relevant [field checks](../cleanui/references/project-lessons.md). Inspect the hero, next section and conversion path with real text on narrow phones, small laptops and wide screens. Follow the CTA through its expected destination and verify responsive menu ownership, keyboard order, content visibility, crops and fallback behavior. Report the tested states and unresolved differences.

For new or revised site copy, run the [copy checker](scripts/copy-lint.mjs) against the relevant rendered HTML or text export with Node 22 or later. From this skill directory run `node scripts/copy-lint.mjs page.html --json`. Its findings point to specific phrases for editorial review. Inspect them in context, preserve approved copy and domain terminology, and verify product claims independently. A lint result is advisory.
