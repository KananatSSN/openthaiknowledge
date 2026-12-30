"""ข้อ 27 — Sides 1, √2, 2, √5, √8, √10 and √18.

``check`` looks for the squares by their diagonals; r is the number of rows above the middle."""
from itertools import combinations

PARAMS = {'r': 3}
ANSWER = 7
VARIANTS = [{'r': 2}]


def solve(r=3):
    dots = {(x, y) for x in range(-r, r + 1) for y in range(-r, r + 1) if abs(x) + abs(y) <= r}
    sizes = set()
    for x, y in dots:
        for a in range(2 * r + 1):
            for b in range(2 * r + 1):
                if a + b > 0 and {(x + a, y + b), (x + a - b, y + b + a), (x - b, y + a)} <= dots:
                    sizes.add(a * a + b * b)
    return len(sizes)


def check(r=3):
    dots = [complex(x, y) for x in range(-r, r + 1) for y in range(abs(x) - r, r - abs(x) + 1)]
    sizes = set()
    for p, q in combinations(dots, 2):
        middle, half = (p + q) / 2, (p - q) / 2
        if middle + 1j * half in dots and middle - 1j * half in dots:
            sizes.add(abs(half) ** 2)
    return len({round(2 * s) for s in sizes})

