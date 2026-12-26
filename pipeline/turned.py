"""UVs and radial LOD reduction for a single turned solid, including the inside of hollow vessels."""
from math import dist

import bpy

from pipeline.craft_lib import make_lathe


def turn(name, profile, segments, mat, smooth=38):
    """Lathe in millimetres. Start and finish on the axis, winding from the foot outwards."""
    assert profile[0][0] == profile[-1][0] == 0 and min(r for r, z in profile[1:-1]) > 0
    body = make_lathe(name, [(r*.001, z*.001) for r, z in profile], segments=segments,
                      mat=mat, auto_smooth_deg=smooth)
    body.modifiers.clear()
    return body


def unwrap(body, profile, segments):
    """Unroll by profile distance. Keep the two pole fans on separate disk charts."""
    mesh = body.data
    n = len(profile) - 2
    assert len(mesh.vertices) == n * segments + 2
    lengths = [0]
    for a, b in zip(profile[1:-2], profile[2:-1]):
        lengths.append(lengths[-1] + dist(a, b))
    scale = min(.91 / lengths[-1], .95 / (6.28 * max(r for r, z in profile)))
    radii = [profile[1][0], profile[-2][0]]
    disk = [min(.226, max(.045, r*scale)) for r in radii]
    bottom = 2 * max(disk) + .045
    for face in mesh.polygons:
        ring = [(i-1)//segments for i in face.vertices]
        cols = [(i-1) % segments for i in face.vertices]
        cap = min(ring) < 0 or max(ring) == n
        top = int(max(ring) == n)
        for loop, idx, row, col in zip(face.loop_indices, face.vertices, ring, cols):
            if cap:
                p = mesh.vertices[idx].co
                s = 1000 * disk[top] / radii[top]
                uv = (.25 + .5*top + p.x*s, .018 + disk[top] + (1 if top else -1)*p.y*s)
            else:
                if col == 0 and segments-1 in cols:
                    col = segments
                uv = (.016 + .968 * col/segments,
                      bottom + (.982-bottom) * lengths[row]/lengths[-1])
            for channel in mesh.uv_layers:
                channel.data[loop].uv = uv


def radial_lod(duplicate, profile, segments, smooth=38):
    """Reduce only the angular sampling so narrow lips and bands retain their UVs."""
    obj = turn("Reduced", profile, segments, duplicate.data.materials[0], smooth)
    for channel in duplicate.data.uv_layers:
        obj.data.uv_layers.new(name=channel.name)
    unwrap(obj, profile, segments)
    duplicate.modifiers.clear()
    duplicate.data = obj.data
    bpy.data.objects.remove(obj, do_unlink=True)
