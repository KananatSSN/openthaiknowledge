"""ข้อ 14 — on the map: depot → Fasai 3.6, down 1.8 to the corner, 3 to Namnao, round the left (4.4 + 4.2 + 2) to school,
round the right (5.4 + 4.2) to the corner, back 1.8 + 3.6: 34 cm = 68 km, 4 litres.

The answer is the litres. Map lengths are in millimetres. ``check`` runs Dijkstra on the road graph."""

from fractions import Fraction

PARAMS = {'depot': 36, 'drop': 18, 'w': 74, 'h': 42, 'nam': 30, 'school': 20, 'km_per_cm': 2, 'kmpl': 17}
ANSWER = 4
VARIANTS = [{'kmpl': 34}, {'km_per_cm': 1, 'kmpl': 17}, {'depot': 61, 'kmpl': 18}]


def solve(depot=36, drop=18, w=74, h=42, nam=30, school=20, km_per_cm=2, kmpl=17):
    to_nam = depot + drop + nam
    nam_school = min((w - nam) + h + school, nam + h + (w - school))
    school_back = min((w - school) + h, school + h + w) + drop + depot
    cm = Fraction(to_nam + nam_school + school_back, 10)
    v = cm * km_per_cm / kmpl
    return int(v) if v.denominator == 1 else float(v)


def check(depot=36, drop=18, w=74, h=42, nam=30, school=20, km_per_cm=2, kmpl=17):
    import heapq
    # rectangle corners TL(0,h) TR(w,h) BL(0,0) BR(w,0); Namnao on the top at x = w − nam; school on the bottom at x = school
    nodes = {"TL": (0, h), "TR": (w, h), "BL": (0, 0), "BR": (w, 0), "N": (w - nam, h), "S": (school, 0)}
    edges = [("TL", "N"), ("N", "TR"), ("TR", "BR"), ("BL", "S"), ("S", "BR"), ("TL", "BL")]
    G = {k: [] for k in nodes}
    for a, b in edges:
        d = abs(nodes[a][0] - nodes[b][0]) + abs(nodes[a][1] - nodes[b][1])
        G[a].append((b, d))
        G[b].append((a, d))
    G["TR"].append(("F", drop))
    G["F"] = [("TR", drop), ("D", depot)]
    G["D"] = [("F", depot)]

    def dist(a, b):
        best = {a: 0}
        pq = [(0, a)]
        while pq:
            d, u = heapq.heappop(pq)
            if u == b:
                return d
            for v, w_ in G[u]:
                if d + w_ < best.get(v, 10 ** 9):
                    best[v] = d + w_
                    heapq.heappush(pq, (d + w_, v))
        return None

    mm = dist("D", "F") + dist("F", "N") + dist("N", "S") + dist("S", "D")
    v = Fraction(mm, 10) * km_per_cm / kmpl
    return int(v) if v.denominator == 1 else float(v)
