"""Deep-drawn aluminium and a single bent wire through a rolled hinge."""
from math import cos, dist, pi, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id":"camping-mess-tin", "category":"outdoors", "budget_tier":"small", "tex_res":1024,
    "name_ja":"アルミの飯ごう", "name_en":"Aluminium Mess Tin",
    "tags":["キャンプ","登山","メスティン","飯盒","アルミ","飯ごう","弁当箱","炊飯",
            "camping","outdoors","mess tin","aluminum","lunch box","cookware"],
    "description_ja":"角に丸みのあるアルミの飯ごうです。黒い被覆を施した持ち手を蓋の上に畳んでいます。幅18.2cm。キャンプ場の調理台や登山道具の棚に。",
    "description_en":"An 18.2 cm wide aluminium mess tin with rounded corners and a black coated wire handle folded onto the lid. For a campsite kitchen or a hiking gear shelf.",
    "ao_samples":512, "studio_backdrop":(.245,.259,.273), "collider_mode":"custom",
    "closeup_targets":[
        ("Pivot", (.085,.010,.030), (.024,.045,.019)),
        ("Coating", (.063,-.017,.068), (.038,-.018,.037)),
        ("Rolled lip", (-.080,-.045,.044), (-.025,-.034,.018)),
        ("Return", (-.069,.004,.068), (-.021,-.014,.058))
    ]
}

# Half-width 86.5, half-depth 52.5. Radii share all four bend centres.
def rim(r,z,n):
    return [(-4.5+x+r*cos((q+j/n)*pi/2), y+r*sin((q+j/n)*pi/2),z)
            for q,(x,y) in enumerate(((65,31),(-65,31),(-65,-31),(65,-31))) for j in range(n+1)]


def wire(n, low):
    # The bottom facet of the spindle bears on the inner facet of the sleeve.
    z0 = 29.7
    shaft, rubber = 2.1/cos(pi/n), 5.5/cos(pi/n)
    rings = []
    def row(p,u,v,r):
        a = (np.arange(n)+.5)*tau/n
        rings.append(np.array(p)+r*(np.outer(np.cos(a),u)+np.outer(np.sin(a),v)))

    x = (1,0,0)
    y = (0,1,0)
    z = (0,0,1)
    for a in np.linspace(0,pi/2,3 if low else 5):
        row((85.8,-10.5-7*sin(a),z0+7*(1-cos(a))),x,(0,sin(a),cos(a)),shaft)
    for a in np.linspace(0,pi/2,4 if low else 5):
        row((78.8+7*cos(a),-17.5,60.5+7*sin(a)),(cos(a),0,sin(a)),y,shaft)
    for x0,r in ((69,shaft),(69,4.9),(68.25,rubber),(66.75,rubber)):
        row((x0,-17.5,67.5),z,y,r)
    far = [a*[1,-1,1] for a in reversed(rings)]
    for a in np.linspace(0,pi,7 if low else 11):
        row((-54-17.5*sin(a),-17.5*cos(a),67.5),z,(sin(a),cos(a),0),rubber)
    return rings+far

# The barrel has a straight back welded into the wall and a continuous bore.
def socket(n):
    for r,d in ((2.4,-9),(4.6,-9),(5.2,-8.45),(5.2,8.45),(4.6,9),(2.4,9)):
        loop = []
        for i in range(n):
            a = (i+.5)*tau/n
            dx,dz = r*cos(a)/cos(pi/n),r*sin(a)/cos(pi/n)
            if r>3 and dx<-.1:
                dx = max(-6.65,dx*2)
                dz *= 1.08
            loop.append((85.8+dx,d,30+dz))
        yield loop


def make(mat,low=False):
    bm = bmesh.new()
    attr = bm.loops.layers.float_vector.new("Layout")

    def face(verts, uv, flat=False):
        coords = dict(zip(verts,uv,strict=True))
        for corner in bm.faces.new(verts).loops:
            corner[attr] = (*coords[corner.vert],float(flat))

    def join(rows, cuts, v0, v1, lengths=None, flats=(), transpose=False):
        rings = [[bm.verts.new((x*.001,y*.001,z*.001)) for x,y,z in row] for row in rows]
        count = len(rings[0])
        if lengths is None:
            lengths = np.linspace(v0,v1,count+1)
        for k, (u0,u1) in enumerate(cuts):
            p,q = rings[k],rings[(k+1)%len(rings)]
            for j in range(count):
                h = (j+1)%count
                va,vb = lengths[j:j+2]
                quad = [(u0,va),(u0,vb),(u1,vb),(u1,va)]
                if transpose:
                    quad = [(v,u) for u,v in quad]
                face([p[j],p[h],q[h],q[j]],quad,k in flats)
        return rings

    def cuts(v):
        return list(zip(v,v[1:]))

    shell = [(14,0),(16.5,.5),(18.3,2),(19.4,4),(19.9,6.5),(19.9,41),
             (19.6,41.6),(18.9,42),(18.9,42.8),(20.4,42.8),(21.5,43.6),
             (21.5,45),(20.7,45.75),(20.7,57.4),(20.2,59.4),(19,61),(16.2,62)]
    steps = 3 if low else 5
    rows = [rim(r,d,steps) for r,d in shell]
    length = np.cumsum([0]+[dist(p,q) for p,q in zip(rows[5],rows[5][1:]+rows[5][:1])])
    axis = [16,27,37,46,55,152,157,162,167,175,182,189,194,229,238,247,258]
    walls = join(rows,cuts(axis),0,0,16+992*length/length[-1],flats=(8,),transpose=True)
    for k,uc in ((0,256),(-1,768)):
        face(walls[k],[(uc+2.84*(x+4.5),426+2.84*y) for x,y,z in rows[k]],True)

    n = 8 if low else 12
    frames = wire(n,low)
    start = 7 if low else 10
    end = len(frames)-1-start
    grip = [201,209,216,223]+list(np.linspace(466,558,len(frames)-2*(start+4)))+[801,808,815,823]
    steel = list(np.interp(np.linspace(0,1,start+1),[0,.4,.5,.9,1],[16,43,103,132,158]))
    if low:
        steel = [16,29,43,103,113,122,132,158]
    coords = cuts(steel)+cuts(grip)+cuts([1024-u for u in reversed(steel)])
    assert len(coords)+1==len(frames)
    loops = join(frames,coords,603,746,flats=(start,end-1))
    for j in range(n):
        h=(j+1)%n
        v0,v1=800+180*j/n,800+180*(j+1)/n
        face([loops[-1][j],loops[-1][h],loops[0][h],loops[0][j]],[(412,v0),(412,v1),(552,v1),(552,v0)])
    join(list(socket(n)),cuts([16,41,49,177,185,210,346]),783,1007,flats=(0,4))
    return new_mesh_object("Mess tin",bm,mat,auto_smooth_deg=49,weighted_normal=False)


def finish():
    v,u = np.mgrid[:1024,:1024].astype(np.float32)+.5
    noise = np.random.default_rng(167).standard_normal(u.shape,dtype=np.float32)
    sleeve = (v>584)&(v<765)&(u>179)&(u<845)
    side = v<275
    s,t = v,u
    grain = np.sin(s*2.04+.17*np.cos(t*.034)+.36*noise)+.55*np.sin(.97*s+.02*t)
    glaze = .04*grain+.034*noise
    mouth = np.exp(-np.square((v-165)/7))*side
    roll = np.exp(-np.square((v-185)/6))*side
    patina = .94+glaze+.054*roll-.49*mouth
    score = np.square(np.sin((u-206)*.53))
    black = np.array([.018,.020,.024],np.float32)*(1+.05*noise+.11*score)[...,None]
    silver = np.array([.77,.774,.76],np.float32)*patina[...,None]
    colour = np.where(sleeve[...,None],black,silver)
    rough = np.where(sleeve,.438+.033*noise,.348+.036*grain+.026*noise-.073*roll)
    relief = np.where(sleeve,.055*noise+.093*score,.048*grain+.033*noise)
    return mat_relief("Brushed aluminium and vinyl",colour.clip(0,1),relief,rough,
                      np.where(sleeve,0,.924).astype(np.float32))


def build():
    return {"objects":[make(finish())]}


def build_colliders(col):
    shapes = [[rim(16,0,2),rim(20.7,61.8,2)]]
    for x,y,w,d,a,b in [(-76,-22,151,44,57,73),(79,-18,12,36,25,68)]:
        shapes.append([[(x,y,z),(x+w,y,z),(x+w,y+d,z),(x,y+d,z)] for z in (a,b)])
    colliders = []
    for i,(base,top) in enumerate(shapes):
        bm = bmesh.new()
        vs = [bm.verts.new((x*.001,y*.001,z*.001)) for x,y,z in base+top]
        n = len(base)
        bm.faces.new(vs[:n])
        bm.faces.new(vs[n:])
        for j in range(n):
            h = (j+1)%n
            bm.faces.new([vs[j],vs[h],vs[h+n],vs[j+n]])
        ob = new_mesh_object(f"UCX_camping-mess-tin_{i+1:02d}",bm,col=col,weighted_normal=False)
        ob.modifiers.clear()
        colliders.append(ob)
    return colliders

def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["Layout"]
    for layer in mesh.uv_layers:
        for item,sample in zip(layer.data,chart.data,strict=True):
            u,v,_ = sample.vector
            item.uv = u/1024,v/1024
    for f in mesh.polygons:
        if chart.data[f.loop_start].vector.z>.5 or max(map(abs,f.normal))>.999999:
            f.use_smooth = False
    mesh.update()
    # Keep the vertical walls tangent to every rounded corner. The lid bead
    # and the floor rollover each have their own slope outside these bands.
    normals = [loop.vector.copy() for loop in mesh.corner_normals]
    for f in mesh.polygons:
        if chart.data[f.loop_start].vector.y > 258 or abs(f.normal.z) > 1e-5:
            continue
        for i in f.loop_indices:
            x,y,_ = mesh.vertices[mesh.loops[i].vertex_index].co
            x += .0045
            dx = x-min(.065,max(-.065,x))
            dy = y-min(.031,max(-.031,y))
            r = (dx*dx+dy*dy)**.5
            normals[i] = (dx/r,dy/r,0.)
    mesh.attributes.remove(chart)
    mesh.normals_split_custom_set(normals)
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
