"""A freshly cut peach sprig with cupped five-lobed flowers and closed buds."""
from math import cos,sin,tau,atan2
import bmesh
import bpy
import numpy as np
from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id":"peach-blossom-sprig","category":"hinamatsuri","budget_tier":"small","tex_res":1024,
    "name_ja":"桃の花の小枝","name_en":"Peach Blossom Sprig",
    "tags":["桃","花","ひな祭り","桃の節句","桃の花","枝","蕾","春","植物",
            "hinamatsuri","peach","blossoms","branch","floral","spring","bud"],
    "description_ja":"ひな祭りに飾る桃の小枝です。約23.5cmの枝に開き具合の異なる四輪と七つのつぼみをつけ、花を上にして横たえました。",
    "description_en":"A spring sprig with four cupped peach blossoms and seven buds. The branch lies flat with the flowers facing upward for a Hina display.",
    "ao_samples":512,"studio_backdrop":(.241,.246,.216),
    "closeup_targets":[
        ("Stamens",(-.03571,-.01318,.015),(-.041,-.058,.18)),
        ("Bud",(.07229,.03782,.010),(.025,-.052,.035)),
        ("Bark",(-.002,-.059,.008),(.038,-.028,.031)),
        ("Calyx",(.033,-.046,.009),(-.014,.028,-.059))
    ],
    "cross_sections":[("Bloom","Y",-.012),("Stem","Y",-.084)]
}

# x, y, radius, center height in mm. Two flats farther up the forks
# steady the cut stem when the sprig lies face up.
STEMS = [
    [(-5,-115,5.6,5.6),(-4,-111,6.1,6.1),(-1,-71,5.41,5.41),(-6,-60,5.6,5.6),
     (-21,-35,4.9,6),(-31,-12,4.9,6.7),(-27,13,3.9,6),(-39,51,3.55,5),
     (-40,72,3.4,3.4),(-50,93,2.45,3.8),(-44,113.75,2,4.5)],
    [(-6,-60,4.1,5.6),(7,-27,4.1,6),(24,-14,3.5,4),(38,4,3.5,3.5),
     (54,29,3.1,3.6),(67,60,2.5,4.1),(85,89,1.99,4.6)],
    [(-21,-35,3.2,6),(-45,-20,2.9,6),(-68,1,2.2,5.5)],
    [(-1,-71,3.6,5.41),(19,-62,3.1,5.1),(37,-45,2.7,6.2)],
    [(-39,51,3.1,5),(-24,47,2.7,6.7),(-3,49,2.6,6.7)],
    [(-40,72,2.43,3.4),(-60,79,2,4.6)],
    [(54,29,2,3.6),(77,39,1.9,5.7)],
    [(67,60,2,4.1),(61,72,1.8,6.1)],
    [(-50,93,1.72,3.8),(-56,96,1.53,4.2)],
]
# Parent branch, node, size and angle.
BLOOMS = [(0,5,28,.28),(3,-1,24,.04),(4,-1,26,.83),(2,-1,16,.46)]
BUDS = [(0,-1,.9),(1,-1,1.05),(1,3,.83),(5,-1,1.04),
        (6,-1,1.15),(7,-1,.76),(8,-1,.94)]


def twig(path,low):
    n = 6 if low else 7
    rows = []
    for k,(x,y,r,z) in enumerate(path):
        a,b = path[max(0,k-1)],path[min(k+1,len(path)-1)]
        angle = atan2(b[1]-a[1],b[0]-a[0])
        ring = []
        for i in range(n):
            h = tau*(i+.5)/n
            radius = (r*.986 if k not in (0,len(path)-1) and i%2 else r)
            ring.append((x-sin(angle)*radius*sin(h),y+cos(angle)*radius*sin(h),
                         z-r*cos(h)/cos(tau/(2*n))))
        rows.append(ring)
    return rows


def blossom(data,low):
    limb,index,size,angle = data
    x,y,_,z = STEMS[limb][index]
    if limb==0:
        z += 1.25  # Clear the thicker fork below the first flower.
    count = 4 if low else 6
    rows = [[] for _ in range(5)]
    for t in range(5*count):
        a = angle+tau*t/(5*count)
        w = t%count
        shape = ([.38,.883,1,.883] if low else [.38,.769,.956,1,.956,.769])[w]
        petal = shape*(1+.042*sin(5.1*(t//count)+angle))
        tilt = 1.64*cos(a*2+.55)+.77*sin(a*3+.29)
        for row,(r,h) in zip(rows,[(.139,-.79),(.968*petal,6.1+2.3*shape+tilt),
                                   (petal,7.3+2.5*shape+tilt),(.105+.316*petal,5.35+.26*tilt),
                                   (.124,6.4)]):
            row.append((x+size*r*cos(a),y+size*r*sin(a),z+h))
    return [(x,y,z-1.69),rows,(x,y,z+8.32)]


def bud(data,low):
    limb,index,s = data
    x,y,_,z = STEMS[limb][index]
    n = 5 if low else 6
    rows = [[(x+s*r*cos(tau*i/n),y+s*r*sin(tau*i/n),z+h*s) for i in range(n)]
            for r,h in ((3.43,-.19),(6.34,4),(4.86,9.16))]
    return [(x,y,z-1.77),rows,(x+.81,y+.82,z+12*s)]


def shapes(low):
    return [twig(p,low) for p in STEMS], [blossom(b,low) for b in BLOOMS], [bud(b,low) for b in BUDS]


def centered(low):
    stems,flowers,buds = shapes(low)
    pts = np.array([p for path in stems for ring in path for p in ring]+
                   [p for _,rows,_ in flowers+buds for ring in rows for p in ring])
    center = (pts.min(axis=0)+pts.max(axis=0))/2
    center[2] = 0
    return stems,flowers,buds,center


def make(mat,low=False):
    bm = bmesh.new()
    atlas = bm.loops.layers.float_vector.new("Layout")
    stems,flowers,buds,center = centered(low)

    def row(points):
        return [bm.verts.new(tuple((p-center)*.001)) for p in points]

    def face(vs,coords,flat=False):
        chart = dict(zip(vs,coords,strict=True))
        for loop in bm.faces.new(vs).loops:
            loop[atlas] = (*chart[loop.vert],float(flat))

    def strip(rings,x,levels,width):
        us = np.linspace(x,x+width,len(rings[0])+1)
        for k,(a,b) in enumerate(zip(rings,rings[1:])):
            y,z = levels[k:k+2]
            for i,(u,v) in enumerate(zip(us,us[1:])):
                j = (i+1)%len(a)
                face([a[i],a[j],b[j],b[i]],[(u,y),(v,y),(v,z),(u,z)])

    def disk(n,x,y):
        return [(x+12*cos(tau*i/n),y+12*sin(tau*i/n)) for i in range(n)]

    def fan(pole,ring,pt,uv,underside):
        v = row([pole])[0]
        for i,p in enumerate(ring):
            indices = (i,i-1) if underside else (i-1,i)
            face([v]+[ring[j] for j in indices],[pt]+[uv[j] for j in indices])

    for k,path in enumerate(stems):
        rings = [row(r) for r in path]
        x = 16+111*k
        nodes = np.array(STEMS[k])
        arc = np.r_[0,np.cumsum(np.linalg.norm(np.diff(nodes[:,:2],axis=0),axis=1))]
        strip(rings,x,560+(353 if k<2 else 131)*arc/arc[-1],82)
        for end,u in [(0,x+20),(-1,x+62)]:
            r = rings[end]
            uv = disk(len(r),u,965)
            if end==0:
                r,uv = r[::-1],uv[::-1]
            face(r,uv,True)

    for i,(base,profile,top) in enumerate(flowers):
        rings = [row(r) for r in profile]
        u = 128+i*256
        scale = 103/BLOOMS[i][2]
        chart = [[(u+scale*(x-top[0]),(126 if k<2 else 373)+scale*(y-top[1])) for x,y,_ in r]
                 for k,r in enumerate(profile)]
        fan(base,rings[0],(u,126),chart[0],True)
        fan(top,rings[-1],(u,373),chart[-1],False)
        strip(rings[1:3],u-108,[513,526],216)
        for k in (0,2,3):
            a,b = rings[k:k+2]
            c,d = chart[k:k+2]
            for j in range(len(a)):
                face([a[j-1],a[j],b[j],b[j-1]],[c[j-1],c[j],d[j],d[j-1]])

    for i,(base,profile,top) in enumerate(buds):
        rings = [row(r) for r in profile]
        x = 16+111*(i+2)
        strip(rings,x,[744,793,838],82)
        fan(base,rings[0],(x+20,885),disk(len(rings[0]),x+20,885),True)
        fan(top,rings[-1],(x+62,885),disk(len(rings[-1]),x+62,885),False)

    bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4])
    return new_mesh_object("Peach blossom",bm,mat,auto_smooth_deg=78,weighted_normal=False)


def build_colliders(col):
    stems,flowers,buds,center = centered(False)
    parts = [a+b for path in stems for a,b in zip(path,path[1:])]
    parts.extend([base,top]+[p for ring in rings for p in ring] for base,rings,top in flowers+buds)
    result = []
    for points in parts:
        bm = bmesh.new()
        sub = [bm.verts.new(tuple((pt-center)*.001)) for pt in points]
        bmesh.ops.convex_hull(bm,input=sub)
        bmesh.ops.delete(bm,geom=[v for v in sub if not v.link_faces],context="VERTS")
        result.append(new_mesh_object(f"UCX_peach-blossom-sprig_{len(result)+1:02d}",bm,col=col,weighted_normal=False))
    return result


def petals():
    v,u = np.mgrid[:1024,:1024].astype(np.float32)+.5
    grain = np.random.default_rng(542).standard_normal(u.shape,dtype=np.float32)
    x,y = u%256-128,v-np.where(v<250,126.,373.).astype(np.float32)
    r = np.hypot(x,y)
    a = np.arctan2(y,x)
    offset = np.array([b[-1] for b in BLOOMS],np.float32)[(u//256).astype(int)]
    vein = np.sin(25*(a-offset)+.048*r+.23*np.sin(.14*r))
    blush = np.clip((r+2*vein)/90,0,1)
    rgb = np.stack((.775+.211*blush,.087+.382*blush,.225+.399*blush),axis=-1)
    bump = .025*grain+.07*vein
    rough = np.full_like(u,.573)

    def paint(mask,c,h):
        rgb[mask] = c
        bump[mask] = h

    # Raised pollen and fine filaments around the central style.
    fil = (a-offset)*15/tau
    strand = r*np.abs(fil-np.rint(fil))*.42
    length = 23+3*np.cos(2.91*np.rint(fil))
    def pollen(distance,c,h):
        alpha = np.clip(.5-distance,0,1)*(v>=250)
        rgb[:] += (np.array(c,np.float32)-rgb)*alpha[...,None]
        bump[:] += (h-bump)*alpha

    pollen(np.maximum(r-length,strand-.9),(.966,.605,.385),.47)
    pollen(np.hypot(strand,r-length)-2.7,(.985,.455,.033),1.18)
    pollen(r-11,(.954,.608,.067),.79)
    pollen(r-5.9,(.88,.778,.238),1.31)
    paint((v<250)&(r<24-7*np.cos(5*(a-offset))),(.363,.068,.083),.32)
    paint((v<250)&(r<15),(.28,.225,.074),.3)
    paint((v>496)&(v<543),(.976,.441,.602),.035)

    # Fine lenticels on the bark and the exposed rings on the cut end.
    stem = v>=543
    s = (u-16)%111
    ridge = .72*np.sin(tau*s/82*8+np.sin(.089*v))+.45*np.cos(1.23*s+np.sin(.07*v))
    variation = 1+.129*ridge+.06*grain+.077*np.sin(s*.31+v*.024)
    rgb[stem] = variation[stem,None]*np.array([.174,.057,.031])
    bump[stem] = (.127*ridge+.071*grain)[stem]
    rough[stem] = .72
    paint(stem&(np.hypot(((s+7*np.floor(v/17))%27-14)/4,v%17-8)<1),(.337,.172,.107),.47)
    cut = np.hypot(u-36,v-965)
    end = cut<10
    rgb[end] = (1+.125*np.cos(cut[end,None]*1.597))*np.array([.594,.308,.131])
    bump[end] = 0

    closed = (v>717)&(v<921)&(u>222)
    tip = v>863
    t = np.clip((v-756)/95,0,1)
    fold = np.cos(5*tau*s/82+2.35*t)
    t[tip] = 1
    fold[tip] = 0
    dye = np.stack((.605+.342*t,.04+.227*t,.143+.318*t),axis=-1)
    rgb[closed] = dye[closed]*(1+.102*fold[closed,None])
    bump[closed] = .367*fold[closed]
    rough[closed] = .552
    paint(closed&np.where(tip,s<41,v<767+13*fold),(.281,.074,.036),.34)
    return mat_relief("Peach and bark",rgb.clip(0,1),bump,rough,0.)


def build():
    bpy.context.scene.render.bake.margin_type = "EXTEND"
    return {"objects":[make(petals())]}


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
