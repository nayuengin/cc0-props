"""Three court attendants with carved sleeves, tied hair and ceremonial vessels."""
from math import cos, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief


PROP_META = {
    "id": "hina-three-attendants", "category": "hinamatsuri", "budget_tier": "small",
    "tex_res": 1024, "ao_samples": 512, "studio_backdrop": (.28,.24,.22),
    "name_ja": "花衣の三人官女", "name_en": "Three Hina Court Ladies in Floral Robes",
    "tags": ["雛祭り", "ひな祭り", "ひな人形", "雛人形", "三人官女", "桃の節句", "提子", "三方", "長柄銚子",
             "緋袴", "梅", "hina dolls", "court attendants", "hinamatsuri", "Japan", "sake"],
    "description_ja": "白い花柄の衣に緋袴を合わせ、後ろ髪を赤い紐で結んだ三人官女です。向かって左から提子、三方、長柄銚子を持ち、中央の一人は座っています。三人並べた幅は25cmです。",
    "description_en": "Three Hina court ladies wear white floral robes over scarlet hakama, with red bows in their hair. Two standing ladies carry sake pitchers, one with a long handle. Between them sits a lady holding a lacquered offering stand. The set is 25 cm wide.",
    "closeup_targets": [
        ("Sake pitcher", (-.092,-.030,.052), (.046,-.053,.023)),
        ("Offering stand", (0,-.028,.031), (-.041,-.062,.029)),
        ("Long handle", (.098,-.030,.052), (.045,-.074,.027)),
        ("Hair ribbon", (.092,.031,.068), (.033,.069,.023)),
    ],
    "cross_sections": [("Pitcher", "X", -.091), ("Stand", "X", .001), ("Ribbon", "Z", .067)],
}


# Profiles in mm. The outer two ladies stand, the centre lady kneels.
STANDING = [(24,19,0),(25.5,20.5,2),(25,19,17),(33,23,23),(30.5,21,43),
            (28.7,20.5,51),(26,18.4,59),(20,15,69),(9,9,73)]
KNEELING = [(35,21,0),(39,23,1.5),(44,25,5),(45.5,25,10),(37,24,21),
            (33,21,30),(28,19,36),(20,15,42),(9,9,45)]
HEAD = [(13,13.5,3),(18.5,17,10),(19.5,18,17),(18,16,24),(13,13,30),
        (7.5,7,33.5),(7,5,36.5)]
# Leave the back of each vessel open between rows 1 and 3 for the hands.
PITCHER = [(6.6,6,-9),(9,7,-5),(10,8,0),(9,7,4),(4,4,6),(3,3,12)]
TRAY = [(10,6,-7.3),(8,6,-4),(10,7,0),(15,8,3),(16,8,6)]
EWER = [(6.5,5.5,-8),(8.3,7,-4),(9,7.5,0),(9,7,3),(7,6,5.4),(4,4,6.9)]
RIM = [(-1,-1),(0,-1),(1,-1),(1,0),(1,1),(0,1),(-1,1),(-1,0)]


def figures(low):
    points,charts = [],{}
    samples = [j for j in range(-8,8) if not low or j%4!=2]

    def vertex(x,y,z):
        points.append((origin+x,y,z))
        return len(points)-1

    def face(ids,uv):
        charts[tuple(ids)] = dict(zip(ids,uv,strict=True))

    def disk(row,centre,u,v,sx,sy,sign):
        pole = vertex(*centre)
        for i in range(len(row)):
            ids = (pole,row[i-1],row[i])[::sign]
            face(ids, [(left+u+sx*(points[j][0]-origin),v+sign*sy*(points[j][1]-centre[1]))
                       for j in ids])

    def join(a,b,v,w,l=0,r=320,skip=()):
        span = 16 if len(a)>8 else len(a)
        keys = samples if len(a)>8 else range(-span//2,span//2)
        for i,k in enumerate(keys):
            if k in skip:
                continue
            j = (i+1)%len(a)
            u,t = [left+l+(r-l)*(.5+q/span) for q in (k,keys[j] if j else span//2)]
            face((a[i],a[j],b[j],b[i]), ((u,v),(t,v),(t,w),(u,w)))

    for index,origin in enumerate((-92,0,92)):
        left = 11+341*index
        seated = index==1
        robe = KNEELING if seated else STANDING
        neck = robe[-1][2]
        level = robe[5][2]
        dress = []
        for i,(a,b,z) in enumerate(robe):
            row = []
            for j in samples:
                # The two sockets receive the cupped hands and the fall of hair.
                if (i,j) in ((5,0),(6,-8)):
                    row.append(None)
                    continue
                t = tau*j/16
                fold = [0,.22,.66,1,1,.82,.52,.24,0][i]
                y = -b*cos(t)-fold*[0,1.35,5.1,2.4,0][min(4,abs(j))]
                h = z+fold*(1.5 if seated else 4)*abs(cos(t))
                if i >= 7 and abs(j) >= 7:
                    # Sweep the rear hair down from the skull into the bow.
                    y = -(15.65 if i==7 else 13.2)*cos(t)
                    if i==7:
                        h = neck-1.44
                row.append(vertex(a*sin(t),y,h))
            top = 16+320*z/neck
            if i:
                skip = (-1,0) if i in (5,6) else ()
                if i in (6,7):
                    skip += (7,-8)
                join(dress[-1],row,last,top,skip=skip)
            else:
                disk(row,(0,0,0),77,685,2,2.7,-1)
            dress.append(row)
            last = top

        previous = dress[-1]
        last = 357
        for i,(a,b,z) in enumerate(HEAD):
            row = []
            for j in samples:
                t = tau*j/16
                y = -b*cos(t)
                if i in (1,2,3) and abs(j)==2:
                    y -= 1.5
                h = neck+z
                if i==6:
                    h += .5-1.5*cos(t)**4
                row.append(vertex(a*sin(t),y,h))
            if i==6:
                join(previous,row,556,578)
            else:
                join(previous,row,last,357+5.3*z)
            last,previous = 357+5.3*z,row
        disk(row,(0,0,neck+36.4),198,626,4,5,1)

        # The red bow is painted across the rounded outer face of the queue.
        edge = [dress[6+k][samples.index((j%16)-8)] for j,k in RIM]
        reach = 28 if seated else 24.5
        length = 18 if seated else 26
        contour = [(-6,-length),(0,-length-1),(6,-length),(7,-length*.58),
                   (5.5,.7),(0,1.4),(-5.5,.7),(-7,-length*.58)]
        curl = [vertex(-x,reach if z<0 else 18.5,neck+z) for x,z in contour]
        join(edge,curl,891,926,0,146)
        middle = vertex(0,reach+3,neck-.5*length)
        for i in range(8):
            ids = middle,curl[i-1],curl[i]
            face(ids,[(left+275-4*(points[q][0]-origin),693+3.2*(points[q][2]-neck)) for q in ids])

        edge = [dress[5+k][samples.index(j)] for j,k in RIM]
        for size,reach,v,w in [(12,25.9,781,800),(6.5,27.15,820,835)]:
            fingers = [vertex(x*size, -reach, level+z*size) for x,z in
                       [(-.9,-.36),(0,-.27),(.9,-.36),(1,0),(.9,.36),(0,.27),(-.9,.36),(-1,0)]]
            join(edge,fingers,v,w)
            edge = fingers

        # The two pitchers and the stand are complete turned forms. Their
        # rear boundaries match a loop of the hands, vertex for vertex.
        profile = (PITCHER,TRAY,EWER)[index]
        tool = []
        for i,(a,b,z) in enumerate(profile):
            row = []
            for j in range(-4,4):
                if (i,j)==(2,-4):
                    row.append(None)
                    continue
                t = tau*j/8
                x,y,h = a*sin(t),-b*cos(t),z
                if index==0 and i in (3,4):
                    if abs(j) in (2,3):
                        x = (10 if i==3 else 7)*(1 if j>0 else -1)
                        y = .7 if abs(j)==2 else 4.7
                    elif j==-1:
                        x,y,h = -13.8,-4.6,4.6+2.8*(i-3)
                if index==2 and i in (3,4):
                    if j==-2:
                        x,h = -13.7,3.5+3*(i-3)
                row.append(vertex(x,-36+y,level+h))
            if i:
                skip = (-4,3) if i in (2,3) else ()
                if i==4 and not seated:
                    skip = (1,) if index==2 else (-3,2)
                join(tool[-1],row,854+(i-1)*17,854+i*17,165,320,skip)
            else:
                disk(row,(0,-36,level+z),51,978,3,4,-1)
            tool.append(row)
        disk(row,(0,-36,level+z),239,979,4,4,1)
        rim = [tool[2+k][(-j)%8] for j,k in RIM]
        join(edge,rim,853,870,0,146)

        if index==0:
            # Turn the side openings into one overhead bail handle.
            edge = [tool[3][6],tool[3][7],tool[4][7],tool[4][6]]
            for n,side in enumerate((1,0,-1)):
                outer,inner = ((11*side,12),(8*side,10)) if side else ((0,17),(0,15))
                arc = [vertex(x,y-36,level+z) for (x,z),y in
                       [(outer,.8),(outer,5.5),(inner,5.5),(inner,.8)]]
                join(edge,arc,677+n*18,695+n*18,168,221)
                edge = arc
            rim = [tool[3][2],tool[3][1],tool[4][1],tool[4][2]]
            join(edge,rim,731,749,168,221)
        elif index==2:
            edge = [tool[3][5],tool[3][6],tool[4][6],tool[4][5]]
            for n,(x,h) in enumerate([(11,5),(28,7)]):
                handle = [vertex(x,y-38.3,level+z+h) for y,z in
                          [(-1.6,-1.3),(1.6,-1.3),(1.6,1.3),(-1.6,1.3)]]
                join(edge,handle,677+n*36,713+n*36,168,221)
                edge = handle
            face(edge,[(left+u,v) for u,v in [(111,966),(144,966),(144,991),(111,991)]])
    # The front of the pitchers and the back of the hair bound the set.
    return [(x,y+6.5,z) for x,y,z in points],charts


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


def portrait(p):
    x,y = p.x,p.y-.9
    a = abs(x)
    # The temple curls and centre part follow the round face onto the cheeks.
    reach = 16.9
    line = 26+.8*np.sin(.46*a)-.012*a*a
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
    for index in range(3):
        left = 11+341*index
        seated = index==1

        def panel(box,centre,scale,*material):
            l,b,r,t = box
            return Paint(atlas,(left+l,b,left+r,t),(left+centre[0],centre[1]),scale,*material)

        # Staggered sprays of plum flowers trail down the white sleeves.
        p = panel((-8,7,328,344),(160,16),(320/180,320/73),IVORY)
        x,y = p.x,p.y
        a = abs(x)
        p.h += .022*np.cos(7*x)*np.sin(6*y)
        for i in range(5):
            for j in range(3):
                mx = 36*i-72+(-7 if (index+j)%2 else 7)
                my = 11+21*j+3*((index+i)%3)
                p.stroke((mx-5,my-6),(mx+3,my+5),.49,OCHRE,.31)
                p.stroke((mx-1,my),(mx-6,my+2),.47,GREEN)
                p.blossom(mx-.5,my-1.1,4.47,PINK,.4*i)
                p.blossom(mx-5,my+3,2.68,(.967,.56,.374))
                p.blossom(mx+4.3,my+4.8,2.4,GOLD)
        # The sleeves arc out over the pleated scarlet skirt.
        skirt = (3 if seated else 16)+.002*(a-48)**2
        front = y-(48 if seated else 51)+a*(1.48 if seated else 1.84)
        seam = np.minimum(y-skirt,front)
        p.ink(seam-2.8,OCHRE,.23,.19)
        p.ink(seam-1.9,IVORY,.01,.39)
        p.ink(seam-.2,WINE,.018,-.51)
        p.ink(seam+1.25,RED)
        pleat = abs((x+7.5)%15-7.5)
        p.ink(np.maximum(seam+1.2,pleat-.52),WINE,.01,-.72)
        p.h += (seam<-1.5)*.57*np.sin(pleat*.39)
        p.rgb *= 1+((seam<-1.5)*.09*np.cos(pleat*.54))[...,None]
        collar = y-46-1.17*a
        for z,c in [(0,WINE),(2.4,RED),(4.8,GOLD),(5.8,IVORY),(10.4,RED),(12.7,IVORY)]:
            p.ink(z-collar,c,.46 if c==GOLD else .012,.26)

        lock = np.maximum(78.6+.27*(73-y)-a,67.05-y)
        p.ink(lock,BLACK,.016,.222,.278)
        p.h += (lock<0)*.038*np.cos(3.15*a)

        p = panel((-8,347,328,544),(160,357),(320/120,5.3),SKIN,.344)
        portrait(p)
        p = panel((-8,546,328,587),(160,556),(3,3),RED,.316)
        p.ink(abs((p.x+7)%14-7)-1.3,GOLD,.645)
        panel((159,592,235,660),(0,0),(1,1),RED,.322)
        panel((-8,596,155,758),(0,0),(1,1),WINE)

        # Each rear panel includes the red tie, its gold bead and two tails.
        panel((-8,881,154,935),(0,0),(1,1),BLACK,.291)
        p = panel((237,596,314,707),(275,693),(4,3.2),BLACK,.272)
        x,y = p.x,p.y
        p.h += .082*np.sin(x*4+.085*y)
        for side in (-1,1):
            p.stroke((0,-2),(side*3.8,-8),.78,RED)
            p.stroke((0,-2),(side*4.7,0),1.15,RED)
            p.stroke((0,-2),(side*4.8,-4.5),1.12,RED)
            p.stroke((side*4.7,0),(side*4.8,-4.5),1.22,RED)
        p.ink(np.hypot(x,y+2)-1.71,GOLD,.85,.62,.291)
        if not seated:
            p = panel((159,668,230,758),(168,677),(1,1),GOLD,.29,.786)
            p.ink(abs(p.y-35)-2.4,OCHRE,.76,.42)
            if index==2:
                panel((102,958,153,1000),(0,0),(1,1),OCHRE,.301,.72)

        p = panel((-8,772,328,809),(0,781),(1,1),IVORY)
        p.ink(abs(p.y-10)-2.2,RED)
        p.ink(abs(p.y-15)-1.6,GOLD,.533)
        panel((-8,811,328,843),(0,0),(1,1),SKIN,.367)
        panel((-8,845,154,878),(0,0),(1,1),SKIN,.367)
        # The offering stand is black lacquer with a gilt rim. The two
        # pitchers have bands of warm brass with an incised flower.
        p = panel((156,845,328,944),(242.5,854),(2.5,2.75),
                  BLACK if seated else GOLD,.286,.04 if seated else .828)
        if seated:
            for n in (1,6,19,23):
                p.ink(abs(p.y-n)-.73,GOLD,.82,.37,.29)
            p.ink(np.hypot(p.x,p.y-8)-2.3,OCHRE,.625)
            p.ink(np.hypot(p.x,p.y-8)-1.52,BLACK,.021,-.51)
        else:
            for n in (2,4,17,20,24):
                p.ink(abs(p.y-n)-.67,OCHRE,.759,.37,.27)
            p.blossom(0,11.2,4.85,GOLD)
        for l,r in ((10,94),(166,313)):
            panel((l,946,r,1020),(0,0),(1,1),BLACK if seated else OCHRE,.277,.02 if seated else .816)
    return finish(atlas)


def proxies():
    for x in (-92,0,92):
        profile = ([(39,23,0),(44,24,10),(19,18,60),(8,8,82)] if x==0 else
                   [(25,20,0),(32,23,23),(19,17,92),(8,8,110)])
        points = [(x+s*a,t*b,z) for s in (-1,1) for t in (-1,1) for a,b,z in profile]
        mid = 30 if x==0 else 51
        points.extend((x+s*10,-43,mid+t*6) for s in (-1,1) for t in (-1,1))
        yield [(u,v+6.5,w) for u,v,w in points]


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
