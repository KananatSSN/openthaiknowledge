"""ข้อ 10 — both groups average 20, so the pooled variance is (30·36 + 20·196)/50 = 100 (σ = 10). Mok is at the 80th percentile
(z = 0.84, 28.4) and Day at the 30th (z = −0.52, 14.8): 13.6 apart.

The answer is the difference, from the printed table. ``solve`` pools the variances; ``check`` builds both groups and reads the
table."""

PARAMS = {'boys': (30, 20, 6), 'girls': (20, 14), 'mean': 20, 'above': 20, 'pct': 30}
ANSWER = 13.6
VARIANTS = [{'pct': 20}, {'girls': (20, 6)}, {'above': 21.2}]
TOL = 1e-9
NOTE = 'Variants use percentiles the printed table lists (0.200, 0.300, 0.579, 0.618, 0.788, 0.800).'


def solve(boys=(30, 20, 6), girls=(20, 14), mean=20, above=20, pct=30):
    import math
    table = {0.200: -0.84, 0.300: -0.52, 0.579: 0.20, 0.618: 0.30, 0.788: 0.80, 0.800: 0.84}
    nb, mb, sb = boys
    ng, sg = girls
    mg = (mean * (nb + ng) - mb * nb) / ng
    var = (nb * (sb * sb + (mb - mean) ** 2) + ng * (sg * sg + (mg - mean) ** 2)) / (nb + ng)
    sd = math.sqrt(var)
    z1, z2 = table[round(1 - above / 100, 3)], table[round(pct / 100, 3)]
    return round((z1 - z2) * sd, 6)


def check(boys=(30, 20, 6), girls=(20, 14), mean=20, above=20, pct=30):
    import math
    rows = ((-0.84, 0.200), (-0.52, 0.300), (0.20, 0.579), (0.30, 0.618), (0.80, 0.788), (0.84, 0.800))
    nb, mb, sb = boys
    ng, sg = girls
    mg = (mean * (nb + ng) - mb * nb) / ng
    data = [mb + sb] * (nb // 2) + [mb - sb] * (nb // 2) + [mg + sg] * (ng // 2) + [mg - sg] * (ng // 2)
    mu = sum(data) / len(data)
    sd = math.sqrt(sum((x - mu) ** 2 for x in data) / len(data))
    z = lambda area: next(z for z, a in rows if abs(a - area) < 1e-9)
    return round((z(1 - above / 100) - z(pct / 100)) * sd, 6)
