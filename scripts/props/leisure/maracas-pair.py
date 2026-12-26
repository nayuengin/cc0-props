"""Pair of lacquered maracas, supported at both the grip and the widest part of each shell."""
from math import atan, cos, sin, pi, tau
import bpy
import numpy as np

from pipeline.craft_lib import make_lathe
from pipeline.pbr_materials import mat_relief
from pipeline.turned import turn

PROP_META = {
    "id": "maracas-pair", "name_ja": "木製マラカスのペア", "name_en": "Sun and Diamond Maracas",
    "category": "leisure", "budget_tier": "small", "tex_res": 1024, "ao_samples": 256,
    "tags": ["マラカス", "楽器", "打楽器", "パーカッション", "リズム", "シェイカー", "音楽室", "木製",
             "maracas", "percussion", "shakers", "instrument", "rhythm", "music"],
    "description_ja": "太陽とひし形の模様を描いた、長さ23.5cmのマラカスです。カエデの柄と色鮮やかな胴がどちらも床に触れるように、2本を並べました。",
    "description_en": "Two 23.5 cm wooden shakers painted with ochre suns and turquoise diamonds. Each rests on its maple grip and rounded shell.",
    "closeup_targets": [
        ("Sun", (-.054,.050,.093), (.006,-.019,.098)),
        ("Diamonds", (.054,.052,.093), (.018,.021,.099)),
        ("Lacquer collar", (-.054,-.017,.042), (.041,-.027,.061)),
        ("Bearing surfaces", (.054,-.092,.002), (.013,-.013,-.054)),
    ],
    "cross_sections": [("Sun shaker", "X", -.054), ("Diamond shaker", "X", .054)],
}

PROFILE = [(0,0), (6,1), (11,4), (14,10), (17,21), (17.5,30), (16,41),
           (12.5,54), (11,72), (12,88), (15,94), (16,96), (16,100), (14,102),
           (16,106), (25,115), (35,124), (43,136), (47,150), (48,168), (46,187),
           (40,205), (31,219), (18,230), (8,234), (0,235)]
# Rows in a half-atlas. Allow more resolution around the two beads under the shell.
ROWS = [18,25,33,46,59,73,86,107,126,135,141,148,155,162,
        186,209,239,268,303,342,378,411,447,476]


def pigments(x, y):
    v = y%512
    u = (x-16)/992
    rgb = np.empty((*x.shape,3),np.float32)
    red, blue = (.69,.055,.018), (.013,.303,.256)
    gold, ivory, ink = (.97,.42,.053), (.944,.739,.383), (.234,.043,.014)
    rgb[:] = (.69,.353,.102)
    rgb[(v>=136)&(v<146)] = (.42,.169,.038)
    rgb[(v>=151)&(v<156)] = ink
    rgb[(v>=164)] = ivory
    a = np.abs(v-313)
    rgb[(a>88)&(a<122)] = red
    rgb[(a>124)&(a<132)] = gold
    rgb[(a>135)&(a<141)] = blue
    rgb[(a>81)&(a<85)] = ink
    turns = np.abs((u*20+.5)%1-.5)
    rgb[np.abs(a-(95+turns*37))<4.8] = ivory
    rgb[(a>116)&(a<119)] = gold
    # A repeating rosette on one shell and a lozenge on the other, closed around the UV seam.
    dx = ((u*4+.5)%1-.5)*248
    dy = (v-313)*1.48
    r = np.hypot(dx,dy)
    angle = np.arctan2(dy,dx)
    diamond = abs(dx)+abs(dy)
    right = y>512
    rays = (np.cos(10*angle)*.5+.5)**2
    rgb[(r<54+54*rays)&~right] = gold
    rgb[(r<50+45*rays)&~right] = red
    rgb[(r<48)&~right] = ink
    rgb[(r<44)&~right] = gold
    rgb[(r<37)&~right] = red
    rgb[(diamond<115)&right] = blue
    rgb[(diamond<85)&right] = ivory
    rgb[(diamond<65)&right] = blue
    rgb[(diamond<31)&right] = gold
    rgb[(diamond<22)&right] = red
    gap = (124-abs(dx))+.8*abs(abs(dy)-66)
    rgb[(gap<36)&~right] = blue
    rgb[(gap<36)&right] = red
    rgb[gap<13] = gold
    rgb[v>481] = (.63,.319,.083)
    rgb[(v>481)&(x>500)] = ivory
    return rgb


def paint():
    y,x = np.mgrid[:1024,:1024].astype(np.float32)+.5
    v = y%512
    u = (x-16)/992
    rng = np.random.default_rng(1107)
    noise = rng.uniform(-1,1,x.shape).astype(np.float32)
    fibres = (np.sin(tau*47*u+2*np.sin(tau*5*u+v*.042))
              + .6*np.sin(tau*113*u+v*.037) + np.sin(tau*21*u-v*.015))
    rgb = np.zeros((*x.shape,3),np.float32)
    for dx in (-.375,-.125,.125,.375):
        for dy in (-.375,-.125,.125,.375):
            rgb += pigments(x+dx,y+dy)*.0625
    wood = (v<164)|(v>481)
    rgb *= (1 + noise*.036 + np.where(wood,.068,.014)*fibres)[...,None]
    height = noise*.05 + np.where(wood,.082,.02)*fibres
    rough = np.where(wood,.412,.28)+.017*(fibres+noise)
    return mat_relief("Painted maple", rgb, height, rough)


def orient(ob, side, n):
    # A pair of points straddles the table on each contact ring, even on the reduced mesh.
    a = pi/n
    c = cos(pi/20)
    b = atan((47-17)*c/(150-21))
    y0 = (235*cos(b)+8*c*sin(b)-1)/2
    z0 = 17*c*cos(b)-21*sin(b)
    for v in ob.data.vertices:
        px,py,t = v.co*1000
        x,y = (px*cos(a)+py*sin(a))/cos(a), (py*cos(a)-px*sin(a))*c/cos(a)
        h = z0+t*sin(b)-y*cos(b)
        assert h > -.001
        v.co = ((x+side*54)*.001, (t*cos(b)+y*sin(b)-y0)*.001, max(0,h)*.001)
    ob.data.update()


def build():
    mat = paint()
    parts = [turn(label, PROFILE, 20, mat, 53) for label in ("Sun","Lozenge")]
    for side,ob in zip((-1,1), parts):
        orient(ob, side, 20)
    return {"objects": parts}


def layout_uv0(opaque_objs, n=20):
    for i,obj in enumerate(opaque_objs):
        mesh = obj.data
        assert len(mesh.vertices) == len(ROWS)*n+2
        for f in mesh.polygons:
            top, bottom = len(mesh.vertices)-1 in f.vertices, 0 in f.vertices
            seam = any((j-1)%n == n-1 for j in f.vertices)
            for v,loop in zip(f.vertices,f.loop_indices):
                row,k = divmod(v-1,n)
                if top or bottom:
                    a = tau*k/n
                    r = (12 if top else 9) if 0<=row<len(ROWS) else 0
                    x = (780 if top else 245)+r*cos(a)
                    y = 495+r*sin(a)*(1 if top else -1)
                else:
                    u = 1 if k==0 and seam else k/n
                    x = 16+992*u
                    y = ROWS[row]
                for layer in mesh.uv_layers:
                    layer.data[loop].uv = (x/1024,(y+i*512)/1024)


def layout_lod1_uv0(lod1_objs):
    for side,obj in zip((-1,1),lod1_objs):
        part = turn("Reduced", PROFILE, 12, obj.data.materials[0], 53)
        for layer in obj.data.uv_layers:
            part.data.uv_layers.new(name=layer.name)
        orient(part,side,12)
        obj.modifiers.clear()
        obj.data = part.data
        bpy.data.objects.remove(part, do_unlink=True)
    layout_uv0(lod1_objs, 12)


def build_colliders(col):
    shells = []
    grip = [(9,2), (17,21), (15,109)]
    head = [(17,105), (47,150), (46,187), (34,215), (11,234)]
    for side in (-1,1):
        for curve in (grip,head):
            part = make_lathe(f"UCX_maracas-pair_{len(shells)+1:02d}", [(r*.001,t*.001) for r,t in curve],
                              8, close_bottom=True, close_top=True, col=col)
            part.modifiers.clear()
            orient(part,side,8)
            shells.append(part)
    return shells
