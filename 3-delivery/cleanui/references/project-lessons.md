# Checks learned from shipped interfaces

Use the section that matches the change. Record the input, surface and observed result in the project's existing evidence location. Use synthetic examples for shared screenshots. Keep each project's brand values, approved exceptions and sensitive records in that project.

## Redesign and reference fidelity

- Read the project-local brand skill, owner feedback, original assets and accepted prototype. Identify the recognizable features the owner wants to keep. A portfolio redesign lost the portrait and original mark that its owner recognized. Reuse approved artwork and keep an easy path to compare with the prior version. Show a representative change against its baseline before applying a new identity throughout a site.
- Use canonical logo exports with their natural proportions and clear space. A drop-in replacement can collide with the header at one width even when the asset is correct. Inspect the header, footer, compact mark and loading state at actual size. Respect distinct marketing, operational and tenant-branded surfaces.
- Compare the implemented overview, dense table and detail workspace against the same prototype states. Record where a primary action drops below the fold, a row loses its grouping or a panel consumes the reading width. Functional tests can pass with all three defects.

## Data, filters and review work

- Use measured data throughout. Distinguish missing, partial, stale and zero. Summaries must retain material flags, scope and evidence coverage. Keep provider status, human decision and next action distinguishable.
- Where the task starts with a population, default to the aggregate. Keep person and period selections through refresh and drill-down. A populated cell should open its underlying breakdown using keyboard or touch, with units, time window and totals that reconcile. Verify Back restores context.
- Put variable-length tables and fixed-height charts in independently sized containers. Check chart dimensions, axes, series and labels after fonts, data and animations settle, including print if supported. Check the plot is populated. A canvas or SVG element alone proves little.
- Exercise shared components in a full page and in their narrowest host. Include long unbroken identifiers, real label lengths, an empty result and a large result. Open the rightmost popover. Inspect link rectangles, scrollable children and actual gutters. For example, a 20px selection column that fits its standalone checkbox can clip the app’s 44px touch target. Verify the actual themed control and hit area in the host. A page can pass an overflow assertion while the control or its text is clipped.

## Forms, dialogs and mobile keyboards

- Walk from the normal entry point through validation, save, Back, resume and retry. Preserve completed input and route section-level actions to their own task. Distinguish “saved”, “submitted” and “reviewed” when the workflow does. Test a differently named instance of a shared form.
- Test focus inside the actual nested dialog, including opening a disclosure, tabbing to its content, closing with the keyboard and restoring focus. A portal can render outside a focus trap. Expand a collapsed group before scrolling its focused child into view.
- At a narrow viewport, focus the bottom input, open the software keyboard, scroll, change field and dismiss it. Check the focused input, error, help and primary action against the visible viewport and safe areas. Test zoom, orientation and sticky footers when applicable. Name the engine, viewport and whether input was simulated or on a physical device.
- Try reversing a transition mid-flight and submitting twice under latency. The final focus, control state and visible result should agree with the last accepted action. Keep status feedback available to assistive technology.

## Nested surfaces, print and test evidence

- Render email or document previews with the real builder and realistic fields. Inspect the iframe's own viewport, link focusability and horizontal overflow. In a read-only preview, exercise keyboard navigation to ensure it cannot trigger live actions. Preview rendering, actual client rendering and delivery are different evidence.
- Verify standalone component sheets, embedded instances and print output separately. Check the phone harness has an effective viewport meta tag. Print media needs an explicit layout when narrow-screen rules would stack columns or hide detail.
- For a viewport matrix, enumerate the expected routes, widths and states and compare with completed captures. Wait for fonts and layout to settle. Check tall sections after fast scrolling and reduced-motion entry. Record the exact failing case. Fix the element causing overflow or hidden content rather than clipping the document.
- When scrolling stutters, measure what runs during a scroll, including application events, background work and renders. Compare the same input and data after the fix before attributing it to layout.
