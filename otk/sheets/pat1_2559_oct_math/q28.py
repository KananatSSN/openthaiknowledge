"""ข้อ 28 — bₙ = a₁ + (a₁ + … + aₙ₋₁). So b₄ = 4a₁ + 3d = 3a₁ + a₄, b₁ + b₂ + b₃ = 5a₁ + a₂, and b₆₀ = a₁ + 59a₃₀.
All three hold.

p and q are the 3 and 5 in ก and ข; ``mid`` is the index 30 in ค. ``solve`` compares coefficients of a₁ and d;
``check`` runs the recursion on several sequences."""
PARAMS = {'p': 3, 'q': 5, 'mid': 30}
ANSWER = 'กขค'
VARIANTS = [{'mid': 29}, {'p': 2}, {'q': 4, 'mid': 31}]


def solve(p, q, mid):
    first = (4, 3) == (p + 1, 3)
    second = (6, 1) == (q + 1, 1)
    third = (60, 59 * 58 // 2) == (60, 59 * (mid - 1))
    return ''.join(n for n, t in zip('กขค', (first, second, third)) if t) or 'ไม่มี'


def check(p, q, mid):
    ok = [True] * 3
    for a1, d in ((1, 0), (0, 1), (3, -2), (7, 5)):
        a = [None] + [a1 + k * d for k in range(59)]
        b = [None, a1]
        for n in range(2, 61):
            b.append(b[n - 1] + a[n - 1])
        ok[0] &= b[4] == p * a[1] + a[4]
        ok[1] &= b[1] + b[2] + b[3] == q * a[1] + a[2]
        ok[2] &= b[60] == a[1] + 59 * a[mid]
    return ''.join(n for n, t in zip('กขค', ok) if t) or 'ไม่มี'
