"""Black three-step stand with red felt folded down over a brocade fringe."""
from math import tau
import bmesh
import bpy
import numpy as np
from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id":"hina-tiered-dais","category":"hinamatsuri","budget_tier":"small","tex_res":1024,
    "name_ja":"緋毛氈の三段雛壇","name_en":"Three-Tier Hina Doll Stand",
    "tags":["雛壇","三段飾り","ひな祭り","桃の節句","緋毛氈","房飾り","台","雛人形",
            "hinamatsuri","stand","festival","hina dolls","tiers","felt","fringe"],
    "description_ja":"幅46.5cmの黒塗りの雛壇です。高さ6.1cmずつの三段に緋毛氈を敷き、縁に金糸と五色の房をあしらいました。",
    "description_en":"A black lacquer stand for Hina dolls. Each of its three steps rises 6.1 cm and is covered in red felt with a five-colour fringe and gold thread.",
    "ao_samples":512, "collider_mode":"boxes", "studio_backdrop":(.273,.265,.253),
    "closeup_targets":[
        ("Fringe",(-.009,-.157,.044),(.036,-.087,.007)),
        ("Felt",(.214,-.045,.122),(.059,-.056,.044)),
        ("End",(-.227,.054,.161),(-.069,-.031,-.017)),
        ("Base",(.213,.14,.003),(.074,.035,-.027))
    ],
    "cross_sections":[("Steps","X",0),("Deck","Z",.121)]
}


def profile(fold):
    row = []
    for k in range(3):
        for y,z in [(3,0),(3,50),(1.91,50),(1.85,32.4+2.1*fold),(.66*fold,32.4+2.1*fold),
                    (.48,53.7),(.48,58.6),(1.23,60.3),(3,61)]:
            row.append((105*k+y,61*k+z))
    return row+[(314.25,183),(315,182.25),(315,0)]


def make(mat,low=False):
    bm = bmesh.new()
    atlas = bm.loops.layers.float_vector.new("Layout")
    def face(verts,uv,flat):
        coords = dict(zip(verts,uv,strict=True))
        for loop in bm.faces.new(verts).loops:
            loop[atlas] = (*coords[loop.vert],float(flat))

    n = 16 if low else 32
    yv = [16+160*k+j for k in range(3) for j in (0,32,36,48,52,93,103,107,111)]
    yv.extend([496,500,580,695])
    rows = []
    for i in range(n+1):
        shape = profile(0 if low else 1-i%2)
        px = -.2325+.465*i/n
        row = [bm.verts.new((px,.001*(y-157.5),.001*z)) for y,z in shape]
        rows.append(row)
        if i==0 or i==n:
            off = 18 if i==0 else 544
            # Separate the narrow fringe returns from the broad lacquered side.
            # Both resolutions keep the same six gold bindings in the atlas.
            side = [j for j in range(len(row)) if j%9 not in (3,4)]
            face([row[j] for j in side],[(off+1.46*shape[j][0],724+1.46*shape[j][1]) for j in side],True)
            for k in range(3):
                band = slice(9*k+2,9*k+6)
                face(row[band],[(off+18+38*k+8*(y-105*k),852+5*(z-61*k-32.4))
                                for y,z in shape[band]],True)
    for i,(a,b) in enumerate(zip(rows,rows[1:])):
        u,w = 16+992*i/n,16+992*(i+1)/n
        for j,(v,h) in enumerate(zip(yv,yv[1:])):
            t = (j+1)%len(a)
            face([a[j],a[t],b[t],b[j]],[(u,v),(u,h),(w,h),(w,v)],
                 j>=27 or j%9 in (0,1,3,5,8))
    return new_mesh_object("Hina steps",bm,mat,auto_smooth_deg=55,weighted_normal=False)


def textile():
    v,u = np.mgrid[:1024,:1024].astype(np.float32)+.5
    noise = np.random.default_rng(1634).standard_normal(v.shape,dtype=np.float32)
    weft = np.sin(1.523*u+.5*np.sin(.533*v))*np.cos(1.47*v+.172*noise)
    felt = .986+.083*noise+.047*weft
    grain = .89+.055*noise+.087*np.sin(.452*v+.5*np.sin(.026*u+.019*v))
    black = np.array([.021,.013,.011],np.float32)
    crimson = np.array([.619,.012,.03],np.float32)
    rgb = grain[...,None]*black
    height,rough,metal = .014*grain,.348+.022*noise,np.zeros_like(u)
    def dye(mask,tint,base,nap,r,m=0):
        rgb[mask] = (base[...,None]*tint)[mask]
        height[mask] = nap[mask]
        rough[mask] = r
        metal[mask] = m

    # Back and underside are bare lacquer. Wrap the felt over the nosing.
    h = (v-16)%160
    fabric = (v>=16)&(v<495.9)&(h>=33)
    y = (u-np.where(u<512,18,544))/1.46
    z = (v-724)/1.46
    for k in range(3):
        fabric |= ((v>=710)&(y>=k*105-1)&(y<k*105+108)&
                   (z>k*61+56)&(z<k*61+62))
    dye(fabric,crimson,felt,.088*noise+.061*weft,.834)
    # Braided gold edging above individual striped silk cords. Each group
    # is tied at the top and spreads out towards the hem.
    gold = np.array([.838,.46,.097],np.float32)
    palette = np.array([(.819,.123,.022),(.938,.765,.462),(.072,.279,.182),
                        (.892,.54,.097),(.296,.07,.125)],np.float32)
    bunch = (u-16)*16/992
    pos = bunch%1-.5
    threads = np.floor(bunch*5).astype(int)%5
    fibres = 2.35*u+1.22*np.sin(.17*h)+6*pos
    rib = (.5+.5*np.cos(fibres))**1.9
    cord = (.7+.35*rib+.058*noise)
    silk = (h>=35.5)&(h<=97)&(v<445)
    dye(silk,palette[threads],cord,.17*rib-.033*noise,.491,.235)
    stripe = np.abs((5*bunch)%1-.5)>.404-.066*np.cos(.15*h)
    braid = (.5+.5*np.cos(1.88*u+np.sin(.93*h)))**2
    trim = silk&(stripe | (h<54.2) | (h>87.75) | (abs(h-82)<1.45))
    trim |= (u-np.where(u<512,18,544)<126)&(v>=837)&(v<=974)
    dye(trim,gold,.738+.301*braid+.047*noise,.109+.133*braid,.362,.728)
    return mat_relief("Lacquer, red felt and fringe",rgb.clip(0,1),height,rough,metal)


def build():
    bpy.context.scene.render.bake.margin_type = "EXTEND"
    boxes = [((0,y*.001,.0305*(k+1)),(.465,depth*.001,.061*(k+1)))
             for k,(y,depth) in enumerate([(-102,105),(3,105),(106.5,102)])]
    return {"objects":[make(textile())],"collider_boxes":boxes}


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
