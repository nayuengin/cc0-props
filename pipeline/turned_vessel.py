"""Turned profiles with continuous sides and separate planar end charts."""
from itertools import pairwise
from math import cos, dist, sin, tau

import bmesh
import bpy
import numpy as np

from pipeline.craft_lib import make_lathe, new_mesh_object


def distances(profile):
    # Angular coordinates on the side have local scale r. Integrating ds/r
    # makes a checker equally square at the neck and across the belly.
    arc = [0.]
    for a, b in pairwise(profile):
        arc.append(arc[-1] + 2 * dist(a, b) / (a[0] + b[0]))
    return np.array(arc)


def throw(name, profile, sides, material, span=(0, 1024), *, split_rim=False, cuts=()):
    """Trace the foot recess, exterior, lip, inner wall and well, in millimetres."""
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("Clay")
    rings = []
    arc = distances(profile)
    counts = [sides]*len(profile) if isinstance(sides, int) else sides
    for (r, z), count in zip(profile, counts, strict=True):
        rings.append([bm.verts.new((-.001*r*sin(tau*j/count), .001*r*cos(tau*j/count), .001*z))
                      for j in range(count)])
    levels = .245 + .74 * arc / arc[-1]
    rim = int(np.argmax(np.array(profile)[:, 1]))
    for k, (a, b) in enumerate(pairwise(rings)):
        left, width = .015625, .96875
        lo, hi = levels[k:k+2]
        if cuts:
            band = sum(k >= cut for cut in cuts)
            edges = (0, *cuts, -1)
            start, stop = arc[edges[band]], arc[edges[band+1]]
            width = 1/(len(cuts)+1) - .03125
            left += band/(len(cuts)+1)
            lo, hi = .245 + .74 * (arc[k:k+2]-start)/(stop-start)
        elif split_rim:
            if k < rim:
                width = .6171875
                lo, hi = .325 + .66 * arc[k:k+2] / arc[rim]
            else:
                left, width = .65625, .328125
                lo, hi = .325 + .333 * (arc[k:k+2]-arc[rim]) / (arc[-1]-arc[rim])
        # On the foot recess and deep inner wall two edges may share an
        # opposite edge. Stitch them with a symmetric fan, including the seam.
        n = min(len(a), len(b))
        if max(len(a), len(b)) not in (n, 2*n):
            raise ValueError("Adjacent rings must match or have a 2:1 ratio")
        for j in range(n):
            span_a, span_b = len(a)//n, len(b)//n
            row = [(a[i % len(a)], i/len(a), lo) for i in range(j*span_a, (j+1)*span_a+1)]
            row += [(b[i % len(b)], i/len(b), hi) for i in range((j+1)*span_b, j*span_b-1, -1)]
            if len(row) == 4:
                faces = [row]
            else:
                pivot = 1 if span_a == 2 else 3
                row = row[pivot:]+row[:pivot]
                faces = [[row[0], p, q] for p, q in pairwise(row[1:])]
            for tri in faces:
                face = bm.faces.new([item[0] for item in tri])
                for loop, (_, u, v) in zip(face.loops, tri):
                    loop[uv].uv = (left + width * u, v)
    center, scale = (.1575, 137.5) if split_rim else (.115, 100)
    for idx, x, sign in [(0, .25, -1), (-1, .75, 1)]:
        r, h = profile[idx]
        pole = bm.verts.new((0, 0, .001*h))
        row = rings[idx]
        for j in range(len(row)):
            face = bm.faces.new((row[j], row[(j+sign) % len(row)], pole))
            for loop in face.loops:
                p = loop.vert.co
                loop[uv].uv = (x + scale*p.x/r, center + sign*scale*p.y/r)
    start, end = span
    if span != (0, 1024):
        for face in bm.faces:
            for loop in face.loops:
                coord = loop[uv].uv
                coord.y = (start + (end-start)*coord.y) / 1024
    return new_mesh_object(name, bm, material, auto_smooth_deg=52, weighted_normal=False)


def layout_uv0(objects):
    for obj in objects:
        layers = obj.data.uv_layers
        src = layers["Clay"]
        for name in ("UVMap", "UVMap_Lightmap"):
            layer = layers.get(name) or layers.new(name=name)
            for dst, point in zip(layer.data, src.data):
                dst.uv = point.uv
        layers.remove(src)
        layers.active = layers["UVMap"]
        layers.active.active_render = True


def reduce_pot(objects, profile, count, span=(0, 1024), *, split_rim=False, cuts=()):
    obj, = objects
    reduced = throw("Coarse", profile, count, obj.data.materials[0], span, split_rim=split_rim, cuts=cuts)
    obj.data = reduced.data
    bpy.data.objects.remove(reduced, do_unlink=True)
    layout_uv0(objects)


def envelope(col, rz):
    return [make_lathe("Envelope", [(.001*r, .001*z) for r, z in rz], segments=20, col=col)]


def band_coordinates(profile, cuts):
    """Pack long profiles as vertical strips, with the seam on a profile ring."""
    steps = distances(profile)
    edges = steps[[0, *cuts, -1]]
    if not np.all(np.diff(edges) > 0):
        raise ValueError("Chart cuts must be ordered interior rings")
    v, u = (np.arange(1024)[:, None]+.5)/1024, (np.arange(1024)[None, :]+.5)/1024
    n = len(cuts)+1
    band = (n*u).astype(int)
    azimuth = (u - band/n - .015625) / (1/n - .03125)
    arc = edges[band] + (v-.245) * (np.diff(edges)[band]/.74)
    arc = np.where(v < .225, np.where(u < .5, 0., steps[-1]), arc)
    return arc, azimuth


def fields(profile, seed, span=(0, 1024), *, split_rim=False, cuts=()):
    """Evaluate elevation, outside mask, azimuth and periodic glaze variation per texel."""
    rng = np.random.default_rng(seed)
    rows = span[1] - span[0]
    v, u = (np.arange(rows)[:, None]+.5)/rows, (np.arange(1024)[None, :]+.5)/1024
    p = np.array(profile)
    steps = distances(profile)
    top = steps[np.argmax(p[:, 1])]
    sample_v = v
    if cuts:
        if split_rim or span != (0, 1024):
            raise ValueError("Strip layout needs the full atlas")
        arc, azimuth = band_coordinates(profile, cuts)
        outside = arc < top
        height = np.interp(arc, steps, p[:, 1])
        sample_v = .245 + .74*arc/steps[-1]
        sample_v = np.where(v < .225, v, sample_v)
    elif split_rim:
        interior = u > .64453125
        arc = np.where(interior, top+(v-.325)*((steps[-1]-top)/.333), (v-.325)*(top/.66))
        azimuth = np.where(interior, (u-.65625)/.328125, (u-.015625)/.6171875)
        outside = ~interior
        height = np.where(v < .31, np.where(u < .5, p[0, 1], p[-1, 1]), np.interp(arc, steps, p[:, 1]))
    else:
        arc = (v-.245) * (steps[-1]/.74)
        outside = (arc < top) & ((v > .225) | (u < .5))
        height = np.where((v < .225) & (u > .5), p[-1, 1], np.interp(arc, steps, p[:, 1]))
        azimuth = (u-.015625) / .96875
    angle = (azimuth-.5)*tau

    def field(rows, columns):
        values = rng.standard_normal((rows, columns))
        y = (sample_v*rows) % rows
        x = (angle*columns/tau) % columns
        i, j = y.astype(int), x.astype(int)
        a, b = y-i, x-j
        a, b = a*a*(3-2*a), b*b*(3-2*b)
        next_i, next_j = (i+1) % rows, (j+1) % columns
        lower = values[i, j]*(1-b) + values[i, next_j]*b
        upper = values[next_i, j]*(1-b) + values[next_i, next_j]*b
        return lower*(1-a) + upper*a

    return height, outside, angle, field
