"""ข้อ 28 — The line passes through the centres (1.5, 1.5) and (4, 1): x + 5y = 9. The answer is the option number.

``check`` turns the sides by 90° to find the corners; e is the 4 of E."""
PARAMS = {'e': 4}
ANSWER = 2
VARIANTS = [{'e': 5}]


def solve(e=4):
    lines = ((1, 4, 8), (1, 5, 9), (1, 6, 7), (2, 6, 9), (2, 7, 7))
    mid = ((1.5, 1.5), ((3 + e + 1) / 2, (1 + e - 3) / 2))
    ok = [k for k, (a, b, c) in enumerate(lines, 1) if all(a * x + b * y == c for x, y in mid)]
    return ok[0] if len(ok) == 1 else None


def check(e=4):
    A, D, E = 1 + 0j, 2j, e + 0j
    B = A + (D - A) / 1j
    F = E + (E - B) * 1j
    m1, m2 = (B + D) / 2, (B + F) / 2
    lines = ((1, 4, 8), (1, 5, 9), (1, 6, 7), (2, 6, 9), (2, 7, 7))
    ok = [k for k, (a, b, c) in enumerate(lines, 1) if all(abs(a * m.real + b * m.imag - c) < 1e-9 for m in (m1, m2))]
    return ok[0] if len(ok) == 1 else None

