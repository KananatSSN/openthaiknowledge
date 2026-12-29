"""ข้อ 35 — A − B, B − C and C − A do not overlap and cover the union apart from A ∩ B ∩ C: 800 − 20 − 700 = 80.

``check`` counts on a made-up list of students."""

PARAMS = {'n': 800, 'gaps': (230, 270, 200), 'none': 20}
ANSWER = 80
VARIANTS = [{'none': 50}, {'gaps': (200, 250, 150)}, {'n': 600, 'gaps': (100, 200, 150)}]


def solve(n=800, gaps=(230, 270, 200), none=20):
    return n - none - sum(gaps)


def check(n=800, gaps=(230, 270, 200), none=20):
    ab, bc, ca = gaps
    # split each difference into its two regions in some way, then look for the size of the middle
    regions = {'A': ab // 2, 'AC': ab - ab // 2, 'B': bc // 3, 'AB': bc - bc // 3, 'C': ca // 4, 'BC': ca - ca // 4}
    for x in range(n + 1):
        r = {**regions, 'ABC': x}
        size = {k: sum(v for name, v in r.items() if k in name) for k in 'ABC'}
        union = sum(size.values()) - sum(sum(v for name, v in r.items() if p in name and q in name)
                                         for p, q in ('AB', 'BC', 'AC')) + x
        if union + none == n:
            return x
