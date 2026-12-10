"""ข้อ 1.15 — the 10 × 10 grid has 57 shaded squares: 57%.

The answer is the percentage. ``rows`` are the grid as read from the picture. ``check`` counts unshaded squares instead."""

from fractions import Fraction

PARAMS = {'rows': ('####..####', '#.##..#.##', '####..####', '...#.#####', '....#.....', '...#.#....', '###.#.....', '####..####', '#.##..#.##', '####..####')}
ANSWER = 57
VARIANTS = [{'rows': ('####..####', '#.##..#.##', '####..####', '...#.#####', '....#.....')}, {'rows': ('...#.#....', '###.#.....', '####..####', '#.##..#.##', '####..####')}, {'rows': ('####..####', '####..####', '....#.....', '###.#.....', '#.##..#.##')}]


def solve(rows=('####..####', '#.##..#.##', '####..####', '...#.#####', '....#.....', '...#.#....', '###.#.....', '####..####', '#.##..#.##', '####..####')):
    shaded = sum(r.count("#") for r in rows)
    v = Fraction(100 * shaded, sum(len(r) for r in rows))
    return int(v) if v.denominator == 1 else float(v)


def check(rows=('####..####', '#.##..#.##', '####..####', '...#.#####', '....#.....', '...#.#....', '###.#.....', '####..####', '#.##..#.##', '####..####')):
    total = len(rows) * len(rows[0])
    v = 100 - 100 * sum(r.count(".") for r in rows) / total
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
