"""Finger-jointed hinoki measure with a heaped serving of roasted soybeans."""
from math import cos, pi, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object

PROP_META = {
    "id": "roasted-bean-masu", "category": "setsubun", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "福豆の枡", "name_en": "Roasted Soybeans in a Masu",
    "tags": ["節分", "福豆", "炒り豆", "大豆", "豆まき", "枡", "升", "檜", "ひのき",
             "setsubun", "soybeans", "roasted beans", "masu", "hinoki", "cypress", "wooden box"],
    "description_ja": "節分の豆まきに使う炒り大豆を、ひのきの枡に山盛りにしました。一辺は8.5cmで、四隅には交互に組んだ板の木口が見えます。",
    "description_en": "An 8.5 cm square hinoki measure heaped with roasted soybeans for Setsubun. Alternating end grain marks the finger joints at each corner.",
    "collider_mode": "grounded_convex", "studio_backdrop": (.239, .219, .211),
    "closeup_targets": [
        ("Seed coats", (0, 0, .067), (.025, -.033, .054)),
        ("Finger joints", (.038, -.042, .027), (.029, -.046, .018)),
        ("Rim and grain", (-.034, .028, .054), (-.036, .025, .04)),
        ("Bevel at base", (-.037, -.039, .005), (-.027, -.047, -.012)),
    ],
    "cross_sections": [("Rim and floor", "X", 0), ("Stack", "Y", -.021)],
}
SIZE = PROP_META["tex_res"]
PITCH = 55/7
RIM = 34.08
XS = (-RIM, -23.5, -10.7, 10.7, 23.5, RIM)
YS = (-RIM, -15.7, 0, 15.7, RIM)


def bed(x, y):
    return 63.37-.0091*x*x-.0082*y*y


# Settled layout in millimetres. The two radii follow each seed's local axes.
# Entries are centre x, centre y, angle, long radius, short radius and height.
SEEDS = [
    (-29.140, -25.871, 2.059, 4.143, 3.904, 7.746),
    (-21.186, -27.232, -0.630, 4.882, 3.946, 7.443),
    (-12.690, -26.949, -1.935, 4.485, 3.598, 6.947),
    (-4.793, -28.746, -1.766, 4.644, 3.995, 7.106),
    (4.463, -26.268, -2.747, 4.600, 3.966, 6.523),
    (11.995, -29.160, -0.693, 4.554, 3.942, 7.358),
    (19.947, -27.736, 0.920, 4.817, 3.742, 7.062),
    (29.140, -26.491, -1.794, 5.072, 4.156, 7.534),
    (-26.028, -18.427, -2.118, 4.288, 3.425, 6.656),
    (-17.315, -20.151, -1.287, 4.748, 3.922, 7.071),
    (-9.217, -19.666, 2.032, 4.487, 3.849, 7.661),
    (0.751, -19.105, -1.488, 4.719, 4.219, 7.730),
    (8.647, -17.441, 1.893, 4.857, 3.951, 7.476),
    (16.001, -20.705, -1.198, 4.419, 4.334, 6.686),
    (24.046, -20.246, 2.550, 4.290, 3.725, 7.858),
    (-29.024, -10.204, 2.090, 4.514, 3.822, 7.006),
    (-20.706, -12.364, 1.791, 4.185, 4.040, 7.827),
    (-12.642, -12.207, -3.072, 4.433, 3.953, 8.025),
    (-4.620, -13.035, 3.005, 4.236, 4.012, 6.240),
    (3.285, -11.450, 0.223, 4.120, 3.782, 6.881),
    (13.510, -11.003, 1.802, 4.155, 3.770, 7.532),
    (21.392, -12.635, -1.557, 4.637, 3.606, 7.053),
    (29.140, -10.456, -2.795, 4.982, 4.109, 7.880),
    (-25.585, -2.904, 2.324, 4.339, 3.944, 7.778),
    (-17.520, -3.189, -1.076, 4.517, 3.928, 7.706),
    (-9.598, -4.733, -1.675, 4.539, 3.909, 6.476),
    (0.503, -3.914, -2.927, 4.233, 3.817, 8.290),
    (8.522, -4.678, -0.684, 4.253, 3.839, 8.100),
    (17.119, -3.588, -2.166, 4.588, 4.279, 6.917),
    (25.712, -3.017, 2.743, 4.778, 4.261, 8.275),
    (-28.551, 4.728, -2.956, 4.756, 4.253, 6.699),
    (-20.497, 4.472, -0.733, 4.980, 4.326, 6.883),
    (-12.489, 3.664, -2.524, 4.458, 3.877, 7.302),
    (-4.559, 2.315, -0.252, 4.229, 3.821, 6.792),
    (5.165, 2.728, 2.196, 4.629, 3.798, 6.740),
    (13.028, 4.547, -1.841, 4.504, 4.143, 6.742),
    (21.037, 3.561, -1.976, 4.588, 4.022, 7.415),
    (29.140, 4.345, 2.610, 4.583, 4.439, 6.436),
    (-25.828, 12.419, 2.309, 4.853, 4.147, 6.854),
    (-17.764, 12.102, -1.707, 4.800, 4.303, 6.688),
    (-6.880, 10.027, -2.576, 4.742, 3.778, 6.944),
    (0.657, 12.905, 1.921, 4.086, 3.705, 7.307),
    (8.713, 12.455, 0.095, 4.401, 3.895, 7.466),
    (17.160, 11.478, 2.408, 4.747, 4.269, 7.847),
    (25.207, 12.089, 0.717, 4.660, 4.140, 7.324),
    (-29.140, 19.778, -2.589, 4.644, 4.084, 7.267),
    (-21.010, 19.540, -2.624, 4.758, 4.001, 6.764),
    (-13.014, 20.602, -2.005, 4.900, 3.942, 6.545),
    (-5.250, 18.403, 0.148, 4.744, 4.431, 7.117),
    (5.137, 21.383, 0.371, 4.661, 4.194, 7.745),
    (12.938, 19.328, -2.528, 4.444, 3.950, 7.398),
    (20.410, 22.363, -0.851, 4.541, 4.361, 6.253),
    (28.003, 19.659, -2.128, 4.977, 4.198, 7.098),
    (-24.541, 27.083, -1.893, 5.067, 4.077, 7.568),
    (-15.551, 29.160, 0.671, 4.767, 3.985, 6.734),
    (-7.851, 26.789, -0.346, 4.527, 4.206, 6.483),
    (0.137, 27.714, 2.292, 4.749, 3.985, 6.380),
    (8.047, 29.160, 1.254, 4.205, 4.054, 6.636),
    (16.095, 29.160, 2.809, 4.686, 4.023, 6.619),
    (27.535, 27.822, -0.210, 4.835, 4.463, 6.921),
]


def masu(low=False, rounded=None):
    points, faces, uv = [], [], []

    def add(p):
        points.append(tuple(p))
        return len(points)-1

    def face(f, coords):
        faces.append(f)
        uv.append([(s/SIZE, t/SIZE) for s, t in coords])

    def flat(f, s, t, k, top=True):
        face(f, [(s+k*points[i][0], t+(k if top else -k)*points[i][1]) for i in f])

    def cap(ring, z, s, t, k, top):
        centre = add((0, 0, z))
        for j in range(len(ring)):
            f = (ring[j-1], ring[j], centre)
            flat(f if top else f[::-1], s, t, k, top)

    def loop(radius, z, lap=None, shared=None, next_lap=None):
        ids = []
        for side in range(4):
            line = [(-radius+.68, -radius), (radius-.68, -radius)]
            if lap is not None:
                # A through finger ends slightly proud of the adjacent board.
                proud = (side+lap) % 2
                end = radius-.174*(1-proud)
                line = [(-radius+.68, -end), (-34.5, -radius+.174),
                        (34.5, -radius+.174), (radius-.68, -end)]
            for j, (x, y) in enumerate(line):
                if lap is not None and j in (1, 2) and shared:
                    ids.append(shared[4*side+j])
                    continue
                for _ in range(side):
                    x, y = -y, x
                height = PITCH*next_lap if next_lap and j in (1, 2) else z
                ids.append(add((x, y, height)))
        return ids

    def panel(a, b):
        for side in range(4):
            def path(edge):
                n = len(edge)//4
                return [edge[(side*n+i) % len(edge)] for i in range(n+1)]

            def plank(f):
                def coord(i):
                    x, y, z = points[i]
                    d = (x, y, -x, -y)[side]
                    if i in (aa[-1], bb[-1]):
                        d = 42.77
                    return 202.5+4.4*d, 11+252*side+4.25*z
                f = tuple(dict.fromkeys(f))
                if len(f) >= 3:
                    face(f, [coord(i) for i in f])

            aa, bb = path(a), path(b)
            if len(aa) == len(bb):
                for j in range(1, len(aa)):
                    plank((aa[j-1], aa[j], bb[j], bb[j-1]))
            else:
                wide, thin = (bb, aa) if len(aa) < len(bb) else (aa, bb)
                for f in [(thin[0], wide[1], wide[0]), (thin[0], thin[1], wide[2], wide[1]),
                          (thin[1], wide[3], wide[2]), (thin[1], thin[2], wide[4], wide[3])]:
                    plank(f if wide is bb else f[::-1])

    def band(a, b, s, t, u, v):
        for i in range(len(a)):
            j = (i+1) % len(a)
            if len(a) == 8:
                # The chamfer is much shorter than the span of a wall.
                start = s+u*(i//2)/4
                x0 = start+(.246*u if i % 2 else 0)
                x1 = start+(.25*u if i % 2 else .246*u)
            else:
                x0, x1 = s+u*i/len(a), s+u*(i+1)/len(a)
            face((a[i], a[j], b[j], b[i]), [(x0, t), (x1, t), (x1, v), (x0, v)])

    # A continuous shell follows the seven interlocking steps at each corner.
    outer = loop(41.64, 0)
    cap(outer, 0, 857, 154, 3.2, False)
    for i in range(7):
        if low and i not in (0, 3, 6):
            continue
        a, b = max(.724, i*PITCH+.129), min(54.276, (i+1)*PITCH-.129)
        for z in [a, b] if not low else [{0: a, 3: 27.5, 6: b}[i]]:
            edge = loop(42.5, z, i, outer if not low and i and z == a else None,
                        i+1 if not low and i < 6 and z == b else None)
            panel(outer, edge)
            outer = edge
    lip = loop(41.64, 55)
    panel(outer, lip)
    for radius, z in ((35.22, 55), (34.5, 54.28)):
        inner = loop(radius, z)
        for i in range(8):
            flat((lip[i-1], lip[i], inner[i], inner[i-1]), 563, 154, 3.2)
        lip = inner
    base = loop(34.5, 8.635)
    band(inner, base, 422, 305, 582, 383)
    floor = loop(33.865, 8)
    band(base, floor, 422, 383, 582, 386)
    cap(floor, 8, 509, 154, 1.2, True)

    # Fill to the wall with a second packed layer. Triangulate every transition
    # explicitly so the rising edge is independent of the reader's quad diagonal.
    grid = {}
    for j, y in enumerate(YS):
        for i, x in enumerate(XS):
            grid[i, j] = add((x, y, bed(x, y)))
            if i and j:
                a, b = grid[i-1, j-1], grid[i, j-1]
                c, d = grid[i, j], grid[i-1, j]
                flat((a, b, c), 930, 558, 2.18)
                flat((a, c, d), 930, 558, 2.18)

    seat = [add((x, y, 8)) for x, y in [(-32.2, -32.2), (32.2, -32.2), (32.2, 32.2), (-32.2, 32.2)]]
    cap(seat, 8.31, 617, 154, 1.3, False)
    for side in range(4):
        x = 422+146*side
        slots = 4 if side % 2 else 5
        row = [grid[((i, 0), (5, i), (5-i, 4), (0, 4-i))[side]] for i in range(slots+1)]
        a, b = seat[side], seat[(side+1) % 4]
        mid = slots//2
        face((a, b, row[mid]), [(x, 413), (x+146, 413), (x+146*mid/slots, 461)])
        for j in range(slots):
            ix = 0 if j < mid else 1
            face(((a, b)[ix], row[j+1], row[j]),
                 [(x+146*ix, 413), (x+146*(j+1)/slots, 461), (x+146*j/slots, 461)])

    for n, (x, y, angle, rx, ry, dz) in enumerate(SEEDS):
        j, i = divmod(n, 8)
        tx, ty = 443+52*i, 519+65*j
        bx, by = 852+21*i, 837+23*j
        ix, iy = np.searchsorted(XS, x)-1, np.searchsorted(YS, y)-1
        x0, y0, h0 = points[grid[ix, iy]]
        sx = (points[grid[ix+1, iy]][2]-h0)/(XS[ix+1]-x0)
        sy = (points[grid[ix, iy+1]][2]-h0)/(YS[iy+1]-y0)
        h = h0+sx*(x-x0)+sy*(y-y0)
        dz = min(70-h, dz)
        st = {}

        def seed_point(a, r, z):
            ax, ay = r*cos(a), r*sin(a)
            dx = rx*ax*cos(angle)-ry*ay*sin(angle)
            dy = rx*ax*sin(angle)+ry*ay*cos(angle)
            if not z:
                dx = min(XS[ix+1]-.04-x, max(x0+.04-x, dx))
                dy = min(YS[iy+1]-.04-y, max(y0+.04-y, dy))
            index = add((x+dx, y+dy, h+sx*dx*(1-z)+sy*dy*(1-z)+z*dz))
            st[index] = (ax, ay)
            return index

        def skin(f, top):
            k, u, v = (21.5, tx, ty) if top else (7.8, bx, by)
            if not top:
                f = f[::-1]
            face(f, [(u+k*st[p][0], v+(k if top else -k)*st[p][1]) for p in f])

        def link(outer, inner, top):
            # Merge the angular intervals between adjacent sample directions.
            a = b = 0
            while a < len(outer) or b < len(inner):
                p, q = outer[a % len(outer)], inner[b % len(inner)]
                if (2*a+1)*len(inner) <= (2*b+1)*len(outer):
                    a += 1
                    skin((p, outer[a % len(outer)], q), top)
                else:
                    b += 1
                    skin((p, inner[b % len(inner)], q), top)

        base = [seed_point(2*pi*k/3, .436, 0) for k in range(3)]
        count = 6 if low else 7
        waist = [seed_point(2*pi*k/count, 1, .452+.12*sin(angle+2*pi*k/count))
                 for k in range(count)]
        # Reserve an extra shoulder sample for the exposed central rows.
        count = 3 if low or n < 18 or n >= 41 else 4
        crown = [seed_point(2*pi*k/count, .678, .79+.071*sin(2*pi*k/count+angle)) for k in range(count)]
        pole = seed_point(0, 0, 1)
        if rounded is not None:
            rounded.update(base+waist+crown+[pole])
        skin(base, False)
        link(waist, base, False)
        link(waist, crown, True)
        for k in range(count):
            skin((crown[k-1], crown[k], pole), True)
    return points, faces, uv


def masu_maps():
    v, u = np.mgrid[:SIZE, :SIZE].astype(np.float32)+.5
    rng = np.random.default_rng(446)
    noise = rng.random(u.shape, dtype=np.float32)-.5
    plank = (u < 406)
    side = np.clip(np.floor(v/252), 0, 3)
    # Long ribbons follow the boards over the rim. The outer strips are in
    # true dimensions, so a cut across the grain also changes its direction.
    x, y = (u-202.5)/4.4, (v-11-252*side)/4.25
    mask = (~plank) & (v < 293)
    a, b = np.where(u < 710, u-563, u-857)/3.2, (v-154)/3.2
    along = (abs(b) >= 34.5) | (u > 710)
    x = np.where(mask, np.where(along, a, b), x)
    y = np.where(mask, np.where(along, b, a), y)
    inside = (~plank) & (v >= 293)
    x = np.where(inside, (u-422)/2.13, x)
    y = np.where(inside, 54-(v-305)/1.69, y)
    g = y+side*11.34+.027*x+.254*np.sin(.061*x+.081*y)+.139*np.cos(.099*x-.224*y)
    g += .071*noise+.048*np.sin(.51*x+.29*y)
    rings = (.5+.5*np.sin(1.994*g+.96*np.sin(.61*g)))**9
    fibre = np.cos(5.434*g+.364*np.cos(.407*x))
    mark = .081*np.sin(.933*g)+.231*rings+.054*fibre+.124*noise
    colour = np.array((.908, .652, .372), np.float32)
    colour = colour-mark[..., None]*np.array((.226, .427, .326), np.float32)
    height = .051*noise-.065*rings-.038*fibre
    rough = .548+.054*rings+.036*noise

    # Cross cuts alternate on neighbouring faces. The cut into each board
    # ends at the inner arris, leaving an uninterrupted central surface.
    lap = np.clip(np.floor(y/PITCH), 0, 6)
    cut = (side+lap) % 2
    distance = abs(x)-34.5
    ends = np.clip(.5+4.4*distance, 0, 1)*cut*plank
    rad = np.hypot(x+.05*noise, 1.14*(y-23))+.077*noise
    pores = .107*np.sin(2.45*rad)+.073*np.sin(5.92*rad)+.208*noise
    section = (1+pores[..., None])*np.array((.518, .251, .085), np.float32)
    colour += ends[..., None]*(section-colour)
    height += ends*(.08+.35*pores)
    rough += ends*.115
    step = abs(y-PITCH*np.clip(np.rint(y/PITCH), 1, 6))
    seam = np.minimum(np.maximum(abs(distance), 1-cut), np.maximum(step, -distance))
    seam = np.where(mask & (u < 710), abs(abs(b)-34.5), seam)
    joint = np.clip(1-.3*noise-3*seam, 0, 1)*((plank | (mask & (u < 710))).astype(np.float32))
    colour *= 1-.562*joint[..., None]
    height -= joint*.41

    # The lower packed layer shows only in the narrow recess around the rim.
    # Stagger its seed coats so there is no continuous horizontal seam.
    sidewall = (u > 406) & (v > 396) & (v < 472)
    k = np.floor((v-463)/7.83)
    a = ((u+8.66*k) % 17.32)/8.66-1
    b = ((v-463) % 7.83)/3.915-1
    relief = np.maximum(0, 1-a*a-b*b)
    colour[sidewall] = (.474+.491*relief[sidewall, None])*np.array((.786, .416, .156), np.float32)
    height[sidewall] = .659*relief[sidewall]

    # Small portions of the next layer can be seen between the loose beans.
    # Vary their positions independently of the top layer.
    panel = np.s_[470:646, 842:1018]
    left = u[panel]-930
    front = v[panel]-558
    relief = np.zeros_like(left)
    tint = np.zeros_like(left)
    marks = np.zeros_like(left)
    for row in range(-5, 6):
        for col in range(-5, 6):
            x = left-(col+.5*(row % 2))*19.1+rng.uniform(-2.42, 2.42)
            y = front-row*16.6+rng.uniform(-2.13, 2.13)
            field = 1-((x+.246*y)/10.62)**2-(y/9.61)**2
            active = field > relief
            tint[active] = rng.uniform(-.063, .088)
            angle = rng.uniform(-pi, pi)
            a, b = x*cos(angle)+y*sin(angle), y*cos(angle)-x*sin(angle)
            hilum = np.hypot((a-1.67)*.37, (b+2.3+.07*a**2)*1.13)
            marks[active] = np.clip(1.37-hilum[active], 0, 1)
            relief = np.maximum(relief, field)
    value = .42+.561*relief+tint-.318*marks+.146*noise[panel]
    colour[panel] = value[..., None]*np.array((.718, .388, .139), np.float32)
    height[panel] = 3.78*relief+.13*noise[panel]-.436*marks
    rough[panel] = .489+.078*noise[panel]
    for n in range(len(SEEDS)):
        j, i = divmod(n, 8)
        ix, iy = 443+52*i, 519+65*j
        sl = np.s_[iy-32:iy+32, ix-26:ix+26]
        x, y = (u[sl]-ix)*.209, (v[sl]-iy)*.193
        light = rng.uniform(-.093, .074)
        tint = np.array((.879+light, .537+light*1.4, .211+light*.91), np.float32)
        grain = noise[sl]
        radius = np.hypot((u[sl]-ix)/21.5, (v[sl]-iy)/21.5)
        edge = np.clip((radius-.35)/.62, 0, 1)
        pores = np.clip((grain-.446)*22, 0, 1)**2
        toast = .043*np.sin(2*x+y+ix)*np.sin(1.61*y-ix)+.023*np.sin(4.58*y-1.87*x)
        layer = .985+toast+.055*grain-.112*pores-.216*edge**2
        pigment = np.minimum(1, layer[..., None]*tint)
        # Toast marks and the curved hilum at varying rotations.
        angle = rng.uniform(-pi, pi)
        c, s = cos(angle), sin(angle)
        a = c*x+s*y-rng.uniform(-.96, .96)
        b = c*y-s*x-rng.uniform(-1.49, 1.49)+.126*a*a
        slit = np.hypot(a/rng.uniform(.83, 1.32), b/.381)+.113*grain
        scar = np.clip(1.377-slit, 0, 1)
        ridge = np.clip(1-2.45*abs(slit-1.12), 0, 1)
        if rng.random() < .34:
            scar *= .04
            ridge *= .07
        pigment *= 1-.765*scar[..., None]
        pigment += ridge[..., None]*(1-pigment)*.367
        colour[sl] = pigment
        height[sl] = .06*grain-.091*pores-.526*scar+.169*ridge+.927*(1-radius**2)
        rough[sl] = .437+.076*grain+.18*scar+.042*edge
        bx, by = 852+21*i, 837+23*j
        sl = np.s_[by-11:by+11, bx-10:bx+10]
        colour[sl] = tint*(.758+noise[sl][..., None]*.156)
        height[sl] = .126*noise[sl]
        rough[sl] = .499+.097*noise[sl]
    dy, dx = np.gradient(height)
    normal = np.stack((-dx, -dy, np.ones_like(dx)), axis=-1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)
    return np.dstack((colour, np.zeros_like(u))), np.dstack((.5+.5*normal, rough))


def bean_material():
    mat = bpy.data.materials.new("Hinoki and roasted soybeans")
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.uv_map = "UVMap"
    normal = nt.nodes.new("ShaderNodeNormalMap")
    normal.uv_map = "UVMap"
    nt.links.new(normal.outputs[0], bsdf.inputs["Normal"])
    for pixels, name, socket in zip(masu_maps(), ("Measure", "Seed coats"),
                                    (bsdf.inputs["Base Color"], normal.inputs["Color"])):
        image = bpy.data.images.new(name, width=SIZE, height=SIZE, alpha=True, float_buffer=True)
        image.colorspace_settings.name = "Non-Color"
        image.alpha_mode = "CHANNEL_PACKED"
        image.pixels.foreach_set(pixels.ravel())
        image.update()
        tex = nt.nodes.new("ShaderNodeTexImage")
        tex.image = image
        nt.links.new(uv.outputs[0], tex.inputs["Vector"])
        nt.links.new(tex.outputs["Color"], socket)
    nt.links.new(tex.outputs["Alpha"], bsdf.inputs["Roughness"])
    return mat


def measure(mat, low=False):
    rounded = set()
    points, faces, _ = masu(low, rounded)
    bm = bmesh.new()
    nodes = [bm.verts.new(tuple(.001*v for v in p)) for p in points]
    for f in faces:
        bm.faces.new([nodes[i] for i in f])
    obj = new_mesh_object("Masu", bm, mat, auto_smooth_deg=39, weighted_normal=False)
    for edge in obj.data.edges:
        a, b = edge.vertices
        if a in rounded or b in rounded:
            edge.use_edge_sharp = False
    obj.data.update()
    return obj


def build():
    return {"objects": [measure(bean_material())]}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, faces, uv = masu(low)
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(faces)
    charts = {frozenset(f): dict(zip(f, coords)) for f, coords in zip(faces, uv)}
    for f in mesh.polygons:
        chart = charts[frozenset(f.vertices)]
        for loop, vertex in zip(f.loop_indices, f.vertices):
            for layer in mesh.uv_layers:
                layer.data[loop].uv = chart[vertex]


def layout_lod1_uv0(lod1_objs):
    target = lod1_objs[0]
    reduced = measure(target.data.materials[0], low=True)
    for layer in target.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    target.modifiers.clear()
    target.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(lod1_objs, low=True)
