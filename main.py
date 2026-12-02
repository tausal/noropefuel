import math
from datetime import datetime
from pathlib import Path

import cadquery as cq

# ==========================================
# PARAMETERS (all units in mm)
# ==========================================
# Fit allowances are added to HOLE diameters. FDM holes usually print
# ~0.1-0.2 mm undersize, so tune these per printer/filament.
FIT_SLIP = 0.1           # Bearing pocket: slides in, then glued with epoxy / retaining compound
FIT_PRESS = 0.0          # Bottom plug: nominal size -> undersized printed hole gives a light press fit
BOLT_CLEARANCE = 8.4     # Clearance bore for the M8 axle bolt

# Handle ergonomic profile: (outer diameter, z-height) control points
HANDLE_LEN = 135.0
HANDLE_BASE_OD = 27.0    # Bottom flat edge
HANDLE_POMMEL_OD = 30.0  # Lower flare (prevents slipping)
HANDLE_PALM_OD = 31.0    # Center palm swell (widest point)
HANDLE_CHOKE_OD = 25.0   # Upper thumb/index pinch zone (narrowest point)
HANDLE_TOP_OD = 30.0     # Bearing housing collar (~4 mm wall around the 608)
POMMEL_Z = 12.0
PALM_Z = 55.0
CHOKE_Z = 98.0
COLLAR_Z = 112.0         # Start of the straight collar around the bearing bore

BALLAST_CAVITY_ID = 16.0 # Hollow core for optional handle weight
PLUG_DEPTH = 10.0

# 608 Bearing dimensions (2RS sealed bearings recommended)
BEARING_OD = 22.0
BEARING_ID = 8.0
BEARING_W = 7.0
BEARING_COUNT = 2        # Two stacked 608s resist the cord's tilting load; 1 also works

# Axle hardware: M8 hex bolt + M8 nyloc nut + 2 spacers (speed rings)
BOLT_HEAD_AF = 13.0      # M8 hex head across flats
BOLT_HEAD_H = 5.3
NUT_AF = 13.0            # M8 nyloc (DIN 985) across flats
NUT_H = 8.0
SPACER_OD = 11.5         # Touches only the bearing inner race, clears the shields
SPACER_T = 1.0
STANDARD_BOLT_LENGTHS = (16, 20, 25, 30, 35)

# Rotor (swivel head carrying the cord). Its lower part sinks into the
# bearing bore and its flange hovers over the handle top: together they form
# a labyrinth that keeps sweat and dust off the bearings.
ROTOR_RADIAL_GAP = 0.55  # Rotor-to-bore gap (per side)
ROTOR_AXIAL_GAP = 0.6    # Flange-to-handle-top gap
ROTOR_FLANGE_OD = 26.0
ROTOR_FLOOR = 1.5        # Wall between the nut pocket and the knot chamber
KNOT_CHAMBER_W = 11.0    # Fits a double overhand / figure-eight in 4 mm paracord
KNOT_CHAMBER_H = 9.0
CORD_FLARE_R = 5.0       # Bell-mouth radius at the cord exit (cord never bends over an edge)
ROOF_STRAIGHT = 1.0      # Straight part of the cord channel below the flare

# Tether & Weighted Ball
CORD_HOLE_DIA = 5.0      # Fits 4mm paracord easily
BALL_OD = 46.0
BALL_CAVITY_DIA = 32.0   # Internal space for ballast weights
BALL_LIP_OD = 38.0       # Alignment lip on the top half
BALL_LIP_H = 2.0
BALL_LIP_CLEARANCE = 0.3 # Diametral clearance of the matching groove


def hex_corner_dia(af):
    """Circumscribed diameter of a hexagon with the given across-flats size."""
    return af / math.cos(math.radians(30))


# ---- Derived dimensions ----
BORE_DIA = BEARING_OD + FIT_SLIP
ROTOR_OD = BORE_DIA - 2 * ROTOR_RADIAL_GAP
NUT_POCKET_DEPTH = NUT_H + 0.2
ROTOR_SINK_H = NUT_POCKET_DEPTH + ROTOR_FLOOR         # Height of the rotor's lower (sunken) section
KNOT_Z = ROTOR_SINK_H                                  # Knot chamber floor (rotor coordinates)
FLARE_Z = KNOT_Z + KNOT_CHAMBER_H + ROOF_STRAIGHT      # Bottom of the bell-mouth
ROTOR_H = FLARE_Z + CORD_FLARE_R

# Handle depths, measured down from the handle top
ROTOR_SINK = ROTOR_SINK_H - ROTOR_AXIAL_GAP            # Rotor bottom below the handle top
BEARING_TOP_DEPTH = ROTOR_SINK + SPACER_T
BORE_DEPTH = BEARING_TOP_DEPTH + BEARING_COUNT * BEARING_W
RELIEF_DIA = hex_corner_dia(BOLT_HEAD_AF) + 2.0       # Bolt head spins freely
RELIEF_DEPTH = SPACER_T + BOLT_HEAD_H + 1.2
CAVITY_FLOOR = 6.0
CAVITY_DEPTH = HANDLE_LEN - BORE_DEPTH - RELIEF_DEPTH - CAVITY_FLOOR

# Bolt: shortest standard length that passes fully through the nyloc insert
BOLT_GRIP = 2 * SPACER_T + BEARING_COUNT * BEARING_W   # Under the head, up to the rotor bottom
BOLT_LEN = min(L for L in STANDARD_BOLT_LENGTHS if L >= BOLT_GRIP + NUT_H + 1.0)
BOLT_TIP_Z = BOLT_LEN - BOLT_GRIP                      # Bolt tip height inside the rotor

# Sanity checks so a changed parameter can't silently break the fit
assert ROTOR_OD < BORE_DIA, "rotor must clear the bearing bore"
assert RELIEF_DIA < BEARING_OD - 2.0, "relief must leave a ledge for the outer race"
assert CAVITY_DEPTH > 20, "ballast cavity too short"
assert BOLT_TIP_Z < KNOT_Z + KNOT_CHAMBER_H / 2, "bolt tip would crowd the knot chamber"
assert ROTOR_FLANGE_OD < HANDLE_TOP_OD - 2.0, "flange must stay over the flat handle top"

# ==========================================
# 1. ERGONOMIC HANDLE BODY
# ==========================================
# Tangents at every control point stop the spline from overshooting:
# the palm is the true maximum and the choke the true minimum.
profile_pts = [
    (HANDLE_POMMEL_OD / 2, POMMEL_Z),
    (HANDLE_PALM_OD / 2, PALM_Z),
    (HANDLE_CHOKE_OD / 2, CHOKE_Z),
    (HANDLE_TOP_OD / 2, COLLAR_Z),
]
profile_tangents = [(0.25, 1), (0.03, 1), (0, 1), (0, 1), (0, 1)]

handle = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(HANDLE_BASE_OD / 2, 0.0)
    .spline(profile_pts, tangents=profile_tangents, includeCurrent=True)
    .lineTo(HANDLE_TOP_OD / 2, HANDLE_LEN)
    .lineTo(0, HANDLE_LEN)
    .close()
    .revolve(360, (0, 0, 0), (0, 1, 0))
)

# Gentle chamfers on top and bottom rims
handle = handle.edges(">Z").chamfer(0.8).edges("<Z").chamfer(1.2)

# Top bore: holds the 608 bearing stack (slip fit + adhesive) and, above it,
# the sunken lower section of the rotor.
handle = handle.faces(">Z").workplane().hole(BORE_DIA, BORE_DEPTH)

# Relief under the bearings: the bolt head and lower spacer spin here without
# touching the handle; the outer race rests on the remaining ledge.
handle = handle.cut(
    cq.Workplane("XY", origin=(0, 0, HANDLE_LEN - BORE_DEPTH - RELIEF_DEPTH))
    .circle(RELIEF_DIA / 2)
    .extrude(RELIEF_DEPTH + 0.01)
)

# Bottom hollow cavity for optional handle ballast
handle = handle.faces("<Z").workplane().hole(BALLAST_CAVITY_ID, CAVITY_DEPTH)

# ==========================================
# 2. BOTTOM PLUG (Seals handle ballast)
# ==========================================
bottom_plug = (
    cq.Workplane("XY")
    .circle((BALLAST_CAVITY_ID + FIT_PRESS) / 2)
    .extrude(PLUG_DEPTH)
    .faces("<Z").workplane()
    .circle(HANDLE_BASE_OD / 2 - 1.5)
    .extrude(3.0)
    .edges("<Z").chamfer(1.0)
)

# ==========================================
# 3. ROTOR (Swivel head clamped to the bearing inner race by an M8 bolt)
# ==========================================
# Stack (bottom to top): bolt head | spacer | 608 inner race(s) | spacer | rotor with captive nyloc nut.
# The cord leaves along the axis through a rounded bell-mouth, so it bends over a
# smooth curve at any swing angle. Its knot sits in a side chamber above the nut.
# Print upright (nut pocket on the bed): no supports needed.
r_low = ROTOR_OD / 2
r_flange = ROTOR_FLANGE_OD / 2
rotor = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(r_low, 0)
    .lineTo(r_low, ROTOR_SINK_H)
    .lineTo(r_flange, ROTOR_SINK_H + (r_flange - r_low))  # 45° underside: prints without support
    .lineTo(r_flange, ROTOR_H)
    .lineTo(0, ROTOR_H)
    .close()
    .revolve(360, (0, 0, 0), (0, 1, 0))
    .edges(">Z").fillet(2.5)
    .edges("<Z").chamfer(0.5)
)
# Captive hex pocket for the nyloc nut, opening on the bottom face
rotor = rotor.cut(
    cq.Workplane("XY").polygon(6, hex_corner_dia(NUT_AF) + 0.3).extrude(NUT_POCKET_DEPTH)
)
# Bolt clearance through the floor above the nut
rotor = rotor.cut(
    cq.Workplane("XY").circle(BOLT_CLEARANCE / 2).extrude(ROTOR_SINK_H + 0.01)
)
# Knot chamber, open to one side so the knot can be tied and pulled in
rotor = rotor.cut(
    cq.Workplane("XY", origin=(0, 0, KNOT_Z))
    .center((r_flange + 1 - KNOT_CHAMBER_W / 2) / 2, 0)  # From just past the axis out through the +X side
    .rect(r_flange + 1 + KNOT_CHAMBER_W / 2, KNOT_CHAMBER_W)
    .extrude(KNOT_CHAMBER_H)
)
# Axial cord channel ending in a quarter-round bell-mouth at the top
rc = CORD_HOLE_DIA / 2
arc_c = (rc + CORD_FLARE_R, FLARE_Z)  # Centre of the flare arc (r, z)
rotor = rotor.cut(
    cq.Workplane("XZ")
    .moveTo(0, KNOT_Z + KNOT_CHAMBER_H - 0.01)
    .lineTo(rc, KNOT_Z + KNOT_CHAMBER_H - 0.01)
    .lineTo(rc, FLARE_Z)
    .threePointArc(
        (arc_c[0] - CORD_FLARE_R * math.sqrt(0.5), arc_c[1] + CORD_FLARE_R * math.sqrt(0.5)),
        (rc + CORD_FLARE_R, ROTOR_H),
    )
    .lineTo(rc + CORD_FLARE_R, ROTOR_H + 1)
    .lineTo(0, ROTOR_H + 1)
    .close()
    .revolve(360, (0, 0, 0), (0, 1, 0))
)

# ==========================================
# 4. SPACER (One above and one below the bearing stack; steel speed rings also work)
# ==========================================
spacer = (
    cq.Workplane("XY")
    .circle(SPACER_OD / 2)
    .circle(BOLT_CLEARANCE / 2)
    .extrude(SPACER_T)
)

# ==========================================
# 5. WEIGHTED BALL (Two different halves: keyed with a lip/groove)
# ==========================================
def ball_shell():
    """Hollow hemisphere, dome up, mating rim at z=0."""
    return (
        cq.Workplane("XY")
        .sphere(BALL_OD / 2)
        .cut(cq.Workplane("XY").rect(BALL_OD, BALL_OD).extrude(-BALL_OD))
        .cut(cq.Workplane("XY").sphere(BALL_CAVITY_DIA / 2))
    )


# Top half: cord hole through the dome + alignment lip below the rim
ball_top = (
    ball_shell()
    .union(
        cq.Workplane("XY")
        .circle(BALL_LIP_OD / 2)
        .circle(BALL_CAVITY_DIA / 2)
        .extrude(-BALL_LIP_H)
    )
    .cut(
        cq.Workplane("XY")
        .circle(CORD_HOLE_DIA / 2)
        .extrude(BALL_OD)
    )
)

# Bottom half: solid dome (no hole for ballast to escape) + matching groove
ball_bottom = ball_shell().cut(
    cq.Workplane("XY")
    .circle((BALL_LIP_OD + BALL_LIP_CLEARANCE) / 2)
    .extrude(BALL_LIP_H + 0.2)
)

PARTS = {
    "handle": handle,
    "bottom_plug": bottom_plug,
    "rotor": rotor,
    "spacer": spacer,
    "ball_top": ball_top,
    "ball_bottom": ball_bottom,
}


def show_in_viewer():
    """Renders an exploded/spaced layout in ocp_vscode without altering exported files."""
    try:
        from ocp_vscode import show
        show(
            handle,
            bottom_plug.translate((0, 0, -25)),
            spacer.translate((0, 0, HANDLE_LEN + 8)),
            rotor.translate((0, 0, HANDLE_LEN + 15)),
            ball_top.translate((60, 0, 10)),
            ball_bottom.translate((60, 0, -10)),
            names=list(PARTS),
        )
    except Exception as exc:
        print(f"(3D viewer skipped: {exc})")


def main():
    out_dir = Path("out") / datetime.now().strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)

    for name, part in PARTS.items():
        cq.exporters.export(part, str(out_dir / f"ropeless_{name}.step"))
        # Fine tessellation keeps bores round enough for the fit allowances above
        cq.exporters.export(
            part,
            str(out_dir / f"ropeless_{name}.stl"),
            tolerance=0.01,
            angularTolerance=0.05,
        )

    print(f"Exported {len(PARTS)} parts to {out_dir}")
    print(f"Hardware per handle: {BEARING_COUNT}x 608 bearing, M8x{BOLT_LEN} hex bolt, M8 nyloc nut")
    show_in_viewer()


if __name__ == "__main__":
    main()