"""Check Technic joints using the LDraw part library and model placements."""

from collections import defaultdict
from functools import cache
from pathlib import Path
import re
from zipfile import ZipFile

import numpy as np


def name_of(name):
    return name.replace("\\", "/").casefold()


def reference(fields):
    values = np.array(fields[2:14], dtype=float)
    transform = np.eye(4)
    transform[:3, 3] = values[:3]
    transform[:3, :3] = values[3:].reshape(3, 3)
    return name_of(" ".join(fields[14:])), transform


def placed(points, transform):
    return points @ transform[:3, :3].T + transform[:3, 3]


class Library:
    def __init__(self, archive):
        self.zip = ZipFile(archive)
        self.names = {name_of(name): name for name in self.zip.namelist()}

    @cache
    def text(self, name):
        if isinstance(name, Path):
            return name.read_text(encoding="utf-8-sig")
        for directory in ("ldraw/parts/", "ldraw/p/", "ldraw/unofficial/parts/"):
            member = self.names.get(directory + name)
            if member is not None:
                return self.zip.read(member).decode("utf-8", errors="replace")
        return None

    def resolve(self, name, parent):
        if self.text(name) is not None:
            return name
        local = (parent / name).resolve()
        if not local.is_file():
            raise ValueError(f"Missing part or submodel: {name} ({parent})")
        return local

    @cache
    def refs(self, part):
        parent = part.parent if isinstance(part, Path) else Path.cwd()
        result = []
        for line in self.text(part).splitlines():
            fields = line.split()
            if len(fields) >= 15 and fields[0] == "1":
                name, transform = reference(fields)
                result.append((self.resolve(name, parent), transform))
        return result

    @cache
    def title(self, part):
        title = self.text(part).splitlines()[0][2:].strip()
        if "Moved to" in title or title.startswith("="):
            refs = self.refs(part)
            if len(refs) == 1:
                return self.title(refs[0][0])
        return title.lstrip("=~")

    def male(self, part):
        title = self.title(part)
        return re.match(r"Technic (Pin|Axle)\b", title) and not re.search(
            r"Joiner|Connector|Double|Triple", title)

    @cache
    def triangles(self, part):
        triangles = []
        for line in self.text(part).splitlines():
            fields = line.split()
            if not fields or fields[0] not in ("3", "4"):
                continue
            vertices = np.array(fields[2:], dtype=float).reshape((-1, 3))
            triangles.append(vertices[:3])
            if len(vertices) == 4:
                triangles.append(vertices[[0, 2, 3]])
        nested = [placed(self.triangles(child), transform) for child, transform in self.refs(part)]
        return np.concatenate([np.array(triangles).reshape((-1, 3, 3)), *nested])

    @cache
    def samples(self, part):
        """Sample real mesh surfaces to detect plastic inside a pin's core."""
        surfaces = []
        for a, b, c in self.triangles(part):
            side = max(np.linalg.norm(b-a), np.linalg.norm(c-a), np.linalg.norm(c-b))
            grid = np.linspace(0, 1, max(2, int(side / 1.5) + 1))
            u, v = np.meshgrid(grid, grid)
            inside = u+v <= 1.0001
            surfaces.append(a + u[inside,None]*(b-a) + v[inside,None]*(c-a))
        return np.concatenate(surfaces) if surfaces else np.zeros((0, 3))

    @cache
    def pin_axis(self, part):
        x = self.triangles(part)[:,:,0]
        return np.array([[x.min(), 0, 0], [x.max(), 0, 0]])

    @cache
    def holes(self, part):
        segments = []
        stack = [(part, np.eye(4))]
        while stack:
            group, base = stack.pop()
            for child, transform in self.refs(group):
                key = Path(child).name
                world = base @ transform
                origin = world[:3, 3]
                axis = world[:3, 1]
                if np.linalg.norm(axis) == 0:
                    continue
                if key.startswith("peghole"):
                    segments.append((origin, origin + 10 * unit(axis)))
                elif key.startswith(("beamhol", "connhol")):
                    segments.append((origin - 10 * axis, origin + 10 * axis))
                elif re.match(r"axl(e|\d)ho", key):
                    segments.append((origin, origin + axis))
                elif (not self.male(part) and re.search(r"-(4|8|16)cyl[a-z0-9]*\.dat$", key)
                      and np.allclose(np.linalg.norm(world[:3, [0, 2]], axis=0), 6, atol=.05)):
                    segments.append((origin, origin + axis))
                elif "ldraw/p/" + str(child) not in self.names or key.startswith("bush"):
                    stack.append((child, world))
        return join_intervals(segments)


def unit(vector):
    return vector / np.linalg.norm(vector)


def join_intervals(segments):
    groups = []
    for a, b in segments:
        length = np.linalg.norm(b-a)
        if length < .9:
            continue
        direction = (b-a) / length
        for origin, axis, intervals in groups:
            if abs(abs(direction @ axis)-1) < .001 and np.linalg.norm(np.cross(a-origin, axis)) < .3:
                intervals.append(sorted(((a-origin) @ axis, (b-origin) @ axis)))
                break
        else:
            groups.append((a, direction, [[0, length]]))
    joined = []
    for origin, axis, intervals in groups:
        merged = []
        for start, end in sorted(intervals):
            if merged and start <= merged[-1][1] + 1.01:
                merged[-1][1] = max(end, merged[-1][1])
            else:
                merged.append([start, end])
        joined.extend((origin + start*axis, origin + end*axis) for start, end in merged if end-start > 3)
    return joined


def model(library, file):
    rows = []

    def expand(path, base, first_step, parents):
        if path in parents:
            raise ValueError(f"Recursive submodel: {path}")
        step = first_step
        for line in library.text(path).splitlines():
            fields = line.split()
            if fields[:2] == ["0", "STEP"]:
                step += 1
            elif len(fields) >= 15 and fields[0] == "1":
                name, transform = reference(fields)
                part = library.resolve(name, path.parent)
                if name.endswith((".ldr", ".mpd")):
                    expand(part, base @ transform, step, parents | {path})
                else:
                    rows.append((step, part, base @ transform))

    expand(file.resolve(), np.eye(4), 1, set())
    if not rows:
        raise ValueError(f"No placements in {file}")
    return rows


def pin_issues(library, rows, hole_owner, hole_start, hole_end):
    if len(hole_start):
        hole_axis = hole_end-hole_start
        hole_axis /= np.linalg.norm(hole_axis, axis=1)[:,None]
    samples = [placed(library.samples(part), transform) for _, part, transform in rows]
    low = np.array([points.min(axis=0) if points.size else [np.inf]*3 for points in samples])
    high = np.array([points.max(axis=0) if points.size else [-np.inf]*3 for points in samples])
    for index, (_, part, transform) in enumerate(rows):
        if not library.male(part):
            continue
        a, b = placed(library.pin_axis(part), transform)
        length = np.linalg.norm(b-a)
        axis = (b-a) / length
        if len(hole_start):
            cosine = np.abs(hole_axis @ axis)
            distance = np.linalg.norm(np.cross(hole_start-a, axis), axis=1)
            start, end = (hole_start-a) @ axis, (hole_end-a) @ axis
            overlap = np.minimum(np.maximum(start,end),length)-np.maximum(np.minimum(start,end),0)
            seated = (hole_owner!=index) & (distance<1) & (overlap>3) & (cosine>.99985)
            nearest = (hole_owner!=index) & (distance<7) & (overlap>6) & (cosine>.9986) & ~seated
            faulty = set(hole_owner[nearest]) - set(hole_owner[seated])
            for other in sorted(faulty):
                yield "crooked", (index, other), "Pin and hole axes are not aligned"
            sits_in_hole = seated.any()
        else:
            sits_in_hole = False
        if not sits_in_hole:
            yield "no-hole", (index,), "Pin or axle sits in no hole"
        title = library.title(part)
        core = 1.5 if title.startswith("Technic Axle") and "Pin" not in title else 3
        candidates = np.where(((low <= np.maximum(a,b)+6) & (high >= np.minimum(a,b)-6)).all(axis=1))[0]
        for other in candidates:
            if index == other:
                continue
            delta = samples[other]-a
            along = delta @ axis
            distance = np.linalg.norm(delta-along[:,None]*axis, axis=1)
            if np.count_nonzero((distance<core) & (along>1.5) & (along<length-1.5)) > 3:
                yield "solid-plastic", (index, int(other)), "Part surface intersects the pin core"


def penetration(a, b):
    center_a, axes_a, size_a = a
    center_b, axes_b, size_b = b
    offset = center_b-center_a
    axes = [*axes_a, *axes_b, *(np.cross(a,b) for a in axes_a for b in axes_b)]
    depth = np.inf
    for vector in axes:
        length = np.linalg.norm(vector)
        if length < .0001:
            continue
        axis = vector / length
        distance = size_a @ np.abs(axes_a @ axis) + size_b @ np.abs(axes_b @ axis) - abs(offset @ axis)
        if distance <= 2:
            return 0
        depth = min(depth, distance)
    return depth


def overlap_issues(library, rows, holes):
    """Test occupied socket surrounds, avoiding assumptions about remote plastic."""
    solid = re.compile(r"Beam|Cross Block|Angle Connector|Liftarm|Panel|Motor|EV3|Gear|Bush|Joiner|Brick|Sensor|Plate|Connector|Wheel")
    cells = []
    for owner, a, b in holes:
        part = rows[owner][1]
        title = library.title(part)
        length = np.linalg.norm(b-a)
        if library.male(part) or not solid.search(title) or "Beacon" in title or length < 8:
            continue
        z = (b-a)/length
        reference_axis = np.eye(3)[np.argmin(np.abs(z))]
        x = unit(np.cross(z, reference_axis))
        cells.append((owner, ((a+b)/2, np.array([x, np.cross(z,x), z]), np.array([6.3,6.3,length/2-1.5]))))
    if not cells:
        return
    centers = np.array([box[0] for _,box in cells])
    radii = np.array([np.linalg.norm(box[2]) for _,box in cells])
    overlaps = defaultdict(float)
    for index, (owner, box) in enumerate(cells):
        close = np.where(np.linalg.norm(centers[index+1:]-box[0], axis=1) < radii[index+1:]+radii[index])[0]
        for other in close+index+1:
            other_owner, other_box = cells[other]
            if owner != other_owner:
                pair = (owner,other_owner)
                overlaps[pair] = max(overlaps[pair], penetration(box,other_box))
    for pair, depth in overlaps.items():
        if depth > 2:
            yield "overlap", pair, f"Socket surrounds overlap by {depth:.1f} LDU"


def issues(library, rows):
    holes = [(index, *placed(np.array([a,b]), transform))
             for index, (_, part, transform) in enumerate(rows)
             for a,b in library.holes(part)]
    owners = np.array([owner for owner,_,_ in holes])
    starts = np.array([a for _,a,_ in holes])
    ends = np.array([b for _,_,b in holes])
    yield from pin_issues(library, rows, owners, starts, ends)
    yield from overlap_issues(library, rows, holes)
