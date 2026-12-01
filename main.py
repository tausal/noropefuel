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
CHOKE_Z = 105.0
COLLAR_Z = 122.0         # Start of the straight bearing collar

BALLAST_CAVITY_ID = 16.0 # Hollow core for optional handle weight
PLUG_DEPTH = 10.0

# 608 Bearing dimensions
BEARING_OD = 22.0
BEARING_ID = 8.0
BEARING_W = 7.0
BEARING_RECESS = 0.3     # Bearing sits this far below the handle top

# Axle hardware: M8x20 hex bolt + M8 nyloc nut + 2 spacers (speed rings)
BOLT_HEAD_AF = 13.0      # M8 hex head across flats
BOLT_HEAD_H = 5.3
NUT_AF = 13.0            # M8 nyloc (DIN 985) across flats
NUT_H = 8.0
SPACER_OD = 11.5         # Touches only the bearing inner race, clears the shields
SPACER_T = 1.0

# Rotor (swivel head carrying the cord)
ROTOR_OD = 21.0
ROTOR_H = 23.0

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


# Derived handle pocket depths (measured down from the handle top)
BEARING_POCKET_DEPTH = BEARING_W + BEARING_RECESS
RELIEF_DIA = hex_corner_dia(BOLT_HEAD_AF) + 2.0       # Bolt head spins freely
RELIEF_DEPTH = SPACER_T + BOLT_HEAD_H + 1.2
CAVITY_DEPTH = HANDLE_LEN - BEARING_POCKET_DEPTH - RELIEF_DEPTH - 6.0  # 6 mm floor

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

# Top pocket for the 608 bearing (slip fit + adhesive)
handle = handle.faces(">Z").workplane().hole(BEARING_OD + FIT_SLIP, BEARING_POCKET_DEPTH)

# Relief under the bearing: the bolt head and lower spacer spin here without
# touching the handle; the outer race rests on the remaining ledge.
handle = handle.cut(
    cq.Workplane("XY", origin=(0, 0, HANDLE_LEN - BEARING_POCKET_DEPTH - RELIEF_DEPTH))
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
# Stack (bottom to top): bolt head | spacer | 608 inner race | spacer | rotor with captive nyloc nut.
# Print upside down (top face on the bed): no supports needed.
nut_pocket_depth = NUT_H + 0.2
bolt_overrun = 4.0                                   # Room for the M8x20 tip
cord_z = nut_pocket_depth + bolt_overrun + 1.5 + CORD_HOLE_DIA / 2

rotor = (
    cq.Workplane("XY")
    .circle(ROTOR_OD / 2)
    .extrude(ROTOR_H)
    .edges(">Z").chamfer(1.5)
    .edges("<Z").chamfer(0.5)
)
# Captive hex pocket for the nyloc nut, opening on the bottom face
rotor = rotor.cut(
    cq.Workplane("XY").polygon(6, hex_corner_dia(NUT_AF) + 0.3).extrude(nut_pocket_depth)
)
# Clearance bore above the nut for the bolt tip
rotor = rotor.cut(
    cq.Workplane("XY").circle(BOLT_CLEARANCE / 2).extrude(nut_pocket_depth + bolt_overrun)
)
# Cord cross-hole straight through the head (cut both ways from the axis)
rotor = rotor.cut(
    cq.Workplane("XZ", origin=(0, 0, cord_z))
    .circle(CORD_HOLE_DIA / 2)
    .extrude(ROTOR_OD, both=True)
)

# ==========================================
# 4. SPACER (One above and one below the bearing; steel speed rings also work)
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
    show_in_viewer()


if __name__ == "__main__":
    main()