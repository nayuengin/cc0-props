"""Flattened enamel canteen, with a saddle stitched sling and fluted screw top."""
from math import cos, sin, pi, tau, asin, sqrt, dist

import bmesh
import bpy
import numpy as np
from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id":"enamel-canteen","category":"outdoors","budget_tier":"small","tex_res":1024,
    "name_ja":"革ベルトのほうろう水筒","name_en":"Enamel Canteen in a Leather Sling",
    "tags":["キャンプ","ほうろう","琺瑯","水筒","登山","水色","革","ピクニック",
            "camping","hiking","canteen","water bottle","enamel","leather","outdoors"],
    "description_ja":"水色のほうろうに茶色い革のベルトを巻いた水筒です。幅19.2cm、厚さ7.2cmの扁平な形で、底にも革を回しています。",
    "description_en":"A pale blue enamel canteen with a ribbed black cap. Two stitched leather straps cradle the flattened body, which measures 19.2 cm across and 7.2 cm deep.",
    "ao_samples":512, "studio_backdrop":(.284,.289,.299), "collider_mode":"custom",
    "closeup_targets":[
        ("Cap",(.007,-.016,.138),(.045,-.05,.018)),
        ("Edge",(.094,-.008,.066),(.036,-.05,.013)),
        ("Stitch",(-.013,-.035,.053),(-.027,-.04,-.024)),
        ("Foot",(.010,-.021,.006),(.03,-.044,-.028))
    ]
}

# Ellipse radii and station height in mm.
LOWER = [(46,16,2),(59,21,3.4),(73,26,8.2),(83,29.4,15.6),
         (89,31.6,25),(92,32.7,36),(93.5,33.3,46),(93.7,33.4,52)]
BODY = LOWER+[(95.3,35.1,52),(96,36,53),(96,36,73),(95.3,35.1,74),(93.7,33.4,74),
             (92,32.9,81),(87.5,32.2,91),(79,31.1,100),(68,29,107),(54,26.5,112),
             (38,22,116),(22,17,118.6),(17.7,16.2,120.6),(16.1,16.1,123),
             (16.1,16.1,129.5),(15,15,130),(15,15,131),(18.1,18.1,131),
             (19,19,132),(19,19,150.6),(18.6,18.6,151.5),(17,17,152)]


def ellipse(rx,ry,z,k):
    # Match the lower strap's contact lines, then ease towards a circle.
    a0 = asin(15/rx) if rx>=46 else .15
    sector = [0]+list(np.linspace(a0,pi/2,k)[:-1])
    ring = []
    for q in range(4):
        aa = sector if q%2==0 else [pi/2]+[pi-t for t in sector[:0:-1]]
        for a in aa:
            ring.append((rx*sin(a+pi*(q//2)),-ry*cos(a+pi*(q//2)),z))
    return ring


def sling():
    # The two ends tuck under the waist belt. The broad foot is the only
    # horizontal part at z=0 and supports the bottle on both sides.
    drape = []
    for (rx,ry,z),a in zip(LOWER+[(93.7,33.4,53.5)],(0,21,48,65,79,85,89,90,90),strict=True):
        def p(x,d):
            return (x,-ry*sqrt(1-(x/rx)**2)-d*sin(a*pi/180),z-d*cos(a*pi/180))
        drape.append([p(-15,-1),p(-15,1.35),p(-14.2,2),p(0,2),p(14.2,2),
                      p(15,1.35),p(15,-1),p(0,-1)])
    front = drape[::-1]
    return front+[[ (x,-y,z) for x,y,z in row ] for row in drape]

def make(mat,low=False):
    bm = bmesh.new()
    atlas = bm.loops.layers.float_vector.new("Layout")

    def face(vs,uv,flat=False):
        coords = dict(zip(vs,uv,strict=True))
        for corner in bm.faces.new(vs).loops:
            corner[atlas] = (*coords[corner.vert],float(flat))

    def rings(rows):
        return [[bm.verts.new((x*.001,y*.001,z*.001)) for x,y,z in row] for row in rows]

    def join(rows,us,vs):
        assert len(rows)==len(vs) and len(us)==len(rows[0])+1
        for i,(a,b) in enumerate(zip(rows,rows[1:])):
            v,w = vs[i:i+2]
            for j,(u,t) in enumerate(zip(us,us[1:])):
                k = (j+1)%len(a)
                face([a[j],a[k],b[k],b[j]],[(u,v),(t,v),(t,w),(u,w)])

    steps = 5 if low else 7
    rows = [ellipse(*e,steps) for e in BODY]
    main = rings(rows)
    strip = rows[9]
    arclen = np.cumsum([0]+[dist(a,b) for a,b in zip(strip,strip[1:]+strip[:1])])
    u = 16+992*arclen/arclen[-1]
    join(main[:8],u,[16,39,76,107,135,167,195,213])
    join(main[7:13],u,[245,254,261,341,348,357])
    join(main[12:25],u,[388,407,431,457,479,503,534,566,578,589,606,611,617])
    join(main[24:],np.linspace(16,336,len(strip)+1),[665,677,684,754,761,767])
    for j,cx,cy,gain in [(0,231,899,4.5),(-1,454,719,4)]:
        face(main[j],[(cx+x*gain,cy+y*gain) for x,y,z in rows[j]],True)
    leather = sling()
    loops = rings(leather)
    s = np.cumsum([0]+[dist(a[3],b[3]) for a,b in zip(leather,leather[1:])])
    join(loops,[580,590,595,661,727,732,742,807,872],658+s*348/s[-1])
    for j,vc in ((0,703),(-1,810)):
        face(loops[j],[(945+3.85*x,vc+9*(abs(y)-33.4)) for x,y,z in leather[j]],True)
    return new_mesh_object("Canteen",bm,mat,auto_smooth_deg=42,weighted_normal=False)


def finish():
    v,u = np.mgrid[:1024,:1024].astype(np.float32)+.5
    noise = np.random.default_rng(270).standard_normal(u.shape,dtype=np.float32)
    small = np.sin(u*.46+np.sin(.41*v))*np.cos(v*.62)
    leather = ((v>229)&(v<373))|((u>553)&(v>637))
    screw = (u<553)&(v>637)&(v<814)
    up = (v>637)&(u>553)&(u<885)
    length = np.where(up,v,u)
    short = np.where(up,(u-661)*.78,v-301)
    edge = np.abs(short)-39
    stitch = np.clip(2.05-np.hypot(np.maximum(0,abs((length-16)%12.4-6.2)-2.27),abs(edge+10)),0,1)
    stitch *= np.logical_or(up,v<380)
    channel = np.exp(-np.square((edge+10)*.32))
    hide = .9+.067*noise+.04*small-.25*channel-.29*np.tanh(np.maximum(edge,0)*.12)
    clay = .98+.013*noise+.01*small
    rib = np.where((u<350)&(v>681)&(v<758),(.5+.5*np.cos(tau*(u-16)/8))**2,0)
    def tint(plane,rgb):
        return plane[...,None]*np.array(rgb,dtype=np.float32)

    colour = tint(clay,(.228,.545,.652))
    brown = tint(hide*(1-stitch),(.41,.159,.057))+tint(stitch,(.91,.643,.354))
    colour = np.where(leather[...,None],brown,colour)
    colour = np.where(screw[...,None],tint(1+.04*noise-.36*rib,(.026,.03,.038)),colour)
    bump = np.where(leather,.077*noise+.09*small-.58*channel+.96*stitch,.013*noise+.009*small)
    bump = np.where(screw,.031*noise-.93*rib,bump)
    rough = np.where(leather,.509+.031*noise+.041*small-.06*stitch,.236+.013*noise)
    rough = np.where(screw,.345+.021*noise+.092*rib,rough)
    return mat_relief("Enamel, leather and ebonite",colour.clip(0,1),bump,rough)


def build():
    return {"objects":[make(finish())]}


def build_colliders(col):
    def section(x,y,z):
        return [(x*sin(tau*i/12),y*cos(tau*i/12),z) for i in range(12)]
    bottom = [(x,y,0) for x in (-14,14) for y in (-15,15)]
    shells = [bottom+section(80,29,15)+section(96,36,61)+section(87,32,91)+section(40,22,116),
              section(18,17,113)+section(19,19,152)]
    result = []
    for i,points in enumerate(shells):
        bm = bmesh.new()
        verts = [bm.verts.new((x*.001,y*.001,z*.001)) for x,y,z in points]
        bmesh.ops.convex_hull(bm,input=verts)
        result.append(new_mesh_object(f"UCX_enamel-canteen_{i+1:02d}",bm,col=col,weighted_normal=False))
    return result

def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["Layout"]
    for layer in mesh.uv_layers:
        for item,sample in zip(layer.data,chart.data,strict=True):
            u,v,_ = sample.vector
            item.uv = u/1024,v/1024
    for f in mesh.polygons:
        if chart.data[f.loop_start].vector.z>.5 or abs(f.normal.z)>.999999:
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
