# Diagnose a failed FDM print

## If the printer is paused

Give a short decision the operator can act on. Keep it paused for a prompt visual check. If nobody can inspect it soon, recommend stopping the job. A detached part, missing support under an upcoming feature, shifted layers or a growing tangle calls for stopping. Keep hands clear of hot or moving parts. Follow the machine’s recovery procedure. On a one-part plate, skipping the only object cannot save the mount.

If the base and supports are intact, compare the current layer to the preview before considering a supervised resume. A camera alert alone cannot identify the cause. Avoid disabling detection or restarting unattended. Preparing a retry file leaves the active job unchanged.

## Collect just enough evidence

Use existing photos and messages first. Ask for the warning, first bad layer or height, printer, nozzle, material, plate and exact file or app profile actually used. A recipient who opened an STL or re-sliced in the cloud may have used different settings. If available, check the timelapse for the first movement before filament tangled.

For a remote operator, ask for three views when convenient, before moving the cooled part if possible.

1. From above, include the whole plate and all supports.
2. At plate level, show both ends and any gap under the base.
3. Up close, show the earliest bad edge, support foot, branch and loose strands. If already removed, include the underside. No need to recreate a failure.

## Use the evidence to choose the next action

| First visible change | Check before a retry |
|---|---|
| Corner curls up, base rocks or a ridge appears near one end | Match the physical plate and filament to the profile. Follow the maker’s surface cleaning and levelling guidance. Inspect first-layer contact. Consider a removable brim or local ears where the footprint is thin. |
| Base stays down but a support tips or breaks | Locate the break. A loose foot points to adhesion. For a snapped trunk, inspect height, bracing, branch diameter, wall count and travel across the branch. Check that additional supports can be removed. |
| Supports stand but the underside sags | Inspect the first unsupported span, bridge direction, cooling, interface coverage and gap. A plate-only constraint may prevent support reaching a feature. Verify the preview after changes. |
| Entire upper section steps sideways above an attached base | Record the axis and height. Check for a collision, curled edge or obstructed travel. Follow the specific printer’s motion diagnostics if it repeats. |
| Camera alert with no clear defect | Compare another angle, the paused layer and the actual profile. Keep the cause open. Avoid prescribing stronger supports on the alert alone. |

## Verify a retry

For Bambu Studio text G-code, run the [slice comparison helper](../scripts/slice_features.py) from the skill directory. Pass one or more exported plate files. Omit the height window if unknown. Use the actual job’s Z height in mm. Support-only layers can change layer numbering across profiles.

```sh
python3 scripts/slice_features.py original.gcode retry.gcode --near-mm 25 --radius-mm 1
```

The report shows extrusion moves grouped by slicer feature, the first and last nominal Z and the number of distinct heights. The range can contain gaps. Check the **XY location** in slicer preview. A bridge on the other end of the plate may be unrelated. Distinguish the support trunk from the interface directly beneath the part. A brim width setting can remain populated while the brim is disabled.

Keep a baseline. Prefer a single targeted change when isolating cause. If minimising retries matters more, combine justified changes and state what remains uncertain. Re-slice, review the actual first layer, failure height and next overhang, and confirm geometry, scale, placement, warnings, time and material. Provide the revised file separately. Observe the first layer and the previous failure point on the next attempt. Only report physical success after inspection.

## Get guidance for the actual machine

Check the current manufacturer manual or support page for the exact model, warning and plate. Cite the relevant section and separate manufacturer guidance from project-specific settings. If an exact code is undocumented, say what the alert itself indicates. Use independent guides for symptom comparisons and leave hardware procedures to the correct manufacturer.

- [Bambu Lab X2D manual](https://csm.bblcdn.com/hub/7c58718aaa2e40edab56efb87419a96a.pdf#page=89) covers camera alerts in §6.4.2 and [first layers, warping, collapse and overhangs](https://csm.bblcdn.com/hub/7c58718aaa2e40edab56efb87419a96a.pdf#page=121) in §§9.2–9.4. For its textured PEI surface, use warm water and neutral detergent, rinse and dry, then check plate selection and bed levelling.
- Prusa’s illustrated guides distinguish [lifting corners](https://help.prusa3d.com/article/warping_2011) from [lateral layer shifts](https://help.prusa3d.com/article/layer-shifting_2020).
