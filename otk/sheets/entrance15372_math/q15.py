"""ข้อ 15 — z = −3/2 − i/2, z − z̄ = −i and (−i)¹⁵ = i, so the real part is ½.

``check`` tries halves for z and multiplies out."""
PARAMS = {'n': 15}
ANSWER = 0.5
VARIANTS = [{'n': 14}, {'n': 13}]


def solve(n=15):
    # z · (−i)ⁿ with z = −3/2 − i/2
    return (-1.5, -0.5, 1.5, 0.5)[n % 4]


def check(n=15):
    z, = [complex(a / 2, b / 2) for a in range(-20, 21) for b in range(-20, 21)
          if abs((1 + 1j) * (complex(a / 2, b / 2) + 1).conjugate() + 1) < 1e-9]
    p = z
    for _ in range(n):
        p *= z - z.conjugate()
    return p.real
