# Art direction and motion

Choose a treatment that explains this site's subject. Density, visual contrast and motion can vary independently. Adjust only the dimension that solves the brief. Use the existing brand and accessibility requirements throughout.

| Requested treatment | Try on a representative section | What to inspect |
|---|---|---|
| Editorial or minimalist | Build hierarchy with a strong type scale, warm or neutral surfaces, generous margins and one revealing crop. Use rules to group related text. | Does the reading order and primary action survive without color or hover? Does the chosen type accommodate the longest actual title? |
| Industrial, Swiss print or telemetry | Use aligned columns, condensed display type, tabular figures and a limited signal palette. Use actual measurements, units and states for technical detail. | Can the visitor distinguish data from decoration? Check small type and contrast with textures disabled and enabled. |
| Tactile or premium | Give a specific object a rim, inset surface or tonal edge. A nested button can communicate press depth. Keep neighboring controls quieter. | Test hit area, focus and contrast on the real background. Remove the outer layer if it obscures the hierarchy. |
| Cinematic, GSAP or scroll-led | Storyboard the sequence, starting with a complete static composition. Use a reveal, sticky stack or horizontal sequence only where it shows progression. Use the project's available motion system. | Reverse scroll, interrupt a transition, navigate by keyboard, resize and use reduced motion. No step may trap scrolling or leave a section invisible. |
| Explicit legacy taste v1 | Set the amount of compositional variation, motion and density independently. For a requested bento, map each cell to real content, choose its span and test reading order after stacking. | Make the same task possible on touch and with static tiles. Review the full grid for empty cells, forced copy or false metrics. |

**Motion implementation.** Give sticky stacks enough scroll length and check that their ancestors allow sticky positioning. For a horizontal sequence, calculate travel from content width minus visible width and recalculate on resize. Use normal document flow on narrow screens where it reads better. For entrance reveals, make the base state visible and enhance after initialization. A tall section may never reach a percentage threshold. Test fast scrolling, reverse direction and interrupted opens/closes. Keep interactions available while an effect runs.

**Film and media.** Check the source at the actual crop for phone, tablet and desktop. Use a separate portrait cut where the subject cannot survive a crop. Keep a meaningful poster visible with reduced motion, a failed load or data saving. Derive playback controls from media events and verify frame advancement, pause/resume, offscreen behavior and the loop seam. A hidden player or successful play request can leave the visitor with an empty hero.

## Two implementation details worth keeping

**Sticky storytelling.** Keep the narrative and its reading order complete in normal flow. Only enable the sticky treatment at a width and height that fit the actual visual. This example pairs an image and text, then stops the image at the boundary of its own section.

```css
.story-media img { display: block; inline-size: 100%; block-size: auto; }
@media (min-width: 54rem) and (min-height: 40rem)
       and (prefers-reduced-motion: no-preference) {
  .story { display: grid; grid-template-columns: 1fr 1fr; gap: var(--section-gap); }
  .story-media { position: sticky; top: var(--header-clearance); align-self: start; }
}
```

Check the sticky child's height against the available viewport and test with the actual header. When using GSAP in an existing stack, scope triggers to their section, tear them down on unmount and rebuild travel measurements when content or fonts resize. On route return, check for duplicate listeners and offscreen focus.

**Translucent controls.** Start with a readable opaque surface. Enhance supported browsers with a translucent fill and backdrop blur only over a bounded area. Test the lightest and darkest frames behind the text, the focused state and the opaque fallback. Use the platform's native material on supported native surfaces. Describe a web approximation honestly.
