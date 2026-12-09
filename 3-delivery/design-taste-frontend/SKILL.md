---
name: design-taste-frontend
description: "Design, implement and critique public-facing marketing websites, landing pages, campaigns and portfolios. Use for brand-led redesigns, service enquiries, conversion journeys and editorial, industrial, tactile or cinematic art direction."
---

# Marketing sites and portfolios

Deliver a working page in the existing project, with its primary journey exercised and its visual direction demonstrated in the browser. A campaign audience deciding whether to enquire needs a different composition from a customer completing the enquiry form.

Use [visitor decisions](references/visitor-decisions.md) for service enquiries, commerce and portfolios.

1. Identify the visitor, their decision, the page's promise, the supporting evidence and the action they can take. Inspect approved copy, assets, local brand guidance, analytics hooks and the current page. On redesigns record the visual signatures and working conversion path to preserve. Treat logo, portrait, content, routes, consent and form contracts as existing constraints.
2. When direction is open, compare genuinely different treatments of the same content, including an evolution of the current design. Anchor a choice in what this particular subject looks or feels like. Use [art direction and motion](references/art-direction.md) for a requested style. Once the user has selected a direction, carry it across breakpoints.
3. Establish the reading order in one representative viewport. Give the strongest evidence room, use a consistent type and spacing system, and place actions where a visitor has enough information to decide. Use only supported claims, testimonials, logos and product screenshots. Omit empty proof sections. Reuse approved assets and identify concept imagery.
4. Build with semantic elements and real destinations. Use the existing stack and design system. Confirm a dependency is present before importing it. Give media intrinsic dimensions and reserve space for third-party widgets. Preserve the page's useful content, form order and focus while images load or motion is disabled.
5. Run the [visual refinement procedure](../cleanui/references/visual-refinement.md) and the relevant [field checks](../cleanui/references/project-lessons.md). Inspect the hero, next section and conversion path with real text on narrow phones, small laptops and wide screens. Follow the CTA through its expected destination and verify responsive menu ownership, keyboard order, content visibility, crops and fallback behavior. Report the tested states and unresolved differences.

For implementation tied to a particular screenshot or mockup use `image-to-code`. For generating a visual direction without implementing the site use `ui-reference-images`.
