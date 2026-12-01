import cadquery as cq
from ocp_vscode import show
from pathlib import Path
from datetime import datetime

# ==========================================
# PARAMETERS (all units in mm)
# ==========================================
TOLERANCE = 0.2          # Press-fit / clearance adjustment

# Handle dimensions
HANDLE_LEN = 135.0
HANDLE_OD = 28.0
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
# 1. HANDLE BODY
# ==========================================
# Main cylinder with ergonomic end chamfers
handle = (
    cq.Workplane("XY")
    .circle(HANDLE_OD / 2)
    .extrude(HANDLE_LEN)
    .edges().chamfer(2.0)
)

# Add subtle grip grooves along the middle section
for z in range(25, int(HANDLE_LEN - 25), 10):
    groove = (
        cq.Workplane("XY")
        .workplane(offset=z)
        .circle(HANDLE_OD / 2 + 1)
        .circle(HANDLE_OD / 2 - 0.8)
        .extrude(2.0)
    )
    handle = handle.cut(groove)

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
    .circle(HANDLE_OD / 2 - 2.0)
    .extrude(3.0)
    .edges("<Z").chamfer(1.0)
)

# ==========================================
# 3. SPINNING ROTOR (Presses into 608 bearing)
# ==========================================
# Shaft fits inside the 8mm bearing bore; flange sits above it with a cord eyelet
rotor = (
    cq.Workplane("XY")
    .circle((BEARING_ID - TOLERANCE) / 2)
    .extrude(BEARING_W + 2.0)
    .faces(">Z").workplane()
    .circle(12.0 / 2)
    .extrude(14.0)
)

# Cross-hole through the top of the rotor to tie the paracord
rotor = (
    rotor.faces(">Z").workplane(offset=-7.0)
    .transformed(rotate=(90, 0, 0))
    .hole(CORD_HOLE_DIA)
)

# ==========================================
# 4. WEIGHTED BALL (Two-piece hollow sphere)
# ==========================================
# Print two halves, fill with steel BBs/nuts, tie paracord inside, and glue shut
ball_half = (
    cq.Workplane("XY")
    .sphere(BALL_OD / 2)
    .cut(cq.Workplane("XY").rect(BALL_OD, BALL_OD).extrude(-BALL_OD))
    .cut(cq.Workplane("XY").sphere(BALL_CAVITY_DIA / 2))
)

# Alignment lip on the mating face + paracord pass-through hole at the pole
ball_half = (
    ball_half.faces(">Z").workplane()
    .hole(CORD_HOLE_DIA)
)

def show_in_viewer(handle, bottom_plug, rotor, ball_half):
    """Attempts to render the assembly in the ocp_vscode viewer if active."""
    try:
        from ocp_vscode import show
        show(handle, bottom_plug, rotor, ball_half, names=["handle", "bottom_plug", "rotor", "ball_half"])
    except Exception as exc:
        print(f"(3D viewer skipped: {exc})")

def main():
    out_dir = Path("out") / datetime.now().strftime("%Y%m%d-%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)

    # ==========================================
    # EXPORT TO STL
    # ==========================================
    cq.exporters.export(handle, str(out_dir / "ropeless_handle.stl"))
    cq.exporters.export(bottom_plug, str(out_dir / "ropeless_bottom_plug.stl"))
    cq.exporters.export(rotor, str(out_dir / "ropeless_rotor.stl"))
    cq.exporters.export(ball_half, str(out_dir /"ropeless_ball_half.stl"))
    
    show_in_viewer(handle, bottom_plug, rotor, ball_half)
    
    
if __name__ == "__main__":
    main()