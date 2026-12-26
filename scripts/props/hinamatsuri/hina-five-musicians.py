"""Five Hina musicians in lacquered caps, each with a different playing pose."""
from math import cos, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief


PROP_META = {
    "id": "hina-five-musicians", "category": "hinamatsuri", "budget_tier": "small",
    "tex_res": 1024, "ao_samples": 512, "studio_backdrop": (.31,.265,.246),
    "name_ja": "金の松をあしらった五人囃子", "name_en": "Five Hina Musicians in Gold Pine Brocade",
    "tags": ["ひな祭り", "桃の節句", "五人囃子", "雛人形", "ひな人形", "太鼓", "大鼓", "小鼓", "笛", "謡",
             "扇", "烏帽子", "松", "hina dolls", "hinamatsuri", "Japan", "drum", "flute", "fan", "musicians"],
    "description_ja": "金の松と梅をあしらった赤い衣に黒い烏帽子をかぶった五人囃子です。向かって左から太鼓、大鼓、小鼓、笛、扇を持つ謡の順に並びます。両端の二人が立ち、間の三人は座っています。全幅は37cmです。",
    "description_en": "Five Hina musicians wear black court caps and red robes embroidered with gold pine and plum blossoms. From left to right they play the taiko drum, two hand drums and a flute, with a singer holding an open fan. The group measures 37 cm across.",
    "closeup_targets": [
        ("Taiko and stand", (-.149,-.032,.031), (.048,-.091,-.012)),
        ("Laced drum", (0,-.027,.031), (.028,-.062,.014)),
        ("Flute and hands", (.074,-.01,.057), (.023,-.064,.019)),
        ("Lacquered cap", (.149,.012,.093), (.033,-.061,.021)),
        ("Fan", (.149,-.019,.046), (-.031,-.067,.023)),
    ],
    "cross_sections": [("Taiko", "X", -.148), ("Flute", "X", .075), ("Shoulders", "Z", .045)],
}
# Cross sections in millimetres. Keep all the front samples in both LODs.
POSITIONS = (-149,-74,0,74,149)
ANGLES = (-180,-130,-90,-52,-24,0,24,52,90,130)
ROBE = [(31,21,0),(36,24.5,6),(32,23,23),(29,21,36),(25,18,49),(20,14,60),(9,9,64)]
HEAD = [(14,13.5,4),(18.5,18,13),(18,17,22),(14.5,14.5,28)]
CAP = [(15.5,15.5,31),(11.2,11.5,42),(8.5,9.5,46)]
RIM = [(-1,2),(0,2),(1,2),(1,3),(1,4),(0,4),(-1,4),(-1,3)]
GRIP = [(-.87,-.41),(0,-.34),(.87,-.41),(1,0),(.87,.41),(0,.34),(-.87,.41),(-1,0)]


def figures(low):
    points,charts = [],{}
    samples = [k for k in ANGLES if not low or abs(k)!=130]

    def vertex(x,y,z):
        points.append((origin+x,y,z))
        return len(points)-1

    def face(ids,uv):
        charts[tuple(ids)] = {i:(u,bottom+v) for i,(u,v) in zip(ids,uv,strict=True)}

    def disk(row,z,u,v,sx,sy,sign):
        pole = vertex(0,0,z)
        for i in range(len(row)):
            ids = (pole,row[i-1],row[i])[::sign]
            face(ids,[(u+sx*(points[q][0]-origin),v+sign*sy*points[q][1]) for q in ids])

    def join(a,b,v,w,l,r,opening=False):
        for i,k in enumerate(samples):
            if opening and k in (-24,0):
                continue
            j = (i+1)%len(a)
            u,t = [l+(r-l)*(.5+q/360) for q in (k,samples[j] if j else 180)]
            face((a[i],a[j],b[j],b[i]), ((u,v),(t,v),(t,w),(u,w)))

    def belt(a,b,v,w):
        # The taiko and the first hand drum use doubled rim resolution.
        step = len(b)//len(a)
        for i in range(len(a)):
            j = (i+1)%len(a)
            u,t = [769+117*q/len(a) for q in (i,i+1)]
            if step==2:
                mid = b[2*i+1]
                face((a[i],mid,b[2*i]),((u,v),((u+t)/2,w),(u,w)))
                face((a[i],a[j],b[2*j],mid),((u,v),(t,v),(t,w),((u+t)/2,w)))
            else:
                face((a[i],a[j],b[j],b[i]),((u,v),(t,v),(t,w),(u,w)))

    for index,origin in enumerate(POSITIONS):
        bottom = 2+index*204
        standing = index in (0,4)
        neck = 64 if standing else 52
        dress = []
        for i,(a,b,z) in enumerate(ROBE):
            row = []
            for k in samples:
                if i==3 and k==0:
                    row.append(None)
                    continue
                t = tau*k/360
                width = a if standing else .953*a
                relief = [0,.9,2.5,3.8,2.4,1.1,0][i] if abs(k) in (24,52) else 0
                row.append(vertex(width*sin(t),-b*cos(t)-relief,z*neck/64))
            if i:
                join(dress[-1],row,last,12+180*z/64,12,300,i in (3,4))
            else:
                disk(row,0,960,55,1.56,1.95,-1)
            dress.append(row)
            last = 12+180*z/64

        edge = dress[-1]
        for profile,base,v0,step in [(HEAD,0,12,4.15),(CAP,28,149,2.38)]:
            last = v0
            for a,b,z in profile:
                row = [vertex(a*sin(tau*k/360),-b*cos(tau*k/360),neck+z) for k in samples]
                end = v0+(z-base)*step
                join(edge,row,last,end,322,570)
                last,edge = end,row
        disk(edge,neck+46,960,154,4.8,3.7,1)

        opening = [dress[i][samples.index(24*j)] for j,i in RIM]
        if index==3:
            # Lift the folded sleeves and turn them up to the flute.
            cuffs = [vertex(12*x,-24.5+10.8*z,43+2.2*z) for x,z in GRIP]
            belt(opening,cuffs,12,34)
            palms = [vertex(10.5*x,-19.2+7*y+(0 if x else 1.4),53.5 if x else 50.5)
                     for x,y in GRIP]
            belt(cuffs,palms,52,68)
            flute = []
            for i,x in enumerate((-22,-11,0,11,22)):
                row = []
                for j in range(-1,5):
                    if i==2 and j==0:
                        row.append(None)
                    else:
                        t = tau*j/6
                        row.append(vertex(x,-17.3+2.3*sin(t),58-2.3*cos(t)))
                if i:
                    u,w = 591+39*(i-1),591+39*i
                    for j in range(6):
                        if i in (2,3) and j<2:
                            continue
                        v,h = 170-23*(j+1),170-23*j
                        k = (j+1)%6
                        face((flute[-1][j],flute[-1][k],row[k],row[j]), ((u,h),(u,v),(w,v),(w,h)))
                flute.append(row)
            lip = [flute[i][j] for i,j in [(1,0),(2,0),(3,0),(3,1),(3,2),(2,2),(1,2),(1,1)]]
            belt(palms,lip,86,100)
            for s in (-1,1):
                pole = vertex(s*22,-17.3,58)
                row = flute[0 if s<0 else -1]
                for i in range(6):
                    ids = (pole,row[i-1],row[i])[::s]
                    face(ids,[(827+35*s+9*(points[q][1]+17.3),151+s*9*(points[q][2]-58))
                              for q in ids])
            continue

        level = (35,31,31,0,37)[index]
        for size,depth,v,w in [(13,26.5,12,34),(4.35,28,52,68),(4.35,29.5,86,100)]:
            row = [vertex(size*x,-depth,level+size*z) for x,z in GRIP]
            belt(opening,row,v,w)
            opening = row

        if index in (0,1):
            radius = 26 if index==0 else 16
            outline = [(radius*sin(tau*(i-2)/16),-radius*cos(tau*(i-2)/16)) for i in range(16)]
            if index==0:
                # The lowest three points widen into a flat lacquered foot.
                outline[1:4] = [(-15,-level),(0,-level),(15,-level)]
        elif index==2:
            outline = [(-15,-14),(0,-11),(15,-14),(15,0),(15,14),(0,11),(-15,14),(-15,0)]
        else:
            outline = [(-4,-4),(0,-5),(4,-4),(23,17),(13,23),(0,25),(-13,23),(-23,17)]
        front = (48,40,43,0,33)[index]
        for depth,scale,v,w in [(29.5,1,117,136),(front-1,1,153,181),(front,.951,181,192)]:
            row = [vertex(x*scale,-depth,level+z*scale) for x,z in outline]
            belt(opening,row,v,w)
            opening = row
        pole = vertex(0,-front,level)
        zoom = (2.55,4.3,4.6,0,3.2)[index]
        for i in range(len(row)):
            ids = (pole,row[i-1],row[i])
            face(ids,[(670+zoom*(points[q][0]-origin),102+zoom*(points[q][2]-level))
                      for q in ids])
    return [(x,y+11.75,z) for x,y,z in points],charts


BLACK = (.014,.009,.012)
IVORY = (.979,.832,.581)
SKIN = (.98,.743,.485)
GOLD = (.965,.604,.152)
OCHRE = (.532,.244,.054)
RED = (.57,.037,.022)
WINE = (.145,.009,.018)
PINK = (.956,.317,.194)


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
    x,y = p.x,p.y
    a = abs(x)
    # The temple curls and centre part follow the round face onto the cheeks.
    reach = 18.2
    line = 23.9-.009*a*a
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
    p.ink(d+.16,IVORY,.251,.24)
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
    for index in range(5):
        bottom = 2+index*204

        def panel(box,centre,scale,*material):
            l,b,r,t = box
            return Paint(atlas,(l,b+bottom,r,t+bottom),(centre[0],bottom+centre[1]),scale,*material)

        p = panel((3,3,309,201),(156,12),(288/174,180/64),(.457,.028,.019))
        embroidery(p,index)
        x,y = p.x,p.y
        seam = y-31+1.17*abs(x)
        p.ink(seam-2.8,WINE,.02,-.43)
        p.ink(seam-.56,(.316,.017,.015))
        p.ink(abs(seam-3)-.66,GOLD,.477)
        p.ink(np.maximum(seam,abs((x+5)%10-5)-.51),WINE,.015,-.53)
        collar = y-38-1.41*abs(x)
        for d,c in [(0,WINE),(2.5,GOLD),(4,RED),(6,IVORY),(9,WINE),(12,RED)]:
            p.ink(d-collar,c,.49 if c==GOLD else .025,.25)
        # A gold pine branch runs across the back of the jacket.
        for side in (-1,1):
            p.stroke((87*side,17),(62*side,39),.66,OCHRE,.58)
            for dx,dy in [(64,39),(69,41),(74,39),(74,29),(79,30),(84,29)]:
                fan = np.hypot(x-dx*side,y-dy)
                p.ink(np.maximum(fan-3.81,dy-.71-y),GOLD,.66,.33)
            p.blossom(71*side,18,4.35,IVORY)

        p = panel((313,3,579,137),(446,12),(248/120,4.15),SKIN,.334)
        portrait(p)
        p.ink(np.maximum(22-abs(p.x),abs(p.y-20+.167*(abs(p.x)-22))-.87),RED)
        p = panel((313,140,579,201),(446,149),(2,2.38),BLACK,.278)
        p.h += .064*np.cos(p.x*1.06)
        p.ink(abs(p.y-3.5)-1.01,RED)
        p.ink(abs(p.y-4.71)-.4,GOLD,.58)
        panel((903,4,1018,106),(0,0),(1,1),WINE)
        panel((903,110,1018,198),(0,0),(1,1),BLACK,.31)

        p = panel((760,3,895,42),(769,12),(1,1),RED)
        p.ink(abs(p.y-8)-3.3,WINE)
        p.ink(abs(p.y-11)-1.45,GOLD,.47)
        p.ink(abs(p.y-15)-1.8,IVORY)
        p = panel((760,44,895,76),(769,52),(1,1),SKIN,.341)
        spread = abs((p.x+14.625)%58.5-29.25)
        if index==3:
            p.ink(7-p.y-.24*spread,RED)
            p.ink(abs(p.y+.24*spread-7)-.85,GOLD,.454)
            p.ink(spread-8+.16*p.y,WINE)
        else:
            p.ink(spread-3.3,WINE)
        p = panel((760,78,895,108),(769,86),(1,1),SKIN,.34)

        if index==3:
            gap = abs((p.x+14.625)%58.5-29.25)
            p.ink(gap-5.4-.12*p.y,WINE)
            p.ink(np.maximum(gap-5.4-.12*p.y,p.y-4.5),RED)
            # The tube's unrolled surface has a cutout for the grip underneath.
            p = panel((582,22,757,180),(669,32),(156/44,138/16),(.065,.022,.008),.293)
            x,y = p.x,p.y
            for a in (5.7,16,20.6):
                p.ink(abs(abs(x)-a)-.84,GOLD,.66,.27)
            for a in (-14,-10,-6,0,6,10):
                p.ink(np.hypot(x-a,y-9.6)-.98,BLACK,.018,-.51)
            for a in (792,862):
                p = panel((a-28,121,a+28,181),(a,151),(9,9),GOLD,.32,.71)
                p.ink(np.hypot(p.x,p.y)-1.53,BLACK,.033,-.47)
            continue

        panel((760,109,895,144),(0,0),(1,1),OCHRE if index==4 else BLACK,.32,.41 if index==4 else .02)
        p = panel((760,145,895,201),(769,153),(1,1),BLACK if index!=4 else GOLD,.291,.65 if index==4 else .02)
        if index!=4:
            x,y = p.x,p.y
            p.ink(abs(y-32)-2.5,GOLD,.675)
            p.ink(abs(y-3)-1.6,OCHRE,.61)
            for h in (10,24):
                p.ink(np.hypot((x+3.66)%7.3125-3.66,y-h)-1.74,GOLD,.77,.46,.29)

        zoom = (2.55,4.3,4.6,0,3.2)[index]
        p = panel((582,6,757,196),(670,102),(zoom,zoom),BLACK,.33)
        x,y = p.x,p.y
        if index in (0,1):
            # Planar circular islands keep both drumskins free of pole seams.
            r = np.hypot(x,y)
            radius = 23 if index==0 else 14
            p.ink(r-radius,GOLD,.76,.32)
            p.ink(r-radius+1.62,WINE,.035)
            p.ink(r-radius+2.21,IVORY,.018,.087,.487)
            a = np.arctan2(y,x)
            rivet = np.hypot(r-radius+.74,1.6*np.sin(10*a))
            p.ink(rivet-.52,OCHRE,.77,.613,.26)
            if index==0:
                p.ink(np.maximum(abs(y+29)-.9,abs(x)-17),GOLD,.71)
                p.blossom(0,-28,4.1,GOLD)
        elif index==2:
            # Crisscrossed yellow cords bind the two skins of the small drum.
            p.ink(abs(abs(x)-11.6)-1.12,OCHRE,.343)
            for t in (-1,1):
                p.stroke((-11,9*t),(11,-9*t),.72,GOLD,.233)
                p.stroke((-11,9*t),(11,9*t),.86,GOLD,.247)
                p.stroke((10*t,-12),(10*t,12),.57,IVORY)
            p.ink(abs(y)-.71,GOLD,.232,.37)
            p.ink(np.hypot(x,y)-1.62,RED)
        else:
            a = np.arctan2(x,np.maximum(.13,y+6))
            p.ink(11-np.hypot(x,y+6),GOLD,.66)
            p.h += .54*np.cos(a*42)
            p.ink(abs(np.sin(a*21))-.147,OCHRE,.752)
            p.ink(np.hypot(x,y+6)-6,RED)
            for b in (-12,0,12):
                p.blossom(b,21-.52*abs(b),3.12,IVORY)
    return finish(atlas)


def proxies():
    for index,x in enumerate(POSITIONS):
        seated = index in (1,2,3)
        neck = 52 if seated else 64
        shape = [(32 if seated else 34,23,0),(18.5,17,neck+20),(9,10,neck+46)]
        hull = [(x+s*a,t*b,z) for s in (-1,1) for t in (-1,1) for a,b,z in shape]
        if index==0:
            hull.extend((x+s*19,-46,z) for s in (-1,1) for z in (0,54))
        elif index!=3:
            depth = (0,39,42,0,32)[index]
            hull.extend((x+s*14,-depth,z) for s in (-1,1) for z in (22,46))
        yield [(u,v+11.75,w) for u,v,w in hull]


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
