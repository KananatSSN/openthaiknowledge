"""ข้อ 29 — with the squares placed as the figure shows (X at the top-left corner, y downward), the line XY halves the total area only for
the largest square's side s = 4, so Y = (11, 6) and XY² = 121 + 36 = 157.

The answer is XY². ``solve`` bisects on s with half-plane clipping; ``check`` tries s on a fine grid and sums cell areas."""

PARAMS = {'layout': ((0, 0, 3), (3, -1, 4), (2, 3, 2), (4, 3, 3), (7, 6, 2))}
ANSWER = 157
VARIANTS = [{'layout': ((0, 0, 3), (3, -1, 3), (2, 3, 2), (4, 3, 3), (7, 6, 2))}, {'layout': ((0, 0, 5), (3, -1, 4), (2, 3, 2), (4, 3, 3), (7, 6, 2))}, {'layout': ((0, 0, 3), (3, -1, 4), (2, 3, 2), (4, 3, 4), (7, 6, 2))}]
TOL = 1e-2
NOTE = 'The positions of the squares are read from the figure as the transcript gives them.'


def solve(layout=((0, 0, 3), (3, -1, 4), (2, 3, 2), (4, 3, 3), (7, 6, 2))):
    def clip(poly, a, b):
        out = []
        for i in range(len(poly)):
            P, Q = poly[i], poly[(i + 1) % len(poly)]
            fp, fq = a * P[0] + b * P[1], a * Q[0] + b * Q[1]
            if fp >= 0:
                out.append(P)
            if fp * fq < 0:
                t = fp / (fp - fq)
                out.append((P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1])))
        return out
    area = lambda P: abs(sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P)))) / 2 if len(P) > 2 else 0.0
    sq = lambda x, y, s: [(x, y), (x + s, y), (x + s, y + s), (x, y + s)]
    def diff(s):
        S = [sq(*t) for t in layout] + [sq(7, 6 - s, s)]
        Yx, Yy = 7 + s, 6.0
        return sum(area(clip(p, Yy, -Yx)) - area(clip(p, -Yy, Yx)) for p in S)
    lo, hi = 2.01, 20.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if diff(lo) * diff(m) > 0 else (lo, m)
    v = (7 + lo) ** 2 + 36
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(layout=((0, 0, 3), (3, -1, 4), (2, 3, 2), (4, 3, 3), (7, 6, 2))):
    def diff(s):
        # cell sampling: every square split into small cells, each counted by the side of its centre
        tot = 0.0
        n = 40
        for x0, y0, side in list(layout) + [(7, 6 - s, s)]:
            h = side / n
            for i in range(n):
                for j in range(n):
                    x, y = x0 + (i + 0.5) * h, y0 + (j + 0.5) * h
                    tot += h * h if y * (7 + s) - x * 6 > 0 else -h * h
        return tot
    best = min((abs(diff(s / 100)), s / 100) for s in range(201, 1000))
    s = best[1]
    v = (7 + s) ** 2 + 36
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
