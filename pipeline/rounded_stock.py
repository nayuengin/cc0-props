"""Face charts for the bevelled cork block and the sheared eraser. CC0 1.0."""

import bpy
import numpy as np

from pipeline.craft_lib import make_beveled_box
from pipeline.turned_vessel import layout_uv0


def charts(size):
    x, y, z = size
    w = x/(x+y)
    # Full-width end faces need sufficient height for the short axis of the
    # block. Keep the nominal layout when its flat end aspect is below 1.85.
    h = min(.5*z/(z+y), .5 - .022 - .978*y/(1.85*x))
    # (face normal, bottom left, upper right, tangent and bitangent).
    # Keep each rounded edge in two charts, projected from the nearer plane.
    for s in (-1, 1):
        b = h if s > 0 else 0
        for d, l, r, u in [(1, 0, w, -s), (0, w, 1, 2*s)]:
            yield (d, s), (l, b), (r, b+h), (u, 3), size
        a = 2*h if s > 0 else .5+h
        yield (2, s), (0, a), (1, a+.5-h), (1, 2*s), size


def coordinates(size, layout=charts):
    """Inverse of the six projections, with 11 px of texture bleed."""
    v, u = np.mgrid[.5:1024, .5:1024]/1024
    xyz = np.zeros((3, 1024, 1024), dtype=np.float32)
    for (d, s), (l, b), (r, t), axes, span in layout(size):
        take = (u >= l) & (u < r) & (v >= b) & (v < t)
        xyz[d][take] = s*size[d]/2
        for a, pos, o, end in zip(axes, (u, v), (l, b), (r, t)):
            i = abs(a)-1
            xyz[i][take] = np.sign(a)*span[i]*((pos[take]-o-.011)/(end-o-.022)-.5)
    assert np.isfinite(xyz).all()
    return xyz


def stock(name, size, radius, shift, segments, material, layout=charts):
    dims = [s*.001 for s in size]
    o = make_beveled_box(name, dims, (0, 0, dims[2]/2), radius*.001, segments, mat=material)
    m = o.data
    layer = m.uv_layers.new(name="Clay")
    atlas = {face: (lo, hi, axes, span) for face, lo, hi, axes, span in layout(size)}
    for poly in m.polygons:
        d = max(range(3), key=lambda i: abs(poly.normal[i]))
        lo, hi, axes, span = atlas[d, 1 if poly.normal[d] > 0 else -1]
        for j in poly.loop_indices:
            co = m.vertices[m.loops[j].vertex_index].co
            uv = []
            for a, l, r in zip(axes, lo, hi):
                i = abs(a)-1
                f = (co[i]/dims[i] - (.5 if i == 2 else 0))*(size[i]/span[i])
                uv.append((l+r)*.5 + np.sign(a)*f*(r-l-.022))
            layer.data[j].uv = uv
    if shift:
        for p in m.vertices:
            p.co.x += .001*shift*(p.co.z/dims[2]-.5)
        hw = max(abs(v.co.x) for v in m.vertices)
        for p in m.vertices:
            p.co.x *= .5*(dims[0]+.001*shift)/hw
        m.update()
    return o


def coarse(objects, name, size, radius, shift, segments, layout=charts):
    o, = objects
    low = stock(name, size, radius, shift, segments, o.data.materials[0], layout)
    o.data = low.data
    bpy.data.objects.remove(low, do_unlink=True)
    layout_uv0(objects)


def contact_shape(col, name, size, radius, shift):
    # An external chamfer lies at most (2 - sqrt(2)) radii from
    # the corner on each edge. Preserve the flat base and full height.
    x, y, z = size
    o = make_beveled_box(name+" Contact", (.001*x, .001*y, .001*z),
                        (0, 0, .0005*z), radius*.00056, 1, col=col)
    if shift:
        # Include the outer tips of both sampled bevels after width correction.
        for p in o.data.vertices:
            p.co.x = (p.co.x+.001*shift*(p.co.z/(.001*z)-.5))*1.016
        o.data.update()
    return [o]
