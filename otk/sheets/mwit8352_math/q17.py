"""ข้อ 17 — A(u, v), B(v, u), C(−v, u), D(−v, −u), E(v, −u): the pentagon is the 2v × 2u rectangle BCDE plus triangle EAB, area
4uv + u(u − v) = u(u + 3v) = 403 = 13·31, so u = 13, v = 6 and u + v = 19.

The answer is u + v. ``solve`` factors the area; ``check`` tries whole 0 < v < u with the shoelace formula.
"""

PARAMS = {"S": 403}
ANSWER = 19
VARIANTS = [{"S": 28}, {"S": 160}, {"S": 88}]


def solve(S=403):
    hits = [u + (S // u - u) // 3 for u in range(1, S + 1) if S % u == 0 and (S // u - u) % 3 == 0 and 0 < (S // u - u) // 3 < u]
    return hits[0] if len(hits) == 1 else None


def check(S=403):
    hits = []
    for u in range(1, S + 1):
        for v in range(1, u):
            P = [(u, v), (v, u), (-v, u), (-v, -u), (v, -u)]
            area = abs(sum(P[i][0] * P[(i + 1) % 5][1] - P[(i + 1) % 5][0] * P[i][1] for i in range(5))) / 2
            if area == S:
                hits.append(u + v)
    return hits[0] if len(hits) == 1 else None
