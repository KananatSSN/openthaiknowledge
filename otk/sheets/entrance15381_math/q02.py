"""ข้อ 2 — the roots are 1 and 2, so b = −9 and c = 6.

``check`` tries whole b and c."""
PARAMS = {'gap': 1, 'prod': 2}
ANSWER = 3
VARIANTS = [{'prod': 12}, {'gap': 2, 'prod': 8}]


def solve(gap=1, prod=2):
    total = (gap * gap + 4 * prod) ** 0.5
    return abs(3 * prod - 3 * total)


def check(gap=1, prod=2):
    found = set()
    for r in range(1, 60):
        s = r + gap
        for c in range(1, 100):
            b = -3 * (r + s)
            if 3 * r * r + b * r + c == 0 == 3 * s * s + b * s + c and r * s == prod:
                found.add(abs(b + c))
    out, = found
    return out
