"""Handheld vocal microphone with a woven steel grille. CC0 1.0."""

import numpy as np

from pipeline import turned_vessel as wheel
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "handheld-microphone",
    "name_ja": "ワイヤレスボーカルマイク",
    "name_en": "Wireless Vocal Microphone",
    "category": "electronics",
    "budget_tier": "small",
    "tex_res": 1024,
    "ao_samples": 512,
    "tags": ["マイク", "ボーカル", "歌", "カラオケ", "ワイヤレス", "ライブ",
             "音響", "機材", "microphone", "wireless", "karaoke", "vocal", "music", "stage", "audio"],
    "description_ja": "銀色の金網で丸いヘッドを覆ったハンドマイク。黒いグリップは下に向かって細くなり、根元にゴムのリングが巻かれている。",
    "description_en": "A handheld vocal mic with a woven steel grille, a narrow gold band and a rubber boot on the tapered black handle.",
    "collider_mode": "grounded_convex",
    "studio_backdrop": (.328, .37, .379),
    "closeup_targets": [
        ("Grid", (.003, -.022, .205), (.019, -.066, .02)),
        ("Ferrule", (-.002, -.017, .172), (-.026, -.062, .013)),
        ("Rubber", (.002, -.013, .011), (.02, -.063, -.008)),
        ("Pole", (.0005, 0, .222), (.004, -.01, .052)),
    ],
    "cross_sections": [("Head", "Y", 0), ("Heel", "X", .009)],
}

PROFILE = [
    (11.9, 0.88), (13.02, 0), (13.82, 0), (14.5, 0.76), (14.5, 14.77),
    (14, 15.44), (13.95, 15.93), (15.62, 107.2), (16.65, 159.55), (17.5, 160.55),
    (17.5, 167.2), (16.83, 167.92), (17.78, 168.88), (17.95, 180.81), (20.295, 183.831),
    (22.364, 187.563), (23.753, 191.598), (24.355, 195.046), (25, 195.73), (25, 199.3),
    (24.355, 199.994), (23.532, 204.268), (22.002, 208.251), (19.805, 211.909), (17.005, 215.129),
    (13.689, 217.815), (9.957, 219.884), (5.922, 221.273), (2.134, 222),
]
CUTS = (7,)

layout_uv0 = wheel.layout_uv0


DOME = 19
RADIUS = 24.48
TOP_SCALE = .234/(RADIUS*np.arctan2(PROFILE[DOME][0], PROFILE[DOME][1]-197.52))


def map_head(obj):
    # One polar chart includes the pole. Interpolating azimuth inside a
    # triangle near the axis otherwise kinks individual strands of wire.
    mesh = obj.data
    uv = mesh.uv_layers["Clay"].data
    steps = wheel.distances(PROFILE)
    limit = .74*(steps[DOME]-steps[7])/(steps[-1]-steps[7])
    for face in mesh.polygons:
        if min(mesh.vertices[i].co.z for i in face.vertices) > .19929:
            for i in face.loop_indices:
                x, y, z = mesh.vertices[mesh.loops[i].vertex_index].co*1000
                r = np.hypot(x, y)
                f = TOP_SCALE*RADIUS*np.arctan2(r, z-197.52)/r if r else 0
                uv[i].uv = (.75+f*x, .75+f*y)
        else:
            for i in face.loop_indices:
                p = uv[i].uv
                if p.x > .5:
                    p.y = .015625+.46875*(p.y-.245)/limit
    return obj


def build():
    z, _, a, noise = wheel.fields(PROFILE, 926, cuts=CUTS)
    steps = wheel.distances(PROFILE)
    v, u = np.mgrid[.5:1024, .5:1024]/1024
    crown = (v > .5) & (u > .5)
    lower = steps[7]+(v-.015625)*(steps[DOME]-steps[7])/.46875
    arc = np.where(u > .5, lower, steps[7]*(v-.245)/.74)
    z = np.where(u > .5, np.interp(arc, steps, np.array(PROFILE)[:, 1]), z)
    z = np.where(crown, 222., z)
    radius = np.interp(arc, steps, np.array(PROFILE)[:, 0])
    rho = RADIUS*np.arctan2(radius, abs(z-197.52))
    x = np.where(crown, (u-.75)/TOP_SCALE, rho*np.sin(a))
    y = np.where(crown, (v-.75)/TOP_SCALE, -rho*np.cos(a))
    # A square weave at 45 degrees with a thin dark liner behind the wire.
    t = np.pi/(1.88*np.sqrt(2))
    h, k = t*(x+y), t*(x-y)
    over = np.cos(h)*np.cos(k)
    left, right = np.cos(h)**6, np.cos(k)**6
    mesh = np.maximum(left*(.84+.16*over), right*(.84-.16*over))
    wire = np.clip(1.72*mesh, 0, 1)
    grille = (z >= 181) & ((z < 195.14) | (z > 199.9))
    band = (z >= 195.14) & (z <= 199.9)
    collar = (z >= 168.55) & (z < 181)
    gold = (z >= 161.55) & (z <= 164.58)
    boot = z < 15.7
    rubber = boot | ((z > 167.24) & (z < 168.56))
    seam = np.exp(-((z-167.94)/.48)**2) + np.exp(-((z-15.68)/.38)**2)
    seam += .55*np.exp(-((z-180.93)/.24)**2)
    edge = np.exp(-((z-195.67)/.29)**2) + np.exp(-((z-199.32)/.29)**2)
    grain = noise(614, 353)
    brush = noise(791, 19)
    fleck = noise(371, 296)
    paint = np.where(boot[..., None], (.051, .055, .06), (.014, .017, .022))
    paint = np.where(collar[..., None], (.053, .065, .078), paint)
    paint = np.where(band[..., None], (.366, .402, .448), paint)
    paint = np.where(gold[..., None], (.932, .522, .123), paint)
    steel = (.009, .011, .014)+wire[..., None]*(.569, .605, .634)
    base = np.where(grille[..., None], steel, paint)
    colour = base*(1+.054*grain+.028*brush+.163*edge-.446*seam)[..., None]
    relief = np.where(grille, 1.86*mesh, .033*grain+.035*fleck-.58*seam)
    rough = np.where(grille, .66-.31*wire, .46+.157*rubber-.181*(gold|band))
    rough += .036*fleck+.016*brush
    metal = np.where(grille, .93*wire, .91*(gold|band)+.38*collar)
    mat = mat_relief("Woven nickel steel and black enamel", colour, relief, rough, metal)
    obj = wheel.throw("VocalMic", PROFILE, [36]*26+[18]*3, mat, cuts=CUTS)
    return {"objects": [map_head(obj)]}


def layout_lod1_uv0(objects):
    obj, = objects
    low = wheel.throw("Coarse", PROFILE, [24]*26+[12]*3, obj.data.materials[0], cuts=CUTS)
    obj.data = map_head(low).data
    wheel.bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def build_colliders(col):
    profile = [(0, 0), (14.85, 0), (25.6, 195.5), (25.6, 200), (24.5, 206.25),
               (21.3, 213), (15.45, 218.1), (7.7, 222), (0, 222)]
    return [wheel.make_lathe("Envelope", [(.001*r, .001*z) for r, z in profile], segments=18, col=col)]
