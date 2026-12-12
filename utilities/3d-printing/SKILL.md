---
name: 3d-printing
description: Design, check and troubleshoot 3D prints. Use for fitted parts, parametric CAD, STL or STEP exports, material and orientation choices, slicer projects, failed prints, lifting, layer shifts, broken supports, Bambu Handy handoff or MakerWorld drafts. Use an image skill alone for picture-only mockups.
---

# 3D printing

Deliver the requested part or change at the stage the user needs. For an existing file or a mobile handoff, start there. Preserve the approved geometry unless the task requires a redesign.

For a paused job, failed FDM print or retry, start with [Diagnose a failed print](references/failed-print.md). Give the immediate action first. Check the printer maker’s guidance and compare the first visible defect with the actual slice before prescribing a fix.

## Establish the fit

- Identify the mating surfaces, direction of insertion, retention, loads, exposure and what must stay accessible. For each critical dimension, distinguish measured, specified, derived and estimated values. Use millimetres unless another unit is requested.
- Check provided files and previous revisions first. Look up the exact model, generation and variant when fit depends on them. Prefer drawings or measurements over a product listing. Check the source licence before adapting or sharing a model and keep its author, link, terms and changes with the work.
- Use photos for context. A known length only scales features in the same plane after correcting perspective. Check for mirrored lettering and locate a fixed asymmetric landmark. For a handed part, name the viewpoint and define axes before reflecting geometry.
- Ask only for missing details that materially change the result. If the user wants one print, produce one best-supported version. Expose uncertain dimensions as parameters, run the available digital checks and state the remaining uncertainty. Offer a small interface test only when useful and wanted.

## Build for the chosen process

1. Keep the editable source. Name the dimensions that control fit, the allowances per side and the overall limits. Separate placement in the assembly from orientation on the build plate. Use a reproducible CAD tool such as CadQuery, OpenSCAD or the existing native project.
2. Model the actual interfaces. For a tapered recess, section both parts at the lip, base and intermediate depths. Check corner radii, liner thickness, seating stops and the entire insertion path. For a fastener or joint, include assembly access, the mating hardware and the swept range. A nominal diameter alone cannot establish fit.
3. Follow the load into the support. Consider leverage, creep, vibration, layer direction and the smallest cross-section. Blend stressed roots and keep supporting walls continuous. For a flush finish, set a common surface datum, match nearby radii and hide seams or support scars away from contact and show faces.
4. Choose material and build orientation together. Check the printer, usable plate, nozzle, filament or resin, environmental exposure and finish. For FDM, inspect actual extrusion paths through thin walls, bridges, overhangs and support removal. Change geometry or orientation before relying on extra infill. For other processes, use their own constraints and post-processing allowances.

## Check the exported files

- Reopen the final export independently. Compare units, part count, critical sections, hole centres, handedness and the overall envelope with the design. A visually correct render can hide disconnected solids or a scale error.
- For STL, run [scripts/check_print.py](scripts/check_print.py) from this skill directory, substituting the real paths and expected XYZ spans in export orientation. Use `uv run` for isolated dependencies or Python with NumPy and trimesh installed. Omit optional arguments that do not apply.

```sh
uv run scripts/check_print.py part.stl --expect-mm 80 35 12 --tolerance-mm 0.1
uv run scripts/check_print.py part.stl --bambu project.3mf
```

- Exit 0 means the reported STL checks passed, 1 means a geometry check failed and 2 means an input could not be checked. The optional 3MF report reads global settings only. Inspect self-intersections, clearances, enclosed cavities and disconnected shells separately.
- Reopen the project in the intended slicer to verify the actual model, plate transforms, overrides and supports. Inspect representative layers and warnings. Fix failures at source and regenerate affected exports.
- For long frames, narrow rails or tall supports, inspect the first layer from above. Check the smallest contact patches and each support foot. Follow the load up to the supported surface. If a brim is needed, verify its generated coverage, removal access and clearance from nearby parts.
- Report exactly what passed. Distinguish CAD checks, a successful slice, an actual print and an installed fit. Label time and filament estimates with the slicer profile. Never use a visualisation as evidence of a physical print.

## Hand over the result

Lead with the one file or link the recipient should use. Include editable CAD, a neutral STEP solid where appropriate, STL in stated units, and the slicer project as useful for this request. Keep superseded versions outside the delivery folder. Include only material warnings, assembly steps, assumptions and unresolved checks that affect use.

- For a phone-only recipient, slicer project or public listing, read [Print files and sharing](references/print-handoff.md).
- For a fitted insert, mount, mirrored part or the earlier Golf project, read [Golf R open-frame mount](references/golf-r.md). Reuse the method. Treat the numbers as project-specific.
