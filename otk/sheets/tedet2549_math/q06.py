"""ข้อ 6 — 159 = 3 · 48 + 15, 48 = 3 · 15 + 3 and 15 = 5 · 3. The answer is the option number.

``check`` cuts the squares off one by one; o lists the options."""
PARAMS = {'o': ((3, 3, 3), (1, 2, 3), (3, 3, 5), (3, 3, 1, 4), (3, 2, 1, 5))}
ANSWER = 3
VARIANTS = [{'o': ((3, 3, 5), (1, 2, 3), (3, 3, 3), (3, 3, 1, 4), (3, 2, 1, 5))}]


def solve(o=((3, 3, 3), (1, 2, 3), (3, 3, 5), (3, 3, 1, 4), (3, 2, 1, 5))):
    a, b, out = 159, 48, []
    while b:
        out.append(a // b)
        a, b = b, a % b
    return o.index(tuple(out)) + 1


def check(o=((3, 3, 3), (1, 2, 3), (3, 3, 5), (3, 3, 1, 4), (3, 2, 1, 5))):
    sides, w, h = {}, 159, 48
    while w and h:
        s = min(w, h)
        sides[s] = sides.get(s, 0) + 1
        w, h = (w - s, h) if w >= h else (w, h - s)
    return next(k for k, v in enumerate(o, 1) if v == tuple(sides.values()))

