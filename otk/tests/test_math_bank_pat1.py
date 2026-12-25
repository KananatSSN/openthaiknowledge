"""Sets built for the PAT 1 papers, checked by routes the generators do not use.

Linear programming is re-solved by scanning a fine grid of the region; the price
stories by brute force over every pair of counts; the adjugate through SymPy; the rows of
beads and the digit conditions by listing every row; squares adding to 0 by scanning whole numbers;
roots and sin x cos x by floating-point values of the printed expressions;
integer triples and remainder conditions by trying every whole number;
powers equal to 1 by exact powers at every third of a whole number.
Each drawn question is re-derived from the numbers printed in its own stem.
The source exams' answers are pinned.
"""

from __future__ import annotations

import math
import random
import re
from fractions import Fraction
from itertools import permutations, product

import pytest

from otk.core import REGISTRY, generate
from otk.sets.math.m1 import prime_factorisation as pf
from otk.sets.math.m4 import basic_counting_principles as bc
from otk.sets.math.m4 import equations_of_lines as el
from otk.sets.math.m4 import exponential as ex
from otk.sets.math.m5 import matrices as mx
from otk.sets.math.m5 import radicals_and_exponents as rx

sympy = pytest.importorskip("sympy")

KEYS = ("math.linear_programming_m4", "math.linear_solution_count_m4", "math.adjugate_m5",
        "math.adjacent_colour_rows_m4", "math.digit_condition_numbers_m4", "math.squares_sum_zero_m4",
        "math.compare_roots_m5", "math.sin_cos_product_m5",
        "math.integer_triples_count_m4", "math.remainder_conditions_m1",
        "math.power_equals_one_m4")


def thirds() -> list[Fraction]:
    return [Fraction(k, 3) for k in range(-90, 91)]


def is_one(base: Fraction, power: Fraction) -> bool:
    """base^power = 1 for real numbers; a negative base needs a whole exponent and 0⁰ has no value."""
    if base == 0:
        return False
    if power.denominator == 1:
        return base ** int(power) == 1
    return base > 0 and base == 1


def brute_pairs(a: int, b: int, c: int) -> list[tuple[int, int]]:
    return [(x, y) for x in range(1, c + 1) for y in range(1, c // b + 1) if a * x + b * y == c]


def scan_best(p: int, q: int, rows, sense: str) -> Fraction:
    """Best P over the quarter-unit grid of the region (its corners are whole numbers)."""
    top = 4 * max(max(Fraction(c, a), Fraction(c, b)) for a, b, c in rows)
    ok = (lambda v, c: v <= 4 * c) if sense == "max" else (lambda v, c: v >= 4 * c)
    values = [p * x + q * y for x in range(int(top) + 5) for y in range(int(top) + 5)
              if all(ok(a * x + b * y, c) for a, b, c in rows)]
    return Fraction(max(values) if sense == "max" else min(values), 4)


def test_exam_answers():
    # PAT 1 (มี.ค. 2560/32): 2 red, 2 green, 3 white with no two neighbours alike.
    assert bc.rows_no_neighbours_alike((2, 2, 3)) == 38
    # PAT 1 (ต.ค. 2558/38): five digits from 1, 2, 3 with a 1, a 2 and at most two 3s.
    assert bc.digit_rows_within(5, ((1, 5), (1, 5), (0, 2))) == 160
    # PAT 1 (มี.ค. 2556/25): √(7∛5) > √(5∛7) > ∛(7√5) > ∛(5√7).
    sixth = [rx._nested_root(*f)[1] for f in ((2, 3, 7, 5), (2, 3, 5, 7), (3, 2, 7, 5), (3, 2, 5, 7))]
    assert sixth == sorted(sixth, reverse=True) == [1715, 875, 245, 175]
    # PAT 1 (ธ.ค. 2554/24): a = 10b and a + 2b + 3c ≤ 50, the same as a' = 11b and a' + b + 3c ≤ 50.
    assert bc.triples_tied(11, 3, 50) == 24
    # PAT 1 (มี.ค. 2555/41): 2a + (b + c + d) = 4 without negatives; d = 0 to 4 leaves 2a + b + c = 4 − d.
    assert sum(bc.triples_weighted(2, 4 - d, 0) for d in range(5)) == 22
    # PAT 1 (มี.ค. 2555/47): 1059, 1417 and 2312 leave 164 when divided by 179.
    assert pf.largest_equal_remainder((1059, 1417, 2312)) == (179, 164)
    # PAT 1 (ต.ค. 2553/29): the whole solutions of (3x² − 11x + 7)^(3x² + 4x + 1) = 1 are 3, −1 and 1; ⅔ and −⅓ also fit.
    assert [x for x in thirds() if is_one(3 * x * x - 11 * x + 7, 3 * x * x + 4 * x + 1)] == [
        -1, Fraction(-1, 3), Fraction(2, 3), 1, 3]
    # The same kind of base in the set's own form: (x − 1)(x − 4) + 1 is −1 at 2 and 3.
    assert ex.power_one_solutions(-5, 5, (1, -7)) == [1, 3, 4, 7]
    # PAT 1 (ก.พ. 2562/13): 5x + 7y = 287 has 8 solutions, 43 to 57 sweets.
    sols = bc.positive_solutions(5, 7, 287)
    assert sorted(sols) == sorted(brute_pairs(5, 7, 287)) and len(sols) == 8
    assert (min(map(sum, sols)), max(map(sum, sols))) == (43, 57)
    # PAT 1 (ก.พ. 2561/12): P ties at two corners of x + 2y = 12 exactly when b = 2a.
    rows = ((1, 2, 12), (-1, -1, -6), (-1, 2, 0))
    top = [(x, y) for x, y in el.lp_corners(rows, "max") if x + 2 * y == 12]
    assert top == [(6, 3), (12, 0)] and 6 + 3 * 2 == 12
    # PAT 1 (ก.พ. 2562/29): a = 2, b = 3 gives greatest 15 and least 10.5.
    values = [2 * x + 3 * y for x, y in el.lp_corners(((1, 3, 12), (-1, -1, -4), (1, -3, -6)), "max")]
    assert (max(values), min(values)) == (15, Fraction(21, 2))
    # PAT 1 (ก.พ. 2563/10): the greatest value of 4x + y is 12 whatever a > 0 is.
    for a in (Fraction(1, 5), Fraction(1, 3), 1, 7):
        assert max(4 * x + y for x, y in el.lp_corners(((1, a, 3), (3, 1, 9)), "max")) == 12
    # PAT 1 (ก.พ. 2563/43): x = 3 and det(x adj A) = 1323.
    adj = mx.mat([[-4, -1, 0], [-2, 0, -2], [1, -5, 1]])
    roots = [x for x in range(1, 50) if mx.det(mx.mat([[-4, -1, x], [-2, x, -2], [1, -5, 1]])) == 49]
    assert roots == [3] and mx.det_scaled_adjugate(3, -7, 3) == 1323 and mx.det(adj) != 49


@pytest.mark.parametrize("rows,sense,corners", random.Random(3).sample(el._LP, 30))
def test_corner_method_matches_a_grid_scan(rows, sense, corners):
    for p, q in ((1, 1), (3, 2), (1, 5), (7, 1)):
        pick = max if sense == "max" else min
        assert pick(p * x + q * y for x, y in corners) == scan_best(p, q, rows, sense)


@pytest.mark.parametrize("a,b,c", random.Random(4).sample(bc._TWO_PRICES, 30))
def test_positive_solutions_match_brute_force(a, b, c):
    assert sorted(bc.positive_solutions(a, b, c)) == sorted(brute_pairs(a, b, c))


@pytest.mark.parametrize("seed", range(12))
def test_adjugate_matches_sympy(seed):
    rng = random.Random(seed)
    n = rng.choice((2, 3))
    while True:
        rows = [[rng.randint(-4, 4) for _ in range(n)] for _ in range(n)]
        if sympy.Matrix(rows).det():
            break
    m = sympy.Matrix(rows)
    assert sympy.Matrix(n, n, [int(v) for r in mx.adjugate(mx.mat(rows)) for v in r]) == m.adjugate()
    for k in (2, -2, 3):
        assert (k * m.adjugate()).det() == int(mx.det_scaled_adjugate(n, int(m.det()), k))


def _raw(block) -> str:
    return block.text if block.kind == "text" else block.tex


def _stem(q) -> str:
    return " ".join(_raw(b) for b in q.stem)


def _answer(q) -> str:
    return "".join(_raw(b) for b in q.choices[q.answer].content)


def _coef(s: str) -> int:
    return int(s) if s else 1


def _value(tex: str) -> Fraction:
    m = re.fullmatch(r"(-?)\\frac\{(\d+)\}\{(\d+)\}", tex)
    return Fraction(int(m[2]), int(m[3])) * (-1 if m[1] else 1) if m else Fraction(tex)


@pytest.mark.parametrize("seed", range(40))
def test_drawn_linear_programmes_re_derived(seed):
    q = generate("math.linear_programming_m4", random.Random(seed))
    stem = _stem(q)
    p, r = re.search(r"P = (\d*)x \+ (\d*)y", stem).groups()
    rows = tuple((_coef(a), _coef(b), int(c)) for a, b, c in
                 re.findall(r"(\d*)x \+ (\d*)y \\[lg]e (\d+)", stem))
    assert len(rows) == 2
    sense = "max" if "สูงสุด" in stem else "min"
    assert Fraction(_answer(q)) == scan_best(_coef(p), _coef(r), rows, sense)


@pytest.mark.parametrize("seed", range(40))
def test_drawn_price_stories_re_derived(seed):
    q = generate("math.linear_solution_count_m4", random.Random(seed))
    stem = _stem(q)
    a, b, c = (int(re.search(pat, stem)[1]) for pat in
               (r"รสนมราคาเม็ดละ (\d+)", r"รสน้ำผึ้งราคาเม็ดละ (\d+)", r"เป็นเงิน (\d+)"))
    totals = [x + y for x, y in brute_pairs(a, b, c)]
    want = len(totals) if "กี่วิธี" in stem else max(totals) if "มากที่สุด" in stem else min(totals)
    assert int(_answer(q)) == want


@pytest.mark.parametrize("seed", range(40))
def test_drawn_adjugates_re_derived(seed):
    q = generate("math.adjugate_m5", random.Random(seed))
    stem, x = _stem(q), sympy.Symbol("x")
    grid = re.search(r"\\begin\{\w+\}(?:\{\w+\})?(.*?)\\end", stem)
    if grid:
        d = int(re.search(r"\\det\(A\) = (-?\d+)", stem)[1])
        m = sympy.Matrix([[sympy.sympify(v.strip()) for v in row.split("&")] for row in grid[1].split(r"\\")])
        assert sympy.solve(m.det() - d ** 2, x) == [int(_answer(q))]
    elif "I" in stem.split("แล้ว")[0].replace("adj", ""):
        d = int(re.search(r"= (-?\d+)I", stem)[1])
        k = int(re.search(r"left\((\d)A", stem)[1])
        assert _value(_answer(q)) == Fraction(str((k * sympy.diag(1, 1, d).inv()).det()))
    else:
        n, d = int(re.search(r"มิติ (\d)", stem)[1]), int(re.search(r"\\det\(A\) = (-?\d+)", stem)[1])
        k = int(re.search(r"left\((-?\d)", stem)[1])
        a = sympy.diag(*[1] * (n - 1), d)
        assert _value(_answer(q)) == int((k * a.adjugate()).det())


@pytest.mark.parametrize("key", KEYS)
def test_choices_are_full(key):
    for seed in range(60):
        q = generate(key, random.Random(seed))
        assert len(q.choices) == REGISTRY[key].max_choices


@pytest.mark.parametrize("seed", range(40))
def test_drawn_colour_rows_re_derived(seed):
    q = generate("math.adjacent_colour_rows_m4", random.Random(seed))
    stem = _stem(q)
    fixed = [int(re.search(rf"สี{name} (\d+) ลูก", stem)[1]) for name in ("แดง", "เขียว", "ขาว")] if "แดง" in stem else None
    if fixed:
        rows = set(permutations([i for i, c in enumerate(fixed) for _ in range(c)]))
    else:
        c, n = int(re.search(r"เลือก (\d+) สี", stem)[1]), int(re.search(r"ทาสีช่อง (\d+) ช่อง", stem)[1])
        rows = product(range(c), repeat=n)
    assert int(_answer(q)) == sum(all(a != b for a, b in zip(r, r[1:])) for r in rows)


@pytest.mark.parametrize("seed", range(40))
def test_drawn_digit_conditions_re_derived(seed):
    q = generate("math.digit_condition_numbers_m4", random.Random(seed))
    stem = _stem(q)
    n, listed = re.search(r"จำนวน (\d+) หลักจากเลขโดด ([\d, ]+?) โดย", stem).groups()
    tests = [(int(d), word, int(r)) for d, word, r in re.findall(r"มีเลข (\d) (พอดี|อย่างน้อย|อย่างมาก) (\d) หลัก", stem)]
    assert tests
    holds = {"พอดี": lambda c, r: c == r, "อย่างน้อย": lambda c, r: c >= r, "อย่างมาก": lambda c, r: c <= r}
    rows = product([int(d) for d in listed.split(",")], repeat=int(n))
    assert int(_answer(q)) == sum(all(holds[w](row.count(d), r) for d, w, r in tests) for row in rows)


@pytest.mark.parametrize("seed", range(40))
def test_drawn_squares_sum_zero_re_derived(seed):
    q = generate("math.squares_sum_zero_m4", random.Random(seed))
    text = _stem(q)
    as_python = lambda t: re.sub(r"(?<=[\dxy)])(?=[xy(])", "*", t.replace("^2", "**2").replace("{", "").replace("}", ""))
    ask = compile(as_python(re.search(r"แล้ว (.+?) มีค่า", text)[1]), "ask", "eval")
    left = compile(as_python(re.search(r"([(x][-+*^()\dxy {}]*)= 0", text)[1]).strip(), "left", "eval")
    fits = [{"x": x, "y": y} for x in range(-20, 21) for y in range(-20, 21) if eval(left, {"x": x, "y": y}) == 0]
    assert len(fits) == 1 and int(_answer(q)) == eval(ask, fits[0])


def _root_value(tex: str) -> float:
    """A printed root such as \\sqrt[3]{5\\sqrt{7}} or a plain number, in floating point."""
    m = re.fullmatch(r"(\d*)\\sqrt(?:\[(\d)\])?\{(.*)\}", tex)
    return float(tex) if m is None else _coef(m[1]) * _root_value(m[3]) ** (1 / int(m[2] or 2))


@pytest.mark.parametrize("seed", range(60))
def test_drawn_root_orders_re_derived(seed):
    q = generate("math.compare_roots_m5", random.Random(seed))
    values = {n: _root_value(t) for n, t in re.findall(r"([abc]) = (\\sqrt.*?)(?=,\\quad| ข้อ)", _stem(q))}
    assert len(values) == 3
    order = sorted(values, key=values.get)
    assert _answer(q) == " < ".join(order)
    assert all(values[y] - values[x] > 1e-9 for x, y in zip(order, order[1:]))


@pytest.mark.parametrize("seed", range(60))
def test_drawn_sin_cos_products_re_derived(seed):
    q = generate("math.sin_cos_product_m5", random.Random(seed))
    given, ask = re.search(r"โดยที่ (.+?) จงหาค่าของ (.+)", _stem(q)).groups()
    sign, k = re.fullmatch(r"\\sin x ([+-]) \\cos x = (.+)", given).groups()
    k = float(_value(k))
    # sin x ± cos x = √2 sin(x ± π/4); both solutions in one turn must give the drawn answer
    shift = math.pi / 4 if sign == "+" else -math.pi / 4
    for angle in (math.asin(k / math.sqrt(2)), math.pi - math.asin(k / math.sqrt(2))):
        x = angle - shift
        s, c = math.sin(x), math.cos(x)
        assert abs((s + c if sign == "+" else s - c) - k) < 1e-9
        code = ask.replace(r"\sin 2x", "2*s*c").replace(r"\tan x + \cot x", "s/c + c/s")
        code = code.replace(r"\sin^3 x", "s**3").replace(r"\cos^3 x", "c**3").replace(r"\sin x \cos x", "s*c")
        code = code.replace(r"\sin x", "s").replace(r"\cos x", "c").replace("^2", "**2")
        assert abs(eval(code, {"s": s, "c": c}) - float(_value(_answer(q)))) < 1e-9


@pytest.mark.parametrize("seed", range(60))
def test_drawn_integer_triples_re_derived(seed):
    q = generate("math.integer_triples_count_m4", random.Random(seed))
    stem = _stem(q)
    lo = 0 if "ไม่เป็นลบ" in stem else 1
    if "≤" in stem:
        k, m, n = map(int, re.search(r"a = (\d+)b และ a \+ b \+ (\d+)c ≤ (\d+)", stem).groups())
        fits = lambda a, b, c: a == k * b and a + b + m * c <= n
    else:
        p, n = map(int, re.search(r"(\d+)a \+ b \+ c = (\d+)", stem).groups())
        fits = lambda a, b, c: p * a + b + c == n
    span = range(lo, n + 1)
    assert int(_answer(q)) == sum(fits(a, b, c) for a in span for b in span for c in span)


@pytest.mark.parametrize("seed", range(60))
def test_drawn_remainder_conditions_re_derived(seed):
    q = generate("math.remainder_conditions_m1", random.Random(seed))
    stem = _stem(q)
    nums = [int(v) for v in re.findall(r"\d+", stem)]
    if "d + r" in stem:
        d = max(d for d in range(1, nums[0]) if len({v % d for v in nums[:3]}) == 1)
        want = d + nums[0] % d
    elif "เท่ากันทุกครั้ง" in stem:
        c, *by, r = nums
        want = next(n for n in range(c + 1, 5000) if all(n % v == r for v in by))
    else:
        want = next(n for n in range(1, 5000) if all(n % v == r for v, r in zip(nums[:3], nums[3:])))
    assert int(_answer(q)) == want


@pytest.mark.parametrize("seed", range(60))
def test_drawn_powers_equal_to_one_re_derived(seed):
    q = generate("math.power_equals_one_m4", random.Random(seed))
    base, power = re.search(r"\\left\((.+)\\right\)\^\{(.+)\} = 1", _stem(q)).groups()
    x = sympy.Symbol("x")
    f, g = (sympy.sympify(re.sub(r"(\d)x", r"\1*x", t.replace("^{2}", "**2").replace("^2", "**2"))) for t in (base, power))

    def value(e, t):
        v = sympy.Poly(e, x).eval(sympy.Rational(t.numerator, t.denominator))
        return Fraction(int(v.p), int(v.q))
    found = [t for t in thirds() if is_one(value(f, t), value(g, t))]
    assert int(_answer(q)) == sum(found)
    # No solution between the thirds: base 1 and exponent 0 have whole roots, and base −1 has whole roots or none.
    for e in (f - 1, g, f + 1):
        assert all(r.is_integer for r in sympy.real_roots(sympy.Poly(e, x)))
