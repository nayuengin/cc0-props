"""Two carved court dolls on individual brocade plinths, each cut from a continuous shell."""
from math import cos, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief


PROP_META = {
    "id": "hina-imperial-pair", "category": "hinamatsuri", "budget_tier": "small",
    "tex_res": 1024, "ao_samples": 512, "studio_backdrop": (.31,.265,.246),
    "name_ja": "松と梅の親王飾り", "name_en": "Imperial Hina Dolls with Pine and Plum",
    "tags": ["ひな祭り", "雛人形", "ひな人形", "お内裏様", "お雛様", "男雛", "女雛", "親王飾り",
             "桃の節句", "笏", "扇", "松", "梅", "hina dolls", "hinamatsuri", "imperial couple", "fan", "Japan"],
    "description_ja": "錦の台に座る二人のひな人形です。向かって左の男雛は紺の衣に笏、右の女雛は朱の重ね衣に花扇を合わせました。台を含めた高さは男雛が15.4cm、女雛が12.4cmです。",
    "description_en": "Two seated Hina dolls on brocade stands. The emperor in navy holds a ceremonial baton and the empress in vermilion opens a floral fan. They stand 15.4 and 12.4 cm tall including the bases.",
    "closeup_targets": [
        ("Court cap", (-.059, -.006, .116), (-.04,-.101,.028)),
        ("Baton and hands", (-.059,-.037,.052), (.032,-.071,.015)),
        ("Fan and sleeves", (.059,-.029,.058), (.032,-.105,.029)),
        ("Brocade edge", (.099,-.032,.013), (.064,-.063,-.014)),
    ],
    "cross_sections": [("Baton", "X", -.058), ("Fan", "X", .06), ("Cushions", "Z", .017)],
}

# Vertical sections in mm. Each interval is unrolled into its own panel
# where the surface changes from lacquer to silk, porcelain or metal.
BASE = [(51.8,42.3,0), (53,43.5,1.2), (53,43.5,5.3), (52,42.5,6.3),
        (52,42.5,19), (50.4,40.9,22)]
ROBE = [(47,36,22), (49.8,38,26), (49.5,36,34), (46,30,45),
        (43,28,52), (39,26,59), (35,23,68), (26,18,77), (11,11,81)]
LORD = [(11,11,81), (15,15.1,84.4), (18.4,18.3,92), (18.8,18.6,99),
        (18.2,17.7,105), (15,15.5,110), (14.1,14,113)]
LADY = [(11,11,81), (20,15,82.3), (26.6,20.3,88), (27,21.4,96),
        (24,19,103), (16.7,14.2,107.5), (8,7,110)]
CAP = [(14.1,14,113), (15.1,14.6,115.3), (9,9,118), (8,7,120), (8,7,122.3),
       (6,6,125), (6,6,152.5), (4.8,4.8,154)]
CROWN = [(8,7,110), (10,6.5,112), (9.4,5,114), (12.5,4,117), (12,3,120)]


def figures(low):
    points, charts = [], {}
    samples = [j for j in range(-8,8) if not low or j%4 != 2]

    def vertex(x,y,z):
        points.append((origin+x,y,z))
        return len(points)-1

    def face(ids, uv):
        charts[tuple(ids)] = dict(zip(ids,uv,strict=True))

    def disc(row, z, u, v, sx, sy, sign):
        pole = vertex(0,0,z)
        for i in range(len(row)):
            ids = (pole,row[i-1],row[i])[::sign]
            face(ids, [(u+(points[j][0]-origin)*sx,v+sign*sy*points[j][1]) for j in ids])

    def belt(a,b,v,w,lo,hi):
        for i in range(len(a)):
            j = (i+1)%len(a)
            u,t = [lo+(hi-lo)*k/len(a) for k in (i,i+1)]
            face((a[i],a[j],b[j],b[i]), ((u,v),(t,v),(t,w),(u,w)))

    # Reserve most of the plinth strip for the broad flats between corners.
    border = [0,61,67,73,120,169,175,181,240,301,307,313,360,409,415,421,480]

    def join(a,b,v,w,opening=False,rim=False):
        for i,k in enumerate(samples):
            if opening and k in (-1,0):
                continue
            j = (i+1)%len(a)
            s = (samples[j] if j else 8)+8
            u = left+(border[k+8] if rim else 30*(k+8))
            t = left+(border[s] if rim else 30*s)
            face((a[i],a[j],b[j],b[i]), ((u,v),(t,v),(t,w),(u,w)))

    for woman,origin in enumerate((-59,59)):
        left = 16+512*woman
        base = []
        for a,b,z in BASE:
            row = []
            for j in samples:
                dx,dy = [(0,-1),(.89,-1),(.971,-.964),(1,-.87),(1,0)][j%4]
                for _ in range((j//4)%4):
                    dx,dy = -dy,dx
                row.append(vertex(a*dx,b*dy,z))
            if base:
                join(base,row,last,16+4*z,rim=True)
            else:
                disc(row,z,left+83,926,1.54,1.82,-1)
            base,last = row,16+4*z

        gown = []
        for i,(a,b,z) in enumerate(ROBE):
            row = []
            for j in samples:
                t = tau*j/16
                # Two gathered sleeves break the ellipse at either side of the lap.
                fold = [0,1.1,1.8,3.7,5.1,4.1,2.1,1,0][i]
                depth = [0,1.1,1.35,.3,0][min(4,abs(j))]
                row.append(None if (i,j)==(4,0) else vertex(a*sin(t),-b*cos(t)-depth*fold,z))
            if i:
                join(gown[-1],row,last,154+4*(z-22),i in (4,5))
            else:
                join(base,row,119,132)
            gown.append(row)
            last = 154+4*(z-22)

        old = gown[-1]
        for section,v0,density in [((LADY if woman else LORD),417,5.35),
                                   ((CROWN if woman else CAP),622,2.98)]:
            for i,(a,b,z) in enumerate(section[1:],1):
                row = []
                for j in samples:
                    t = tau*j/16
                    x,y,h = a*sin(t),-b*cos(t),z
                    if section is LADY and i in (2,3,4):
                        # Recessed temples framed by the sides of the coiffure.
                        if abs(j)==1:
                            y += 1.45
                        elif abs(j)==2:
                            y -= 2.45
                    if section is CAP and i in (3,4) and abs(j)==4:
                        x *= 2.78
                    if section is CROWN and i>=3:
                        h += (4 if i==4 else 1.7)*cos(t*6)
                    row.append(vertex(x,y,h))
                join(old,row,v0+density*(section[i-1][2]-section[0][2]),v0+density*(z-section[0][2]))
                old = row
        disc(old,120 if woman else 154,left+409,953,4.4,5.7,1)

        # An eight-sided opening in the lap leads to both hands, then to the
        # rear of the fan or baton. No hidden box or intersecting token.
        perimeter = [(-1,3),(0,3),(1,3),(1,4),(1,5),(0,5),(-1,5),(-1,4)]
        opening = [gown[k][samples.index(j)] for j,k in perimeter]
        fan = [(-4.2,48),(0,46.7),(4.2,48),(23.6,67),(13.1,73),
               (0,75),(-13.1,73),(-23.6,67)]
        baton = [(-2.9,46),(0,45.1),(2.9,46),(5.1,78),(4.3,80),
                 (0,80.6),(-4.3,80),(-5.1,78)]
        outline = fan if woman else baton
        support = [(-7,48.3),(0,49),(7,48.3),(14.2,52),(8,55.5),
                   (0,54.6),(-8,55.5),(-14.2,52)]
        middle = [(-1.4,50),(0,49.7),(1.4,50),(2.2,52),(1.4,54),
                  (0,54.3),(-1.4,54),(-2.2,52)]
        for profile,depth,v,w in [(support,35,774,793), (middle,38,814,836),
                                    (middle,39.5,856,864), (outline,39.5,884,922),
                                    (outline,41.4,943,954)]:
            row = [vertex(x,-depth,z) for x,z in profile]
            belt(opening,row,v,w,left+183,left+325)
            opening = row
        edge = [vertex(.955*x,-42.1,52+.96*(z-52)) for x,z in outline]
        belt(opening,edge,954,962,left+183,left+325)
        pole = vertex(0,-42.1,52)
        for i in range(8):
            ids = pole,edge[i-1],edge[i]
            face(ids, [(left+409+3*(points[j][0]-origin),786+3.1*(points[j][2]-45))
                       for j in ids])
    return points,charts


BLACK = (.014,.009,.012)
IVORY = (.979,.832,.581)
SKIN = (.98,.743,.485)
GOLD = (.965,.604,.152)
OCHRE = (.532,.244,.054)
RED = (.57,.037,.022)
WINE = (.145,.009,.018)
PINK = (.956,.317,.194)
GREEN = (.066,.207,.164)


class Paint:
    """Local coordinates for a padded UV island. Colours are linear RGB."""
    def __init__(self, atlas, box, centre, scale, colour, rough=.46, metal=.01):
        l,b,r,t = box
        self.rgb,self.h,self.r,self.m = [a[b:t,l:r] for a in atlas]
        v,u = np.mgrid[b:t,l:r].astype(np.float32)+.5
        self.x,self.y = (u-centre[0])/scale[0],(v-centre[1])/scale[1]
        self.aa = min(scale)
        self.rgb[:] = colour
        self.r[:] = rough
        self.m[:] = metal

    def ink(self,d,c,met=.02,h=.13,r=.43):
        a = np.clip(.5-self.aa*d,0,1)
        self.rgb += (c-self.rgb)*a[...,None]
        for f,value in ((self.h,h),(self.r,r),(self.m,met)):
            f += (value-f)*a

    def stroke(self,a,b,w,c,met=.02):
        x,y = self.x-a[0],self.y-a[1]
        dx,dy = b[0]-a[0],b[1]-a[1]
        t = np.clip((x*dx+y*dy)/(dx*dx+dy*dy),0,1)
        self.ink(np.hypot(x-t*dx,y-t*dy)-w,c,met,.24,.34)

    def blossom(self,a,b,r,c,phase=0):
        x,y = self.x-a,self.y-b
        ang = np.arctan2(y,x)*5+phase
        edge = np.hypot(x,y)-r*(.84+.15*np.cos(ang))
        self.ink(edge-.16,OCHRE,.43)
        self.ink(edge+.15,c,.13,.29)
        self.ink(np.hypot(x,y)-.29*r,GOLD,.71,.38,.32)


def portrait(p, woman):
    x,y = p.x,p.y
    a = abs(x)
    # The temple curls and centre part follow the round face onto the cheeks.
    reach = 11.8 if woman else 19.5
    line = 23.5+.8*np.sin(.46*a)-.014*a*a if woman else 24.8-.006*a*a
    hair = np.minimum(reach-a-.029*(y-13.5)**2,line-y)
    p.ink(hair,BLACK,.016,.215,.279)
    p.h += (hair<0)*.027*np.cos(4.5*a+.024*y*y)
    cheek = np.exp(-.10*(a-7.1)**2-.145*(y-10.4)**2)
    p.rgb += (.97*np.array((.966,.219,.124))-p.rgb)*(.37*cheek)[...,None]
    eye = a-5.56
    p.ink(np.maximum(abs(eye)-3.0,abs(y-14.7+.103*eye**2)-.31),BLACK,.02,.155,.32)
    p.ink(np.maximum(abs(eye-.18)-2.18,abs(y-18.85+.075*eye**2)-.28),(.118,.052,.033))
    p.h += .78*np.exp(-1.05*x*x-.16*(y-12.4)**2)
    p.ink(np.hypot(x,2.3*(y-11.1))-.61,(.64,.289,.137))
    p.ink(np.maximum(a-1.9,abs(y-7.35-.116*x*x)-.42),(.475,.005,.012))
    p.ink(np.hypot(x,1.7*(y-6.83))-.99,RED,.05,.19,.33)


def embroidery(p, shift=0):
    # Staggered ume medallions, with small loose petals between clusters.
    a = (p.x+5*shift+13*np.floor((p.y+5)/15))%29-14.5
    b = (p.y+5)%15-7.5
    phi = np.arctan2(b,a)*5+shift
    dist = np.hypot(a,b)
    d = dist-3.14-.68*np.cos(phi)
    p.ink(d-.18,OCHRE,.39)
    p.ink(d+.16,IVORY,.119,.24)
    p.ink(dist-1.25,GOLD,.76,.31,.327)
    p.ink(np.hypot(a-5.1,b-2.3)-1.04,PINK,.11)
    p.ink(np.hypot(a+4.7,b+1.8)-.72,GOLD,.61)
    pine = np.minimum(np.hypot(abs(a)-12,b+3),np.hypot(abs(a)-14.5,b+.72))
    p.ink(np.maximum(pine-2.71,-3.5-b),GOLD,.55,.245)
    p.ink(np.hypot(abs(a)-12,b-4.2)-.61,IVORY)
    p.h += .024*np.sin(8*p.x+2*p.y)*np.cos(9*p.y)


def atlas_base():
    field = np.zeros((1024,1024),np.float32)
    return np.zeros((1024,1024,3),np.float32),field.copy(),field+.42,field.copy()


def finish(atlas):
    rgb,h,r,m = atlas
    grain = np.random.default_rng(630).standard_normal(r.shape).astype(np.float32)
    return mat_relief("Painted silk and lacquer", rgb*(1+.004*grain[...,None]),
                      h+.009*grain,r+.008*grain,m)


def decoration():
    atlas = atlas_base()
    for woman in (0,1):
        left = 16+woman*512

        def panel(box,centre,scale,*material):
            l,b,r,t = box
            return Paint(atlas,(left+l,b,left+r,t),(left+centre[0],centre[1]),scale,*material)

        p = panel((-8,8,488,111),(240,16),(4/3,4),BLACK,.245)
        x,y = p.x,p.y
        silk = np.array([GREEN,IVORY,RED,OCHRE,(.15,.059,.127),PINK],np.float32)
        band = np.floor((x+192)/12).astype(int)%6
        p.rgb[y>6] = silk[band[y>6]]
        p.ink(abs(y-5.72)-.44,GOLD,.864)
        p.ink(np.maximum(6-y,5.24-abs((x+192)%12-6)),GOLD,.62)
        p.ink(abs((x+192)%12-6)+.64*abs(y-13)-3.92,GOLD,.64,.28)
        p.ink(abs((x+192)%12-6)+.64*abs(y-13)-1.87,RED)
        p.ink(abs(y-20.55)-.46,IVORY)
        panel((-8,113,488,141),(0,0),(1,1),OCHRE,.39,.43)
        panel((-8,838,173,1014),(0,0),(1,1),BLACK,.316)

        cloth = RED if woman else (.016,.029,.068)
        p = panel((-8,145,488,399),(240,154),(480/290,4),cloth)
        x,y = p.x,p.y
        embroidery(p,woman)
        # Nested hems follow the arc of each sleeve, with the lap below them.
        seam = y-33+.79*abs(x)
        p.ink(seam-3.45,WINE if woman else BLACK,.02,-.38)
        p.ink(seam+1.5,(.333,.008,.021) if woman else (.018,.019,.039))
        p.ink(np.maximum(seam+1.5,abs(abs(x)-8-.13*y)-.76),OCHRE,.439)
        for offset,c in enumerate(([GREEN,IVORY,RED,IVORY,OCHRE,PINK] if woman else
                                    [BLACK,RED,IVORY,OCHRE,BLACK,cloth])):
            p.ink(abs(seam+1-offset*1.3)-.68,c,.088,.38-.039*offset)
        collar = y-35-abs(x)*.99
        for s,c in [(0,WINE),(2.2,GOLD),(3.2,RED),(6.4,IVORY),(9.6,cloth),(14,IVORY)]:
            p.ink(s-collar,c,.36 if c==GOLD else .017,.22)

        p = panel((-8,406,488,601),(240,417),(4,5.35),SKIN,.355)
        portrait(p,woman)
        if woman:
            p = panel((-8,612,488,756),(240,622),(4,2.98),GOLD,.249,.91)
            p.ink(np.hypot((p.x+6)%12-6,p.y-4.7)-2.08,OCHRE,.893)
            p.ink(np.hypot((p.x+6)%12-6,p.y-4.7)-1.38,RED,.17,.41)
        else:
            p = panel((-8,612,488,756),(240,622),(4,2.98),BLACK,.265)
            p.h += .039*np.sin(1.56*p.x)
            p.ink(abs(p.y-2.16)-.46,OCHRE,.45)
        panel((345,912,478,1008),(0,0),(1,1),GOLD if woman else BLACK,.279,.88 if woman else .02)

        # Separate UV islands keep metallic edges off the hands.
        p = panel((176,765,333,803),(183,774),(1,1),cloth)
        p.ink(abs(p.y-7)-1.8,IVORY)
        p.ink(abs(p.y-11)-2.2,WINE)
        p.ink(abs(p.y-14)-1.3,GOLD,.62)
        for bottom,top,c,metal in [(805,844,SKIN,.02),(847,874,SKIN,.02),
                                   (876,932,OCHRE,.43),(934,971,GOLD,.72)]:
            panel((176,bottom,333,top),(0,0),(1,1),c,.36,metal)
        p = panel((336,769,486,905),(409,786),(3,3.1),IVORY if woman else (.859,.48,.161),.37,.18)
        x,y = p.x,p.y
        if woman:
            a = np.arctan2(x,np.maximum(.06,y+1))
            p.h += .44*np.cos(a*46)
            p.ink(abs(np.sin(a*23))-.156,OCHRE,.562)
            p.ink(np.hypot(x,y+1)-13.4,GOLD,.632)
            p.ink(np.hypot(x,y+1)-5.5,RED)
            p.stroke((-1.7,12),(10,20),.36,GREEN)
            p.stroke((-1,12),(-7,22),.42,GREEN)
            for a,b,r in [(-11,19,3.2),(-4,24,3.7),(4,19,3.1),(12,21,2.9)]:
                p.blossom(a,b,r,PINK)
        else:
            p.rgb *= 1+.054*np.cos(7*x+.12*np.sin(y*.4))[...,None]
    return finish(atlas)


def proxies():
    for x in (-59,59):
        profile = [(52,42.3,0),(52,42.3,22),(32,30,74)]
        profile.extend([(6,6,154)] if x<0 else [(17,16,111),(11,4,124)])
        yield [(x+s*a,t*b,z) for s in (-1,1) for t in (-1,1) for a,b,z in profile]


def carving(mat, low=False):
    points, charts = figures(low)
    bm = bmesh.new()
    vs = [bm.verts.new(tuple(t*.001 for t in p)) for p in points]
    for ids in charts:
        bm.faces.new([vs[i] for i in ids])
    return new_mesh_object("Hina dolls", bm, mat, auto_smooth_deg=58, weighted_normal=False)


def build():
    return {"objects": [carving(decoration())]}


def layout_uv0(opaque_objs, low=False):
    mesh = opaque_objs[0].data
    points, charts = figures(low)
    lookup = {frozenset(face): chart for face,chart in charts.items()}
    assert len(mesh.vertices) == len(points) and len(mesh.polygons) == len(lookup)
    bpy.context.scene.render.bake.margin_type = "EXTEND"
    normals = [(0,0,0)]*len(mesh.loops)
    for face in mesh.polygons:
        chart = lookup[frozenset(face.vertices)]
        flat = max(abs(t) for t in face.normal) > .999999
        for loop,i in zip(face.loop_indices, face.vertices):
            u,v = chart[i]
            for layer in mesh.uv_layers:
                layer.data[loop].uv = u/1024,v/1024
            if flat:
                normals[loop] = tuple(face.normal)
    mesh.normals_split_custom_set(normals)
    mesh.update()


def layout_lod1_uv0(lod1_objs):
    obj = lod1_objs[0]
    reduced = carving(obj.data.materials[0], True)
    for layer in obj.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    obj.modifiers.clear()
    obj.data = reduced.data
    bpy.data.objects.remove(reduced,do_unlink=True)
    layout_uv0(lod1_objs,True)


def build_colliders(col):
    objects = []
    for i,points in enumerate(proxies(),1):
        bm = bmesh.new()
        for p in points:
            bm.verts.new(tuple(t*.001 for t in p))
        bmesh.ops.convex_hull(bm,input=bm.verts[:])
        name = f"UCX_{PROP_META['id']}_{i:02d}"
        objects.append(new_mesh_object(name,bm,col=col,weighted_normal=False))
    return objects
