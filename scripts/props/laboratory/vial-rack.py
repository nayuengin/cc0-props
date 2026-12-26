"""Four colour-coded sample tubes in a powder-coated display stand."""
from math import cos, sin, tau, dist

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief


PROP_META = {
    "id": "vial-rack", "category": "laboratory", "budget_tier": "small", "tex_res": 1024,
    "name_ja": "検体チューブとスタンド", "name_en": "Sample Tubes and Rack",
    "tags": ["試験管", "試験管立て", "検体", "採血管", "チューブ", "検査室", "研究室", "実験室", "病院",
             "laboratory", "vial", "sample", "tube", "rack", "medical", "hospital", "science"],
    "description_ja": "白い金属製スタンドに、紫、青、緑、赤のキャップを付けた検体チューブを4本並べました。ラベルは無地で、液面は不透明な表面に描いています。",
    "description_en": "Four colour-coded tubes sit on a white metal stand with rubber feet. Each has a blank label, a fluted cap and a painted liquid level on an opaque body.",
    "ao_samples": 512, "studio_backdrop": (.232,.314,.375),
    "closeup_targets": [
        ("Cap knurling", (-.036,-.009,.086), (.029,-.046,.024)),
        ("Label", (.012,-.008,.056), (-.021,-.045,.009)),
        ("Lower bearing", (-.036,-.007,.01), (-.007,-.032,.007)),
        ("Post and shoe", (.05,-.01,.005), (.027,-.026,-.018)),
        ("Rim and post", (.05,-.011,.05), (.028,-.033,-.021)),
    ],
    "cross_sections": [("Tube feet", "Y", .001), ("Top rail", "Z", .051)],
}

# Radius, height in mm and height in texture space.
TUBE = [(6,9,16),(7.9,10.2,25),(8.45,12.55,35),(8.45,75,306),
        (9.55,75,311),(10.7,76.2,317),(10.7,78,325),(10.1,78.4,328),
        (10.7,79,332),(10.7,95.8,398),(9.5,97,405)]


def stand(material, low=False):
    bm = bmesh.new()
    print_layer = bm.loops.layers.float_vector.new("TubePaint")

    def vertex(x,y,z):
        return bm.verts.new((x*.001,y*.001,z*.001))

    def face(vs,uvs):
        for loop,uv in zip(bm.faces.new(vs).loops,uvs,strict=True):
            loop[print_layer] = (*uv,0)

    def belt(a,b,u,width,v,w):
        arc = [0]
        for i,p in enumerate(a):
            arc.append(arc[-1]+dist(p.co,a[(i+1)%len(a)].co))
        for i in range(len(a)):
            j = (i+1)%len(a)
            p,q = [u+width*t/arc[-1] for t in arc[i:i+2]]
            face([a[i],a[j],b[j],b[i]], [(p,v),(q,v),(q,w),(p,w)])

    def column(x,y,profile,n,u,w,ends):
        for k,(r,z,v) in enumerate(profile):
            row = [vertex(x-r*sin(i*tau/n),y+r*cos(i*tau/n),z) for i in range(n)]
            if k:
                belt(prev,row,u,w,profile[k-1][2],v)
            else:
                first = row
            prev = row
        for (uc,vc,rad),ring,d in zip(ends,(first,row),(-1,1)):
            angles = [tau*i/n for i in range(n)]
            face(ring, [(uc-rad*sin(a),vc+d*rad*cos(a)) for a in angles])

    for j,x in enumerate((-36,-12,12,36)):
        mid = j*256+128
        column(x,0,TUBE,8 if low else 14,mid-114,228,[(mid,570,30),(mid,469,50)])

    # The metal base and the hollow perimeter rail use concentric corner arcs.
    def contour(r,z):
        row = []
        n = 2 if low else 3
        for i,(sx,sy) in enumerate(((-1,-1),(1,-1),(1,1),(-1,1))):
            for j in range(n+1):
                a = tau*(2+i+j/n)/4
                row.append(vertex(sx*49.5+r*cos(a),sy*9.5+r*sin(a),z))
        return row

    rim = [(1.55,49,615),(5.24,49,633),(6,49.76,638),(6,52.24,648),
           (5.24,53,653),(1.55,53,671),(.8,52.25,676),(.8,49.75,686)]
    for i,(r,z,v) in enumerate(rim):
        row = contour(r,z)
        if i:
            belt(prev,row,14,996,rim[i-1][2],v)
        else:
            start = row
        prev = row
    belt(row,start,14,996,686,691)
    for i,(r,z,v) in enumerate([(5,4,707),(6,5,712),(6,8,724),(5,9,729)]):
        row = contour(r,z)
        if i:
            belt(prev,row,14,996,last,v)
        if i in (0,3):
            offset = 216 if i else 638
            face(row,[(offset+3530*p.co.x,798+3530*p.co.y) for p in row])
        prev,last = row,v

    for k,(sx,sy) in enumerate(((-1,-1),(1,-1),(-1,1),(1,1))):
        x,y = sx*51.82,sy*11.82
        u = 16+249*k
        column(x,y,[(1.65,9,866),(1.65,49,1007)],6 if low else 8,u,45,
               [(u+66,878,10),(u+66,910,10)])
        column(x,y,[(2.48,0,946),(3.06,.75,953),(3.06,4,974)],6 if low else 8,u+92,134,
               [(u+130,904,21),(u+194,904,21)])
    return new_mesh_object("Laboratory stand",bm,material,auto_smooth_deg=47,weighted_normal=False)


def finish():
    v,u = np.mgrid[:1024,:1024].astype(np.float32)+.5
    grain = np.random.default_rng(87).standard_normal(v.shape,dtype=np.float32)
    rgb = np.ones((*u.shape,3),np.float32)*(.846,.818,.749)
    ht = .017*grain
    rough = .327+.018*grain
    caps = [(.44,.122,.476),(.019,.276,.64),(.029,.373,.133),(.741,.034,.023)]
    for k,colour in enumerate(caps):
        x = u-128-256*k
        body = (abs(x)<128)&(v<309)
        level = np.clip((v-266)*.46,0,1)
        under = .88-.27*np.exp(-((v-264)/3)**2)
        liquid = under[...,None]*np.array([.155,.005,.008])
        shoulder = np.array([.68,.622,.544])
        paint = liquid+(shoulder-liquid)*level[...,None]
        taper = (np.maximum(0,abs(x)-76)**2 + np.maximum(0,abs(v-160)-73)**2)**.5
        label = np.clip(5.2-taper,0,1)
        paper = np.array([.981,.856,.641])*(1+.022*grain[...,None])
        rgb[body] = (paint+(paper-paint)*label[...,None])[body]
        rough[body] = (.159+label*(.435+.021*grain))[body]
        ht[body] = (label*(.52+.041*grain))[body]
        top = (abs(x)<128)&(v>=309)&(v<532)
        ribs = .5-.5*np.cos(tau*40*(x/228+.5))
        flute = np.clip(np.minimum(v-332,398-v)*.38,0,1)
        groove = np.exp(-((np.hypot(x,v-469)-41.6)/1.68)**2)
        ht[top] += (.49*flute*ribs-.47*groove)[top]
        rgb[top] = np.array(colour)*(1-.182*groove-.139*flute*ribs+.009*grain)[top,None]
        rough[top] = (.261+.086*ribs*flute)[top]
        bottom = (abs(x)<128)&(v>=532)&(v<607)
        rgb[bottom] = (.123,.009,.013)
        rough[bottom] = .156
        shoe = (v>=857)&(u>16+249*k+83)&(u<16+249*k+240)
        rgb[shoe] = np.array([.045,.032,.024])*(1+.053*grain[shoe,None])
        rough[shoe] = .589+.024*grain[shoe]
    return mat_relief("Coloured caps and ivory enamel",rgb.clip(0,1),ht,rough)


def build():
    return {"objects":[stand(finish())]}


def layout_uv0(opaque_objs):
    mesh = opaque_objs[0].data
    paint = mesh.attributes["TubePaint"]
    for layer in mesh.uv_layers:
        for uv,p in zip(layer.data,paint.data,strict=True):
            u,v,_ = p.vector
            uv.uv = u/1024,v/1024
    normals = [(0,0,0)]*len(mesh.loops)
    for f in mesh.polygons:
        if abs(f.normal.z)>.999999:
            f.use_smooth = False
            continue
        v = paint.data[f.loop_start].vector.y
        if 615 <= v <= 729:
            # Concentric fillets meet both long and short faces at their tangents.
            f.use_smooth = True
            for i in f.loop_indices:
                p = mesh.vertices[mesh.loops[i].vertex_index].co
                x = p.x - max(-.0495,min(.0495,p.x))
                y = p.y - max(-.0095,min(.0095,p.y))
                radial = ((1-f.normal.z**2)/(x*x+y*y))**.5
                if x*f.normal.x+y*f.normal.y < 0:
                    radial = -radial
                normals[i] = (x*radial,y*radial,f.normal.z)
    mesh.attributes.remove(paint)
    mesh.update()
    mesh.normals_split_custom_set(normals)


def layout_lod1_uv0(lod1_objs):
    ob = lod1_objs[0]
    reduced = stand(ob.data.materials[0],True)
    for layer in ob.data.uv_layers:
        reduced.data.uv_layers.new(name=layer.name)
    reduced.data.uv_layers["UVMap"].active_render = True
    ob.modifiers.clear()
    ob.data = reduced.data
    bpy.data.objects.remove(reduced,do_unlink=True)
    layout_uv0(lod1_objs)


def build_colliders(col):
    from pipeline.craft_lib import make_lathe
    out = []
    def hull(x,y,r,lo,hi,n):
        obj = make_lathe(f"UCX_vial-rack_{len(out)+1:02d}",[(r*.001,lo*.001),(r*.001,hi*.001)],
                         segments=n,close_bottom=True,close_top=True,col=col)
        obj.modifiers.clear()
        for v in obj.data.vertices:
            v.co.x += x*.001
            v.co.y += y*.001
        out.append(obj)
    for x in (-36,-12,12,36):
        hull(x,0,9.55,9,97,8)
    for x in (-51.82,51.82):
        for y in (-11.82,11.82):
            hull(x,y,2.4,0,4,6)
            hull(x,y,1.8,9,49,6)
    def beam(x0,x1,y0,y1,z0,z1):
        bm = bmesh.new()
        for x in (x0,x1):
            for y in (y0,y1):
                for z in (z0,z1):
                    bm.verts.new((x*.001,y*.001,z*.001))
        bmesh.ops.convex_hull(bm,input=bm.verts[:])
        out.append(new_mesh_object(f"UCX_vial-rack_{len(out)+1:02d}",bm,col=col,weighted_normal=False))
    beam(-54.5,54.5,-14.5,14.5,4,9)
    for y in (-12.9,12.9):
        beam(-53.65,53.65,y-2.3,y+2.3,49,53)
    for x in (-52.9,52.9):
        beam(x-2.3,x+2.3,-10.6,10.6,49,53)
    return out
