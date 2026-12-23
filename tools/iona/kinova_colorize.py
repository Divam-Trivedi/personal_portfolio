#!/usr/bin/env python3
"""Turn the single-colour Kinova Gen3 link STLs into textured GLBs.

The official STLs have no colour. On the real arm each actuator interface is a blue
collar with KINOVA lettering and a dark end face; the links between are white. This script
detects those collars geometrically (flat end face + a step ~30 mm behind it), splits each
mesh into white / dark / blue(+text texture) primitives, and writes a GLB per link.
Source STLs: Kinova ros_kortex (BSD), assets/iona/kortex/arms/gen3/7dof/meshes/.
"""
import sys, io, json, struct, pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[2]
MESH = ROOT / "assets/iona/kortex/arms/gen3/7dof/meshes"
LINKS = ["base_link", "shoulder_link", "half_arm_1_link", "half_arm_2_link", "forearm_link",
         "spherical_wrist_1_link", "spherical_wrist_2_link", "bracelet_with_vision_link", "bracelet_no_vision_link"]
BLUE = (30, 52, 150)

def load_stl(p):
    d = p.read_bytes(); n = struct.unpack("<I", d[80:84])[0]
    a = np.frombuffer(d[84:84 + 50 * n], dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")]))
    return a["v"].reshape(-1, 3, 3).astype(np.float64)

def caps(t, nn, area, c):
    out = []
    for ax in range(3):
        for s in (1, -1):
            m = nn[:, ax] * s > 0.995
            if not m.any(): continue
            off = np.round(c[m, ax], 3)
            for o in np.unique(off):
                sel = np.zeros(len(t), bool); sel[np.where(m)[0][off == o]] = True
                A = area[sel].sum()
                if A > 0.0025:
                    pts = t[sel].reshape(-1, 3); oth = [k for k in range(3) if k != ax]
                    cen = pts[:, oth].mean(0); r = np.linalg.norm(pts[:, oth] - cen, axis=1).max()
                    out.append(dict(ax=ax, s=s, o=float(o), sel=sel, cen=cen, r=float(r), oth=oth))
    return out

def classify(name, t):
    a = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); area = np.linalg.norm(a, axis=1) / 2
    nn = a / (2 * area[:, None] + 1e-12); c = t.mean(1)
    lab = np.zeros(len(t), int)          # 0 white, 1 dark, 2 blue
    slabs = []                           # (axis, centre(2), lo, hi) for UVs
    if name == "base_link":
        cyl = (c[:, 0] > -0.04) & (np.abs(nn[:, 2]) < 0.6)
        lab[cyl] = 2; slabs.append((2, np.array([0.0, 0.0]), 0.0, 0.154, 2))
        lab[(c[:, 0] <= -0.04)] = 1
        lab[(nn[:, 2] < -0.99)] = 1
        return lab, slabs, nn
    cs = caps(t, nn, area, c)
    for A in cs:
        for B in cs:
            if A is B or A["ax"] != B["ax"] or A["s"] != -B["s"]: continue
            d = (A["o"] - B["o"]) * A["s"]                     # A outer face, B is the step behind it
            if 0.024 < d < 0.040 and np.linalg.norm(A["cen"] - B["cen"]) < 0.01 and A["r"] > 0.028:
                ax = A["ax"]; lo, hi = sorted((A["o"] - A["s"] * 0.021, A["o"]))
                ra = np.linalg.norm(t[:, :, A["oth"]] - A["cen"], axis=2)             # per-vertex radius about the axis
                za = t[:, :, ax]
                wall = (np.abs(nn[:, ax]) < 0.5) & (za > lo - 2e-4).all(1) & (za < hi + 2e-4).all(1) \
                    & (ra > A["r"] * 0.93).all(1) & (ra < A["r"] * 1.1).all(1)
                lab[wall] = 2; lab[A["sel"]] = 1
                slabs.append((ax, A["cen"], lo, hi, A["oth"]))
    # tool-end flange of the bracelet: dark
    if name.startswith("bracelet"):
        lab[(nn[:, 2] < -0.99) & (c[:, 2] < -0.055)] = 1
    return lab, slabs, nn

def smooth_normals(t, fn, area):
    key = np.round(t.reshape(-1, 3), 5)
    _, inv = np.unique(key, axis=0, return_inverse=True)
    acc = np.zeros((inv.max() + 1, 3))
    np.add.at(acc, inv, np.repeat(fn * area[:, None], 3, axis=0))
    avg = acc[inv]; avg /= np.linalg.norm(avg, axis=1, keepdims=True) + 1e-12
    f3 = np.repeat(fn, 3, axis=0)
    ok = (avg * f3).sum(1) > np.cos(np.radians(32))
    return np.where(ok[:, None], avg, f3).reshape(-1, 3, 3)

def texture():
    W, H = 2048, 128
    im = Image.new("RGB", (W, H), BLUE); d = ImageDraw.Draw(im)
    try: font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 70, index=1)
    except Exception: font = ImageFont.load_default()
    txt = "K I N O V A"
    for cx in (W * 0.25, W * 0.75):
        bb = d.textbbox((0, 0), txt, font=font)
        d.text((cx - (bb[2] - bb[0]) / 2, H / 2 - (bb[3] + bb[1]) / 2), txt, font=font, fill=(222, 228, 245))
    b = io.BytesIO(); im.save(b, "PNG"); return b.getvalue()

def uv_for(tris, slabs_of_tri):
    uv = np.zeros((len(tris), 3, 2))
    for i, (ax, cen, lo, hi, oth) in enumerate(slabs_of_tri):
        p = tris[i]; o = oth if not isinstance(oth, int) else [k for k in range(3) if k != ax]
        ang = np.arctan2(p[:, o[1]] - cen[1], p[:, o[0]] - cen[0]) / (2 * np.pi)
        if ang.max() - ang.min() > 0.5: ang = np.where(ang < 0, ang + 1, ang)
        uv[i, :, 0] = ang
        uv[i, :, 1] = 1 - (p[:, ax] - lo) / (hi - lo)
    return uv

def pack(prims, png):
    bin_ = bytearray(); views = []; acc = []; meshp = []; mats = []

    def add(data, target=None):
        while len(bin_) % 4: bin_.append(0)
        views.append(dict(buffer=0, byteOffset=len(bin_), byteLength=len(data), **({"target": target} if target else {})))
        bin_.extend(data); return len(views) - 1

    for P in prims:
        v, n, uv, idx = P["pos"], P["nrm"], P.get("uv"), P["idx"]
        a_pos = len(acc); acc.append(dict(bufferView=add(v.astype("<f4").tobytes(), 34962), componentType=5126, count=len(v), type="VEC3",
                                          min=v.min(0).tolist(), max=v.max(0).tolist()))
        a_n = len(acc); acc.append(dict(bufferView=add(n.astype("<f4").tobytes(), 34962), componentType=5126, count=len(n), type="VEC3"))
        attrs = {"POSITION": a_pos, "NORMAL": a_n}
        if uv is not None:
            attrs["TEXCOORD_0"] = len(acc); acc.append(dict(bufferView=add(uv.astype("<f4").tobytes(), 34962), componentType=5126, count=len(uv), type="VEC2"))
        a_i = len(acc); acc.append(dict(bufferView=add(idx.astype("<u4").tobytes(), 34963), componentType=5125, count=len(idx), type="SCALAR"))
        meshp.append(dict(attributes=attrs, indices=a_i, material=len(mats)))
        mats.append(P["mat"])
    gl = dict(asset=dict(version="2.0", generator="iona/kinova_colorize.py"), scene=0, scenes=[dict(nodes=[0])], nodes=[dict(mesh=0)],
              meshes=[dict(primitives=meshp)], materials=mats, accessors=acc, bufferViews=views, buffers=[dict(byteLength=0)])
    if png:
        gl["images"] = [dict(bufferView=add(png), mimeType="image/png")]
        gl["samplers"] = [dict(magFilter=9729, minFilter=9987, wrapS=10497, wrapT=33071)]
        gl["textures"] = [dict(source=0, sampler=0)]
    gl["buffers"][0]["byteLength"] = len(bin_)
    j = json.dumps(gl, separators=(",", ":")).encode()
    while len(j) % 4: j += b" "
    while len(bin_) % 4: bin_.append(0)
    return struct.pack("<4sII", b"glTF", 2, 12 + 8 + len(j) + 8 + len(bin_)) + struct.pack("<I4s", len(j), b"JSON") + j + struct.pack("<I4s", len(bin_), b"BIN\0") + bytes(bin_)

def index(pos, nrm, uv=None):
    cols = [pos.reshape(-1, 3), nrm.reshape(-1, 3)] + ([uv.reshape(-1, 2)] if uv is not None else [])
    key = np.round(np.concatenate(cols, axis=1), 5)
    u, first, inv = np.unique(key, axis=0, return_index=True, return_inverse=True)
    nrm = nrm / (np.linalg.norm(nrm, axis=-1, keepdims=True) + 1e-12)
    return (pos.reshape(-1, 3)[first], nrm.reshape(-1, 3)[first], None if uv is None else uv.reshape(-1, 2)[first], inv.astype(np.uint32))

MATS = {0: dict(name="white", pbrMetallicRoughness=dict(baseColorFactor=[0.93, 0.93, 0.94, 1], metallicFactor=0.05, roughnessFactor=0.42)),
        1: dict(name="dark", pbrMetallicRoughness=dict(baseColorFactor=[0.08, 0.08, 0.09, 1], metallicFactor=0.35, roughnessFactor=0.5)),
        2: dict(name="blue", pbrMetallicRoughness=dict(baseColorTexture=dict(index=0), metallicFactor=0.15, roughnessFactor=0.38))}

def main(only=None):
    png = texture()
    for name in LINKS:
        if only and name not in only: continue
        t = load_stl(MESH / f"{name}.STL")
        t = t[np.linalg.norm(np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]), axis=1) > 2e-9]   # drop degenerate triangles
        lab, slabs, nn = classify(name, t)
        a = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); area = np.linalg.norm(a, axis=1) / 2
        nrm = smooth_normals(t, nn, area)
        prims = []
        for L in (0, 1, 2):
            m = lab == L
            if not m.any(): continue
            tris, nr = t[m], nrm[m]; uv = None
            if L == 2:
                # assign each blue triangle to the slab containing it
                per = []
                for tri in tris:
                    cc = tri.mean(0); best = slabs[0]
                    for s in slabs:
                        ax, cen, lo, hi, oth = s
                        if lo - 1e-3 <= cc[ax] <= hi + 1e-3 and np.linalg.norm(cc[[k for k in range(3) if k != ax]] - cen) < 0.1: best = s; break
                    per.append(best)
                uv = uv_for(tris, per)
            pos, nr2, uv2, idx = index(tris, nr, uv)
            P = dict(pos=pos, nrm=nr2, idx=idx, mat=MATS[L]);
            if uv2 is not None: P["uv"] = uv2
            prims.append(P)
        data = pack(prims, png if (lab == 2).any() else None)
        # a material that references a texture needs one; drop texture ref if none
        (MESH / f"{name}.glb").write_bytes(data)
        print(f"{name}: white {int((lab==0).sum())} dark {int((lab==1).sum())} blue {int((lab==2).sum())} -> {len(data)//1024} KB")

if __name__ == "__main__":
    main(sys.argv[1:] or None)
