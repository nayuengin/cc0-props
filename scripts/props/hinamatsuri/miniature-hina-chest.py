"""A miniature three-drawer lacquer chest with inset plum sprays and drop rings."""
from math import sin,cos,tau
import bmesh
import bpy
import numpy as np
from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id":"miniature-hina-chest","category":"hinamatsuri","budget_tier":"small","tex_res":1024,
    "name_ja":"梅の蒔絵の雛箪笥","name_en":"Miniature Hina Chest with Plum Blossoms",
    "tags":["雛道具","雛箪笥","箪笥","ひな祭り","桃の節句","蒔絵","梅","漆器","引出し",
            "hinamatsuri","chest","furniture","drawers","plum","miniature","lacquer"],
    "description_ja":"雛飾りに添える幅12cmの小さな箪笥です。黒塗りの三段の引き出しに梅の蒔絵と金の輪の引き手をあしらいました。引き出しは固定です。",
    "description_en":"A 12 cm miniature chest for a Hina display. Gold plum sprays flank three drop rings on black lacquer. The drawers are fixed in place.",
    "ao_samples":512,"collider_mode":"boxes","studio_backdrop":(.3,.277,.246),
    "closeup_targets":[
        ("Ring",(0,-.025,.041),(.012,-.048,.014)),
        ("Plum",(-.032,-.022,.018),(-.026,-.059,.012)),
        ("Corner",(.056,.022,.072),(.033,.047,.028)),
        ("Foot",(.05,-.015,.005),(.025,-.042,-.018))
    ],
    "cross_sections":[("Pins","X",0),("Stile","X",.051),("Panel","Z",.039)]
}

FEET = [(s*51,3.2+t*16) for s in (-1,1) for t in (-1,1)]


def make(mat,low=False):
    bm = bmesh.new()
    atlas = bm.loops.layers.float_vector.new("Layout")

    def row(points):
        return [bm.verts.new(tuple(q*.001 for q in p)) for p in points]

    def face(vs,coords,flat=False):
        chart = dict(zip(vs,coords,strict=True))
        for loop in bm.faces.new(vs).loops:
            loop[atlas] = (*chart[loop.vert],float(flat))

    def wrap(rows,us,vs,flat=False):
        for i,(a,b) in enumerate(zip(rows,rows[1:])):
            h,j = vs[i:i+2]
            for k,(u,v) in enumerate(zip(us,us[1:])):
                t = (k+1)%len(a)
                face([a[k],a[t],b[t],b[k]],[(u,h),(v,h),(v,j),(u,j)],flat)

    def rect(a,b,d):
        return [(-a+d,-b),(a-d,-b),(a,-b+d),(a,b-d),(a-d,b),(-a+d,b),(-a,b-d),(-a,-b+d)]

    def panel(center,shape,us,vs,caps,vertical=False):
        ox,oy,oz = center
        rings = []
        for a,b,d,h in shape:
            rings.append(row((ox+x,oy-h,oz+y) if vertical else (ox+x,oy+y,oz+h)
                             for x,y in rect(a,b,d)))
        wrap(rings,us,vs,True)
        for i,(u,v,s) in zip([0,-1],caps):
            face(rings[i],[(u+x*s,v+y*s) for x,y in rect(*shape[i][:3])],True)

    panel((0,3.2,0),[(57.5,21.4,1.3,6),(60,23.8,1.7,7.5),(60,23.8,1.7,9.4),
                     (58.8,22.6,1.36,10.6),(58.8,22.6,1.36,69.7),(60,23.8,1.7,71),
                     (60,23.8,1.7,73.9),(59,22.8,1.3,75)],
          [16,346,354,504,512,842,850,1000,1008],[16,24,31,38,206,214,225,232],
          [(230,345,3.49),(754,345,3.8)])
    for j,(x,y) in enumerate(FEET):
        u = 16+125*j
        panel((x,y,0),[(5.6,4.2,1,0),(6.5,5.1,1.2,.9),(6.5,5.1,1.2,4.3),(7,5.6,1.3,7.5)],
              np.linspace(u,u+102,9),[867,872,885,899],[(u+23,821,3.3),(u+79,821,3.05)])

    for j in range(3):
        z = 20+20*j
        v = 505+108*j
        panel((0,0,z),[(53,8.9,1,18.4),(53,8.9,1,21),(52.1,8,1,22.1)],
              np.linspace(551,1006,9),[v+23,v+33,v+39],
              [(778,v-16,3.27),(270,v,4.8)],True)
        # The boss has a waist to hold the top of the ring.
        u = 540+j*159
        n = 10 if low else 14
        angles = np.arange(n)*tau/n
        post = [row((r*cos(a),-d,z+3.4+r*sin(a)) for a in angles)
                for r,d in [(3.7,21.4),(3.7,22.9),(3,23.6),(1.65,23.9),
                            (1.65,25.8),(2.55,26.2),(2.1,27)]]
        wrap(post,np.linspace(u,u+136,n+1),[800,812,820,825,836,842,848])
        for i,offset in ((0,32),(-1,96)):
            face(post[i],[(u+offset+18*cos(a),883+18*sin(a)) for a in angles],True)

        n,s = (14,5) if low else (22,7)
        loop = []
        for a in np.arange(n)*tau/n:
            loop.append(row(((5.48+1.08*cos(b))*sin(a),-24.96+1.08*sin(b),
                             z-2.08+(5.48+1.08*cos(b))*cos(a)) for b in np.arange(s)*tau/s))
        u = 16+334*j
        wrap(loop+loop[:1],np.linspace(u,u+308,s+1),np.linspace(932,1008,n+1))
    bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4])
    return new_mesh_object("Ume chest",bm,mat,auto_smooth_deg=77,weighted_normal=False)


def decoration():
    v,u = np.mgrid[:1024,:1024].astype(np.float32)+.5
    rng = np.random.default_rng(392)
    speck = rng.standard_normal(v.shape,dtype=np.float32)
    grain = .067*np.sin(.238*v+.49*np.sin(.095*v+.04*u))+.028*speck
    rgb = (1+grain[...,None])*np.array([.016,.010,.009],np.float32)
    bump = grain*.036
    rough = .293+grain*.19
    metal = np.zeros_like(u)
    foil = np.array([.957,.538,.122],np.float32)
    def leaf(mask,colour=foil,h=.23,m=.78):
        rgb[mask] = (1+.065*speck[mask,None])*colour
        bump[mask] = h+.022*speck[mask]
        rough[mask] = .347+.054*speck[mask]
        metal[mask] = m

    # Plates wrap around the top and bottom corners.
    x = (u-16)%496
    dx = np.minimum(abs(x-334),np.minimum(abs(x-492),abs(x+4)))
    dy = np.minimum(abs(v-26),abs(v-222))
    leaf((v<240)&((dy<8)|(dx+dy<36)))
    leaf((dy<11)&(dx<35))
    leaf(((u>526)&(v>781))|(v>916))
    leaf((dx+dy<31)&(np.hypot(dx-10,dy-11)<2.5),(.441,.199,.033))
    leaf((abs(v-39)<1.52)|(abs(v-205)<1.52))

    # Local mm coordinates keep the branchwork inside each recessed front.
    x = abs(u-270)/4.8
    j = np.floor((v-451)/108)
    y = ((v-451)%108-54)/4.8
    drawer = (u<536)&(j>=0)&(j<3)
    leaf(drawer&((abs(abs(y)-7.27)<.224)|(abs(x-51.19)<.218)),(.649,.267,.046),.129)
    a = x + (j-1)*2
    b = np.where(j==1,-y,y)
    def branch(x1,y1,x2,y2,w):
        dx,dy = x2-x1,y2-y1
        t = np.clip(((a-x1)*dx+(b-y1)*dy)/(dx*dx+dy*dy),0,1)
        d = np.hypot(a-x1-t*dx,b-y1-t*dy)
        leaf(drawer&(d<w*(1-.57*t)),(.661,.302,.042))

    branch(48,-3.4,32,1.2,.56)
    branch(32,1.2,17,.15,.35)
    branch(25,.68,13,3.35,.22)
    branch(38,-.5,28,-4.69,.39)
    branch(39,-.71,44,4.76,.36)
    branch(25,.68,21,-3,.3)
    for i,(cx,cy,r) in enumerate([(17,2.64,1.23),(22,-2,2.2),(28,1.4,3.78),
                                  (33,-3.1,1.45),(39,.26,2.8),(44,4.52,1.4)]):
        dx,dy = a-cx,b-cy
        dist = np.hypot(dx,dy)
        angle = np.arctan2(dy,dx)+i+.27*j
        petal = dist/r+.167*np.cos(5*angle)
        leaf(drawer&(petal<.876))
        leaf(drawer&(petal<.715),(.928,.685,.322) if i%2 else (.94,.454,.135),.29,.43)
        leaf(drawer&(dist<r*.29),(.571,.136,.03),.24,.304)
        leaf(drawer&(dist<r*.12))

    a = (u-16)%496-413
    b = v-117
    drawer = (abs(a)<68)&(abs(b)<68)
    branch(-47,-38,-9,-16,2.3)
    branch(-9,-16,23,54,2)
    branch(-9,-16,42,-2,1.7)
    for i,(cx,cy,r) in enumerate([(-29,-31,10),(-9,-15,16),(25,-7,12),(12,24,8),(21,49,5)]):
        dx,dy = a-cx,b-cy
        d = np.hypot(dx,dy)
        leaf(drawer&(d<r*(.85+.155*np.cos(5*np.arctan2(dy,dx)+i))))
        leaf(drawer&(d<r*.28),(.731,.206,.034),.25,.39)
    return mat_relief("Plum lacquer and brass",rgb.clip(0,1),bump,rough,metal)


def build():
    bpy.context.scene.render.bake.margin_type = "EXTEND"
    boxes = [((0,.0032,.0405),(.120,.0476,.069))]
    boxes.extend([((x*.001,y*.001,.0035),(.012,.009,.007)) for x,y in FEET])
    boxes.extend([((0,-.0207,.040),(.106,.0028,.058)),
                  ((0,-.0244,.040),(.012,.005,.054))])
    return {"objects":[make(decoration())],"collider_boxes":boxes}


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
