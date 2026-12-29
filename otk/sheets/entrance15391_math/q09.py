"""ข้อ 9 — aₙ = (1 − 1/2ⁿ)² + 9 → 10.

``check`` multiplies zₙ by its conjugate for a large n."""
PARAMS = {'c': 3}                               # the imaginary part
ANSWER = 10
VARIANTS = [{'c': 2}]


def solve(c=3):
    return 1 + c * c


def check(c=3):
    z = complex(1 - 0.5 ** 60, -c)
    return (z * z.conjugate()).real
