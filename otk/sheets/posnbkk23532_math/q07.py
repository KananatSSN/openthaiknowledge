"""ข้อ 7 — with A = (0, 0), B = (4, 0) and C = (4, c), E lies on y = x; ∠AEC = 100°, so ED makes 55° with EC and △CDE has angles 80°, 55°, 45°.
The pentagon's area comes to 8 = AB²/2 for every c below 4.

The answer is the area for AB = L and BC = c. ``solve`` returns L²/2; ``check`` builds the points and uses the shoelace formula."""

PARAMS = {'L': 4.0, 'c': 2.0}
ANSWER = 8
VARIANTS = [{'c': 1.0}, {'c': 3.0}, {'L': 6.0, 'c': 2.5}]
TOL = 1e-9
NOTE = 'Read from the figure: ∠A = 45°, ∠B = 90°, ∠BCE = 125°, ∠ECD = 80° and ED at 25° to AE produced.'


def solve(L=4.0, c=2.0):
    v = L * L / 2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(L=4.0, c=2.0):
    import math
    A, B, C = (0.0, 0.0), (L, 0.0), (L, c)
    th = math.radians(-90 - 125)
    d = (math.cos(th), math.sin(th))
    t = (C[1] - C[0]) / (d[0] - d[1])
    E = (C[0] + t * d[0], C[1] + t * d[1])
    ce = math.atan2(E[1] - C[1], E[0] - C[0])
    ec = math.atan2(C[1] - E[1], C[0] - E[0])
    cd = ce - math.radians(80)
    ed = ec + math.radians(55)
    a1, a2 = (math.cos(cd), math.sin(cd)), (math.cos(ed), math.sin(ed))
    den = a1[0] * a2[1] - a1[1] * a2[0]
    u = ((E[0] - C[0]) * a2[1] - (E[1] - C[1]) * a2[0]) / den
    D = (C[0] + u * a1[0], C[1] + u * a1[1])
    ext = (E[0] / math.hypot(*E), E[1] / math.hypot(*E))
    edv = (D[0] - E[0], D[1] - E[1])
    assert abs(math.degrees(math.acos((ext[0] * edv[0] + ext[1] * edv[1]) / math.hypot(*edv))) - 25) < 1e-9
    P = [A, B, C, D, E]
    v = abs(sum(P[i][0] * P[(i + 1) % 5][1] - P[(i + 1) % 5][0] * P[i][1] for i in range(5))) / 2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
