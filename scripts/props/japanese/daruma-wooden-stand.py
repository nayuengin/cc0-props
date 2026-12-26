"""Vermilion papier-mâché daruma. Sculpted hood, ink and gilding on a recessed lacquer stand."""

import math

import bpy
import bmesh
import numpy as np
from mathutils import Vector

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id": "daruma-wooden-stand",
    "name_ja": "黒漆の台座とだるま",
    "name_en": "Traditional Lacquered Daruma on Stand",
    "category": "new-year", "ao_samples": 512,
    "budget_tier": "small",
    "tex_res": 1024,
    "tags": [
        "だるま", "達磨", "張り子", "縁起物", "置物", "漆", "金彩", "正月", "必勝祈願",
        "daruma", "figurine", "lucky charm", "papier-mache", "lacquer", "japanese", "decor",
    ],
    "description_ja": (
        "丸い胴を朱色に塗った、張り子のだるまです。"
        "顔は胴から一段くぼませ、眉やひげを墨で描き、お腹には金色で「吉」の字を入れました。"
        "両目の入った姿で、四隅を落とした黒漆の台座に載っています。"
    ),
    "description_en": (
        "A vermilion papier-mache daruma with both eyes painted in. The face sits in a real recess below a rolled "
        "hood edge, with ink brows and whiskers, a gilt good-luck character on the belly and a carved seat "
        "in a black lacquer plinth with cut corners."
    ),
    "closeup_targets": [
        ("recessed_face_and_brows", (0.0, -0.062, 0.116), (0.050, -0.170, 0.040)),
        ("gilded_belly_character", (0.0, -0.058, 0.057), (-0.045, -0.160, 0.030)),
        ("figure_seated_on_plinth", (0.022, -0.034, 0.031), (0.075, -0.140, 0.045)),
        ("plinth_ground_contact", (0.066, -0.060, 0.005), (0.090, -0.130, 0.035)),
    ],
    "cross_sections": [
        ("nose_belly_and_seat", "X", 0.0),
        ("eye_layers_and_recess", "X", 0.018),
    ],
}

TAU = math.tau

# Egg: elliptical plan, taller above its equator and fuller below it.
A, B, C_UP, C_DN = 0.068, 0.063, 0.086, 0.062
P_UP, P_DN = 2.15, 2.5
PLINTH_TOP, SEAT_DEPTH = 0.030, 0.004
CENTER = Vector((0.0, 0.0, PLINTH_TOP - SEAT_DEPTH + C_DN))

# Face axis; (u, v) are angles in radians to the viewer's right and up from it.
TILT = math.radians(24.0)
FWD = Vector((0.0, -math.cos(TILT), math.sin(TILT)))
UP = Vector((0.0, math.sin(TILT), math.cos(TILT)))
RIGHT = Vector((1.0, 0.0, 0.0))
WIN_U, WIN_V, WIN_P = 0.70, 0.51, 2.2
def radius(d):
    """Distance from CENTER to the egg surface along unit direction d."""
    rho = math.hypot(d.x / A, d.y / B)
    c, p = (C_UP, P_UP) if d.z >= 0.0 else (C_DN, P_DN)
    return (rho ** p + abs(d.z / c) ** p) ** (-1.0 / p)


def axis_dir(u, v):
    a = math.hypot(u, v)
    if a < 1e-9:
        return FWD.copy()
    s = math.sin(a) / a
    return FWD * math.cos(a) + RIGHT * (u * s) + UP * (v * s)


def window(beta):
    """Angular reach of the face opening: rounded shield with a shallow dip at the hood centre."""
    reach = (abs(math.cos(beta) / WIN_U) ** WIN_P + abs(math.sin(beta) / WIN_V) ** WIN_P) ** (-1.0 / WIN_P)
    off_top = math.remainder(beta - math.pi / 2.0, TAU)
    dip = 0.09 * math.exp(-((off_top / 0.35) ** 2))
    return reach * (1.0 + 0.05 * math.sin(beta)) * (1.0 - dip)


def window_skew(phi):
    """Shift toward equal turning so the tight ends of the opening get the denser vertices."""
    e = 1.0 / (WIN_P - 1.0)
    u = math.copysign(WIN_U * (WIN_U * abs(math.cos(phi))) ** e, math.cos(phi))
    v = math.copysign(WIN_V * (WIN_V * abs(math.sin(phi))) ** e, math.sin(phi))
    return 0.6 * math.remainder(math.atan2(v, u) - phi, TAU)


def face_point(u, v, lift=0.0):
    """Point on the recessed face skin, 3 mm below the egg at the centre and 5 mm at the edge."""
    d = axis_dir(u, v)
    w = min(math.hypot(u, v) / window(math.atan2(v, u)), 1.2)
    return CENTER + d * (radius(d) - 0.0030 - 0.0022 * w * w + lift)


def octagon(inset, z):
    """Plinth plan with cut corners, offset inward by inset."""
    hx, hy, cut = 0.076, 0.070, 0.014
    x, y = hx - inset, hy - inset
    corner = cut + inset * (math.sqrt(2.0) - 1.0)
    xv, yv = hx - corner, hy - corner
    return [(x, -yv, z), (x, yv, z), (xv, y, z), (-xv, y, z), (-x, yv, z), (-x, -yv, z), (-xv, -y, z), (xv, -y, z)]


# A single continuous skin from the nose through the inset cheek to the back pole.
def figure(material, n):
    spans = (0, .016, .038, .073, .112, .159, .215, .278, .345, .41,
             .475, .54, .606, .672, .738, .804, .87, .935)
    cheeks = ((.120,.0037), (.198,.0007), (.415,0), (.674,0), (.852,0), (.956,0))
    points = [face_point(0,0,.0046)]
    uv = [(270,235)]
    sh = {}
    for row in range(len(cheeks)+len(spans)):
        for k in range(n):
            phi = TAU*(.25+k/n)
            stage = max(0,row-len(cheeks))
            beta = phi+window_skew(phi)*max(0,1-stage/5)
            a = window(beta)
            if row<len(cheeks):
                share, lift = cheeks[row]
                u,v = a*share*math.cos(beta), a*share*math.sin(beta)
                p = face_point(u,v,lift)
                uv.append((270+350*u,235+350*v))
            else:
                t = spans[stage]
                u = a+(math.pi-a)*t
                d = axis_dir(u*math.cos(beta),u*math.sin(beta))
                p = CENTER+d*(radius(d)+(-.0016,.0012,.0007)[stage] if stage<3 else radius(d))
                p.z = max(.0277,p.z)
                if not stage:
                    uv.append((270+350*a*math.cos(beta),235+350*a*math.sin(beta)))
                else:
                    uv.append(None)
                sh[len(points)] = (k,1006-(875*t if t<=.28 else 245+(t-.28)*373))
            points.append(p)
    points.append(CENTER-FWD*radius(-FWD))
    ob = skin("Daruma", points, n, material, True)
    # Maintain a continuous polar chart on the face and a crown seam behind the brow.
    def chart(i,face):
        if len(points)-1 in face:
            if i==len(points)-1:
                return 756,425
            a = TAU*((i-1)%n)/n
            return 756+32*math.cos(a),425-32*math.sin(a)
        if min(face)<=len(cheeks)*n:
            return uv[i]
        k,y = sh[i]
        if k==0 and any(sh[j][0]==n-1 for j in face):
            k = n
        return 16+992*k/n,y
    return ob,chart


def skin(name, points, n, mat, tips):
    bm = bmesh.new()
    bm.loops.layers.float_vector.new("brush")
    vs = [bm.verts.new(p) for p in points]
    rings = vs[1:-1] if tips else vs
    def connect(a,b,c,d):
        bm.faces.new((a,b,c,d))
    for i in range(0,len(rings)-n,n):
        for k in range(n):
            j = (k+1)%n
            connect(rings[i+k], rings[i+j], rings[i+j+n],rings[i+k+n])
    if tips:
        for k in range(n):
            j = (k+1)%n
            bm.faces.new((vs[0],rings[k],rings[j]))
            bm.faces.new((vs[-1],rings[k-n],rings[j-n]))
    else:
        bm.faces.new(rings[:n])
        bm.faces.new(rings[-n:])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return new_mesh_object(name,bm,mat,auto_smooth_deg=61 if tips else 22,weighted_normal=False)


def plinth(material):
    profile = ((.002,0), (0,.002), (0,.009), (.003,.012), (.0064,.013),
               (.0064,.018), (.001,.0195), (.001,.0268), (.0042,PLINTH_TOP))
    pts = [p for d,z in profile for p in octagon(d,z)]
    for r,z in ((.042,.030),(.039,.0289),(.038,.0277)):
        for i in range(8):
            a = TAU*(i-.5)/8
            pts.append((r*math.cos(a),r*math.sin(a),z))
    ob = skin("Recessed plinth",pts,8,material,False)
    def chart(i,face):
        x,y,z = pts[i]
        if max(face)<8:
            return 664+1210*x,122-1210*y
        if min(face)>=len(pts)-8:
            return 894+2400*x,122+2400*y
        row,k = divmod(i,8)
        if k==0 and any(j%8==7 for j in face):
            k=8
        return 560+55*k, (234,242,254,262,270,290,300,313,322,346,355,366)[row]
    return ob,chart


def assemble(material, low=False):
    obs = []
    for ob, chart in (figure(material, 24 if low else 36), plinth(material)):
        mesh = ob.data
        brush = mesh.attributes["brush"]
        for face in mesh.polygons:
            indices = tuple(face.vertices)
            for j,i in zip(face.loop_indices,indices):
                brush.data[j].vector = (*chart(i,indices),0)
        obs.append(ob)
    return obs

def paint():
    y,x = np.mgrid[:1024,:1024].astype(np.float32)+.5
    rng = np.random.default_rng(606)
    noise = rng.normal(size=x.shape).astype(np.float32)
    fibres = sum(np.roll(noise,(i,i//3),(0,1)) for i in range(-3,4))
    rgb = np.empty((*x.shape,3),np.float32)
    rgb[:] = (.674,.036,.012)
    ht = .066*noise+.022*fibres
    rough = .439+.021*noise+.012*fibres
    metal = np.zeros_like(x)
    black = (.012,.008,.009)
    gilding = (.974,.57,.11)
    def ink(distance,color=black,rise=.19):
        m = np.clip(.5-distance,0.,1.)
        rgb[:] += (color-rgb)*m[...,None]
        ht[:] += rise*m
        if color==gilding:
            metal[:] = np.maximum(metal,m*.78)
            rough[:] += (.304-rough)*m

    # All coordinates are on the unrolled skin; no loose letters or eye disks.
    board = (x>540)&(y<387)
    rgb[board] = (.019,.009,.011)
    rough[board] = .302+noise[board]*.016
    ht[board] = .011*noise[board]
    rgb[board] *= (1+.074*np.sin(y[board]*.492+np.sin(x[board]*.036)+.096*fibres[board]))[:,None]
    ink(np.maximum(abs(y-280)-4.8,537-x),gilding)
    u,v = x-270,y-235
    absu = abs(u)
    rgb[(x<535)&(y<460)] = (.931,.676,.424)
    r = np.hypot(absu-100,v-24)
    ink(r-68)
    ink(r-61,(.98,.928,.799))
    ink(r-33)
    ink(np.hypot(u-100*np.sign(u)+9,v-35)-7,(.99,.969,.906))
    def arc(start, end, center, curvature, width, taper, color=black, swing=0):
        t = (absu-start)/(end-start)
        h = center-curvature*(t-.5)**2+swing*(t-.5)
        span = np.maximum(start-absu,absu-end)
        thick = width*(.098+.902*np.maximum(0,np.sin(math.pi*np.clip(t,0,1)))**taper)
        ink(np.maximum(span,abs(v-h)-thick),color)
    arc(10,195,118,236,21,.77,swing=-7)
    arc(22,185,124,227,4.5,.61,gilding,-7)
    arc(90,202,107,165,4,.7,swing=-40)
    arc(19,203,-77,-208,15,.83,swing=25)
    arc(39,179,-98,-109,5,.84,swing=3)
    arc(69,199,-61,-147,4.8,1,swing=21)
    ink(np.maximum(absu-34,abs(v+102+u*u*.009)-4),(.626,.016,.012))
    ink(np.maximum(absu-25,abs(v+34-.025*u*u)-2.1))
    # 吉, painted with rounded stroke terminals on the belly.
    a,b = abs(x-512),y-856
    for xx,yy,w,h in [(0,37,38,5),(0,28,5,31),(0,4,31,4),
                      (0,-17,31,4),(26,-36,5,23),(0,-56,30,4)]:
        dx,dy = abs(a-xx)-w+3,abs(b-yy)-h+3
        ink(np.hypot(np.maximum(dx,0),np.maximum(dy,0))-3,gilding)
    for off,w in [(0,8),(18,3.3)]:
        t = np.clip((b+104)/216,0,1)
        ink(np.maximum(abs(a-86-off-24*np.sin(t*math.pi))-w*(.13+.87*np.sin(math.pi*t)),
                       abs(b-4)-108),gilding)
    rgb *= (1+noise*.031+fibres*.012)[...,None]
    return mat_relief("Vermilion and gold",rgb.clip(0,1),ht,rough,metal)


def build():
    return {"objects":assemble(paint())}


def layout_uv0(opaque_objs):
    for ob in opaque_objs:
        mesh = ob.data
        brush = mesh.attributes["brush"]
        for layer in mesh.uv_layers:
            for p,b in zip(layer.data,brush.data,strict=True):
                x,y,_ = b.vector
                p.uv = x/1024,y/1024
        mesh.attributes.remove(brush)
        for f in mesh.polygons:
            if abs(f.normal.z)>.999999 or ob==opaque_objs[1]:
                f.use_smooth = False
        mesh.update()


def layout_lod1_uv0(lod1_objs):
    for dup,part in zip(lod1_objs,assemble(lod1_objs[0].data.materials[0],True),strict=True):
        for layer in dup.data.uv_layers:
            part.data.uv_layers.new(name=layer.name)
        dup.modifiers.clear()
        dup.data = part.data
        bpy.data.objects.remove(part,do_unlink=True)
    layout_uv0(lod1_objs)


def build_colliders(col):
    from pipeline.craft_lib import make_lathe
    pts = [q for d,z in ((.002,0),(.002,.030)) for q in octagon(d,z)]
    bm = bmesh.new()
    for p in pts:
        bm.verts.new(p)
    bmesh.ops.convex_hull(bm,input=bm.verts[:])
    base = new_mesh_object("UCX_daruma-wooden-stand_01",bm,col=col,weighted_normal=False)
    egg = make_lathe("UCX_daruma-wooden-stand_02",
                     [(.032,.028),(.064,.064),(.068,.094),(.05,.15),(.018,.174)],10,
                     close_bottom=True,close_top=True,col=col)
    egg.modifiers.clear()
    for v in egg.data.vertices:
        v.co.y *= B/A
    egg.data.update()
    return [base,egg]
