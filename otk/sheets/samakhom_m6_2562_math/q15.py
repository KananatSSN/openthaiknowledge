"""ข้อ 15 — (b − a)(c − a)(c − b) = 16 = 2·4·2, so b = a + 2 and c = a + 4: ac − b² = −4.

``v`` is the 16. ``check`` works the determinant out for all a, b, c up to 40."""
PARAMS = {'v': 16}
ANSWER = -4
VARIANTS = [{'v': 2}, {'v': 54}, {'v': 128}]


def solve(v):
    gaps = [(p, q) for p in range(1, v + 1) for q in range(1, v + 1) if p * q * (p + q) == v]
    assert len(gaps) == 1 and gaps[0][0] == gaps[0][1]    # with equal gaps the value does not depend on a
    return -gaps[0][0] ** 2


def check(v):
    out = set()
    for a in range(1, 41):
        for b in range(a + 1, 41):
            for c in range(b + 1, 41):
                if b * c * c - c * b * b - (a * c * c - c * a * a) + a * b * b - b * a * a == v:
                    out.add(a * c - b * b)
    return out.pop() if len(out) == 1 else None
