"""Sets built for the วิชาสามัญ คณิตศาสตร์ papers, checked by routes the generators do not use.

The magic square is re-solved as a linear system in SymPy (eight line sums, the
shown cells fixed); the HCF/LCM pairs are found by brute force over every pair;
the m that make n/(n − m) whole come from SymPy's divisor list.
The source exams' answers are pinned.
"""

from __future__ import annotations

import math
import random
import re
from fractions import Fraction

import pytest

from otk.core import REGISTRY, generate
from otk.sets.math.m1 import integers as mi
from otk.sets.math.p6 import gcd_and_lcm as gl

sympy = pytest.importorskip("sympy")

KEYS = ("math.magic_square_m1", "math.gcd_lcm_pair_p6", "math.divisor_quotient_p6")


def sympy_magic(known: dict[tuple[int, int], Fraction]) -> tuple[Fraction, Fraction]:
    """(centre, line sum) of the 3 × 3 magic square with the given cells, by linear algebra."""
    cells = {(r, c): sympy.Symbol(f"c{r}{c}") for r in range(3) for c in range(3)}
    s = sympy.Symbol("s")
    lines = [[(r, c) for c in range(3)] for r in range(3)] + [[(r, c) for r in range(3)] for c in range(3)]
    lines += [[(0, 0), (1, 1), (2, 2)], [(0, 2), (1, 1), (2, 0)]]
    eqs = [sum(cells[p] for p in line) - s for line in lines]
    eqs += [cells[p] - sympy.Rational(v.numerator, v.denominator) for p, v in known.items()]
    sol = sympy.solve(eqs, list(cells.values()) + [s], dict=True)
    assert len(sol) == 1 and s in sol[0] and cells[(1, 1)] in sol[0], sol   # determined
    return Fraction(str(sol[0][cells[(1, 1)]])), Fraction(str(sol[0][s]))


def brute_pairs(g: int, lcm: int):
    return [(a, b) for a in range(1, lcm + 1) for b in range(a + 1, lcm + 1)
            if math.gcd(a, b) == g and math.lcm(a, b) == lcm]


def test_exam_answers():
    # วิชาสามัญ คณิตศาสตร์ 2 (มี.ค. 2563/18): the fifteenths square, centre 1/3.
    grid = [[Fraction(n, 15) for n in row] for row in ((2, 7, 6), (9, 5, 1), (4, 3, 8))]
    assert mi.magic_centre(grid) == Fraction(1, 3)
    # วิชาสามัญ คณิตศาสตร์ 1 (มี.ค. 2563/2) and /13.
    assert gl.pairs_with_digits(50, 600, 3) == [(150, 200)]
    assert gl.lcm_from_product_and_gap(3 * 2 ** 7, 5 * 2 ** 3) == [48]
    # วิชาสามัญ คณิตศาสตร์ 1 (ธ.ค. 2559/28): n = 2¹⁰⁰, so n − m = 2ᵏ (k < 100).
    n = 2 ** 100
    assert sum(n - d for d in sympy.divisors(n) if d < n) == 99 * 2 ** 100 + 1
    assert all(gl.quotient_makers(2 ** e) == [2 ** e - 2 ** k for k in range(e)] for e in range(1, 12))


@pytest.mark.parametrize("turn", range(8))
def test_magic_formulas_match_sympy(turn):
    rng = random.Random(turn)
    first, step = Fraction(rng.randint(-9, 9), rng.choice((1, 6, 15))), Fraction(rng.randint(1, 4), 5)
    grid = mi.magic_grid(first, step, turn)
    outer = {(r, c): grid[r][c] for r in range(3) for c in range(3) if (r, c) != (1, 1)}
    centre, total = sympy_magic(outer)
    assert mi.magic_centre(grid) == centre
    corners = {p: grid[p[0]][p[1]] for p in ((0, 0), (0, 2), (2, 0), (2, 2))}
    assert mi.magic_sum_from_corners(grid[0][0], grid[2][2]) == sympy_magic(corners)[1] == total


@pytest.mark.parametrize("g,lcm,digits", random.Random(7).sample(gl._PAIR_DIGITS, 25))
def test_pair_digits_match_brute_force(g, lcm, digits):
    lo, hi = 10 ** (digits - 1), 10 ** digits
    brute = [p for p in brute_pairs(g, lcm) if lo <= p[0] < hi and lo <= p[1] < hi]
    assert gl.pairs_with_digits(g, lcm, digits) == brute and len(brute) == 1


@pytest.mark.parametrize("product,gap", random.Random(8).sample(gl._PRODUCT_GAP, 25))
def test_product_gap_matches_brute_force(product, gap):
    found = {math.lcm(a, product // a) for a in range(1, product + 1) if product % a == 0
             and math.lcm(a, product // a) - math.gcd(a, product // a) == gap}
    assert gl.lcm_from_product_and_gap(product, gap) == sorted(found) and len(found) == 1


def _tex_value(tex: str) -> Fraction:
    m = re.fullmatch(r"(-?)\\frac\{(\d+)\}\{(\d+)\}", tex)
    return Fraction(int(m[2]), int(m[3])) * (-1 if m[1] else 1) if m else Fraction(tex)


@pytest.mark.parametrize("seed", range(40))
def test_generated_magic_squares_re_derived(seed):
    q = generate("math.magic_square_m1", random.Random(seed))
    tex = q.stem[1].tex
    body = tex.split(r"\hline", 1)[1].rsplit(r"\\ \hline \end{array}", 1)[0]
    rows = [r.strip().split(" & ") for r in body.split(r"\\ \hline")]
    known = {(r, c): _tex_value(v.strip()) for r, row in enumerate(rows) for c, v in enumerate(row)
             if v.strip() not in ("a", r"\phantom{0}")}
    centre, total = sympy_magic(known)
    want = centre if len(known) == 8 else total
    assert _tex_value(q.choices[q.answer].content[0].tex) == want


@pytest.mark.parametrize("seed", range(40))
def test_generated_pairs_re_derived(seed):
    q = generate("math.gcd_lcm_pair_p6", random.Random(seed))
    stem = q.stem[0].text
    nums = [int(n) for n in re.findall(r"\d+", stem)]
    if "หลัก" in stem:
        digits, g, lcm = nums[0], nums[1], nums[2]
        lo, hi = 10 ** (digits - 1), 10 ** digits
        (a, b), = [p for p in brute_pairs(g, lcm) if lo <= p[0] < hi and lo <= p[1] < hi]
        want = a + b
    else:
        product, gap = nums[0], nums[1]
        (want,) = {math.lcm(a, product // a) for a in range(1, product + 1) if product % a == 0
                   and math.lcm(a, product // a) - math.gcd(a, product // a) == gap}
    assert int(q.choices[q.answer].content[0].tex) == want


@pytest.mark.parametrize("seed", range(40))
def test_generated_quotients_re_derived(seed):
    q = generate("math.divisor_quotient_p6", random.Random(seed))
    stem = q.stem[0].text
    n = int(re.findall(r"\d+", stem)[0])
    ms = [n - d for d in sympy.divisors(n) if d < n]
    assert ms and all(n % (n - m) == 0 for m in ms)
    want = sum(ms) if "ผลบวก" in stem else len(ms)
    assert int(q.choices[q.answer].content[0].tex) == want


@pytest.mark.parametrize("key", KEYS)
def test_choice_count(key):
    for seed in range(60):
        q = generate(key, random.Random(seed))
        assert len(q.choices) == REGISTRY[key].max_choices
