"""ข้อ 24 — (1 − z₁)(1 − z₂)(1 − z₃) = 0 under the two conditions, so one of them is 1; ก holds in each case, and in ข z₃ = 1 gives |1 + i||1 − i| = 2.

``check`` tries number triples that satisfy both conditions."""
PARAMS = {'stated': 4}
ANSWER = 'ก'
VARIANTS = [{'stated': 2}]


def solve(stated=4):
    return 'ก, ข' if abs(abs(1 + 1j) * abs(1 - 1j) - stated) < 1e-9 else 'ก'


def check(stated=4):
    first = second = True
    for w in (2 + 1j, -0.5j, 3 - 2j, -1 + 0.1j):
        for z in ((1, w, 1 / w), (w, 1, 1 / w), (w, 1 / w, 1)):
            assert abs(z[0] * z[1] * z[2] - 1) < 1e-12 and abs(sum(z) - sum(1 / t for t in z)) < 1e-12
            first &= abs((1 - z[0]) * (1 - z[1]) - (1 - 1 / z[0]) * (1 - 1 / z[1])) < 1e-9
            if abs(z[0] - 1) > 1e-9 and abs(z[1] - 1) > 1e-9:
                second &= abs(abs(z[2] + 1j) * abs(z[2] - 1j) - stated) < 1e-9
    return ', '.join(n for n, t in (('ก', first), ('ข', second)) if t) or 'ไม่มี'
