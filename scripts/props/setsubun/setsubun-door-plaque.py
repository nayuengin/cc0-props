"""A threaded door talisman, with a sardine and holly painted in mineral colours."""
from math import atan2, cos, sin, tau, dist
import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id":"setsubun-door-plaque","category":"setsubun","budget_tier":"small","tex_res":1024,
    "name_ja":"柊鰯の戸口札","name_en":"Holly and Sardine Door Charm",
    "tags":["柊鰯","節分","戸口","木札","厄除け","柊","いわし","魔除け","組紐",
            "setsubun","holly","sardine","plaque","charm","wood","door","braid"],
    "description_ja":"一尾の鰯と赤い実のついた柊を描いた節分の木札です。幅11cmの板の上に穴を開け、赤い組紐を通しました。",
    "description_en":"A painted sardine and a sprig of holly decorate a wooden charm for the doorway at Setsubun. A red cord runs through a hole in the 11 cm wide board.",
    "ao_samples":512, "studio_backdrop":(.235,.223,.205), "collider_mode":"custom",
    "closeup_targets":[
        ("Braid",(0,-.006,.142),(.034,-.041,.022)),
        ("Sardine",(-.026,-.006,.083),(.009,-.043,.008)),
        ("Holly",(.006,-.006,.028),(.012,-.046,.008)),
        ("Bore",(0,.006,.122),(.011,.042,-.016))
    ],
    "cross_sections":[("Cord","X",0),("Hole","Z",.122),("Board","Z",.062)]
}


def outline():
    # Cast rays from the centre of the hole through each change of slope.
    edge = [(0,135),(1.2,134.8),(53,116.5),(54.4,115.6),(55,114),(55,2),
            (54.41,.59),(53,0),(0,0)]
    pts = []
    for a,b in zip(edge,edge[1:]):
        pts.append(a)
        lo, hi = [atan2(x,z-121.8) for x,z in (a,b)]
        for k in range(1,12):
            angle = tau*k/24
            if lo+.069 < angle < hi-.069:
                dx,dz = b[0]-a[0],b[1]-a[1]
                t = ((a[1]-121.8)*sin(angle)-a[0]*cos(angle))/(dx*cos(angle)-dz*sin(angle))
                assert 0<t<1
                pts.append((a[0]+t*dx,a[1]+t*dz))
    return pts+[edge[-1]]+[(-x,z) for x,z in pts[:0:-1]]


def board():
    edge = np.array(outline())
    a = np.arctan2(edge[:,0],edge[:,1]-121.8)
    d = np.roll(edge,-1,axis=0)-edge
    normal = np.stack([d[:,1],-d[:,0]],axis=1)/np.linalg.norm(d,axis=1)[:,None]
    bisector = normal+np.roll(normal,1,axis=0)
    inset = edge+bisector/np.sum(bisector*normal,axis=1)[:,None]
    def outer(y,pts):
        return [(x,y,z) for x,z in pts]
    def hole(y,r):
        return [(r*sin(t),y,121.8+min(r-.3,r*cos(t))) for t in a]
    return [outer(-6,inset),outer(-5,edge),outer(5,edge),outer(6,inset),
            hole(-6,6.5),hole(-5,5.5),hole(5,5.5),hole(6,6.5)]


def strands(low):
    # The short loop goes down the back, passes through the board and returns to the knot.
    m = 4 if low else 6
    path = [(3.1,142),(6.8,138.7),(9.4,136.6),(10.8,133.5)]
    path += [(6.7+4.1*cos(t),128.7-4.1*sin(t)) for t in np.linspace(0,tau/4,m+1)]
    lower = [(0,y,z) for y,z in path+[(-y,z) for y,z in path[::-1]]]
    yield lower,[1,0,0]
    arch = [(3.6,145),(6.1,151),(8.2,158),(9,163)]
    arch += [(9*cos(t),163+9*sin(t)) for t in np.linspace(0,tau/4,m+1)[1:]]
    upper = [(x,0,z) for x,z in arch+[(-x,z) for x,z in arch[-2::-1]]]
    yield upper,[0,1,0]


def tube(path,axis,n):
    p = np.array(path)
    d = np.gradient(p,axis=0)
    a = np.cross(d,axis)
    a /= np.linalg.norm(a,axis=1)[:,None]
    b = np.array(axis)
    return [[v+2.4*(cos(tau*i/n)*w+sin(tau*i/n)*b) for i in range(n)]
            for v,w in zip(p,a,strict=True)]


def make(mat,low=False):
    bm = bmesh.new()
    atlas = bm.loops.layers.float_vector.new("Layout")

    def face(vs,uv,flat=False):
        coords = dict(zip(vs,uv,strict=True))
        for corner in bm.faces.new(vs).loops:
            corner[atlas] = (*coords[corner.vert],float(flat))

    def rings(rows):
        return [[bm.verts.new((.001*x,.001*y,.001*z)) for x,y,z in row] for row in rows]

    def join(rows,us,vs):
        assert len(rows)==len(vs) and len(us)==len(rows[0])+1
        for i,(a,b) in enumerate(zip(rows,rows[1:])):
            v,w = vs[i:i+2]
            for j,(u,t) in enumerate(zip(us,us[1:])):
                k = (j+1)%len(a)
                face([a[j],a[k],b[k],b[j]],[(u,v),(t,v),(t,w),(u,w)])


    wood = board()
    planks = rings(wood)
    for i,v in [(0,622),(4,712)]:
        row = wood[i+1]
        stride = np.cumsum([0]+[dist(a,b) for a,b in zip(row,row[1:]+row[:1])])
        join(planks[i:i+4],16+992*stride/stride[-1],[v,v+9,v+53,v+62])
    n = len(planks[0])
    for i,cx in ((0,252),(3,772)):
        for j in range(n):
            k = (j+1)%n
            corners = [(i,j),(i,k),(i+4,k),(i+4,j)]
            face([planks[a][b] for a,b in corners],
                 [(cx+wood[a][b][0]*4.2,18+4.2*wood[a][b][2]) for a,b in corners],True)

    def silk(rows,x,w,y,h,r):
        strands = rings(rows)
        n = len(rows[0])
        offsets = np.cumsum([0]+[dist(np.mean(a,axis=0),np.mean(b,axis=0)) for a,b in zip(rows,rows[1:])])
        join(strands,np.linspace(y,y+h,n+1),x+w*offsets/offsets[-1])
        for j,cx in ((0,950),(-1,991)):
            face(strands[j],[(y+h/2+r*cos(tau*i/n),cx+r*sin(tau*i/n)) for i in range(n)],True)

    for i,(path,axis) in enumerate(strands(low)):
        silk(tube(path,axis,8 if low else 12),812,105,16+458*i,343,15)
    n = 12 if low else 20
    knot = [(6.1,137),(8.3,138.5),(8.7,140.6),(8.35,142.8),
            (8.9,144.8),(8.1,147.5),(5.5,148.6)]
    silk([[(r*cos(tau*j/n),r*sin(tau*j/n),z) for j in range(n)] for r,z in knot],
         812,105,891,117,17)
    return new_mesh_object("DoorCharm",bm,mat,auto_smooth_deg=41,weighted_normal=False)


def finish():
    v,u = np.mgrid[:1024,:1024].astype(np.float32)+.5
    speck = np.random.default_rng(329).standard_normal(v.shape,dtype=np.float32)
    # Sample one board in object space across both faces, bevels, edges and bore.
    a = np.where(u<512,u,u-520+12*4.2*.79)
    b = v.copy()
    rings = board()
    for i,base in ((0,622),(4,712)):
        row = rings[i+1]
        stride = np.cumsum([0]+[dist(x,y) for x,y in zip(row,row[1:]+row[:1])])
        edge = 16+992*stride/stride[-1]
        band = slice(base-12,base+74)
        layers = []
        for r in rings[i:i+4]:
            x,y,z = np.array(r+r[:1]).T
            layers.append([np.interp(u[0],edge,252+4.2*(x+.79*(y+6))),
                           np.interp(u[0],edge,18+4.2*z)])
        step = np.interp(v[band,0]-base,[0,9,53,62],[0,1,2,3])
        lo = step.astype(int).clip(0,2)
        w = (step-lo)[:,None,None]
        layer = np.array(layers)
        coords = (1-w)*layer[lo]+w*layer[lo+1]
        a[band],b[band] = coords[:,0],coords[:,1]
    arc = a+np.sin(.008*b+a*.044)*1.48+.13*speck+.000026*(b-380)**2
    fibre = np.sin(arc*1.31)*np.sin(arc*2.71)
    late = (.5+.5*np.sin(.344*arc+.69*np.cos(arc*.057)))**5
    wood = 1+.029*speck+.045*fibre-.138*late
    colour = wood[...,None]*np.array((.848,.58,.296),np.float32)
    bump = .052*fibre+.031*speck-.08*late
    rough = .486+.027*speck+.07*late
    x,z = (u-252)/4.2,(v-18)/4.2
    ink,red,navy = (.041,.024,.015),(.645,.035,.011),(.026,.048,.135)

    def brush(mask,c):
        colour[mask] = ((.967+.038*speck[mask]+.06*fibre[mask])[:,None]*np.array(c))
        bump[mask] = .094+.025*fibre[mask]
        rough[mask] = .478+.036*speck[mask]

    # A silver sardine with a blue back, forked tail, fins and lateral spots.
    a = x+.047*z
    b = z-83-.072*x+.0025*x*x
    def oval(i,j,w,h):
        return ((a-i)/w)**2+((b-j)/h)**2<1
    for pad,c in [(0,navy),(.69,(.149,.182,.321))]:
        brush((a>27)&(abs(b)<.682*(a-27)-pad)&(a<42+abs(b)*.48-pad*1.8),c)
        brush((a>2+pad)&(a<13-pad)&(b<8+.685*(a-2)-pad)&(b>1.05*(a-6)+pad),c)
        brush((a>-16+pad)&(a<-5-pad)&(b>-.54*(a+16)-11+pad)&(b<.8*(a+7)-5-pad),c)
    curve = 1-((a+5)/39.8)**2
    girth = 10.9*np.sqrt(curve.clip(0,1))*(.89-.0078*a)
    body = (a<34.3)&(curve>0)&(abs(b)<girth)
    brush(body,navy)
    silver = body&(abs(b)<girth-.86)&(a<33.8)
    brush(silver,(.819,.751,.592))
    brush(silver&(b>-.548*girth),(.536,.544,.579))
    brush(silver&(b>2+.026*a),(.101,.164,.306))
    brush(silver&(b>5+.054*a),(.062,.097,.214))
    for j in range(3):
        t = (a+1.6*(j%2))%3.2-1.6
        brush(silver&(a>-24)&(abs(b+3.6-4*j-.395*t*t)<.18),(.36,.389,.47))
    for i in range(9):
        brush(oval(-16+5.55*i,1.5+.011*i*i,1.03-.055*i,1.26-.068*i),navy)
    brush(body&(abs(a+24.5+.053*(b+.68)**2)<.47)&(b<5.1),navy)
    brush(body&(a<-36)&(abs(b+.29*(a+44)+.8)<.42),navy)
    for i,c in [(4.45,navy),(3.5,(.882,.801,.58)),(2.08,ink)]:
        brush(oval(-33,1.25,i,i),c)
    brush(silver&(a>-24)&(a<-13)&(abs(b+.297*(a+23)+.75)<.227*(-13-a)),navy)

    # Three serrated leaves, cut with a fine brush along each rib.
    for dx,dz,length,width,base in [(-.735,.678,43,11.7,(.038,.099,.025)),
                                    (.796,.605,39,9.4,(.096,.168,.029)),
                                    (.979,-.204,40,11.3,(.031,.077,.019))]:
        t = x*dx+(z-28)*dz
        q = -x*dz+(z-28)*dx-1.14*np.sin(.091*t)
        f = np.maximum(0,1-(t/length*2-1)**2)**.668
        teeth = (np.abs(((t-.31*abs(q))/length*4.5)%1-.5)*2)**3
        leaf = (t>=0)&(t<=length)&(abs(q)<width*f*(.682+.425*teeth))
        brush(leaf,ink)
        inside = leaf&(abs(q)<width*f*(.682+.425*teeth)-.52)
        brush(inside,base)
        brush(inside&(q>0),np.array(base)*1.52)
        branch = abs(((t-.78*abs(q))/length*4.5+.5)%1-.5)
        brush(inside&((abs(q)<.38)|(branch<.031)),(.32,.322,.073))
    brush((z>11)&(z<30)&(abs(x-.31*(z-28))<1),(.158,.059,.016))
    for i,j in [(-4,26),(3.5,30.5),(3,21.1)]:
        r = np.hypot(x-i,z-j)
        brush(r<5.1,ink)
        brush(r<4.65,red)
        brush(np.hypot(x-i-1.5,z-j+.8)<.97,(.234,.014,.006))

    silk = v>=794
    twine = np.cos(.324*v+np.sin(.224*u)*1.4)*np.sin(.427*u)
    plait = (.5+.5*np.sin(.176*u+1.84*np.cos(.112*v)))**3
    colour[silk] = ((.805+.069*speck-.259*plait+.089*twine)[silk,None]*
                    np.array((.787,.023,.012)))
    bump[silk] = (.08*twine-.269*plait+.054*speck)[silk]
    rough[silk] = .64+.061*twine[silk]
    return mat_relief("Vermilion braid and painted cedar",colour.clip(0,1),bump,rough)


def build():
    bpy.context.scene.render.bake.margin_type = "EXTEND"
    return {"objects":[make(finish())]}


def build_colliders(col):
    pieces = [board()[1]+board()[2],[(8.7*cos(i*tau/10),8.7*sin(i*tau/10),z)
                                  for i in range(10) for z in (137,148.6)]]
    for path,axis in strands(False):
        pieces.append([p for row in tube(path,axis,8) for p in row])
    result = []
    for i,pts in enumerate(pieces):
        bm = bmesh.new()
        verts = [bm.verts.new(tuple(.001*x for x in p)) for p in pts]
        bmesh.ops.convex_hull(bm,input=verts)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces],context="VERTS")
        result.append(new_mesh_object(f"UCX_setsubun-door-plaque_{i+1:02d}",bm,
                                      col=col,weighted_normal=False))
    return result


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    chart = mesh.attributes["Layout"]
    for layer in mesh.uv_layers:
        for item,sample in zip(layer.data,chart.data,strict=True):
            u,v,_ = sample.vector
            item.uv = u/1024,v/1024
    for f in mesh.polygons:
        if chart.data[f.loop_start].vector.z>.5 or (
            620 < chart.data[f.loop_start].vector.y < 700 and max(map(abs,f.normal))>.999999
        ):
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
