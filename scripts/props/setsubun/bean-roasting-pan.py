"""Deep bean roaster with a steel tang, turned maple and two flush rivet heads."""
from pipeline.craft_lib import make_lathe
from pipeline.turned import turn, unwrap, radial_lod
from pipeline.pbr_materials import mat_metal, mat_wood

PROP_META = {
    "id": "bean-roasting-pan", "name_ja": "木柄の豆炒り鍋", "name_en": "Maple-Handled Bean Roaster",
    "category": "setsubun", "budget_tier": "small", "tex_res": 1024, "ao_samples": 512,
    "tags": ["節分", "炒り豆", "豆まき", "福豆", "鉄鍋", "調理器具", "豆炒り", "setsubun",
             "roaster", "soybeans", "iron pan", "kitchen", "maple", "cooking"],
    "description_ja": "節分の福豆を炒る直径20.2cmの鉄鍋です。豆がこぼれにくい深めの胴に、真鍮の鋲を打ったカエデの柄を取り付けました。",
    "description_en": "A deep iron pan for roasting soybeans at Setsubun. Two brass rivets secure the turned maple handle in its socket.",
    "closeup_targets": [
        ("Rolled edge", (-.089, -.100, .046), (.019, -.048, .021)),
        ("Cast socket", (.010, -.010, .028), (.026, -.064, .022)),
        ("Rivets", (.038, 0, .041), (.011, -.046, .047)),
        ("Foot", (-.089, -.092, .003), (.003, -.037, -.042)),
    ],
    "cross_sections": [("Socket and rivets", "Y", .0004), ("Wall and floor", "X", -.093)],
}

# Sections in the local axis of revolution, in millimetres.
BASIN = [(0,0), (91,0), (94,.6), (97,2.6), (99,5.5), (99.6,9),
         (99.6,43), (101,44.6), (101,46.6), (99.6,48), (96,48),
         (94.2,46.5), (94.2,12.5), (93.6,9.4), (92,7.2), (89,5.7), (86,5), (0,5)]
SHAFT = [(0,96), (14,96), (14,103), (13,106), (13,132), (13.6,133), (13.6,136),
         (12.4,137), (11.3,137), (11.3,140), (13.5,144), (14.1,149),
         (14.8,249), (16.2,267), (16.2,272), (15.1,275), (12.5,277.4), (9,279), (0,279)]
PIN = [(0,38.5), (3.25,38.5), (3.25,40.1), (2.6,40.9), (1.7,41.25), (0,41.25)]
ORIGINS = [(-.089,0,0), (-.089,0,.0265), (.023,0,0), (.037,0,0)]
SHAPES = [BASIN, SHAFT, PIN, PIN]
COUNTS = [(36, 16, 12, 12), (24, 12, 8, 8)]


def build():
    iron = mat_metal("Seasoned iron", color=(.038,.035,.033), roughness=.55, wear=.03)
    brass = mat_metal("Rivets", kind="brass", roughness=.3, wear=.02)
    obs = [turn(name, section, n, mat) for name, section, n, mat in
           zip(("Basin","Tang","Root fastener","End fastener"), SHAPES, COUNTS[0], (iron,iron,brass,brass))]
    obs[1].data.materials.append(mat_wood("Grip", species="maple", grain_axis="X", wear=.02))
    for f in obs[1].data.polygons:
        f.material_index = int(min(1+(i-1)//16 for i in f.vertices) >= 8)
    for i, ob in enumerate(obs):
        place(ob, i)
    return {"objects": obs}


def place(ob, i, restore=False):
    dx, dy, dz = ORIGINS[i]
    for v in ob.data.vertices:
        x, y, z = v.co
        if restore:
            p = (x-dx, y-dy, z-dz)
            v.co = (p[1],p[2],p[0]) if i == 1 else p
        else:
            if i == 1:
                x,y,z = z,x,y
            v.co = (x+dx,y+dy,z+dz)
    ob.data.update()


def pack(objects, low):
    rects = [(0,0,.73,1), (.735,0,.26,.81), (.744,.828,.112,.158), (.873,.828,.112,.158)]
    for i, ob in enumerate(objects):
        section, n = SHAPES[i], COUNTS[low][i]
        if low:
            radial_lod(ob, section, n)
        else:
            place(ob, i, True)
            unwrap(ob, section, n)
        place(ob, i)
        x,y,w,h = rects[i]
        for layer in ob.data.uv_layers:
            for item in layer.data:
                u,v = item.uv
                item.uv = (x+w*u, y+h*v)


def layout_uv0(opaque_objs):
    pack(opaque_objs, False)


def layout_lod1_uv0(lod1_objs):
    pack(lod1_objs, True)


def build_colliders(col):
    out = []
    for i, profile, n in [(0, [(91,0), (100,6), (101,48)], 12), (1, [(14,99), (16,279)], 7)]:
        body = make_lathe(f"UCX_bean-roasting-pan_{i+1:02d}", [(r*.001, z*.001) for r,z in profile],
                          n, close_bottom=True, close_top=True, col=col)
        body.modifiers.clear()
        place(body, i)
        out.append(body)
    return out
