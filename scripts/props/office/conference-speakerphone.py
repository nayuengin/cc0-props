"""Twelve-sided meeting speaker with a perforated grille and three inset switches."""
from math import sin, cos, pi, atan2, tau
import bpy
import numpy as np

from pipeline.turned import turn
from pipeline.pbr_materials import mat_relief
from pipeline.craft_lib import apply_smooth_by_angle, make_lathe


PROP_META = {
    "id": "conference-speakerphone", "name_ja": "会議用スピーカーフォン", "name_en": "Conference Speakerphone",
    "category": "office", "budget_tier": "small", "tex_res": 1024, "ao_samples": 256,
    "tags": ["オフィス", "会議室", "Web会議", "スピーカー", "マイク", "音響", "卓上", "会議",
             "speakerphone", "conference", "meeting", "office", "speaker", "microphone", "audio"],
    "description_ja": "会議テーブルに置く直径約15cmのスピーカーフォンです。12面の外装に、マイク・通話・音量のボタンを並べました。天板は細かな穴の凹凸を法線マップで表現しています。",
    "description_en": "A compact tabletop speakerphone with a twelve-sided shell and three rubber controls. The grille perforations are relief-mapped. Static model.",
    "closeup_targets": [
        ("Grille surround", (0,-.052,.055), (.013,-.027,.041)),
        ("Phone control", (0,-.065,.037), (.016,-.049,.023)),
        ("Lower seam", (.032,-.065,.024), (.032,-.048,.012)),
        ("Rubber foot", (.015,-.051,.002), (.013,-.041,-.024)),
    ],
    "cross_sections": [("Centre switch", "X", .0004), ("Housing seam", "Z", .024)],
}

# Last coordinate gives the height of each row on the atlas.
SHELL = [(0, 0, 0), (53, 0, 553), (54, .65, 562), (54, 2.8, 577),
         (57, 2.8, 594), (59.5, 4.3, 610), (73.4, 21.8, 703), (73.6, 22.6, 712),
         (73.1, 23, 719), (73.1, 23.5, 730), (74, 23.9, 736), (74, 24.7, 743),
         (58, 50.7, 886), (57, 51.7, 894), (54.3, 52.5, 910), (53.8, 52.8, 919),
         (53.5, 53.5, 935), (52, 53.5, 958), (51.7, 53.2, 970), (51.1, 55.1, 985),
         (49.9, 56, 1005), (0, 56, 0)]
KEY = [(0, -1.7, 0), (7.85, -1.7, 223), (7.85, .78, 236), (7.15, 1.32, 242),
       (6.42, 1.32, 251), (6.42, 1.73, 258), (6, 2.08, 266), (5.3, 2.20, 274), (0, 2.2, 0)]
KEYS = [616, 775, 934]


def colour_maps():
    y, x = np.mgrid[:1024, :1024].astype(np.float32)+.5
    grain = np.random.default_rng(8047).uniform(-.5, .5, x.shape).astype(np.float32)
    rgb = np.empty((*x.shape, 3), np.float32)
    rgb[:] = (.045, .052, .06)
    height = .055*grain
    rough = .49+.063*grain
    metal = np.zeros_like(x)
    foot = ((y > 534) & (y < 583)) | ((y > 714) & (y < 733)) | ((x > 529) & (y < 534))
    rgb[foot] = (.012, .014, .016)
    rough[foot] += .18
    ring = (y >= 927) & (y < 965)
    rgb[ring] = (.254, .695, .495)
    rough[ring] = .24
    edge = y >= 966
    rgb[edge] = (.16, .18, .2)
    metal[edge] = .74
    # Staggered apertures in the metal grille. Keep the rim continuous.
    r = np.hypot(x-267, y-267)
    mask = r < 258
    row = np.floor((y-267)/9.5+.5)
    dx = (x-267+5.5*(row+1)) % 11-5.5
    dy = y-267-9.5*row
    dist = np.hypot(dx,dy)
    hole = np.clip((3.86-dist)/1.48, 0, 1)*(np.hypot(x-dx-267, y-dy-267) < 238)
    metal[mask] = .73*(1-hole[mask])
    height[mask] -= 2.2*hole[mask]
    rgb[mask] = (1-.977*hole[mask,None])*np.array([.164,.178,.186])
    rough[mask] = .41+.36*hole[mask]
    ink = np.zeros_like(x, dtype=bool)
    for i, cx in enumerate(KEYS):
        u, v = x-cx, y-99
        def line(ax, ay, bx, by, width=3.6):
            t = ((u-ax)*(bx-ax)+(v-ay)*(by-ay))/((bx-ax)**2+(by-ay)**2)
            t = t.clip(0,1)
            return (u-ax-t*(bx-ax))**2+(v-ay-t*(by-ay))**2 < width**2
        pad = (u*u+v*v < 68**2) | ((abs(u) < 75) & (y > 254) & (y < 284))
        rgb[pad] = (.069,.079,.084)
        if i == 0:
            mic = line(0,0,0,21,10)
            arc = abs(np.hypot(u,v)-20)<3.4
            ink |= mic | (arc & (v<=0)) | line(0,-20,0,-32) | line(-12,-32,12,-32)
            ink |= line(-20,0,-20,7) | line(20,0,20,7)
        elif i == 1:
            bend = np.hypot(u-29,v-29)
            ink |= (abs(bend-48)<6.7) & (u<20) & (v<20)
            ink |= line(-24,20,-13,14,9.7) | line(20,-24,14,-13,9.7)
        else:
            ink |= ((u>=-30)&(u<=-18)&(abs(v)<11)) | ((u>=-20)&(u<0)&(abs(v)<26+.87*u))
            a = np.hypot(u+8,v)
            ink |= ((abs(a-23)<3.4) | (abs(a-37)<3.4)) & (u>5) & (abs(v) < .85*(u+8))
    rgb *= (1+.114*grain)[...,None]
    rgb[ink] = (.88,.93,.89)
    height[ink] += .38
    return rgb, height, rough, metal


def part(i, mat, low):
    profile = KEY if i else SHELL
    n = (8 if low else 12) if i else (24 if low else 36)
    obj = turn("Push switch" if i else "Speaker", [(r,z) for r,z,_ in profile], n, mat)
    if i:
        a = (i-2)*pi/6 - pi/2
        tilt = atan2(26, 16*cos(pi/12))
        for v in obj.data.vertices:
            x,y,z = v.co
            radial = .066*cos(pi/12) - y*cos(tilt) + z*sin(tilt)
            v.co = (radial*cos(a)-x*sin(a), radial*sin(a)+x*cos(a),
                    .0377+y*sin(tilt)+z*cos(tilt))
    else:
        for v in obj.data.vertices:
            if v.index in (0,len(obj.data.vertices)-1):
                continue
            j,k = divmod(v.index-1, n)
            r,z,_ = profile[j+1]
            a = tau*k/n+pi/12
            if 4 <= j+1 <= 13:
                r *= cos(pi/12)/cos((a+pi/12)%(pi/6)-pi/12)
            v.co = (.001*r*cos(a), .001*r*sin(a), .001*z)
    obj.data.update()
    apply_smooth_by_angle(obj, 22, weighted_normal=False)
    return obj


def build():
    mat = mat_relief("Grille and controls", *colour_maps())
    return {"objects": [part(i, mat, False) for i in range(4)]}


def layout_uv0(opaque_objs, low=False):
    for i,obj in enumerate(opaque_objs):
        profile = KEY if i else SHELL
        mesh = obj.data
        n = (len(mesh.vertices)-2)//(len(profile)-2)
        assert len(mesh.vertices) == (len(profile)-2)*n+2
        normals = [(0,0,0)]*len(mesh.loops)
        for f in mesh.polygons:
            top, bottom = len(mesh.vertices)-1 in f.vertices, 0 in f.vertices
            seam = any((j-1)%n == n-1 for j in f.vertices)
            rows = [(j-1)//n+1 for j in f.vertices]
            for v,loop,row in zip(f.vertices, f.loop_indices, rows):
                k = (v-1)%n
                if top or bottom:
                    cx,cy,r = ((KEYS[i-1],99,59) if top else (KEYS[i-1],192,14)) if i else (
                        (267,267,247) if top else (653,414,104))
                    a = tau*k/n+(0 if i else pi/12)
                    if v == 0 or v == len(mesh.vertices)-1:
                        r = 0
                    x, y = cx+r*cos(a), cy+r*sin(a)*(1 if top else -1)
                    normals[loop] = tuple(f.normal)
                else:
                    u = 1 if k == 0 and seam else k/n
                    x = KEYS[i-1]+137*(u-.5) if i else 16+992*u
                    y = profile[row][2]
                    if not i and min(rows) in (5, 11):
                        normals[loop] = tuple(f.normal)
                for layer in mesh.uv_layers:
                    layer.data[loop].uv = (x/1024, y/1024)
        mesh.normals_split_custom_set(normals)
        mesh.update()


def layout_lod1_uv0(lod1_objs):
    for i,dup in enumerate(lod1_objs):
        low = part(i, dup.data.materials[0], True)
        for layer in dup.data.uv_layers:
            low.data.uv_layers.new(name=layer.name)
        dup.modifiers.clear()
        dup.data = low.data
        bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(lod1_objs, True)


def build_colliders(col):
    shape = make_lathe("UCX_conference-speakerphone_01", [(.054,0), (.074,.024), (.055,.056)],
                       12, close_bottom=True, close_top=True, col=col)
    shape.modifiers.clear()
    for v in shape.data.vertices:
        x,y,z = v.co
        a = pi/12
        v.co = (x*cos(a)-y*sin(a), y*cos(a)+x*sin(a), z)
    shape.data.update()
    return [shape]
