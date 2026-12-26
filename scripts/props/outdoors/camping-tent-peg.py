"""One-piece forged tent peg, with a cross-drilled eye and a returned hook."""
from math import cos, dist, pi, sin, tau

import bpy
import bmesh
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief


PROP_META = {
    "id":"camping-tent-peg", "category":"outdoors", "budget_tier":"small", "tex_res":1024,
    "name_ja":"テントペグ", "name_en":"Tent Peg",
    "tags":["ペグ","テントペグ","杭","キャンプ","アウトドア","テント","設営","金物",
            "tent peg","camping","outdoors","ground stake","tent","hiking"],
    "description_ja":"先のとがった鋼の軸に、目印になるオレンジの塗装を施した長さ21.8cmのペグです。頭部に丸い打面、ロープを通す穴、折り返した鉤があります。",
    "description_en":"A 21.8 cm steel tent peg with an orange head, a round striking face, a through-hole for a cord and a hooked return.",
    "ao_samples":384, "collider_mode":"boxes", "studio_backdrop":(.29,.309,.33),
    "closeup_targets":[
        ("Eye", (.016,.082,.016), (-.018,-.01,.055)),
        ("Tip", (.016,-.098,.006), (.045,-.031,.036)),
        ("Hook", (-.021,.077,.011), (-.034,.036,.052)),
        ("Striker", (.016,.108,.008), (.013,.061,.027)),
    ],
    "cross_sections":[("Stem","X",.016),("Head","Y",.081)],
}


def profile(low=False):
    pts,faces,maps,flats = [],[],[],set()

    def vert(x,y,z):
        pts.append((x,y,z))
        return len(pts)-1

    def face(f,uv,flat=False):
        faces.append(f)
        maps.append(uv)
        if flat:
            flats.add(frozenset(f))

    def strip(a,b,u,v,w,end,ref,omit=()):
        length = np.cumsum([0]+[dist(pts[p],pts[q]) for p,q in zip(ref,ref[1:]+ref[:1])])
        vs = v+length*(end-v)/length[-1]
        for i in range(len(a)):
            if i in omit:
                continue
            j = (i+1)%len(a)
            t,s = vs[i:i+2]
            face([a[i],a[j],b[j],b[i]],[(u,t),(u,s),(w,s),(w,t)])

    def rounded(rx,ry,r,n):
        for k,(sx,sy) in enumerate([(-1,-1),(1,-1),(1,1),(-1,1)]):
            for j in range(n+1):
                t = pi*(1+.5*(k+j/n))
                yield sx*(rx-r)+r*cos(t),sy*(ry-r)+r*sin(t)

    def disk(row,center,project):
        c = vert(*center)
        for i,p in enumerate(row):
            f = [row[i-1],p,c]
            face(f,[project(j) for j in f],True)

    # Broad flats on the shank keep the peg from rolling.
    n = 2 if low else 4
    step = n+1
    bottom,right,top,left = [step*k-1 for k in range(1,5)]
    shaft = [
        (-109,.56,.48,6,15), (-108.2,.92,.79,6,22), (-86,5.92,5.15,6,135),
        (-84,6,5.2,6,148), (61,6,5.2,6,975), (64,6.11,5.2,6.11,1009)]
    head = [
        (65,6.62,4.8,6.62,28), (67,7.96,3.41,7.15,44),
        (71,9.85,2,8,76), (74,10,2,8,98), (90,10,2,8,224),
        (92,9.82,2.4,8,239), (95,8.41,4.5,8,262),
        (96,7.54,6.82,8,275), (97,7.54,6.82,8,286),
        (98,9.48,8.76,8,305), (99.6,10,9.38,8,320),
        (107.5,10,9.38,8,379), (108.65,9.55,9,8,393), (109,8.68,8.13,8,401)]
    if low:
        shaft.pop(2)
        head = [head[i] for i in (0,2,3,4,6,7,8,10,11,13)]
    rows = []
    for y,r,b,c,u in shaft:
        rows.append([vert(x,y,c+z) for x,z in rounded(r,r,b,n)])
    for i in range(1,len(rows)):
        strip(rows[i-1],rows[i],shaft[i-1][-1],14,shaft[i][-1],246,rows[-1])
    disk(rows[0],(0,-109,6),lambda j:(932+18*pts[j][0],281+18*(pts[j][2]-6)))

    rows = [rows[-1]]
    for y,r,b,c,u in head:
        # The eye block has a 16 x 16 flat on each broad side.
        rz = c
        rows.append([vert(x,y,c+z) for x,z in rounded(r,rz,min(b,rz-.24),n)])
    eye = rows[1+next(i for i,a in enumerate(head) if a[0]==90)]
    u0 = 14
    for (y,r,b,c,u),a,row in zip(head,rows,rows[1:]):
        omit = ()
        if y==90:
            omit = (bottom,top,left)
            lower,upper = a,row
        strip(a,row,u0,334,u,1007,eye,omit)
        u0 = u
    disk(rows[-1],(0,109,8),lambda j:(943+6*pts[j][0],687+6*(pts[j][2]-8)))

    def fill(outer,ring,draw):
        # One diagonal station per quadrant. Preserve the straight edges
        # of the rectangular opening and fan into the round bore.
        q = len(ring)//4
        for i,p in enumerate(outer):
            nxt = outer[(i+1)%4]
            arc = [ring[(i*q+j)%len(ring)] for j in range(q+1)]
            mid = q//2
            draw([p,nxt,arc[mid]])
            for j in range(q):
                draw([p if j<mid else nxt,arc[j+1],arc[j]])

    holes = []
    m = 16 if low else 28
    for idx,(edge,z,direction) in enumerate(((bottom,0,1),(top,16,-1))):
        p,q = (edge,edge+1) if not idx else (edge+1,edge)
        aperture = [lower[p],lower[q],upper[q],upper[p]]
        for j,(radius,depth) in enumerate([(6.73,0),(5.97,.36),(5.61,1.15)]):
            ring = [vert(radius*cos(tau*i/m-.75*pi),82+radius*sin(tau*i/m-.75*pi),z+direction*depth)
                    for i in range(m)]
            if not j:
                def draw(f):
                    face(f,[(532+212*idx+11*pts[v][0],447+11*(pts[v][1]-82)) for v in f],True)
                fill(aperture,ring,draw)
            else:
                u = 443+idx*182
                strip(prev,ring,u+14*(j-1),571,u+14*j,748,prev)
            prev = ring
        holes.append(ring)
    strip(*holes,498,571,594,748,holes[0])

    # The hook grows out of a socket in the side. Roll the cross section
    # through the elbow without collapsing the inside radius.
    corner = [lower[0],upper[0],upper[left],lower[left]]
    path = [(-10.8,82,0,6.25,5.35,1.89,7.9,446),(-13.2,82,0,4.78,5.07,2.36,7.8,478),
            (-17.2,82,0,4.5,4.86,2.37,7.8,516),(-30,82,0,4.5,4.86,2.37,7.8,640)]
    k = 5 if low else 9
    for i in range(1,k+1):
        angle = pi*i/(2*k)
        path.append((-30-8*sin(angle),74+8*cos(angle),angle,4.5,4.86,2.37,7.8,640+128*i/k))
    path += [(-38,65,pi/2,4.64,5.01,2.25,7.35,833),
             (-38,57,pi/2,4.74,6.34,2.32,6.55,903),
             (-38,55,pi/2,4.75,6.5,2.15,6.5,924),
             (-38,51,pi/2,4.75,6.5,2.15,6.5,961),
             (-38,49,pi/2,4.05,5.81,1.94,6.5,982),
             (-38,48,pi/2,2.6,4.02,1.81,6.5,1006)]
    if low:
        path.pop(2)
        path.pop(-5)
    for i,(x,y,t,w,h,r,c,u) in enumerate(path):
        row = [vert(x-a*sin(t),y+a*cos(t),c+b) for a,b in rounded(w,h,r,2 if low else 4)]
        if not i:
            def draw(f):
                face(f,[(939+8*(pts[v][1]-82),408+8*(pts[v][2]-8)) for v in f])
            # The first corner of each rounded quadrant lies on the
            # incoming side. Rotate the ring to begin on the diagonal.
            offset = 1 if low else 2
            fill(corner,row[offset:]+row[:offset],draw)
            guide = row
        else:
            strip(prev,row,last,776,u,1009,guide)
        prev,last = row,u
    disk(row,(-38,48,6.5),lambda j:(939+11*(pts[j][0]+38),542+11*(pts[j][2]-6.5)))
    pts = np.array(pts)
    pts[:,0] -= (pts[:,0].max()+pts[:,0].min())*.5
    return pts,faces,maps,flats


def shape(mat,low=False):
    points,faces,atlas,planar = profile(low)
    bm = bmesh.new()
    layer = bm.loops.layers.float_vector.new("SteelFinish")
    vs = [bm.verts.new(p*.001) for p in points]
    for ids,coords in zip(faces,atlas,strict=True):
        v = [vs[i] for i in ids]
        uv = dict(zip(v,coords,strict=True))
        for loop in bm.faces.new(v).loops:
            loop[layer] = (*uv[loop.vert], int(frozenset(ids) in planar))
    return new_mesh_object("Forged peg",bm,mat,auto_smooth_deg=43,weighted_normal=False)




def finish():
    v,u = np.mgrid[:1024,:1024].astype(np.float32)+.5
    noise = np.random.default_rng(3412).standard_normal(u.shape,dtype=np.float32)
    striae = np.sin(v*1.63+.074*np.sin(u*.25)+noise*.6)
    t = .049*striae+.063*noise
    steel = (v<304)|((u>869)&(v>603)&(v<764))|((u<425)&(u>379))
    scuffs = .09*noise+.043*striae+.06*np.sin(.21*v)
    strike = np.abs(np.hypot(u-943,v-687)-49)
    wear = .53*np.exp(-np.square(strike/6))
    coat = (1+.037*noise)[:,:,None]*np.array([.958,.127,.006])
    iron = (1+t+wear+.31*scuffs)[:,:,None]*np.array([.392,.356,.321])
    rgb = np.where(steel[:,:,None],iron,coat)
    height = np.where(steel,.046*noise+.029*striae,.053*noise)
    rough = np.where(steel,.404+.061*noise+.024*striae,.332+.018*noise)
    return mat_relief("Painted steel",rgb.astype(np.float32).clip(0,1),height,rough,
                      np.where(steel,.887,.027).astype(np.float32))


def build():
    # Separate rails leave the eye and the underside of the hook open.
    blocks = [
        (0,-10,6,10.8,148,12), (0,-95,6,4,22,4),
        (0,69.5,7.5,16,11,15), (0,99,8,17,20,16),
        (-8,82,8,4,14,15), (8,82,8,4,14,15),
        (-22,82,7.8,24,9,10),
        (-38,66.5,6.5,8,31,13)]
    colliders = [(((x+16.375)*.001,y*.001,z*.001),(a*.001,b*.001,c*.001))
                 for x,y,z,a,b,c in blocks]
    return {"objects":[shape(finish())],"collider_boxes":colliders}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["SteelFinish"]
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
    lower = shape(ob.data.materials[0], True)
    for layer in ob.data.uv_layers:
        lower.data.uv_layers.new(name=layer.name)
    lower.data.uv_layers["UVMap"].active_render = True
    ob.modifiers.clear()
    ob.data = lower.data
    bpy.data.objects.remove(lower, do_unlink=True)
    layout_uv0(lod1_objs)
