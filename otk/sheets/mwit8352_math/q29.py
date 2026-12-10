"""ข้อ 1.1.1 (รอบ 2) — the cross net (top flap filled circle; strip open circle, filled triangle, open triangle, open square; bottom flap filled
square under the open triangle) folded with the pictures outside, front = filled square and right = filled triangle: the top is the
open circle (option D).

The answer is the top face's picture. ``solve`` rolls a cube over the net (laid pictures-down), tracking which body face touches each cell; ``check`` folds the
net geometrically, turning each cell 90° about its hinge in 3-D, and reads the faces' outward normals. Both then take top = front × right.
"""

import numpy as np

NET = {(0, 1): "filled circle", (1, 0): "open circle", (1, 1): "filled triangle", (1, 2): "open triangle", (1, 3): "open square",
       (2, 2): "filled square"}
PARAMS = {"front": "filled square", "right": "filled triangle"}
ANSWER = "open circle"
VARIANTS = [{"front": "filled square", "right": "open circle"}, {"front": "open circle", "right": "filled triangle"},
            {"front": "open square", "right": "filled circle"}]
NOTE = "The top flap's column is not drawn clearly; it does not change which faces are adjacent or the answer."
STEPS = {(0, 1): "W", (0, -1): "E", (-1, 0): "N", (1, 0): "S"}  # the net lies pictures-down, so seen from above it is mirrored


def _top(normal, front, right):
    t = np.cross(normal[front], normal[right])
    return next(k for k, v in normal.items() if np.allclose(v, t))


def solve(front="filled square", right="filled triangle"):
    vec = {"U": (0, 0, 1), "D": (0, 0, -1), "N": (0, 1, 0), "S": (0, -1, 0), "E": (1, 0, 0), "W": (-1, 0, 0)}
    start = next(iter(NET))
    orient = {d: d for d in vec}                  # table direction -> body face (named by its starting direction)
    normal = {NET[start]: np.array(vec["D"])}
    seen, stack = {start}, [(start, orient)]
    roll = {"E": ("E", "W"), "W": ("W", "E"), "N": ("N", "S"), "S": ("S", "N")}
    while stack:
        cell, o = stack.pop()
        for (dr, dc), d in STEPS.items():
            nxt = (cell[0] + dr, cell[1] + dc)
            if nxt in NET and nxt not in seen:
                fwd, back = roll[d]
                n = dict(o)
                n["D"], n[back], n["U"], n[fwd] = o[fwd], o["D"], o[back], o["U"]
                seen.add(nxt)
                normal[NET[nxt]] = np.array(vec[n["D"]])
                stack.append((nxt, n))
    return _top(normal, front, right)


def check(front="filled square", right="filled triangle"):
    def rot(axis_pt, axis_dir, ang):
        k = axis_dir / np.linalg.norm(axis_dir)
        K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
        R = np.eye(3) + np.sin(ang) * K + (1 - np.cos(ang)) * K @ K
        return lambda p: R @ (p - axis_pt) + axis_pt

    def corners(cell):                            # net plane: x = column, y = −row
        r, c = cell
        return [np.array([c, -r, 0.0]), np.array([c + 1, -r, 0.0]), np.array([c + 1, -r - 1, 0.0]), np.array([c, -r - 1, 0.0])]

    start = next(iter(NET))
    placed = {start: corners(start)}
    seen, stack = {start}, [(start, lambda p: p)]
    while stack:
        cell, T = stack.pop()
        for (dr, dc), _ in STEPS.items():
            nxt = (cell[0] + dr, cell[1] + dc)
            if nxt not in NET or nxt in seen:
                continue
            a, b = (set(map(tuple, corners(cell))) & set(map(tuple, corners(nxt))))
            a, b = np.array(a), np.array(b)
            centre = np.mean(corners(cell), axis=0)
            hinge = rot(a, b - a, np.pi / 2)
            # the pictures face +z (the reader), so the cube closes on the −z side to keep them outside
            if hinge(np.mean(corners(nxt), axis=0))[2] > 0:
                hinge = rot(a, b - a, -np.pi / 2)
            T2 = (lambda T, h: (lambda p: T(h(p))))(T, hinge)
            placed[nxt] = [T2(p) for p in corners(nxt)]
            seen.add(nxt)
            stack.append((nxt, T2))
            _ = centre
    centre = np.mean([np.mean(v, axis=0) for v in placed.values()], axis=0)
    normal = {}
    for cell, pts in placed.items():
        d = np.mean(pts, axis=0) - centre
        normal[NET[cell]] = np.round(d / np.linalg.norm(d)).astype(int)
    return _top(normal, front, right)
