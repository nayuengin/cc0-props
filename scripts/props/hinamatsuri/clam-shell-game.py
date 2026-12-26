"""A matched pair of painted clam shells, propped on their natural flat patches."""
from math import cos,exp,sin,tau
import bmesh
import bpy
import numpy as np
from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief

PROP_META = {
    "id":"clam-shell-game","category":"hinamatsuri","budget_tier":"small","tex_res":1024,
    "name_ja":"松と桜の貝合わせ","name_en":"Painted Shell Pair with Pine and Cherry",
    "tags":["貝合わせ","貝覆い","雛道具","ひな祭り","桃の節句","桜","蛤","はまぐり","松","金箔",
            "hinamatsuri","kaiawase","clam","shells","cherry blossom","pine","bridge"],
    "description_ja":"幅約6.6cmのはまぐりの貝殻を内側が見えるように並べました。金地の左に松と朱の橋、右に桜と御殿を描いています。",
    "description_en":"Two open clam shells for a Hina display. A pine and a red bridge on one half face a flowering cherry and a palace on the other. Each shell is about 6.6 cm wide.",
    "ao_samples":512,"studio_backdrop":(.267,.238,.216),
    "closeup_targets":[
        ("Pine",(-.039,.001,.008),(-.029,-.036,.135)),
        ("Palace",(.035,.002,.007),(.025,-.028,.129)),
        ("Hinge",(.036,.022,.021),(.027,.089,.032)),
        ("Growth",(-.035,.004,.011),(.018,.094,-.085))
    ],
    "cross_sections":[("Valves","Y",0),("Lip","X",-.035),("Foot","X",.035)]
}

# Outside, round lip, inside. Match the two surfaces at the thin forward edge.
PROFILE = [(.223,0),(.325,0),(.46,0),(.61,0),(.718,0),(.818,0),(.912,0),
           (.976,0),(1,0),(.998,.69),(.985,1.07),(.957,1.28),(.907,1.55),
           (.78,1.87),(.63,2.11),(.46,2.27),(.24,2.36)]


# The hinge extends the back of the bounding box. Use its center in all exports.
OFFSET = (5.45*exp(-(.033/.211)**2)-1.3)/2


def point(j,k,a):
    r,h = PROFILE[k]
    # Reserve extra segments around the umbo on both valves and their hulls.
    a += .46*cos(a)*max(0,sin(a))**2
    x,y = r*cos(a),r*sin(a)
    w = 1 if j else -1
    px = w*35+32.1*x*(1-.185*y)+w*1.8*y*y
    py = 24.5*y
    pz = h+max(0,r-.223)**1.62*(29.5+8.8*sin(a))
    if y>0:
        shoulder = y**2.5*max(0,min(1,(r-.35)/.57))
        crown = shoulder*exp(-((cos(a)-w*.033)/.211)**2)
        px += w*1.3*crown
        py += 5.45*crown-1.3*shoulder
        pz += 6.4*crown-2.7*shoulder+1.7*w*x*shoulder
    return px,py-OFFSET,pz


def make(mat,low=False):
    bm = bmesh.new()
    atlas = bm.loops.layers.float_vector.new("Layout")
    def vert(p):
        return bm.verts.new(tuple(v*.001 for v in p))

    def face(ids,uv,flat=False):
        data = dict(zip(ids,uv,strict=True))
        for loop in bm.faces.new(ids).loops:
            loop[atlas] = (*data[loop.vert],float(flat))

    # Preserve the hinge outline and identical seats. Simplify the profile for LOD1.
    n = 28
    levels = [k for k in range(17) if not low or k not in (2,4,7,9,13,15)]
    for j in (0,1):
        u = 256+512*j
        def disc(k,t,inside):
            a = tau*t/n
            r = PROFILE[k][0]
            return u+231*r*cos(a),(803 if inside else 200)+179*r*sin(a)

        rings = {k:[vert(point(j,k,tau*t/n)) for t in range(n)] for k in levels}
        for i,k in enumerate(levels[:-1]):
            m = levels[i+1]
            for t in range(n):
                w = (t+1)%n
                if 6<=k<12:
                    x = 16+t*992/n
                    z = 16+(t+1)*992/n
                    y,h = [410+107*j+13*(l-6) for l in (k,m)]
                    uv = [(x,y),(z,y),(z,h),(x,h)]
                else:
                    uv = [disc(l,q,k>=12) for l,q in ((k,t),(k,w),(m,w),(m,t))]
                face([rings[k][t],rings[k][w],rings[m][w],rings[m][t]],uv)
        for k,z,v in [(0,0,200),(16,2.388,803)]:
            center = vert(((35 if j else -35),-OFFSET,z))
            for t in range(n):
                w = (t+1)%n
                face([center,rings[k][t],rings[k][w]],[(u,v),disc(k,t,k>0),disc(k,w,k>0)],k==0)
    return new_mesh_object("Hamaguri",bm,mat,auto_smooth_deg=68,weighted_normal=False)


def build_colliders(col):
    result = []
    for j in (0,1):
        # A low central pad and a fan of thin sectors leave room inside each shell.
        parts = [[point(j,k,tau*t/14) for k in (0,16) for t in range(14)]]
        for t in range(14):
            parts.append([point(j,k,tau*(t+d)/14) for d in (0,.5,1) for k in (0,3,5,8,10,14,16)])
        for points in parts:
            bm = bmesh.new()
            sub = [bm.verts.new(tuple(x*.001 for x in pt)) for pt in points]
            bmesh.ops.convex_hull(bm,input=sub)
            bmesh.ops.delete(bm,geom=[v for v in sub if not v.link_faces],context="VERTS")
            result.append(new_mesh_object(f"UCX_clam-shell-game_{len(result)+1:02d}",bm,col=col,weighted_normal=False))
    return result


def enamel():
    v,u = np.mgrid[:1024,:1024].astype(np.float32)+.5
    rng = np.random.default_rng(1133)
    grain = rng.standard_normal(v.shape,dtype=np.float32)
    x,y = ((u%512)-256)/231,(v-200)/179
    r = np.hypot(x,y)
    # Successive growth arcs fan out from the hinge, approaching the broad lip.
    crest = .84
    dy = y-crest
    arc = (crest*dy+np.sqrt(dy*dy+(1-crest**2)*x*x))/(1-crest**2)
    a = np.arctan2(x,-dy)
    ring = arc*(1+.013*np.cos(7*a))+.004*np.sin(14*a)
    ridge = .5+.5*np.cos(151*ring-1.6*np.sin(25*arc))
    rays = np.sin(113*a+.6*arc)*np.clip(4*arc,0,1)
    chestnut = np.cos(24*a+1.1*np.sin(38*ring))
    band = np.clip(1.38-1.5*r,0,1)
    shell = .96+band*(-.092+.107*np.sin(36*ring)-.152*ridge+.038*rays-.165*np.maximum(chestnut,0))+.038*grain
    ivory = np.array([.984,.822,.614],np.float32)
    gold = np.array([.89,.56,.15],np.float32)
    rgb = shell[...,None]*ivory
    umbo = np.exp(-((x/.29)**2+(dy/.227)**2))
    rgb *= 1-umbo[...,None]*np.array([.27,.46,.56],np.float32)
    bump = (.16*ridge+.054*rays)*band+.029*grain
    rough = .395+.04*ridge+.03*grain
    metal = np.zeros_like(u)

    def brush(mask,colour,gloss=.345,m=.054,h=.123):
        rgb[mask] = (1+.063*grain[mask,None])*colour
        rough[mask] = gloss+.024*grain[mask]
        bump[mask] = h+.037*grain[mask]
        metal[mask] = m

    rim = (v>387)&(v<619)
    b = (v-410+16)%107-16
    brush(rim,ivory)
    hinge = np.clip((.083-abs((u-16)/992-.25))/.065,0,1)
    age = (rim*hinge*np.clip((64-b)/28,0,1))[...,None]
    rgb *= 1-age*np.array([.27,.46,.56],np.float32)
    brush(rim&(b>61),gold,.336,.714)
    brush(rim&(abs(b-44)<1.84),(.779,.545,.32))
    brush(v>=619,gold,.389,.652)
    # Each painting stays inside a raised border of gold leaf.
    for j in (0,1):
        t,s = np.mgrid[:344,:448].astype(np.float32)+.5
        x,y = (s-224)/2.31,(t-172)/1.79
        mask = np.hypot(x,y)<83
        rect = np.s_[631:975,32+j*512:480+j*512]
        def ink(d,c,met=.048,h=.215):
            chosen = (d<=0)&mask
            rgb[rect][chosen] = (1+.078*grain[rect][chosen,None])*c
            metal[rect][chosen] = met
            rough[rect][chosen] = .412
            bump[rect][chosen] = h

        def branch(a,b,c,d,r):
            dx,dy = c-a,d-b
            k = np.clip(((x-a)*dx+(y-b)*dy)/(dx*dx+dy*dy),0,1)
            ink(np.hypot(x-a-k*dx,y-b-k*dy)-r*(1-.5*k),umber)
        umber = (.114,.041,.021)
        red,black = (.745,.042,.022),(.034,.039,.041)
        blue = (.119,.296,.379)
        for k in range(3):
            y0 = 44-25*k
            edge = y0+7*np.sin(.068*x+k*4)+13*np.cos(.036*x+3*k+.2*j)
            ink(y-edge,[(.779,.591,.32),(.656,.481,.233),(.367,.386,.193)][k],.27)
        coast = -13+9*np.sin(.052*x+2*j+.8)
        ink(y-coast,blue)
        for k in range(43):
            px,py = rng.uniform(-86,86),rng.uniform(-78,-22.4)
            ink(np.maximum(abs(x-px)-rng.uniform(3,14),abs(y-py)-.55),ivory)
        if not j:
            # Lacquered footbridge, with a second curve reflected below it.
            arch = -9-.0081*(x-20)**2
            ink(np.maximum(abs(y-arch)-4,abs(x-20)-52),umber)
            ink(np.maximum(abs(y-arch-1)-2.8,abs(x-20)-53),red)
            ink(np.maximum(abs(y-arch-12)-1.7,abs(x-20)-53),red)
            ink(np.maximum(abs(y-arch-6)-9,abs((x-14)%12-6)-1.7)+(abs(x-20)>50)*30,red)
            ink(np.maximum(abs(y-(-64-arch+.7*np.sin(x)))-1.5,abs(x-20)-39),(.318,.125,.074))
            ink(x+36+6*np.sin(.083*y)+.017*(y+16)**2,(.147,.228,.079))
            branch(-64,-32,-41,16,7)
            branch(-41,16,-48,42,5)
            branch(-41,16,-8,22,3.6)
            branch(-44,33,-1,46,2.8)
            for dx,dy,w in [(-47,49,19),(-57,26,15),(-24,40,21),(-6,47,12),(-10,22,18),(-42,6,17)]:
                fx,fy = (x-dx)/w,(y-dy)/w
                edge = np.maximum(-.16-fy,fx*fx+1.93*fy*fy-.994+.078*np.cos(13*fx))
                ink(edge-.14,umber)
                ink(edge,(.035,.146,.081))
                ink(np.maximum(edge+.12,fy-.29-.093*np.cos(fx*27)),(.14,.296,.161))
        else:
            for i,(px,py,w) in enumerate([(-17,0,33),(-17,19,24)]):
                dx,dy = abs(x-px),y-py
                ink(np.maximum(dx-w,abs(dy)-9),red)
                ink(np.maximum(dx-w+3,abs(dy)-6),ivory)
                ink(np.maximum(dx-w,abs(dy)-8)+15*(abs((dx+4)%8-4)>1.2),red)
                roof = 18-10*np.sin(1.83*dx/(w+9))
                ink(np.maximum(dx-w-9,abs(dy-roof)-4.24),black)
                ink(np.maximum(dx-w-9,abs(dy-roof+4)-.91),gold,.687)
            ink(np.maximum(abs(x+17)-1.59,abs(y-43)-10),umber)
            branch(78,-31,49,17,6.4)
            branch(49,17,60,52,3.7)
            branch(49,17,17,34,4.5)
            branch(60,0,29,-10,4)
            branch(37,23,13,53,2.4)
        blooms = [(26,54),(46,37),(38,25),(19,37),(52,8),(62,-19),(35,-7)] if j else [(-51,-26),(-44,-42),(-30,-48),(-59,-13)]
        for cx,cy in blooms:
            for i in range(5):
                dx,dy = x-cx-rng.uniform(-8,8),y-cy-rng.uniform(-8,8)
                d = np.hypot(dx,dy)
                phi = np.arctan2(dy,dx)*5+.82*i
                shape = d-4.31-1.09*np.cos(phi)
                ink(shape-.6,(.739,.174,.143))
                ink(shape,(.964,.657,.524) if i%2 else (.983,.406,.31))
                ink(d-1.49,gold,.622)
        ink(np.abs(np.hypot(x,y)-81.3)-.83,ivory,.31)
    return mat_relief("Shell and gold leaf",rgb.clip(0,1),bump,rough,metal)


def build():
    bpy.context.scene.render.bake.margin_type = "EXTEND"
    return {"objects":[make(enamel())]}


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
