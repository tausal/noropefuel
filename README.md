# 3D-Printable Weighted Ropeless Jump Rope

A parametric CadQuery design for weighted ropeless jump rope handles, built to replicate the centrifugal pull and smooth wrist rotation of a real jump rope in tight indoor spaces.

## Features
- **Ergonomic Contoured Handle:** Revolved spline profile with a pommel flare, palm swell, and thumb/index choke.
- **Twin 608 Bearing Swivel on a Metal Axle:** The rotor is clamped to the inner races of two stacked 608 bearings by an M8 bolt and nyloc nut. It can't pull out, and the two bearings resist the cord's tilting load far better than one. The printed parts carry no shaft loads.
- **Smooth Cord Exit:** The cord leaves along the axis through a rounded bell-mouth (5 mm radius), so it bends over a smooth curve at any swing angle instead of over a sharp hole edge. The knot sits hidden in a chamber inside the rotor.
- **Labyrinth Dust Seal:** The rotor's lower section runs inside the bearing bore with a 0.55 mm gap, and its flange hovers 0.6 mm over the handle top, so sweat and dust have no direct path to the bearings.
- **Customizable Weighting:** Hollow cavities in both the handle and the tethered ball for tuning ballast weight.
- **Keyed Ball Halves:** A lip on the top half locates in a groove on the bottom half for gluing; only the top half has a cord hole.
- **Parametric & Viewer-Ready:** All key dimensions and fit allowances are at the top of `main.py`, with an exploded preview in `ocp_vscode` and timestamped exports in `out/`.

---

## Requirements
```
pip install cadquery ocp_vscode
```
Then run `python main.py`. STEP and STL files for every part are written to `out/YYYYMMDD-HHMMSS/` (ignored by git), and an exploded assembly is shown in VS Code if the OCP CAD Viewer extension is running.

---

## Bill of Materials (Per Pair)
| Item | Qty | Notes |
|---|---|---|
| **608-2RS Bearings** | 4 | 22 mm OD × 8 mm ID × 7 mm width, sealed (2 stacked per handle). With `BEARING_COUNT = 1` you need 2 |
| **M8×25 hex bolt** | 2 | Full or part thread; the axle through the bearings (M8×20 with `BEARING_COUNT = 1`; `main.py` prints the length) |
| **M8 nyloc nut** (DIN 985) | 2 | 13 mm AF × 8 mm, sits captive in the rotor |
| **Spacers** | 4 | Printed `ropeless_spacer`, or steel skateboard speed rings (stronger) |
| **4 mm Paracord** | ~50 cm | Cut into two ~25 cm tethers |
| **Ballast Weight** | 120–200 g total | Steel BBs, M10/M12 nuts, or coins (aim for 60–100 g per ball) |
| **Adhesive** | — | Epoxy or bearing retaining compound for the bearings; epoxy or superglue for the ball halves |

---

## Generated Parts (print 2× of each)
- `ropeless_handle`: Contoured handle body with a bore for the bearing stack and the sunken rotor, a relief under the bearings for the bolt head, and an internal ballast cavity.
- `ropeless_bottom_plug`: Press-fit cap to seal the handle ballast cavity.
- `ropeless_rotor`: Swivel head with a captive nut pocket, a side-opening knot chamber and a bell-mouthed axial cord exit.
- `ropeless_spacer`: Thin washer that touches only the bearing inner race (print 4×, or use speed rings).
- `ropeless_ball_top`: Ball half with the cord hole and alignment lip.
- `ropeless_ball_bottom`: Solid ball half with the matching groove.

---

## Adjusting the dimensions
All dimensions are at the top of `main.py`. The fit allowances are added to hole diameters:
- `FIT_SLIP`: bearing pocket (the bearing slides in and is glued).
- `FIT_PRESS`: bottom plug (nominal size; printed holes usually come out slightly undersize, which gives a light press fit).
- `BOLT_CLEARANCE`: bore for the M8 bolt.

`BEARING_COUNT` sets one or two stacked bearings; the bore depth, ballast cavity and bolt length follow automatically. `CORD_FLARE_R` and `KNOT_CHAMBER_*` set the cord exit and knot room. The script checks the key clearances when it runs and stops with a message if a change breaks one.

Ergonomics are set with `HANDLE_*_OD` and the matching `*_Z` heights.

## 3D Printing Guide
- **Material:** PETG or PLA+ is recommended over standard brittle PLA due to repeated centrifugal loads and impacts.
- **Walls & Infill:** Use 4+ perimeters (walls), at least 4–5 top/bottom layers, and 25%+ gyroid or cubic infill for strength and balance. Print the rotor at 100% infill or with 6+ walls.
- **Print Orientation & Supports:**
    - `ropeless_handle`: Print upright (bearing pocket at the top). No supports needed.
    - `ropeless_bottom_plug`: Print with the flange on the bed, no supports.
    - `ropeless_rotor`: Print upright (nut pocket on the bed). The flange has a 45° underside and the knot chamber roof is a short bridge, so no supports are needed.
    - `ropeless_spacer`: Print flat.
    - `ropeless_ball_top` / `ropeless_ball_bottom`: Print with the mating rim on the bed. The inside of the dome needs supports; tree supports inside the cavity are easy to remove. Keep the lip, groove and cord hole clean.
- **Grip Texture:** Slicing with fuzzy skin on the handle's outer walls (for example, ~0.15 mm thickness and ~0.2 mm point distance, excluding the bearing pocket and plug bore) adds helpful grip on the contoured surface.
- **Tolerance Check:** Fits vary by printer, filament and flow rate. Test-fit the bearing, nut and plug before printing a full batch, and adjust the `FIT_*` values if needed.

## Assembly Instructions

1. **Build the swivel (outside the handle):** Push a nyloc nut into the rotor's hex pocket. Stack: bolt → spacer → two 608 bearings (pressed face to face) → spacer → rotor. Hold the bolt head with a 13 mm wrench and turn the rotor until the inner races are clamped firmly. The rotor and bolt should now turn together with the inner races while the outer races spin freely.
2. **Install the swivel:** Put a thin ring of epoxy or retaining compound on the outer races only (keep it away from the seals), then drop the assembly into the top bore of `ropeless_handle` so the bolt head sits in the relief below and the rotor's lower section sinks into the bore. Let it cure with the handle upright. Check that the rotor spins without touching the handle; it should have an even gap all round.
3. **Prepare the Tether & Ball:**
   - Pass one end of a ~25 cm piece of 4 mm paracord through the hole in `ropeless_ball_top` from the outside to the inside.
   - Tie a secure stopper knot (such as a double overhand or figure-eight knot) on the inside so it cannot pull back through.
   - Fill `ropeless_ball_bottom` with your chosen ballast (steel BBs, nuts, or coins). A little hot glue or silicone around the weight helps prevent rattling during swings.
4. **Close the Ball:** Apply adhesive to the rim and lip, press the lip of the top half into the groove of the bottom half, and hold until cured.
5. **Attach to the Rotor:** Feed the free end of the paracord down through the bell-mouth on top of the rotor and pull it out through the side window of the knot chamber. Tie a stopper knot at your preferred tether length, then pull the cord back from the top so the knot seats against the chamber roof. Melt-seal the cord end. Repeat all steps for the second handle.
6. **Optional handle ballast:** Fill the handle cavity, pack it so it can't rattle, and press in `ropeless_bottom_plug` (add a drop of glue if it feels loose).

## Safety
- A hard, weighted ball on a short cord can hurt if it hits a shin, wrist or face. Start light and keep others clear.
- Before each session, check the knots, the glued ball seam and that the bearing is still seated. Replace frayed cord.