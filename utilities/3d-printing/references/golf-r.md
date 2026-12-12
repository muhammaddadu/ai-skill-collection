# Worked example • Golf R Mk8.5 RHD console mount, V2

The aim was to reuse an existing phone head, keep the narrow pocket open and avoid the DSG controls. The final design used one full-length frame with a blended upright. The earlier short insert was retired. No physical fit was confirmed.

## Reconstruct the mating geometry

Looking forwards from the seats, +X points right, +Y towards the dashboard and +Z upwards. The pocket is **left** of the selector. The straight edge is on the right, the wide end towards the dashboard. Set Z = 0 at the intended flush rim. Reflect the asymmetric footprint once. Place the arm independently so it clears the selector and aims towards the driver.

- The downloaded [Golf 8 insert by Bambloulou](https://makerworld.com/en/models/2587726-golf-8-center-console-phone-holder-storage-insert) measured about 174.05 × 41.73 × 30 mm. Its flexible material could accommodate a different fit from rigid filament. The reference carried [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Credit it, identify the changes and preserve the noncommercial restriction.
- The [UK design by GoProhor](https://cults3d.com/en/3d-model/tool/uk-volkswagen-golf-8-r-gti-center-console-magsafe-mount-holder) listed a separate base about 26.11 mm deep. That informed the estimated depth. Neither source established the actual pocket depth, liner or interchangeability across generations.
- The V2 CadQuery model used a 26 mm deep open frame, 3.4 mm rails, 3° draft and a reinforced bridge under the upright. Its exported footprint was 173.37 × 41.10 mm. The entire part including the swept arm occupied about **70.47 × 173.37 × 122.50 mm XYZ**. Use the latter for an STL envelope check. Using the footprint for the slicer would miss the overhang.

## Check fit at more than one height

Compare outlines at matched elevations, including the ends and changes in slope. V2 compared 13 sections against the mirrored reference, once aligning the lips and again aligning the bases. This bounded the shape against another part. A smaller outline can still rock, bottom out on a liner or lift under load. Check support and retention separately.

The ball centre sat 88 mm above the rim. The design used 18° yaw towards the driver and 18° upward tilt. A 17 mm ball and 10 mm neck were chosen for a donor head with a screw collar. Check the original ball, collar bore, socket travel and assembly order. Slide the loose collar over the ball before seating the socket.

For the folded portrait phone, model its width, height, case, rear features and offset from ball centre to phone centre. Rotate the corners about the ball through the expected angles. Check hand access, sight lines, cables and the nearest control throughout the movement. Verify in a parked car before use.

## Carry the right revision to the printer

The X2D project used a textured PEI plate, standard 0.4 mm nozzles, 0.16 mm layers, six walls, 45% gyroid and tree supports from the plate. The slicer estimated 4 h 24 min and about 94 g with supports. PLA was for a temporary fit check. A parked cabin can heat up even in winter. Check the chosen filament’s temperature and creep data before longer use, then re-slice and reassess dimensions if material changes.
