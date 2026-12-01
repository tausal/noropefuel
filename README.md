# 3D-Printable Weighted Ropeless Jump Rope

A parametric CadQuery design for weighted ropeless jump rope handles, built to replicate the centrifugal pull and smooth wrist rotation of a real jump rope in tight indoor spaces.

## Features
- **Ergonomic Contoured Handle:** Revolved spline profile with a pommel flare, palm swell, and thumb/index choke.
- **608 Bearing Core:** Low-friction spinning rotor pressed into a standard skateboard bearing.
- **Customizable Weighting:** Hollow cavities in both the handle and the tethered ball for tuning ballast weight.
- **Parametric & Viewer-Ready:** All key dimensions and press-fit tolerances are exposed at the top of the script, with an exploded preview in `ocp_vscode` and timestamped exports in `out/`.

---

## Bill of Materials (Per Pair)
| Item | Qty | Notes |
|---|---|---|
| **608 Bearings** | 2 | 22 mm OD × 8 mm ID × 7 mm width (standard skateboard bearings) |
| **4 mm Paracord** | ~50 cm | Cut into two ~25 cm tethers |
| **Ballast Weight** | 120–200 g total | Steel BBs, M10/M12 nuts, or coins (aim for 60–100 g per ball) |
| **Adhesive** | — | Superglue or epoxy for sealing the ball halves (and securing loose bearings if needed) |

---

## Generated Parts (Print 2× of each, 4× ball halves)
- `ropeless_handle` — Contoured handle body with 608 bearing pocket and internal ballast cavity.
- `ropeless_bottom_plug` — Press-fit cap to seal the handle ballast cavity.
- `ropeless_rotor` — Bearing insert shaft with a cross-hole eyelet for tying the paracord.
- `ropeless_ball_half` — Half of the hollow weighted sphere (print two per handle).

---

## Adjusting the dimensions
Adjust tolerances or ergonomic dimensions at the top of the script (e.g., TOLERANCE, HANDLE_PALM_OD, HANDLE_CHOKE_OD).

## Run the script to generate timestamped .stl and .step exports in out/YYYYMMDD-HHMMSS/ and preview the exploded assembly in VS Code.

## 3D Printing Guide
- Material: PETG or PLA+ is recommended over standard brittle PLA due to repeated centrifugal loads and impacts.

- Walls & Infill: Use 4+ perimeters (walls), at least 4–5 top/bottom layers, and 25%+ gyroid or cubic infill for strength and balance.

- Print Orientation & Supports:

    - ropeless_handle: Print upright (+Z bearing pocket at the top). No supports needed if the bearing pocket overhang is clean, or use minimal tree supports if your printer struggles with small overhangs.

    - ropeless_bottom_plug: Print flat/upright with no supports.

    - ropeless_rotor: Print lying flat on its side (with supports) so layer lines run lengthwise along the shaft. Printing vertically places layer lines across the shaft, making it much more likely to snap under centrifugal force.

    - ropeless_ball_half: Print flat face down or dome-up depending on your slicer/support preference; keep the cord hole and mating rim clean.

    - Grip Texture: Slicing with fuzzy skin on the handle's outer walls (for example, ~0.15 mm thickness and ~0.2 mm point distance, excluding bearing/plug fits if needed) adds helpful grip on the contoured surface.

    - Tolerance Check: Because press-fit tightness varies by printer, filament, and flow rate, test-fit the 608 bearing and rotor before gluing or sending a full batch—adjust TOLERANCE in the script if fits are too tight or too loose.
  
## Assembly Instructions

1. Install the 608 Bearing: Press a 608 bearing into the top pocket of ropeless_handle until flush/seated. If the outer race feels loose, apply a small drop of superglue or retaining compound (avoid getting adhesive inside the bearing balls).

2. Install the Rotor: Press ropeless_rotor into the inner race of the 608 bearing so it spins freely with minimal wobble.

3. Prepare the Tether & Ball:

   - Pass one end of a ~25 cm piece of 4 mm paracord through the hole in a ropeless_ball_half from the outside to the inside.

   - Tie a secure stopper knot (such as a double overhand or figure-eight knot) on the inside so it cannot pull back through.

   - Fill the ball cavity with your chosen ballast (steel BBs, nuts, or coins). Adding a little hot glue or silicone around the weight helps prevent rattling during swings.

4. Close the Ball: Apply adhesive evenly to the mating rim of the two ropeless_ball_half pieces, align them carefully, press together, and hold until cured.

5. Attach to the Rotor: Thread the free end of the paracord through the cross-hole eyelet on ropeless_rotor and tie a secure knot at your preferred tether length. Repeat all steps for the second handle.