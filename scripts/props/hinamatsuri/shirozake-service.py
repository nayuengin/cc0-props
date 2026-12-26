"""One porcelain flask and two matching sake cups painted with peach branches."""
from math import tau

import bpy
import numpy as np

from pipeline.craft_lib import make_lathe
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "shirozake-service", "category": "hinamatsuri", "budget_tier": "small",
    "tex_res": 1024, "ao_samples": 512, "studio_backdrop": (.29, .235, .214),
    "name_ja": "桃の花の白酒セット", "name_en": "Peach Blossom Shirozake Set",
    "tags": ["ひな祭り", "雛祭り", "桃の節句", "白酒", "酒器", "徳利", "盃", "桃の花", "白磁", "金彩",
             "hinamatsuri", "peach blossom", "shirozake", "sake", "flask", "cup", "porcelain", "tokkuri"],
    "description_ja": "桃の枝を描いた白磁の徳利と、小さな盃二つの組み合わせです。高さ10.3cmの徳利も、おそろいの盃も、口元を細い金の線で縁取りました。",
    "description_en": "A 10.3 cm porcelain flask and two small sake cups for the Doll Festival. Peach branches wind around the white glaze, with fine gold lines along all three rims.",
    "closeup_targets": [
        ("Peach branches", (0, -.017, .045), (.012, -.104, .021)),
        ("Flared neck", (0, .023, .102), (.042, -.041, .044)),
        ("Cup rim and well", (-.037, -.04, .024), (.021, -.045, .057)),
        ("Recessed feet", (.037, -.04, .004), (.033, -.067, -.032)),
    ],
    "cross_sections": [("Full flask", "X", 0), ("Left cup", "X", -.037), ("Two feet", "Y", -.04)],
}

# Radius and height in millimetres, followed by the distance along the print in pixels.
FLASK = [
    (19, 3.5, 186), (20, 0, 195), (24, 0, 206), (25, 4.5, 217),
    (32.7, 11, 246), (38.7, 21, 283), (41, 33, 320), (40.2, 44, 356),
    (36.7, 54, 394), (31.2, 62, 426), (15.6, 75, 492), (13, 81, 511),
    (13.7, 90, 529), (19, 102.2, 558), (18.6, 103, 561), (16, 103, 568),
    (10.6, 90, 594), (10, 80, 608), (13, 73, 618), (34, 54, 668),
    (38, 31, 705), (29, 13.7, 739), (19, 8, 753),
]
CUP = [
    (9, 3.5, 783), (9.65, 0, 794), (12, 0, 801), (12.1, 5, 816),
    (16.1, 8, 832), (19.5, 13.4, 853), (22.5, 24, 886), (24, 29.4, 903),
    (23.6, 30, 906), (21.7, 30, 912), (17.3, 14.3, 964), (14.4, 10.2, 981), (9, 7, 1006),
]
CENTERS = [(0, 23), (-37, -40), (37, -40)]


def service(low):
    for k, (x, y) in enumerate(CENTERS):
        rows = CUP if k else FLASK
        n = (12 if low else 16) if k else (16 if low else 24)
        profile = [(0, rows[0][1])] + [(r, z) for r, z, v in rows] + [(0, rows[-1][1])]
        yield profile, n, (.001*x, .001*y, 0), rows


def painting():
    y, x = np.mgrid[:1024, :1024].astype(np.float32) + .5
    noise = np.random.default_rng(226).normal(0, 1, x.shape).astype(np.float32)
    rgb = np.empty((*x.shape, 3), np.float32)
    rgb[:] = (.923, .905, .85)
    h = .009*noise
    metal = np.zeros_like(x)
    rough = .215 + .009*noise

    def ink(d, colour, gold=False):
        a = np.clip(.5-d, 0, 1)
        rgb[:] += (colour-rgb)*a[..., None]
        h[:] += a*.13
        if gold:
            metal[:] = np.maximum(metal, a*.8)
            rough[:] += a*(.31-rough)

    gold = (.99, .538, .13)
    ink(abs(y-561)-4.3, gold, True)
    ink(abs(y-906)-3.9, gold, True)
    ink(abs(y-211)-1.7, gold, True)
    ink(abs(y-805)-1.4, gold, True)

    # The flat shoulder flutes are moulded in the glaze.
    h += .93*np.cos((x-16)*tau*24/992)*np.clip(1-((y-474)/56)**2, 0, 1)**2

    def branch(cx, cy, scale, direction):
        u, v = (x-cx)*direction/scale, (y-cy)/scale
        def stem(a, b, r, tip):
            dx, dy = b[0]-a[0], b[1]-a[1]
            t = np.clip(((u-a[0])*dx+(v-a[1])*dy)/(dx*dx+dy*dy), 0, 1)
            ink((np.hypot(u-a[0]-t*dx, v-a[1]-t*dy)-r-(tip-r)*t)*scale, (.276,.084,.03))
        stem((-120,-65),(-49,-25),6.5,5)
        stem((-49,-25),(24,-14),5,3.3)
        stem((24,-14),(102,35),3.3,1.9)
        stem((-52,-29),(-59,18),4,2.3)
        stem((42,-4),(33,43),3,2.1)
        stem((-67,-34),(-111,13),3.3,1.8)
        for a, b, r in [(-111,12,9), (100,34,11), (85,40,7)]:
            ink((np.hypot(u-a,v-b)-r)*scale, (.84,.101,.05))
        for a, b, r, colour in [(-60,22,33,(.97,.234,.167)), (32,41,37,(.92,.096,.066)),
                                 (7,-14,26,(.975,.355,.21))]:
            for i in range(5):
                t = tau*i/5 + .34
                ink((np.hypot(u-a-r*.59*np.cos(t),v-b-r*.59*np.sin(t))-r*.446)*scale, colour)
            for i in range(8):
                t = tau*i/8
                ink((np.hypot(u-a-r*.332*np.cos(t),v-b-r*.332*np.sin(t))-r*.066)*scale, gold, True)
            ink((np.hypot(u-a,v-b)-r*.177)*scale, (.996,.76,.32))

    for pos, scale, direction in [(512,1.29,1), (139,.79,-1), (855,.883,1)]:
        branch(pos,342,scale,direction)
    for pos, direction in [(257,1),(767,-1)]:
        branch(pos,855,.424,direction)
    return mat_relief("Painted porcelain", rgb*(1+.008*noise[...,None]), h, rough, metal)


def vessels(mat, low=False):
    result = []
    for i, (profile, n, center, _) in enumerate(service(low)):
        obj = make_lathe(("Tokkuri","Left cup","Right cup")[i],
                         [(.001*r,.001*z) for r,z in profile], segments=n,
                         center=center, mat=mat, auto_smooth_deg=44)
        obj.modifiers.clear()
        result.append(obj)
    return result


def build():
    return {"objects": vessels(painting())}


def layout_uv0(opaque_objs, low=False):
    for k, (obj, (_, n, c, rows)) in enumerate(zip(opaque_objs, service(low), strict=True)):
        mesh = obj.data
        assert len(mesh.vertices) == 2+n*len(rows)
        for f in mesh.polygons:
            if abs(f.normal.z) > .999999:
                f.use_smooth = False
            cap = 0 in f.vertices[:] or len(mesh.vertices)-1 in f.vertices[:]
            if not cap:
                cols = [((i-1) % n - n//4) % n for i in f.vertices]
            for loop, i in zip(f.loop_indices, f.vertices):
                if cap:
                    top = int(len(mesh.vertices)-1 in f.vertices[:])
                    p = mesh.vertices[i].co
                    radius = rows[-top][0]
                    u = 87+170*(2*k+top)+73000*(p.x-c[0])/radius
                    v = 88+(2*top-1)*73000*(p.y-c[1])/radius
                else:
                    j, col = divmod(i-1, n)
                    col = (col-n//4) % n
                    if col == 0 and n-1 in cols:
                        col = n
                    u = (16+992*col/n if k == 0 else 16+510*(k-1)+482*col/n)
                    v = rows[j][2]
                for layer in mesh.uv_layers:
                    layer.data[loop].uv = u/1024, v/1024
        mesh.update()


def layout_lod1_uv0(lod1_objs):
    reduced = vessels(lod1_objs[0].data.materials[0], True)
    for ob, new in zip(lod1_objs, reduced, strict=True):
        for channel in ob.data.uv_layers:
            new.data.uv_layers.new(name=channel.name)
        new.data.uv_layers["UVMap"].active_render = True
        ob.modifiers.clear()
        ob.data = new.data
        bpy.data.objects.remove(new, do_unlink=True)
    layout_uv0(lod1_objs, True)


def build_colliders(col):
    result = []
    profiles = [
        (0, [(24,0),(33,11),(41,32),(37,54),(31,62),(15.6,75)]),
        (0, [(15.6,75),(13,81)]),
        (0, [(13,81),(19,103)]),
        (1, [(12,0),(19.5,13.4),(24,30)]),
        (2, [(12,0),(19.5,13.4),(24,30)]),
    ]
    for index, (k, rings) in enumerate(profiles, 1):
        x, y = CENTERS[k]
        obj = make_lathe(f"UCX_shirozake-service_{index:02d}", [(.001*r,.001*z) for r,z in rings],
                         segments=8, center=(.001*x,.001*y,0), close_bottom=True, close_top=True, col=col)
        obj.modifiers.clear()
        result.append(obj)
    return result
