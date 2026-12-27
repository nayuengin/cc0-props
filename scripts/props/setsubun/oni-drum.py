"""Barrel drum with two tacked heads and gilt chevrons. CC0 1.0."""

from math import cos, sin, tau

import bmesh
import numpy as np

from pipeline import turned_vessel as wheel
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "oni-drum",
    "name_ja": "朱塗りの鬼太鼓",
    "name_en": "Vermilion Oni Drum",
    "category": "setsubun",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["節分", "鬼", "和太鼓", "太鼓", "祭り", "打楽器",
             "朱塗り", "oni", "drum", "taiko", "percussion", "festival"],
    "description_ja": "節分の鬼をイメージした小ぶりの太鼓。朱塗りの胴に金の山形を描き、上下の張り皮に黒い鋲を並べた。",
    "description_en": "A small festival drum with tacked hide heads, a vermilion lacquered body and a band of gold chevrons.",
    "collider_mode": "grounded_convex",
    "studio_backdrop": (.36, .343, .311),
    "closeup_targets": [
        ("Drumhead", (.009, -.012, .179), (.046, -.094, .205)),
        ("Tacks", (.001, -.078, .167), (.023, -.097, .03)),
        ("Chevrons", (0, -.087, .09), (.065, -.112, .019)),
        ("Return", (.012, -.074, .021), (-.032, -.12, -.015)),
    ],
    "cross_sections": [("Shell", "Y", 0), ("Binding", "X", .067)],
}

PROFILE = [
    (66, 0), (70.3, 0.48), (74, 2.64), (77.2, 7.2), (81.3, 20.8),
    (80.9, 22.9), (78, 24.2), (83.3, 43), (86.2, 66), (87, 90),
    (86.2, 114), (83.3, 137), (78, 155.8), (80.9, 157.1), (81.3, 159.2),
    (77.2, 172.8), (74, 177.36), (70.3, 179.52), (66, 180),
]

layout_uv0 = wheel.layout_uv0


def drum(mat, coarse=False):
    # Seat the peened heads in the same watertight surface as the folded hide.
    # Each base ring sits below that surface, then flares out into the dome.
    counts = [16]+[32]*17+[16]
    if coarse:
        counts[7:12] = [16]*5
    obj = wheel.throw("Oni drum", PROFILE, counts, mat)
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    uv = bm.loops.layers.uv["Clay"]
    nails = 0
    for face in list(bm.faces):
        h = sorted(round(v.co.z*1000, 1) for v in face.verts)
        if h not in ([7.2, 7.2, 20.8, 20.8], [159.2, 159.2, 172.8, 172.8]):
            continue
        loops = sorted(face.loops, key=lambda l: (l[uv].uv.y, l[uv].uv.x))
        q = [loops[i] for i in (0, 1, 3, 2)]
        if round((q[0][uv].uv.x-.015625)*32/.96875) % 2:
            continue
        normal = face.normal.copy()
        corners = [l.vert for l in q]
        coords = {l.vert: l[uv].uv.copy() for l in q}
        bm.faces.remove(face)
        nails += 1

        def make(nodes):
            f = bm.faces.new(nodes)
            f.smooth = True
            for loop in f.loops:
                loop[uv].uv = coords[loop.vert]

        def pin(x, y, depth):
            left = corners[0].co.lerp(corners[3].co, y)
            right = corners[1].co.lerp(corners[2].co, y)
            pos = left.lerp(right, x)+normal*(depth*.001)
            vertex = bm.verts.new(pos)
            a = coords[corners[0]].lerp(coords[corners[3]], y)
            b = coords[corners[1]].lerp(coords[corners[2]], y)
            coords[vertex] = a.lerp(b, x)
            return vertex

        def ring(r, d):
            return [pin(.5+r*cos(i*tau/6)/15.5, .5+r*sin(i*tau/6)/14.2, d)
                    for i in range(4, 10)]

        a, b, c, d = corners
        seat = ring(5.9, -.31)
        p, q, r, s, t, u = seat
        for tri in ((a,b,q),(a,q,p),(b,r,q),(b,c,r),(c,s,r),
                    (c,d,t),(c,t,s),(d,u,t),(d,a,u),(a,p,u)):
            make(tri)
        head = seat if coarse else ring(4.62, 1.94)
        tip = pin(.5, .5, 2.68)
        for i in range(6):
            j = (i+1) % 6
            if not coarse:
                make((seat[i], seat[j], head[j], head[i]))
            make((head[i], head[j], tip))
            bm.edges.get((seat[i], seat[j])).smooth = False
    if nails != 32:
        raise ValueError("Incomplete head bindings")
    bm.to_mesh(obj.data)
    bm.free()
    obj.data.update()
    return obj


def build():
    z, _, angle, noise = wheel.fields(PROFILE, 357)
    height = np.minimum(z, 180-z)
    fibres = noise(34, 221)
    dimples = noise(371, 481)
    mottling = noise(53, 92)
    red = (.392, .023, .008)*(1+.061*fibres+.044*mottling+.024*dimples)[..., None]
    skin = (.723, .513, .286)*(1+.057*mottling+.086*dimples)[..., None]
    # One downward and one upward triangle per repeat. Narrow keylines
    # stop the tips before the red lacquer shows through the chevrons.
    gold = np.array((.816, .493, .093))
    line = 90+10.8*(4*abs((angle*7/np.pi+.5) % 1-.5)-1)
    gilt = np.clip(2.64-abs(line-z), 0, 1)
    band = np.clip(13.7-abs(z-90), 0, 1)
    borders = np.clip(1.72-abs(13.32-abs(z-90)), 0, 1)
    enamel = np.where((z > line)[..., None], red*.68, (.016, .007, .004))
    gold_mask = np.maximum(gilt, borders)
    paint = red+(enamel-red)*band[..., None]
    paint += (gold-paint)*gold_mask[..., None]
    hide = np.clip((23.85-height)*1.55, 0, 1)
    step = ((angle*16/np.pi-.5+1) % 2-1)
    x = np.abs(step*15.5)
    y = np.abs(height-14)*1.045
    radius = np.maximum(y/.8660254, x+y*.57735027)
    rim = np.exp(-np.square((radius-6.0)/.74))
    heads = np.clip((5.82-radius)*1.95+.5, 0, 1)
    peen = np.sqrt(np.clip(1-(radius/5.9)**2, 0, 1))
    skin *= (1-.36*rim)[..., None]
    colour = paint+(skin-paint)*hide[..., None]
    iron = (.073, .042, .023)+peen[..., None]*(.082, .047, .028)
    colour += (iron-colour)*heads[..., None]
    metal = .84*heads+.79*gold_mask
    rough = .246+.026*mottling+.011*dimples+.364*hide-.263*heads
    relief = .031*fibres+.036*gold_mask+dimples*(.009+.066*hide)-.43*rim+.14*peen
    mat = mat_relief("Hide and vermilion lacquer", colour, relief, rough, metal)
    return {"objects": [drum(mat)]}


def layout_lod1_uv0(objects):
    obj, = objects
    low = drum(obj.data.materials[0], coarse=True)
    obj.data = low.data
    wheel.bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    return wheel.envelope(col, [(0, 0), (72, 0), (80, 6), (84, 14), (87.2, 49),
                                (88.3, 78), (88.3, 102), (87.2, 131), (84, 166),
                                (80, 174), (72, 180), (0, 180)])
