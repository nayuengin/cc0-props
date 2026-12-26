# Independent Adversarial 3D Review — `maracas-pair`

- **Final Verdict**: **PASS** (Round 2)
- **Latest Severity Counts**: `S0=0` / `S1=0` / `S2=0` / `S3=0`

## Round 2 — PASS

- **Reviewed At**: `2026-12-26T13:04:42+09:00`
- **Severity**: `S0=0`, `S1=0`, `S2=0`, `S3=0`
- **Blind Identification**: A matched pair of handheld maracas resting side by side, with turned wood grips and two distinct red, turquoise and ochre motifs on the bulbous rattle heads.
- **Summary**: Two recognizable painted maracas. Examined each separately at both resolutions, including the pole caps, recessed collars and undersides. Ten small projections with changes of light, angle and saturation retain the paired silhouette and two different center motifs. No S0 to S2 defect found in the static exports.

### Structural Review

- **fastening**: Each turned profile has a single closed surface from the grip end through the collar to the crown. Shared loops form the shoulders and groove. There is no floating trim, intersecting shaft, separate painted skin or exposed open end.
- **load_path**: Each head bears directly on one edge of its curved body. The integral collar and shaft connect the head to a second bearing edge on the bulb of the grip. Neither instrument needs the other to hold its pose.
- **stability**: Each body has four vertices at Z=0 on two edges, with no horizontal bottom triangle. For each instrument the full contact hull encloses 1341.67 mm2 between Y=-90.513 and 41.846. The uniform-volume centroid projects to X=+/-54, Y=38.864 with 2.982 mm margin. Reduced hulls enclose 2269.80 mm2 between -90.676 and 41.683 with the same margin at Y=38.701. These are support polygons, not flat contact areas.
- **material_grain_direction**: Fine fibers follow both grip axes and continue around their narrowed sections. The painted central fields, toothed borders and bands turn with the heads. No cross-grain stripe, stray paint on the grips or visible break at the wrap seam.

### Parts Checked

| ID | Part | Status |
|---|---|---|
| 0 | Left sunburst maraca, integral end, waist, collar, painted head and crown | PASS |
| 1 | Right diamond maraca, integral end, waist, collar, painted head and crown | PASS |

### Joints Checked

| ID | Pair | Intent | Status | Note |
|---|---|---|---|---|
| J01 | 0 grip to collar to head | Continuous turned shoulder | PASS | The 22 mm waist broadens to 32 mm. The collar returns to 28 mm at its groove and swells to 32 mm before the head flares to 96 mm. All transitions share vertices at both levels. |
| J02 | 1 grip to collar to head | Continuous turned shoulder | PASS | The same 22, 32, 28, 32 and 96 mm widths are present here too. Both end fans close independently with no hole or added band. |
| J03 | 0 to 1 | Keep the two instruments separate | PASS | Centers are 108 mm apart and the two 96 mm heads leave 12 mm clear at both resolutions. Hiding either body exposes a complete inner flank on its neighbor. |
| J04 | 0 to floor | Rest on grip and head | PASS | At X=-54 the full contact edges span 5.385 and 14.888 mm, increasing to 9.110 and 25.187 mm in LOD1. Collision pieces 0 and 1 also reach Z=0. |
| J05 | 1 to floor | Rest independently on grip and head | PASS | At X=54 the same two contact widths and heights were measured separately. Collision pieces 2 and 3 reach the same plane and contain the projected centroid between their bearing edges. |

### Findings

No defects found (`S0=0, S1=0, S2=0`).
