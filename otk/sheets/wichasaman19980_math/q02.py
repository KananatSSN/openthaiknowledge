"""ข้อ 2 — Over U = {2, 3, 4}: ก is true at x = 2, ข is true → false, ค is true at x = 3 (false → false).

The answer lists the true statements. ``check`` rewrites each connective."""

PARAMS = {'U': (2, 3, 4)}
ANSWER = 'ก, ค'
VARIANTS = [{'U': (2,)}, {'U': (0, 5)}, {'U': (3, 4, 5)}]


def solve(U=(2, 3, 4)):
    truth = {
        'ก': any((x + 1 <= 5) == (2 * x > 1) for x in U),
        'ข': (not all(x * x > 1 for x in U)) or any(x - 3 > 1 for x in U),
        'ค': any((x + 2 != x * x) or (x * x < 0) for x in U),
    }
    return ', '.join(k for k, v in truth.items() if v)


def check(U=(2, 3, 4)):
    # ก: 1/2 < x ≤ 4 (both true) — both false needs x > 4 and x ≤ 1/2, impossible.
    # ข: fails only when every |x| > 1 and no x > 4.  ค: x² < 0 never holds, so x ∉ {−1, 2}.
    out = []
    if [x for x in U if 0.5 < x <= 4]:
        out.append('ก')
    if min(abs(x) for x in U) <= 1 or max(U) > 4:
        out.append('ข')
    if set(U) - {-1, 2}:
        out.append('ค')
    return ', '.join(out)
