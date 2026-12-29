"""ข้อ 19 — 50 < 65; shop 1 has P₈₀ > Q₃ = 80, the greatest value of shop 2; the ranges between quartiles are 40 and 35: ก, ข.

``check`` builds 30-day data that fit both plots and measures them; m1 is the median of shop 1."""
PARAMS = {'m1': 50}
ANSWER = 'ก, ข'
VARIANTS = [{'m1': 70}]


def solve(m1=50):
    facts = (('ก', m1 < 65), ('ข', 80 >= 80), ('ค', 80 - 40 < 70 - 35))
    return ', '.join(k for k, ok in facts if ok)


def check(m1=50):
    def at(data, r):
        k = r * (len(data) + 1)
        i, part = k // 100, k % 100 / 100
        return data[i - 1] + part * (data[i] - data[i - 1])

    def build(low, q1, med, q3, high):
        # positions 7.75, 15.5, 23.25 of 30; a small step d keeps all values distinct
        d = 0.01
        points = {1: low, 7: q1 - 3 * d, 8: q1 + d, 15: med - d, 16: med + d, 23: q3 - d, 24: q3 + 3 * d, 30: high}
        keys = sorted(points)
        data = []
        for a, b in zip(keys, keys[1:]):
            data += [points[a] + (points[b] - points[a]) * t / (b - a) for t in range(b - a)]
        return data + [high]
    one, two = build(30, 40, m1, 80, 85), build(20, 35, 65, 70, 80)
    assert len(set(one)) == 30 and abs(at(one, 25) - 40) < 1e-9 and abs(at(one, 75) - 80) < 1e-9
    assert abs(at(two, 25) - 35) < 1e-9 and abs(at(two, 75) - 70) < 1e-9
    tests = {'ก': at(one, 50) < at(two, 50), 'ข': at(one, 80) > at(two, 80),
             'ค': at(one, 75) - at(one, 25) < at(two, 75) - at(two, 25)}
    return ', '.join(k for k, ok in tests.items() if ok)
