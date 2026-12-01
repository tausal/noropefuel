import cadquery as cq
from pathlib import Path
from datetime import datetime

# ==========================================
# PARAMETERS (all units in mm)
# ==========================================
TOLERANCE = 0.2          # Press-fit / clearance adjustment

# Handle ergonomic profile dimensions
HANDLE_LEN = 135.0
HANDLE_BASE_OD = 27.0    # Bottom flat edge
HANDLE_POMMEL_OD = 30.0  # Lower flare (prevents slipping)
HANDLE_PALM_OD = 31.0    # Center palm swell
HANDLE_CHOKE_OD = 25.0   # Upper thumb/index pinch zone
HANDLE_TOP_OD = 28.0     # Bearing housing collar

BALLAST_CAVITY_ID = 16.0 # Hollow core for optional handle weight
PLUG_DEPTH = 10.0

# 608 Bearing dimensions
BEARING_OD = 22.0
BEARING_ID = 8.0
BEARING_W = 7.0

# Tether & Weighted Ball
CORD_HOLE_DIA = 5.0      # Fits 4mm paracord easily
BALL_OD = 46.0
BALL_CAVITY_DIA = 32.0   # Internal space for ballast weights

# ==========================================
# 1. ERGONOMIC HANDLE BODY
# ==========================================
# (radius, z-height) control points for the revolved grip contour
profile_pts = [
    (HANDLE_BASE_OD / 2, 0.0),
    (HANDLE_POMMEL_OD / 2, 14.0),
    (HANDLE_PALM_OD / 2, 58.0),
    (HANDLE_CHOKE_OD / 2, 108.0),
    (HANDLE_TOP_OD / 2, HANDLE_LEN - 10.0),
    (HANDLE_TOP_OD / 2, HANDLE_LEN),
]

handle = (
    cq.Workplane("XZ")
    .moveTo(0, 0)
    .lineTo(profile_pts[0][0], profile_pts[0][1])
    .spline(profile_pts[1:], includeCurrent=True)
    .lineTo(0, HANDLE_LEN)
    .close()
    .revolve(360, (0, 0, 0), (0, 1, 0))
)

# Gentle chamfers on top and bottom rims
handle = (
    handle
    .edges(">Z").chamfer(1.2)
    .edges("<Z").chamfer(1.2)
)

# Top pocket for 608 bearing (press-fit)
handle = (
    handle.faces(">Z").workplane()
    .hole(BEARING_OD + TOLERANCE, BEARING_W + 0.5)
)

# Bottom hollow cavity for optional handle ballast
handle = (
    handle.faces("<Z").workplane()
    .hole(BALLAST_CAVITY_ID, HANDLE_LEN - BEARING_W - 15.0)
)

# ==========================================
# 2. BOTTOM PLUG (Seals handle ballast)
# ==========================================
bottom_plug = (
    cq.Workplane("XY")
    .circle((BALLAST_CAVITY_ID - TOLERANCE) / 2)
    .extrude(PLUG_DEPTH)
    .faces("<Z").workplane()
    .circle(HANDLE_BASE_OD / 2 - 1.5)
    .extrude(3.0)
    .edges("<Z").chamfer(1.0)
)

# ==========================================
# 3. SPINNING ROTOR (Presses into 608 bearing)
# ==========================================
rotor = (
    cq.Workplane("XY")
    .circle((BEARING_ID - TOLERANCE) / 2)
    .extrude(BEARING_W + 2.0)
    .faces(">Z").workplane()
    .circle(12.0 / 2)
    .extrude(14.0)
)

rotor = (
    rotor.faces(">Z").workplane(offset=-7.0)
    .transformed(rotate=(90, 0, 0))
    .hole(CORD_HOLE_DIA)
)

# ==========================================
# 4. WEIGHTED BALL (Two-piece hollow sphere)
# ==========================================
ball_half = (
    cq.Workplane("XY")
    .sphere(BALL_OD / 2)
    .cut(cq.Workplane("XY").rect(BALL_OD, BALL_OD).extrude(-BALL_OD))
    .cut(cq.Workplane("XY").sphere(BALL_CAVITY_DIA / 2))
)

ball_half = (
    ball_half.faces(">Z").workplane()
    .hole(CORD_HOLE_DIA)
)

def show_in_viewer(handle, bottom_plug, rotor, ball_half):
    """Renders an exploded/spaced layout in ocp_vscode without altering exported STLs."""
    try:
        from ocp_vscode import show
        show(
            handle,
            bottom_plug.translate((0, 0, -25)),
            rotor.translate((0, 0, HANDLE_LEN + 15)),
            ball_half.translate((60, 0, 0)),
            names=["handle", "bottom_plug", "rotor", "ball_half"],
        )
    except Exception as exc:
        print(f"(3D viewer skipped: {exc})")

def main():
    out_dir = Path("out") / datetime.now().strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)

    cq.exporters.export(handle, str(out_dir / "ropeless_handle.step"))
    cq.exporters.export(bottom_plug, str(out_dir / "ropeless_bottom_plug.step"))
    cq.exporters.export(rotor, str(out_dir / "ropeless_rotor.step"))
    cq.exporters.export(ball_half, str(out_dir / "ropeless_ball_half.step"))

    cq.exporters.export(handle, str(out_dir / "ropeless_handle.stl"))
    cq.exporters.export(bottom_plug, str(out_dir / "ropeless_bottom_plug.stl"))
    cq.exporters.export(rotor, str(out_dir / "ropeless_rotor.stl"))
    cq.exporters.export(ball_half, str(out_dir / "ropeless_ball_half.stl"))
    
    show_in_viewer(handle, bottom_plug, rotor, ball_half)
    
    
if __name__ == "__main__":
    main()