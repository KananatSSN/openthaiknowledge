"""ข้อ 13 — A = 7² = 49 (perimeter 28), B = 5 × 12 = 60, C = 8 × 6 / 2 = 24: B > A > C (option 2).

The answer is the order, largest first. ``check`` counts unit squares (half-squares for the kite)."""

PARAMS = {'perim': 28, 'rect': (5, 12), 'diag': (8, 6)}
ANSWER = "BAC"
VARIANTS = [{'perim': 40}, {'diag': (20, 12)}, {'rect': (3, 4)}]


def solve(perim=28, rect=(5, 12), diag=(8, 6)):
    v = {"A": (perim / 4) ** 2, "B": rect[0] * rect[1], "C": diag[0] * diag[1] / 2}
    return "".join(sorted(v, key=v.get, reverse=True))


def check(perim=28, rect=(5, 12), diag=(8, 6)):
    s = perim // 4
    v = {"A": sum(1 for _ in range(s) for _ in range(s)), "B": sum(1 for _ in range(rect[0]) for _ in range(rect[1])),
         "C": sum(1 for _ in range(diag[0]) for _ in range(diag[1])) / 2}
    return "".join(sorted(v, key=v.get, reverse=True))
