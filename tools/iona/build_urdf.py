#!/usr/bin/env python3
"""Generate assets/iona/iona.urdf.

IONA = Fetch Freight100 base + custom aluminium lift torso + two Kinova Gen3 7-DoF
arms with Robotiq 2F-85 grippers + Dynamixel pan/tilt neck + RealSense D435 cameras.

Official parts (Freight base, Gen3 arms, Robotiq gripper) come from the public
fetch_description / ros_kortex packages, copied unchanged into assets/iona/.
Everything custom (torso, neck, mounts, cameras) is built from primitives using the
parameters below. Edit a number, re-run, reload the page.
"""
import re, math, pathlib
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[2]
KORTEX = ROOT / "assets/iona/kortex"
SRC_ARM = pathlib.Path(
    "/private/tmp/claude-501/s/399361562898/scratchpad/src/kortex/repo/kortex_description/arms/gen3/7dof/urdf")

# ---- custom-hardware parameters (metres) -- estimates, correct them as needed ----
P = dict(
    mount_x=-0.0869, mount_z=0.3774,   # where Fetch's own torso attaches on the base top
    col_y=0.12,                        # columns sit on the 3rd screw column from each side
    col_h=1.50,                        # column height above the base
    col_w=0.04, col_d=0.08,            # extrusion cross-section (y, x)
    diamond_side=0.28,                 # side length of the rhombus
    bar_w=0.04, bar_t=0.02,            # aluminium bar width / thickness
    carriage_x=0.075,                  # how far the diamond plane sits in front of the columns
    travel=0.72,                       # lift travel (m): capped so the diamond stays on the 1.5 m columns
    diamond_center_z0=0.60,            # diamond centre above the deck at the bottom stop (clears the foot frame)
    neck_cam_above_chest=0.375,        # neck camera height above the chest camera
)

def f(v): return f"{v:.5g}"

def box(name, size, xyz, rgba, rpy="0 0 0"):
    return (f'<visual><origin xyz="{xyz}" rpy="{rpy}"/><geometry><box size="{size}"/></geometry>'
            f'<material name="{name}"><color rgba="{rgba}"/></material></visual>')

def cyl(name, r, l, xyz, rgba, rpy="0 0 0"):
    return (f'<visual><origin xyz="{xyz}" rpy="{rpy}"/><geometry><cylinder radius="{r}" length="{l}"/></geometry>'
            f'<material name="{name}"><color rgba="{rgba}"/></material></visual>')

def tslot(prefix, w, d, h, z0=0.0):
    """Aluminium T-slot extrusion look: solid core + dark slot channels on every face (w = y-width, d = x-depth)."""
    v = [box("alu", f"{d} {w} {h}", f"0 0 {f(z0 + h/2)}", ALU)]
    sw, e = 0.0085, 0.0006                   # slot opening width, how far the dark channel sits proud
    nslot = lambda L: 2 if L > 0.06 else 1
    for sg in (1, -1):                        # faces with normal +-x (width w)
        n = nslot(w)
        for k in range(n):
            cy = (0 if n == 1 else (-1 if k == 0 else 1) * w * 0.25)
            v.append(box("slot", f"{e*2} {sw} {h}", f"{f(sg*d/2)} {f(cy)} {f(z0 + h/2)}", SLOT))
    for sg in (1, -1):                        # faces with normal +-y (width d)
        n = nslot(d)
        for k in range(n):
            cx = (0 if n == 1 else (-1 if k == 0 else 1) * d * 0.25)
            v.append(box("slot", f"{sw} {e*2} {h}", f"{f(cx)} {f(sg*w/2)} {f(z0 + h/2)}", SLOT))
    return v

def bolt(x, y, z, axis="x", r=0.0065, l=0.006):
    rpy = {"x": "0 1.5708 0", "y": "1.5708 0 0", "z": "0 0 0"}[axis]
    return cyl("bolt", r, l, f"{x} {y} {z}", "0.05 0.05 0.06 1", rpy)

def link(name, *visuals):
    return f'<link name="{name}">' + "".join(visuals) + "</link>"

def joint(name, typ, parent, child, xyz="0 0 0", rpy="0 0 0", axis=None, lim=None):
    s = f'<joint name="{name}" type="{typ}"><origin xyz="{xyz}" rpy="{rpy}"/><parent link="{parent}"/><child link="{child}"/>'
    if axis: s += f'<axis xyz="{axis}"/>'
    if lim: s += f'<limit lower="{lim[0]}" upper="{lim[1]}" effort="100" velocity="1.0"/>'
    return s + "</joint>"

ALU = "0.78 0.79 0.80 1"; ALU_D = "0.62 0.63 0.65 1"; BLACK = "0.08 0.08 0.09 1"; BLUE = "0.17 0.22 0.62 1"
CAM = "0.72 0.74 0.76 1"; SLOT = "0.07 0.07 0.08 1"

def d435(prefix, parent, xyz, rpy="0 0 0"):
    """Intel RealSense D435 (90 x 25 x 25 mm): stadium-shaped brushed-aluminium shell with rounded ends and
    top vent slots, black front glass, left IR imager, larger IR projector, right IR imager, RGB sensor."""
    X = "0 1.5708 0"; GL = "0.02 0.022 0.028 1"
    vis = [box("alu_d", "0.0215 0.065 0.025", "-0.0017 0 0", ALU_D)]
    for sg in (1, -1):
        vis.append(cyl("alu_d", 0.0125, 0.0215, f"-0.0017 {sg*0.0325} 0", ALU_D, X))
        vis.append(cyl("glass", 0.0108, 0.0034, f"0.0108 {sg*0.0312} 0", GL, X))
    vis.append(box("glass", "0.0034 0.0624 0.0216", "0.0108 0 0", GL))
    for k in range(18):                              # vent slots on the top face
        vis.append(box("slot", "0.011 0.0016 0.0008", f"-0.0035 {-0.034 + k*0.004} 0.0125", SLOT))
    vis += [box("plate", "0.0026 0.0060 0.0068", "-0.0148 0 0", BLACK),                    # USB-C on the rear
            cyl("bolt", 0.0035, 0.0012, "-0.0128 0.025 0", "0.05 0.05 0.06 1", X)]          # tripod thread
    # (y, housing radius, lens radius, lens colour): left imager, projector, right imager, RGB
    for y, hr, lr, col in ((-0.0325, 0.0058, 0.0034, "0.05 0.06 0.12 1"), (-0.0075, 0.0088, 0.0052, "0.04 0.10 0.09 1"),
                           (0.0175, 0.0058, 0.0034, "0.05 0.06 0.12 1"), (0.0325, 0.0050, 0.0030, "0.10 0.08 0.22 1")):
        vis.append(cyl("slot", hr, 0.0022, f"0.0130 {y} 0", "0.02 0.02 0.025 1", X))
        vis.append(cyl("plate", lr + 0.0007, 0.0006, f"0.0143 {y} 0", "0.28 0.29 0.31 1", X))
        vis.append(cyl("lens", lr, 0.0010, f"0.0147 {y} 0", col, X))
    return [link(f"{prefix}_link", *vis), joint(f"{prefix}_joint", "fixed", parent, f"{prefix}_link", xyz, rpy)]

def arm(prefix, vision, parent, xyz, rpy):
    """Gen3 7-DoF (official URDF V12) with names prefixed; plus Robotiq 2F-85."""
    fn = "GEN3-7DOF-VISION_ARM_URDF_V12.urdf" if vision else "GEN3-7DOF-NOVISION_FOR_URDF_ARM_V12.urdf"
    tree = ET.parse(SRC_ARM / fn).getroot()
    out = []
    names = {l.get("name") for l in tree.findall("link")}
    keep_links = [l for l in tree.findall("link") if not l.get("name").startswith("camera_")]
    for l in keep_links:
        l.set("name", prefix + l.get("name"))
        for tag in ("inertial", "collision"):
            for e in l.findall(tag): l.remove(e)
        for m in l.iter("mesh"):
            m.set("filename", m.get("filename").replace(".STL", ".glb"))
        out.append(ET.tostring(l, encoding="unicode"))
    for j in tree.findall("joint"):
        if j.find("child").get("link").startswith("camera_") or j.find("child").get("link").startswith("depth") :
            continue
        if j.find("child").get("link") in ("camera_link", "camera_depth_frame", "camera_color_frame"):
            continue
        j.set("name", prefix + j.get("name"))
        for t in ("parent", "child"):
            e = j.find(t); e.set("link", prefix + e.get("link"))
        for e in j.findall("limit"):
            if "effort" not in e.attrib: e.set("effort", "40")
            e.attrib.setdefault("velocity", "1.0")
        out.append(ET.tostring(j, encoding="unicode"))
    out.append(joint(f"{prefix}mount", "fixed", parent, f"{prefix}base_link", xyz, rpy))
    # ---- Robotiq 2F-85 (from robotiq_arg2f_85_model_macro.xacro, expanded) ----
    g = prefix; eff = f"{prefix}end_effector_link"
    GR = "package://kortex_description/grippers/robotiq_2f_85/meshes"
    def mesh(m, rgba, scale=True):
        sc = ' scale="0.001 0.001 0.001"' if scale else ""
        return (f'<visual><origin xyz="0 0 0" rpy="0 0 0"/><geometry><mesh filename="{GR}/{m}"{sc}/></geometry>'
                f'<material name=""><color rgba="{rgba}"/></material></visual>')
    out.append(joint(f"{g}gripper_base_joint", "fixed", eff, f"{g}robotiq_arg2f_base_link", rpy="0 0 1.57"))
    out.append(link(f"{g}robotiq_arg2f_base_link", mesh("collision/robotiq_arg2f_base_link.stl", "0.1 0.1 0.1 1", False)))
    out.append(link(f"{g}tool_frame"))
    out.append(joint(f"{g}tool_frame_joint", "fixed", eff, f"{g}tool_frame", xyz="0 0 0.120"))
    for side, refl in (("left", 1.0), ("right", -1.0)):
        p = f"{g}{side}_"
        out.append(link(p + "outer_knuckle", mesh("visual/robotiq_arg2f_85_outer_knuckle.dae", "0.79 0.82 0.93 1")))
        out.append(link(p + "outer_finger", mesh("visual/robotiq_arg2f_85_outer_finger.dae", "0.1 0.1 0.1 1")))
        out.append(link(p + "inner_knuckle", mesh("visual/robotiq_arg2f_85_inner_knuckle.dae", "0.1 0.1 0.1 1")))
        out.append(link(p + "inner_finger", mesh("visual/robotiq_arg2f_85_inner_finger.dae", "0.1 0.1 0.1 1")))
        out.append(link(p + "inner_finger_pad", box("pad", "0.022 0.00635 0.0375", "0 0 0", "0.9 0.9 0.9 1")))
        out.append(joint(p + "outer_finger_joint", "fixed", p + "outer_knuckle", p + "outer_finger", "0 0.0315 -0.0041"))
        out.append(f'<joint name="{p}inner_knuckle_joint" type="revolute"><origin xyz="0 {f(refl*-0.0127)} 0.06142" rpy="0 0 {f((1+refl)*math.pi/2)}"/>'
                   f'<parent link="{g}robotiq_arg2f_base_link"/><child link="{p}inner_knuckle"/><axis xyz="1 0 0"/>'
                   f'<limit lower="0" upper="0.8757" velocity="2" effort="1000"/><mimic joint="{g}finger_joint" multiplier="1" offset="0"/></joint>')
        out.append(f'<joint name="{p}inner_finger_joint" type="revolute"><origin xyz="0 0.0061 0.0471" rpy="0 0 0"/>'
                   f'<parent link="{p}outer_finger"/><child link="{p}inner_finger"/><axis xyz="1 0 0"/>'
                   f'<limit lower="-0.8757" upper="0.8757" velocity="2" effort="1000"/><mimic joint="{g}finger_joint" multiplier="-1" offset="0"/></joint>')
        out.append(joint(p + "inner_finger_pad_joint", "fixed", p + "inner_finger", p + "inner_finger_pad", "0 -0.0220203 0.03242"))
    out.append(f'<joint name="{g}finger_joint" type="revolute"><origin xyz="0 -0.0306011 0.054904" rpy="0 0 {f(math.pi)}"/>'
               f'<parent link="{g}robotiq_arg2f_base_link"/><child link="{g}left_outer_knuckle"/><axis xyz="1 0 0"/>'
               f'<limit lower="0" upper="0.8" velocity="2" effort="1000"/></joint>')
    out.append(f'<joint name="{g}right_outer_knuckle_joint" type="revolute"><origin xyz="0 0.0306011 0.054904" rpy="0 0 0"/>'
               f'<parent link="{g}robotiq_arg2f_base_link"/><child link="{g}right_outer_knuckle"/><axis xyz="1 0 0"/>'
               f'<limit lower="0" upper="0.81" velocity="2" effort="1000"/><mimic joint="{g}finger_joint" multiplier="1" offset="0"/></joint>')
    return out


def tbar(c, L, w=0.04, axis="x", phi=0.0):
    """T-slot bar visuals. axis 'x': along x, tilted about y by phi (local frame rotated). axis 'y': along y."""
    e = 0.0006; sw = 0.0085; cph, sph = math.cos(phi), math.sin(phi)
    def tr(a, b, cc): return (c[0] + a*cph + cc*sph, c[1] + b, c[2] - a*sph + cc*cph)
    def at(a, b, cc, size, name, rgba):
        x, y, z = tr(a, b, cc); return box(name, size, f"{f(x)} {f(y)} {f(z)}", rgba, rpy=f"0 {f(phi)} 0")
    if axis == "x":
        v = [at(0, 0, 0, f"{L} {w} {w}", "alu", ALU)]
        v.append(at(0, 0, w/2, f"{L*0.97:.4f} {sw} {2*e}", "slot", SLOT))
        v += [at(0, sg*w/2, 0, f"{L*0.97:.4f} {2*e} {sw}", "slot", SLOT) for sg in (1, -1)]
        v.append(at(0, 0, -w/2, f"{L*0.97:.4f} {sw} {2*e}", "slot", SLOT))
    else:
        v = [box("alu", f"{w} {L} {w}", f"{c[0]} {c[1]} {c[2]}", ALU),
             box("slot", f"{sw} {L*0.97:.4f} {2*e}", f"{c[0]} {c[1]} {f(c[2]+w/2)}", SLOT)]
        v += [box("slot", f"{2*e} {L*0.97:.4f} {sw}", f"{f(c[0]+sg*w/2)} {c[1]} {c[2]}", SLOT) for sg in (1, -1)]
    return v

def foot(s):
    """T-slot foot frame on the deck: two rails, front crossbar, slanted braces, electronics board, camera plate."""
    cy = s["col_y"]; v = []; bv = []
    for sg in (1, -1):
        v += tbar((0.11, sg*cy, 0.02), 0.34)                         # rails under the towers, running forward
        # slanted brace from the front of the rail up to the tower face
        F = (0.26, 0.04); T = (0.04, 0.26)      # equal legs (0.22 m): a 45-45-90 triangle
        dx, dz = T[0] - F[0], T[1] - F[1]; L = math.hypot(dx, dz)
        v += tbar(((F[0] + T[0]) / 2, sg*cy, (F[1] + T[1]) / 2), L, 0.035, "x", math.atan2(-dz, dx))
        v.append(box("bracket", "0.05 0.05 0.05", f"0.26 {f(sg*(cy+0.02))} 0.03", BLACK))   # black front corner blocks
    v += tbar((0.26, 0, 0.02), 2*cy + 0.04, 0.04, "y")                # front crossbar
    # electronics board: horizontal, on standoffs in the cavity between the deck, the towers and the slanted braces
    ctr = (0.150, 0.0, 0.058)          # board centre (x forward, z up); the rails' top face is at z = 0.04
    def onb(n, b, u, size, name, rgba):
        """n = height above the board centre line, b = sideways, u = along x; size is given as (thickness, width, length)."""
        t_, w_, l_ = (float(x) for x in size.split())
        return box(name, f"{l_:.4f} {w_:.4f} {t_:.4f}", f"{f(ctr[0] + u*0.55)} {f(b)} {f(ctr[2] + n)}", rgba)
    for sx in (-0.07, 0.07):                                            # four standoffs
        for sy in (-0.06, 0.06):
            bv.append(cyl("bolt", 0.004, 0.012, f"{f(ctr[0] + sx)} {sy} 0.046", "0.7 0.7 0.72 1"))
    bv.append(onb(-0.004, 0, 0, "0.004 0.17 0.30", "alu", ALU))        # backing plate
    bv.append(onb(0.002, 0, 0, "0.003 0.15 0.29", "board", "0.04 0.05 0.05 1"))
    import random; rnd = random.Random(7)
    for i in range(9):                                                  # green screw terminals
        bv.append(onb(0.0105, -0.055 + (i % 3) * 0.04, -0.12 + (i // 3) * 0.12, "0.015 0.012 0.03", "term", "0.12 0.62 0.28 1"))
    for i in range(8):                                                  # black ICs / connectors
        bv.append(onb(0.007, rnd.uniform(-0.055, 0.055), rnd.uniform(-0.13, 0.13), f"0.008 {rnd.choice([0.014, 0.02, 0.03])} {rnd.choice([0.02, 0.03])}", "ic", "0.02 0.02 0.025 1"))
    for i, col in enumerate(("0.85 0.12 0.12 1", "0.12 0.3 0.85 1", "0.9 0.75 0.1 1", "0.12 0.3 0.85 1")):
        bv.append(onb(0.009, -0.045 + i * 0.03, 0.10, "0.012 0.016 0.02", "wire", col))
    bv.append(onb(0.007, 0.05, -0.05, "0.014 0.03 0.07", "pcb", "0.1 0.22 0.55 1"))   # blue motor-driver-style board
    # fixed camera plate across the towers, below the diamond's lowest position
    v.append(box("alu", f"0.012 {2*cy - 0.04:.3f} 0.11", "0.046 0 0.32", ALU_D))
    return v, bv

def build():
    s = P
    out = ['<?xml version="1.0"?>', '<robot name="iona">']
    # ---- Freight100 base (official fetch_description/freight.urdf) ----
    FM = "package://fetch_description/meshes"
    def fmesh(m, rgba, xyz="0 0 0", rpy="0 0 0"):
        return (f'<visual><origin xyz="{xyz}" rpy="{rpy}"/><geometry><mesh filename="{FM}/{m}"/></geometry>'
                f'<material name=""><color rgba="{rgba}"/></material></visual>')
    out += [link("base_link", fmesh("base_link.dae", "0.356 0.361 0.376 1")),
            link("r_wheel_link", fmesh("r_wheel_link.STL", "0.086 0.506 0.767 1")),
            link("l_wheel_link", fmesh("l_wheel_link.STL", "0.086 0.506 0.767 1")),
            link("estop_link", fmesh("estop_link.STL", "0.8 0.0 0.0 1")),
            link("laser_link", fmesh("laser_link.STL", "0.792 0.82 0.933 1")),
            joint("r_wheel_joint", "continuous", "base_link", "r_wheel_link", "0.0012914 -0.18738 0.055325", axis="0 1 0"),
            joint("l_wheel_joint", "continuous", "base_link", "l_wheel_link", "0.0012914 0.18738 0.055325", axis="0 1 0"),
            joint("estop_joint", "fixed", "base_link", "estop_link", "-0.12465 0.23892 0.31127", "1.5708 0 0"),
            joint("laser_joint", "fixed", "base_link", "laser_link", "0.235 0 0.2878", "3.14159265359 0 0")]
    # ---- columns + lift ----
    out.append(link("torso_frame"))
    out.append(joint("torso_frame_joint", "fixed", "base_link", "torso_frame", f"{s['mount_x']} 0 {s['mount_z']}"))
    fv, bv = foot(s)
    out.append(link("foot", *fv)); out.append(joint("foot_joint", "fixed", "torso_frame", "foot"))
    out.append(link("electronics_board", *bv)); out.append(joint("board_joint", "fixed", "torso_frame", "electronics_board"))
    out += d435("base_cam", "torso_frame", "0.0665 0 0.32")             # D435i on the base, facing forward
    for side, sg in (("l", 1), ("r", -1)):
        out.append(link(f"column_{side}", *tslot(side, s['col_w'], s['col_d'], s['col_h']),
                        box("alu", f"{s['col_d']+0.012} {s['col_w']+0.012} 0.012", "0 0 0.006", ALU_D),
                        box("alu", f"{s['col_d']+0.012} {s['col_w']+0.012} 0.012", f"0 0 {f(s['col_h']-0.006)}", ALU_D)))
        out.append(joint(f"column_{side}_joint", "fixed", "torso_frame", f"column_{side}", f"0 {f(sg*s['col_y'])} 0"))
    # ---- diamond carriage (prismatic) ----
    d = s["diamond_side"]; h = d / math.sqrt(2)          # half-diagonal
    vis = []
    for i, (cy, cz, ang) in enumerate([(h/2, h/2, -45), (-h/2, h/2, 45), (h/2, -h/2, 45), (-h/2, -h/2, -45)]):
        r = f"{f(math.radians(ang))} 0 0"
        vis.append(box("alu_d", f"{s['bar_t']} {d:.4f} {s['bar_w']}", f"0 {f(cy)} {f(cz)}", ALU_D, rpy=r))
        # T-slot channel running along the bar's front face
        vis.append(box("slot", f"0.0008 {d*0.82:.4f} 0.009", f"{s['bar_t']/2} {f(cy)} {f(cz)}", SLOT, rpy=r))
    for sy, sz in ((1, 0), (-1, 0), (0, 1), (0, -1)):      # round pivot discs at the four vertices
        vis.append(cyl("alu", 0.026, 0.030, f"0.0 {f(sy*h)} {f(sz*h)}", ALU, "0 1.5708 0"))
        vis.append(bolt(0.0165, sy*h, sz*h, "x", 0.0085, 0.006))
    for sy, sz in ((1, 1), (-1, 1), (1, -1), (-1, -1)):    # bolts near the middle of each bar
        vis.append(bolt(0.011, sy*h/2*1.0, sz*h/2*1.0, "x", 0.0045, 0.004))
    vis.append(box("alu", f"0.03 0.07 {f(d*0.9)}", f"{-s['carriage_x']+0.02} 0 0", ALU))
    vis.append(box("slot", "0.001 0.012 %s" % f(d*0.88), f"{-s['carriage_x']+0.0355} 0.015 0", SLOT))
    vis.append(box("slot", "0.001 0.012 %s" % f(d*0.88), f"{-s['carriage_x']+0.0355} -0.015 0", SLOT))
    out.append(link("carriage", *vis))
    z0 = s["diamond_center_z0"]
    out.append(joint("torso_lift_joint", "prismatic", "torso_frame", "carriage",
                     f"{s['carriage_x']} 0 {z0}", axis="0 0 1", lim=(0, s["travel"])))
    # lead screw (cosmetic; the screw is fixed, carriage rides on it)
    out.append(link("lead_screw", cyl("steel", 0.011, s['col_h']*0.95, f"0 0 {f(s['col_h']*0.475)}", "0.55 0.56 0.58 1"),
                    *[cyl("thread", 0.0125, 0.003, f"0 0 {f(0.05 + k*0.03)}", "0.35 0.36 0.38 1") for k in range(int(s['col_h']*0.95/0.03) - 2)]))
    out.append(joint("lead_screw_joint", "fixed", "torso_frame", "lead_screw", f"{-0.0} 0 0"))
    # chest camera at the diamond centre, facing +x
    out += d435("chest_cam", "carriage", "0.025 0 0")
    # ---- arms on the upper left / right sloped edges, base axis normal to the edge ----
    off = 0.03
    for pre, vision, sg in (("left_", False, 1), ("right_", True, -1)):
        ang = -sg * math.pi / 4          # tilt outward 45deg about x
        nrm = (0, -math.sin(ang), math.cos(ang))
        px = 0.012; py = sg * h / 2 + nrm[1] * off; pz = h / 2 + nrm[2] * off
        # mounting plate
        out.append(link(f"{pre}mount_plate", cyl("plate", 0.085, 0.012, "0 0 0.006", BLACK),
                        *[bolt(0.068*math.cos(a), 0.068*math.sin(a), 0.0125, "z", 0.005, 0.004) for a in [k*math.pi/3 for k in range(6)]]))
        out.append(joint(f"{pre}mount_plate_joint", "fixed", "carriage", f"{pre}mount_plate",
                         f"{px} {f(py - nrm[1]*0.0)} {f(pz - nrm[2]*0.0)}", f"{f(ang)} 0 0"))
        out += arm(pre, vision, f"{pre}mount_plate", "0 0 0.012", "0 0 0")
    # D435 replaces the left arm's wrist camera module, mounted on the bracelet side
    out += d435("left_wrist_cam", "left_end_effector_link", "0 0.058 -0.02", "0 0 1.5708")
    # ---- neck: mast + Dynamixel pan/tilt + D435 ----
    top = h + 0.02; cam_h = s["neck_cam_above_chest"]; pan_z = cam_h - 0.075
    out.append(link("neck_mast", box("mast", "0.03 0.03 %s" % f(pan_z - top), f"0 0 {f((pan_z-top)/2)}", ALU)))
    out.append(joint("neck_mast_joint", "fixed", "carriage", "neck_mast", f"0.0 0 {f(top)}"))
    out.append(link("neck_pan_link", box("dxl1", "0.036 0.046 0.034", "0 0 0.017", "0.13 0.13 0.15 1"),
                    box("brk", "0.03 0.075 0.006", "0 0 0.045", ALU)))
    out.append(joint("neck_pan_joint", "revolute", "neck_mast", "neck_pan_link", f"0 0 {f(pan_z-top)}",
                     axis="0 0 1", lim=(-1.57, 1.57)))
    out.append(link("neck_tilt_link", box("dxl2", "0.046 0.036 0.034", "0 0 0", "0.13 0.13 0.15 1"),
                    box("bracket", "0.012 0.06 0.045", "0.028 0 0.012", ALU)))
    out.append(joint("neck_tilt_joint", "revolute", "neck_pan_link", "neck_tilt_link", "0 0 0.07",
                     axis="0 1 0", lim=(-0.7, 0.9)))
    out += d435("neck_cam", "neck_tilt_link", "0.042 0 0.012")
    out.append("</robot>")
    return "\n".join(out)

if __name__ == "__main__":
    xml = build()
    ET.fromstring(xml)  # well-formedness check
    (ROOT / "assets/iona/iona.urdf").write_text(xml)
    n = len(re.findall(r"<joint ", xml)); print(f"wrote assets/iona/iona.urdf ({len(xml)//1024} KB, {n} joints)")
