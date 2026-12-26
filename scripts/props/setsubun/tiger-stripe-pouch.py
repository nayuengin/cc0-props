"""A tiger-striped drawstring bag with a flared, gathered mouth and braided ties."""
from math import cos, sin, tau, dist

import bmesh
import bpy
import numpy as np
from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id":"tiger-stripe-pouch","category":"setsubun","budget_tier":"small","tex_res":1024,
    "name_ja":"節分の虎柄巾着","name_en":"Tiger-Stripe Drawstring Pouch",
    "tags":["節分","虎柄","鬼","福豆","巾着","和小物","豆まき","袋",
            "setsubun","tiger","stripes","pouch","drawstring","fabric","oni","beans"],
    "description_ja":"鬼の腰巻きを思わせる虎柄の巾着です。ふっくらとした黄色い布の口を、房のついた紺の組み紐で結びました。",
    "description_en":"A soft pouch with the tiger stripes of a festival ogre’s costume. A navy cord gathers the fabric into folds and ends in a pair of small tassels.",
    "ao_samples":512, "studio_backdrop":(.276,.281,.294), "collider_mode":"custom",
    "closeup_targets":[
        ("Knot",(0,-.029,.128),(-.012,-.141,.009)),
        ("Hem",(.018,-.023,.149),(.03,-.048,.034)),
        ("Tie",(.038,-.047,.057),(.035,-.051,.002)),
        ("Seam",(-.08,0,.047),(-.051,-.016,-.026))
    ]
}

# Radii, height, radial gathering, height change and V coordinate, in mm and px.
CUT = [(49,29,0,0,0,16),(64,37,1.3,.3,0,49),(75,43,6,.5,.4,73),
       (79,45,14,.65,.45,96),(80.5,46,51,.85,.45,208),
       (78.5,45,70,1,.51,265),(71,42,87,1.5,.63,321),(60,36,101,2.1,.8,376),
       (47,29.5,112,3.2,1.1,430),(36,22.6,120,3.9,.75,472),
       (31,20,123,2.4,.4,500),(35,24,124.5,.58,.35,519),
       (36,25,128,.45,.35,532),(35,24,131.5,.55,.4,545),(31,20,133,2.3,.6,564),
       (42,26,151,5.2,2.6,638),(42,25,153,5.2,2.8,648),
       (38,21,153,4.7,2.8,661),(21.2,11.6,132,3.55,1.95,696),
       (2.2,1.42,113,.33,0,730)]

def folds(k):
    rx,ry,z,dr,dz,_ = CUT[k]
    row = []
    for j in range(32):
        a = tau*j/32
        t = cos(8*a+.33*sin(3*a)+.004*z)
        row.append((-(rx+dr*t)*sin(a),(ry+dr*t)*cos(a),z+dz*sin(8*a-.6*cos(2*a))))
    return row


def cord(path,n):
    pts = np.array(path,float)
    dp = np.gradient(pts[:,:3],axis=0)
    normal = np.cross(dp,[0,1,0])
    normal /= np.linalg.norm(normal,axis=1)[:,None]
    side = np.cross(dp,normal)
    side /= np.linalg.norm(side,axis=1)[:,None]
    return [[p[:3]+p[3]*(cos(tau*j/n)*a+sin(tau*j/n)*b) for j in range(n)]
            for p,a,b in zip(pts,normal,side,strict=True)]


_origin = [0.,0.]


def make(mat,low=False):
    bm = bmesh.new()
    atlas = bm.loops.layers.float_vector.new("Layout")

    def face(vs,uv,flat=False):
        coords = dict(zip(vs,uv,strict=True))
        for corner in bm.faces.new(vs).loops:
            corner[atlas] = (*coords[corner.vert],float(flat))

    def rings(rows):
        return [[bm.verts.new((x*.001,y*.001,z*.001)) for x,y,z in row] for row in rows]

    def join(rows,us,vs,invert=False):
        assert len(rows)==len(vs) and len(us)==len(rows[0])+1
        for i,(a,b) in enumerate(zip(rows,rows[1:])):
            v,w = vs[i:i+2]
            for j,(u,t) in enumerate(zip(us,us[1:])):
                k = (j+1)%len(a)
                coords = [(u,v),(t,v),(t,w),(u,w)]
                face([a[j],a[k],b[k],b[j]],[p[::-1] for p in coords] if invert else coords)

    levels = [i for i in range(len(CUT)) if not low or i not in (1,5,7)]
    cut = [folds(i) for i in levels]
    bag = rings(cut)
    join(bag,np.linspace(16,1008,33),[CUT[i][-1] for i in levels])
    for j,cx,cy,zoom in ((0,190,878,3.1),(-1,462,878,25)):
        face(bag[j],[(cx+x*zoom,cy+y*zoom) for x,y,z in cut[j]],True)

    def tie(path,start,stop,y,n):
        data = cord(path,n)
        shape = rings(data)
        length = np.cumsum([0]+[dist(a[:3],b[:3]) for a,b in zip(path,path[1:])])
        join(shape,np.linspace(y,y+31,n+1),start+(stop-start)*length/length[-1],True)
        for k,x in ((0,949),(-1,989)):
            face(shape[k],[(x+13*cos(tau*i/n),y+16+13*sin(tau*i/n)) for i in range(n)],True)

    for side in (-1,1):
        loop = [(4,-30,132),(15,-30,132),(32,-29,130),(47,-26,125),
                (55,-24,120),(59,-24,114),(58,-25,109),(53,-27,106),
                (46,-29,106),(36,-31,110),(23,-31,117),(12,-30,122),(4,-30,123)]
        y = 763 if side<0 else 862
        tie([(x*side,b,z,3.55) for x,b,z in loop],584,917,y,5 if low else 6)
        tail = [(4,-37.5,126,3.23),(14,-39,117,3.23),(23,-40,104,3.45),
                (30,-42,88,3.45),(35,-45,73,3.45),(37,-46,65,3.45),
                (37.4,-46,64,5.8),(37.8,-46,61,6.6),(38.3,-46,58.6,5.8),
                (38.5,-46,57.6,4.2),(39.5,-46,50,6.2),
                (39.6,-46,48.6,5.8)]
        tie([(side*x,b,z,r) for x,b,z,r in tail],584,917,y+49,5 if low else 6)
    tie([(x,-32,127.5,r) for x,r in [(-11,6.8),(-9,9.7),(-4.1,10.3),
                                    (0,9.9),(4.1,10.3),(9,9.7),(11,6.8)]],
        584,730,962,6 if low else 8)
    if not low:
        for axis in range(2):
            coords = [v.co[axis] for v in bm.verts]
            _origin[axis] = (min(coords)+max(coords))*.5
    bmesh.ops.translate(bm,vec=(-_origin[0],-_origin[1],0),verts=list(bm.verts))
    return new_mesh_object("KinChaku",bm,mat,auto_smooth_deg=67,weighted_normal=False)


def cloth():
    v,u = np.mgrid[:1024,:1024].astype(np.float32)+.5
    rng = np.random.default_rng(223)
    grain = rng.normal(0,1,u.shape).astype(np.float32)
    textile = np.cos((u-16)*tau*232/992)*np.cos(v*tau/4.2)
    ink = np.zeros_like(v)
    for index,(cx,base,span) in enumerate([(254,40,195),(768,92,211),(293,154,232),
                                           (729,209,262),(237,275,235),(737,326,215),
                                           (264,385,218),(773,438,167)]):
        x = (u-cx)/span
        band = v-base-23*x-9*np.cos(x*6+index)-3*np.sin(16*x)-2*textile
        width = 22*np.maximum(0,1-np.abs(x)**1.45)+1.5*np.cos(x*13+index)
        stripe = np.clip(width-abs(band)+.81*grain,0,1)*(abs(x)<1)
        ink = np.maximum(ink,stripe)
        tine = abs(band-23*np.sin((x+.15)*3.7))
        ink = np.maximum(ink,np.clip(9-11*abs(x+.18)-tine+grain,0,1))
    seam = abs((u-16)%496-248)
    piping = np.exp(-.15*seam**2)*(v<495)
    stripe = np.where(v>742,.0,ink)
    def tint(f,rgb):
        return f[...,None]*np.array(rgb,dtype=np.float32)
    cotton = tint(1-stripe,(.96,.418,.024))+tint(stripe,(.036,.023,.021))
    cotton *= (.927+.042*grain+.079*textile-.38*piping)[...,None]
    tie = ((v>509)&(v<554))|((v>745)&(u>555))
    across,along = np.where(v>745,u,v),np.where(v>745,v,u)
    ribs = np.sin(.83*across+.53*along)*np.sin(.71*across-.6*along)
    braid = np.where((v>800)&(v<951)&(u>878)&(u<931),np.cos(1.61*along),ribs)
    navy = tint(1+.06*grain+.209*braid,(.023,.034,.072))
    bump = np.where(tie,.204*braid,.114*textile-.48*piping)+.065*grain
    rough = np.where(tie,.643+.05*braid,.809+.035*textile)+.026*grain
    return mat_relief("Woven cotton and cord",np.where(tie[...,None],navy,cotton).clip(0,1),
                      bump,rough.clip(.42,.98))


def build():
    return {"objects":[make(cloth())]}


def build_colliders(col):
    def section(x,y,z):
        return [(x*sin(tau*i/12),y*cos(tau*i/12),z) for i in range(12)]
    shells = [section(49,29,0)+section(77,44,10)+section(81,46,48)+section(75,44,80)
              +section(37,24,124), section(32,21,120)+section(45,28,154)]
    result = []
    for i,points in enumerate(shells):
        bm = bmesh.new()
        verts = [bm.verts.new((x*.001-_origin[0],y*.001-_origin[1],z*.001)) for x,y,z in points]
        bmesh.ops.convex_hull(bm,input=verts)
        result.append(new_mesh_object(f"UCX_tiger-stripe-pouch_{i+1:02d}",bm,col=col,weighted_normal=False))
    return result

def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["Layout"]
    for layer in mesh.uv_layers:
        for item,sample in zip(layer.data,chart.data,strict=True):
            u,v,_ = sample.vector
            item.uv = u/1024,v/1024
    for f in mesh.polygons:
        if chart.data[f.loop_start].vector.z>.5:
            f.use_smooth = False
    mesh.attributes.remove(chart)
    mesh.update()


def layout_lod1_uv0(lod1_objs):
    ob = lod1_objs[0]
    lower = make(ob.data.materials[0], True)
    for layer in ob.data.uv_layers:
        lower.data.uv_layers.new(name=layer.name)
    lower.data.uv_layers["UVMap"].active_render = True
    ob.modifiers.clear()
    ob.data = lower.data
    bpy.data.objects.remove(lower, do_unlink=True)
    layout_uv0(lod1_objs)
