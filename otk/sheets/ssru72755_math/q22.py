"""ข้อ 6.1 — in Z₅[x], (x − 1)(x + 2) + (x + a)(x + 1) + (x + b)(x + 2) = 3x² + (a + b + 4)x + (a + 2b − 2) must equal 3x² + c₁x + c₀
((c₁, c₀) = (3, 2)): a + b = 4, a + 2b = 4, so b = 0, a = 4.

The answer is (a, b). ``solve`` solves the linear system mod 5; ``check`` tries every a, b by multiplying out.
"""

PARAMS = {"c": (3, 2)}
ANSWER = (4, 0)
VARIANTS = [{"c": (0, 0)}, {"c": (4, 1)}, {"c": (1, 3)}]


def solve(c=(3, 2)):
    c1, c0 = c
    b = (c0 + 2 - (c1 - 4)) % 5
    return ((c1 - 4 - b) % 5, b)


def check(c=(3, 2)):
    def mul(f, g):
        out = [0] * (len(f) + len(g) - 1)
        for i, u in enumerate(f):
            for j, v in enumerate(g):
                out[i + j] = (out[i + j] + u * v) % 5
        return out

    found = []
    for a in range(5):
        for b in range(5):
            s = [sum(t) % 5 for t in zip(mul([-1, 1], [2, 1]), mul([a, 1], [1, 1]), mul([b, 1], [2, 1]))]
            if s == [c[1] % 5, c[0] % 5, 3]:
                found.append((a, b))
    return found[0] if len(found) == 1 else None
