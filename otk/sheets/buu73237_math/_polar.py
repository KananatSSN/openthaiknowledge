"""The polar graphs of ข้อ 11 (options (1)–(15)) and a signature that tells them apart:
(number of lobes, how many lobe tips lie on an axis, the direction of greatest extent: "+x", "-x", "+y", "-y", "x-sym",
"y-sym" or "all").

An option is (kind, a, b): "r2cos"/"r2sin" for r² = b·cos 2θ / b·sin 2θ; "rose_sin"/"rose_cos" for r = sin(bθ) / cos(bθ);
"lim_sin"/"lim_cos" for r = a + b·sin θ / a + b·cos θ (a = 0 is a circle).

``signature`` reads it off the formula; ``signature_numeric`` samples the curve: lobes are the maximal θ-intervals with r ≠ 0
(merged across 2π), deduplicated by the Cartesian point of each interval's tip.
"""

import math

OPTIONS = {1: ("r2cos", 0, -9), 2: ("r2cos", 0, 9), 3: ("r2sin", 0, 9), 4: ("rose_sin", 0, 8), 5: ("rose_cos", 0, 8),
           6: ("rose_sin", 0, 4), 7: ("rose_cos", 0, 4), 8: ("lim_sin", 0, 4), 9: ("lim_cos", 0, 4), 10: ("lim_cos", 0, -4),
           11: ("lim_sin", 1, 2), 12: ("lim_sin", 1, -2), 13: ("lim_cos", 1, 1), 14: ("lim_cos", 1, 2), 15: ("lim_sin", 1, -1)}


def signature(opt):
    kind, a, b = opt
    if kind == "r2cos":
        return (2, 2, "x-sym" if b > 0 else "y-sym")
    if kind == "r2sin":
        return (2, 0, "all")
    if kind in ("rose_sin", "rose_cos"):
        lobes = 2 * b if b % 2 == 0 else b
        # |r| peaks at θ = (k + offset)π/b with r = (−1)^k; a negative r points the opposite way (θ + π)
        offset = 0.5 if kind == "rose_sin" else 0.0
        angles = {round(((k + offset) * math.pi / b + math.pi * (k % 2)) % (2 * math.pi), 9) for k in range(2 * b)}
        on_axis = sum(1 for t in angles if abs(math.sin(2 * t)) < 1e-9)
        return (lobes, on_axis, "all")
    axis = "x" if kind == "lim_cos" else "y"
    direction = ("+" if b > 0 else "-") + axis
    lobes = 2 if abs(b) > a > 0 else 1
    return (lobes, lobes, direction)


def _r_values(opt, th):
    kind, a, b = opt
    if kind == "r2cos":
        v = b * math.cos(2 * th)
        return [math.sqrt(v), -math.sqrt(v)] if v > 1e-12 else []
    if kind == "r2sin":
        v = b * math.sin(2 * th)
        return [math.sqrt(v), -math.sqrt(v)] if v > 1e-12 else []
    if kind == "rose_sin":
        return [math.sin(b * th)]
    if kind == "rose_cos":
        return [math.cos(b * th)]
    return [a + b * (math.sin(th) if kind == "lim_sin" else math.cos(th))]


def signature_numeric(opt, n=7200):
    ths = [2 * math.pi * i / n for i in range(n)]
    runs, cur = [], []
    for th in ths:
        rs = [r for r in _r_values(opt, th) if abs(r) > 1e-9]
        if rs:
            cur.append((th, rs))
        elif cur:
            runs.append(cur)
            cur = []
    if cur:
        if runs and runs[0][0][0] == 0.0:
            runs[0] = cur + runs[0]
        else:
            runs.append(cur)
    tips, pts = set(), []
    for run in runs:
        for sign in (0, 1):
            best = None
            for th, rs in run:
                if sign < len(rs):
                    r = rs[sign]
                    if best is None or abs(r) > abs(best[1]):
                        best = (th, r)
            if best:
                th, r = best
                tips.add((round(r * math.cos(th), 3) + 0.0, round(r * math.sin(th), 3) + 0.0))
        for th, rs in run:
            pts += [(r * math.cos(th), r * math.sin(th)) for r in rs]
    on_axis = sum(1 for x, y in tips if abs(x) < 2e-3 or abs(y) < 2e-3)
    ext = {"+x": max(p[0] for p in pts), "-x": -min(p[0] for p in pts), "+y": max(p[1] for p in pts), "-y": -min(p[1] for p in pts)}
    top = max(ext.values())
    near = {k for k, v in ext.items() if v > top * (1 - 1e-3)}
    if len(near) == 4:
        direction = "all"
    elif near == {"+x", "-x"}:
        direction = "x-sym"
    elif near == {"+y", "-y"}:
        direction = "y-sym"
    else:
        direction = near.pop() if len(near) == 1 else "mixed"
    return (len(tips), on_axis, direction)


def matches(target, numeric=False):
    sig = signature_numeric if numeric else signature
    return tuple(k for k, opt in OPTIONS.items() if sig(opt) == tuple(target))
