# 3D-Printable Weighted Ropeless Jump Rope

A parametric CadQuery design for weighted ropeless jump rope handles, built to replicate the centrifugal pull and smooth wrist rotation of a real jump rope in tight indoor spaces.

## Features
- **Ergonomic Contoured Handle:** Revolved spline profile with a pommel flare, palm swell, and thumb/index choke.
- **608 Bearing Swivel on a Metal Axle:** The rotor is clamped to the bearing's inner race by an M8 bolt and nyloc nut, so it can't pull out or wobble, and the printed parts carry no shaft loads.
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
| **608 Bearings** | 2 | 22 mm OD × 8 mm ID × 7 mm width (standard skateboard bearings) |
| **M8×20 hex bolt** | 2 | Full or part thread; the axle through the bearing |
| **M8 nyloc nut** (DIN 985) | 2 | 13 mm AF × 8 mm, sits captive in the rotor |
| **Spacers** | 4 | Printed `ropeless_spacer`, or steel skateboard speed rings (stronger) |
| **4 mm Paracord** | ~50 cm | Cut into two ~25 cm tethers |
| **Ballast Weight** | 120–200 g total | Steel BBs, M10/M12 nuts, or coins (aim for 60–100 g per ball) |
| **Adhesive** | — | Epoxy or bearing retaining compound for the bearings; epoxy or superglue for the ball halves |

---

## Generated Parts (print 2× of each)
- `ropeless_handle`: Contoured handle body with a 608 bearing pocket, a relief under the bearing for the bolt head, and an internal ballast cavity.
- `ropeless_bottom_plug`: Press-fit cap to seal the handle ballast cavity.
- `ropeless_rotor`: Swivel head with a captive nut pocket and a cord cross-hole.
- `ropeless_spacer`: Thin washer that touches only the bearing inner race (print 4×, or use speed rings).
- `ropeless_ball_top`: Ball half with the cord hole and alignment lip.
- `ropeless_ball_bottom`: Solid ball half with the matching groove.

---

## Adjusting the dimensions
All dimensions are at the top of `main.py`. The fit allowances are added to hole diameters:
- `FIT_SLIP`: bearing pocket (the bearing slides in and is glued).
- `FIT_PRESS`: bottom plug (nominal size; printed holes usually come out slightly undersize, which gives a light press fit).
- `BOLT_CLEARANCE`: bore for the M8 bolt.

Ergonomics are set with `HANDLE_*_OD` and the matching `*_Z` heights.

## 3D Printing Guide
- **Material:** PETG or PLA+ is recommended over standard brittle PLA due to repeated centrifugal loads and impacts.
- **Walls & Infill:** Use 4+ perimeters (walls), at least 4–5 top/bottom layers, and 25%+ gyroid or cubic infill for strength and balance. Print the rotor at 100% infill or with 6+ walls.
- **Print Orientation & Supports:**
    - `ropeless_handle`: Print upright (bearing pocket at the top). No supports needed.
    - `ropeless_bottom_plug`: Print with the flange on the bed, no supports.
    - `ropeless_rotor`: Print **upside down** (chamfered top face on the bed) so the nut pocket opens upward. No supports needed.
    - `ropeless_spacer`: Print flat.
    - `ropeless_ball_top` / `ropeless_ball_bottom`: Print with the mating rim on the bed. The inside of the dome needs supports; tree supports inside the cavity are easy to remove. Keep the lip, groove and cord hole clean.
- **Grip Texture:** Slicing with fuzzy skin on the handle's outer walls (for example, ~0.15 mm thickness and ~0.2 mm point distance, excluding the bearing pocket and plug bore) adds helpful grip on the contoured surface.
- **Tolerance Check:** Fits vary by printer, filament and flow rate. Test-fit the bearing, nut and plug before printing a full batch, and adjust the `FIT_*` values if needed.

## Assembly Instructions

1. **Build the swivel (outside the handle):** Push a nyloc nut into the rotor's hex pocket. Stack: bolt → spacer → 608 bearing (inner race) → spacer → rotor. Hold the bolt head with a 13 mm wrench and turn the rotor until the inner race is clamped firmly. The rotor and bolt should now turn together with the inner race while the outer race spins freely.
2. **Install the swivel:** Put a thin ring of epoxy or retaining compound on the bearing's outer race only (keep it away from the shields), then drop the assembly into the top pocket of `ropeless_handle` so the bolt head sits in the relief below. Let it cure with the handle upright. Check that the rotor spins without touching the handle.
3. **Prepare the Tether & Ball:**
   - Pass one end of a ~25 cm piece of 4 mm paracord through the hole in `ropeless_ball_top` from the outside to the inside.
   - Tie a secure stopper knot (such as a double overhand or figure-eight knot) on the inside so it cannot pull back through.
   - Fill `ropeless_ball_bottom` with your chosen ballast (steel BBs, nuts, or coins). A little hot glue or silicone around the weight helps prevent rattling during swings.
4. **Close the Ball:** Apply adhesive to the rim and lip, press the lip of the top half into the groove of the bottom half, and hold until cured.
5. **Attach to the Rotor:** Thread the free end of the paracord through the rotor's cross-hole and tie a secure knot at your preferred tether length. Lightly sand or melt-seal the hole edges if they look sharp. Repeat all steps for the second handle.
6. **Optional handle ballast:** Fill the handle cavity, pack it so it can't rattle, and press in `ropeless_bottom_plug` (add a drop of glue if it feels loose).

## Safety
- A hard, weighted ball on a short cord can hurt if it hits a shin, wrist or face. Start light and keep others clear.
- Before each session, check the knots, the glued ball seam and that the bearing is still seated. Replace frayed cord.