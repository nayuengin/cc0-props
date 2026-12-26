"""One-piece moulds with a continuous print across the front and a separate sole."""
from math import cos, pi, sin

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import new_mesh_object
from pipeline.pbr_materials import mat_relief


def satin(point, profile, expression, centre, scale):
    """Draw the pad print in millimetres, accounting for the changing profile."""
    v, u = (np.indices((1024, 1024), dtype=np.float32) + .5)/1024
    row = (v-.26)*len(profile)/.72
    levels = np.arange(len(profile))
    angle = np.linspace(-pi, pi, 513)
    a = np.interp(u, .5+.48*(angle+.45*np.sin(angle))/pi, angle)
    radius = np.interp(row, levels, [r[0] for r in profile])
    z = np.interp(row, levels, [point(0, *r)[2] for r in profile])
    x, y = a*radius/scale, (z-centre)/scale
    grain = np.random.default_rng(431).normal(size=u.shape)
    colour = np.array([.386, .113, .043]) * (1+.018*grain[..., None])
    rough = .46 + .014*grain
    height = .026*grain
    ink, blush = (.043,.009,.004), (.98,.334,.141)

    def paint(distance, rgb=ink):
        t = np.clip(.5-distance/.49, 0, 1)
        colour[:] += (rgb-colour)*t[..., None]
        rough[:] += (.334-rough)*t
        height[:] += (.095-height)*t

    def oval(cx, cy, rx, ry, rgb=ink):
        paint((np.hypot((x-cx)/rx, (y-cy)/ry)-1)*min(rx, ry), rgb)

    def stroke(px, py, r):
        # Round caps at both ends of each brush stroke.
        d = np.full_like(x, 1000.)
        for i in range(1, len(px)):
            dx, dy = px[i]-px[i-1], py[i]-py[i-1]
            ex, ey = x-px[i-1], y-py[i-1]
            t = np.clip((ex*dx+ey*dy)/(dx*dx+dy*dy), 0, 1)
            d = np.minimum(d, np.hypot(ex-t*dx, ey-t*dy))
        paint(d-r)

    t = np.linspace(-1, 1, 11)
    for side in (-1, 1):
        cx = 21*side
        oval(35*side, -6, 8, 4.3, blush)
        if expression == "dizzy":
            phase = np.linspace(.4, 3.95*pi, 37)
            r = np.linspace(1, 8, len(phase))
            stroke(cx+side*r*np.cos(phase), 4+r*np.sin(phase), 1.26)
        elif expression == "sleep":
            stroke(cx+6.8*t, 5*t*t-1, 1.58)
        elif expression == "wink" and side == 1:
            stroke([26, 20, 15, 21, 27], [10, 8, 4, 4, 2], 1.6)
        else:
            oval(cx, 5, 4.9, 7.1)
            oval(cx+.65, 7.8, 1.58, 1.94, (1,.92,.81))

    if expression == "sleep":
        stroke(7.2*t, 3.9*t*t-8, 1.49)
    elif expression == "gasp":
        oval(0, -9, 7.6, 10.2)
        oval(0, -10, 4.9, 6.7, (.96,.238,.172))
    elif expression == "dizzy":
        d = np.hypot(np.maximum(abs(x)-7, 0), y+9) - 4.1 - 1.4*np.cos((abs(x)-7)*pi/7)
        paint(d)
        paint(d+2.1, (.97,.202,.104))
    else:
        d = np.maximum((np.hypot(x/10, (y+4)/14)-1)*10, y+3-.013*x*x)
        paint(d)
        tongue = np.hypot(x, (y+17)*1.3)-10
        paint(np.maximum(tongue, d+2.1), (1.,.209,.128))
    return mat_relief("Cocoa satin", colour, height, rough)


def layout_uv0(objects):
    mesh = objects[0].data
    chart = mesh.attributes["Print"]
    for layer in mesh.uv_layers:
        for uv, entry in zip(layer.data, chart.data, strict=True):
            uv.uv = entry.vector[:2]
    mesh.attributes.remove(chart)
    mesh.update()


def mould(name, profile, point, tip, segments, expression, face):
    # Rows are specified in millimetres. Both LODs use the same print coordinates.
    def shell(material, steps):
        bm = bmesh.new()
        chart = bm.loops.layers.float_vector.new("Print")

        def vertex(p):
            return bm.verts.new(tuple(.001 * t for t in p))

        def patch(verts, coords):
            for loop, uv in zip(bm.faces.new(verts).loops, coords, strict=True):
                loop[chart] = (*uv, 0)

        angles = [pi * (2*j/steps - 1) for j in range(steps+1)]
        rows = [[vertex(point(a, *row)) for a in angles[:-1]] for row in profile]
        foot, peak = vertex((0, 0, 0)), vertex(tip)
        u = [.5 + .48 * (a + .45*sin(a)) / pi for a in angles]
        v = [.26 + .72*i/len(rows) for i in range(len(rows)+1)]
        sole = [(.5 + .105*sin(a), .13 + .105*cos(a)) for a in angles]
        for j in range(steps):
            k = (j+1) % steps
            patch((foot, rows[0][k], rows[0][j]), ((.5, .13), sole[j+1], sole[j]))
            for i, (lo, hi) in enumerate(zip(rows, rows[1:])):
                patch((lo[j], lo[k], hi[k], hi[j]),
                      ((u[j], v[i]), (u[j+1], v[i]), (u[j+1], v[i+1]), (u[j], v[i+1])))
            patch((rows[-1][j], rows[-1][k], peak),
                  ((u[j], v[-2]), (u[j+1], v[-2]), ((u[j]+u[j+1])/2, v[-1])))
        assert all(e.is_manifold for e in bm.edges)
        return new_mesh_object(name, bm, material, auto_smooth_deg=178, weighted_normal=False)

    def build():
        material = satin(point, profile, expression, *face)
        return {"objects": [shell(material, segments[0])]}

    def lod(objects):
        ob = objects[0]
        reduced = shell(ob.data.materials[0], segments[1])
        # Normalization centres the bounding box, including asymmetric lobes.
        for axis in (0, 1):
            coords = [v.co[axis] for v in reduced.data.vertices]
            centre = (max(coords)+min(coords))*.5
            for vert in reduced.data.vertices:
                vert.co[axis] -= centre
        for layer in ob.data.uv_layers:
            reduced.data.uv_layers.new(name=layer.name)
        reduced.data.uv_layers["UVMap"].active_render = True
        ob.modifiers.clear()
        ob.data = reduced.data
        bpy.data.objects.remove(reduced, do_unlink=True)
        layout_uv0(objects)

    return build, lod
