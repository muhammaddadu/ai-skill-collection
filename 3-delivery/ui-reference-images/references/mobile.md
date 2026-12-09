# Mobile screens and flows

Choose iOS, Android or an explicitly cross-platform design. Establish the device proportions, safe areas, system bars, native navigation, icon family, text scale, media aspect ratios and primary action. Use a clean screen image for handoff. Include a device frame when the presentation calls for it.

Map the user's path before drawing multiple screens. Give each screen a purpose and keep the same entity, selection and progress visible across list, detail, edit and confirmation. Include focused inputs, keyboard, loading, errors or empty states where the brief asks to see those transitions. Reserve space for the keyboard and system gestures. Avoid placing important content underneath a home indicator or camera cutout.

Generate each view at a readable size using the first approved view as reference. Inspect the smallest labels, touch affordances, real copy lengths, cropping and alignment of persistent navigation across the sequence. A crop of a contact sheet cannot recover missing screen detail. Clearly distinguish the pictured flow from tested platform behavior.

**Example brief fragment.** “Three separate portrait screens of the same app: basket, delivery address, review. Use the supplied basket items throughout. Show the keyboard and a field error in the address screen. On review, show the corrected address, a reachable change action and the same total. Carry the selected navigation style, device proportions and safe areas through all three.” Inspect the sequence in order. A changed product, missing amount or inexplicable screen transition is a continuity defect even when each individual image looks good.
