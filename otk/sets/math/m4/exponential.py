"""สมการเลขชี้กำลัง

คณิตศาสตร์ · ม.4 · สสวท. เพิ่มเติม
Indicators: ค เพิ่มเติม จำนวนและพีชคณิต 3 ม.4/4

Sets moved here from: math, math_algebra, math_bank_powers.
"""

from __future__ import annotations

import math
from fractions import Fraction
from random import Random

from otk.core.content import math as content_math
from otk.core.content import text
from otk.core.provenance import Provenance
from otk.core.question import GeneratedQuestion
from otk.core.registry import QuestionType, question_type
from otk.kit.math_problems import MathDraw, MathType, WordProblem, frac_tex, poly_tex
from otk.sets._support.math_algebra import _pow
from otk.sets._support.math_bank_powers import M4, _tex_q
from otk.sets._support.math_m4 import maths as _num_maths


def solve_factored(a: int, total: int) -> int:
    """x with a^(x+1) + a^x + a^(x−1) = total: a^(x−1)·(a² + a + 1) = total."""
    q, r = divmod(total, a * a + a + 1)
    assert r == 0
    k = round(math.log(q, a))
    assert a ** k == q
    return k + 1


def substitution_solutions(a: int, m: int, n: int) -> list[int]:
    """Real x with a^(2x) − (a^m + a^n)·a^x + a^(m+n) = 0: u = a^x is a^m or a^n."""
    return sorted({m, n})


def solve_exp_inequality(a: Fraction, p: int, q: int, r: int, s: int) -> tuple[Fraction, bool]:
    """a^(px + q) > a^(rx + s), p ≠ r: the solution is x > t (True) or x < t (False).

    Compare exponents, flipping when 0 < a < 1, then divide by p − r,
    flipping again when it is negative.
    """
    t = Fraction(s - q, p - r)
    return t, (p - r > 0) == (a > 1)


@question_type("math.exponential_equation",
               display_name={"th": "สมการเลขชี้กำลัง"}, level={"th": "ม.4"},
               topic="สมการเลขชี้กำลัง")
class ExponentialEquation(MathType):
    def expr(self, rng: Random):
        if rng.random() < 0.3:
            p, i, j = rng.choice([(2, 2, 3), (2, 3, 2), (2, 2, 5),
                                  (3, 2, 3), (2, 3, 4), (3, 3, 2)])
            x = Fraction(j, i)
            return MathDraw(rf"{p ** i}^{{x}} = {p ** j}", rf"x = {frac_tex(x)}",
                            hint=rf"\text{{write both sides as powers of }} {p}",
                            prompt="จงแก้สมการ")
        b = rng.choice([2, 3, 5])
        k = rng.randint(2, 5 if b == 2 else 3)
        s = rng.randint(-2, 2)
        lhs = "x" if s == 0 else f"x {'+' if s > 0 else '-'} {abs(s)}"
        return MathDraw(rf"{b}^{{{lhs}}} = {b ** k}", rf"x = {k - s}",
                        hint=rf"{b ** k} = {b}^{{{k}}}", prompt="จงแก้สมการ")
ExponentialEquation.PROVENANCE = Provenance("original")


@question_type("math.exponential_equation_same_base",
               display_name={"th": "สมการเลขชี้กำลัง (ทำฐานให้เท่ากัน)"},
               level={"th": "ม.4"}, topic="สมการเลขชี้กำลัง")
class ExponentialSameBase(MathType):
    def expr(self, rng: Random, base_lo: int = 2, base_hi: int = 5):
        b = rng.randint(base_lo, base_hi)
        k = rng.randint(2, 3)                     # the right side is b^(k·m)
        m = rng.randint(2, 4)                     # not 1: b^k^1 hides the step
        c = rng.randint(-6, 6)
        # b^(x + c) = (b^k)^m  ⟹  x + c = k·m
        x = k * m - c
        return MathDraw(
            rf"{b}^{{{poly_tex((1, 'x'), (c, ''))}}} = {_pow(str(b ** k), m)}",
            f"x = {x}", prompt="จงแก้สมการ",
            distractors=[f"x = {k * m + c}", f"x = {b ** k * m - c}",
                         f"x = {m - c}"])
ExponentialSameBase.PROVENANCE = Provenance("original")


@question_type("math.exponential_growth_word",
               display_name={"th": "โจทย์ปัญหาการเติบโตแบบเลขชี้กำลัง"},
               level={"th": "ม.4"}, topic="สมการเลขชี้กำลัง")
class ExponentialGrowthWord(WordProblem):
    def expr(self, rng: Random, start_lo: int = 10, start_hi: int = 500,
             periods_hi: int = 6):
        start = rng.randrange(start_lo, start_hi, 10)
        factor = rng.choice([2, 3])
        periods = rng.randint(2, periods_hi)
        hours = rng.choice([1, 2, 3])
        final = start * factor ** periods
        kind = rng.randrange(4)
        # Linear growth in place of repeated multiplication, and one period short.
        wrongs = [str(start * factor * periods), str(start * factor ** (periods - 1)),
                  str(start + factor * periods)]
        if kind == 0:
            prompt = (f"แบคทีเรียเริ่มต้น {start} ตัว และเพิ่มเป็น {factor} เท่า "
                      f"ทุก {hours} ชั่วโมง เมื่อผ่านไป {hours * periods} ชั่วโมง "
                      "จะมีแบคทีเรียกี่ตัว")
        elif kind == 1:
            prompt = (f"ข่าวลือแพร่ต่อกันไป ทุก {hours} วัน จำนวนคนที่รู้ข่าวเพิ่มเป็น {factor} เท่า "
                      f"วันแรกมีคนรู้ {start} คน อีก {hours * periods} วันจะมีคนรู้ข่าวกี่คน")
        elif kind == 2:
            return MathDraw("", str(periods * hours),
                            prompt=(f"แบคทีเรียเริ่มต้น {start} ตัว เพิ่มเป็น {factor} เท่าทุก {hours} ชั่วโมง "
                                    f"ต้องใช้เวลากี่ชั่วโมงจึงจะมีแบคทีเรีย {final} ตัว"),
                            # Counting periods instead of hours, and one period too many.
                            distractors=[str(periods), str((periods + 1) * hours),
                                         str(final // start)])
        else:
            half = start * factor ** periods
            return MathDraw("", str(start),
                            prompt=(f"สารกัมมันตรังสีมวล {half} กรัม สลายเหลือ 1/{factor} ของมวลเดิมทุก "
                                    f"{hours} ปี เมื่อผ่านไป {hours * periods} ปี จะเหลือสารกี่กรัม"),
                            distractors=[str(half // (factor * periods)) if half % (factor * periods) == 0
                                         else str(start * factor), str(start * factor),
                                         str(half - start)])
        return MathDraw("", str(final), prompt=prompt, distractors=wrongs)
ExponentialGrowthWord.PROVENANCE = Provenance("original")


@question_type("math.exponential_equation_advanced_m4",
               display_name={"th": "สมการและอสมการเลขชี้กำลังรูปแบบซับซ้อน"},
               level=M4, topic="สมการเลขชี้กำลัง")
class ExponentialEquationAdvancedM4(QuestionType):
    def build(self, rng: Random) -> GeneratedQuestion:
        kind = rng.randrange(4)
        if kind == 0:
            a, x = rng.choice((2, 3, 5)), rng.randint(2, 5)
            total = a ** (x + 1) + a ** x + a ** (x - 1)
            right = solve_factored(a, total)
            stem = [text("จำนวนจริง x ที่สอดคล้องกับสมการ"),
                    content_math(rf"{a}^{{x + 1}} + {a}^{{x}} + {a}^{{x - 1}} = {total}"),
                    text("เท่ากับเท่าใด")]
            # Stopping at x − 1 (the factored exponent); one too many; the factor's power.
            return _num_maths(stem, str(right), [str(right - 1), str(right + 1), str(right - 2)],
                              self.topic)
        if kind == 1:
            a = rng.choice((2, 3))
            m, n = sorted(rng.sample(range(0, 5), 2))
            p, q = a ** m, a ** n
            right = sum(substitution_solutions(a, m, n))
            stem = [text("ผลบวกของคำตอบทั้งหมดของสมการ"),
                    content_math(rf"{a}^{{2x}} - {p + q} \cdot {a}^{{x}} + {p * q} = 0"),
                    text("เท่ากับเท่าใด")]
            # The roots of the quadratic in u, summed; their product; one solution only.
            return _num_maths(stem, str(right), [str(p + q), str(m * n), str(n)], self.topic)
        if kind == 2:
            # a^(x²) = (a^b)^(cx − d), so x² − bcx + bd = 0 with integer roots.
            a, b = rng.choice((2, 3)), rng.choice((2, 3))
            while True:
                r1, r2 = rng.randint(-3, 8), rng.randint(-3, 8)
                if r1 != r2 and (r1 + r2) % b == 0 and (r1 * r2) % b == 0 and r1 + r2 != 0:
                    break
            c, d = (r1 + r2) // b, (r1 * r2) // b
            right = r1 + r2
            coef = "" if c == 1 else ("-" if c == -1 else str(c))
            inner = f"{coef}x {'-' if d > 0 else '+'} {abs(d)}" if d else f"{coef}x"
            stem = [text("ผลบวกของคำตอบของสมการ"),
                    content_math(rf"{a}^{{x^{{2}}}} = {a ** b}^{{{inner}}}"), text("เท่ากับเท่าใด")]
            # Forgetting to rewrite the base (c alone); the product of roots; b·d.
            return _num_maths(stem, str(right), [str(c), str(r1 * r2), str(b * d)], self.topic)
        # a^(px + q) > a^(rx + s): flip the inequality when 0 < a < 1.
        a = rng.choice((Fraction(1, 2), Fraction(1, 3), Fraction(2), Fraction(3)))
        while True:
            p, q, r, s = rng.randint(1, 4), rng.randint(-5, 5), rng.randint(-3, 3), rng.randint(-5, 5)
            if p != r and (s - q) % (p - r) == 0:
                break
        t, greater = solve_exp_inequality(a, p, q, r, s)
        right = rf"({frac_tex(t)}, \infty)" if greater else rf"(-\infty, {frac_tex(t)})"
        other = rf"(-\infty, {frac_tex(t)})" if greater else rf"({frac_tex(t)}, \infty)"
        base_tex = frac_tex(a) if a.denominator == 1 else rf"\left({frac_tex(a)}\right)"
        def lin(k: int, c: int) -> str:
            head = f"{'' if k == 1 else ('-' if k == -1 else k)}x"
            return head if c == 0 else f"{head} {'+' if c > 0 else '-'} {abs(c)}"
        rhs = f"{base_tex}^{{{lin(r, s)}}}" if r else f"{base_tex}^{{{s}}}"
        stem = [text("เซตคำตอบของอสมการ"),
                content_math(rf"{base_tex}^{{{lin(p, q)}}} > {rhs}"), text("คือเซตในข้อใด")]
        # Forgetting to flip for a base below 1 (or flipping for one above); a sign slip on t.
        wrongs = [other, rf"({frac_tex(-t)}, \infty)", rf"(-\infty, {frac_tex(-t)})"]
        if t == 0:
            wrongs = [other, r"(1, \infty)", r"(-\infty, -1)"]
        return _tex_q(stem, right, wrongs, self.topic)
ExponentialEquationAdvancedM4.PROVENANCE = Provenance("adapted", sources=('openthaiknowledge-bank/mathematics/level/upper-secondary/rathcenter/5-exponents',))


from otk.core.provenance import Provenance  # noqa: E402
from otk.core.registry import QuestionType, question_type  # noqa: E402
from otk.kit.math_problems import MathType, WordProblem  # noqa: E402
from otk.sets._support.math_m4 import M4 as LEVEL  # noqa: E402


def _nz4(rng: Random, lo: int, hi: int) -> int:
    return rng.choice((1, -1)) * rng.randint(lo, hi)


def _tk4(*values: str, answer: str) -> list[str]:
    """Distinct TeX distractors, the answer left out."""
    return [v for v in dict.fromkeys(values) if v != answer]


def _fk4(*values, answer: Fraction) -> list[str]:
    """Distinct fraction distractors as TeX, the answer left out."""
    return _tk4(*(frac_tex(Fraction(v)) for v in values), answer=frac_tex(answer))


def _pt4(x, y) -> str:
    return f"({frac_tex(Fraction(x))}, {frac_tex(Fraction(y))})"


def _nk4(*values: int, answer: int, lo: int | None = None) -> list[str]:
    """Distinct whole-number distractors, the answer (and values below lo) left out."""
    return _tk4(*(str(v) for v in values if lo is None or v >= lo), answer=str(answer))

# ── More exponential equations (2026-11): equal powers of two, an exponent from the laws, doubling, an
# exponential inequality, a coefficient in front, and a sum of equal powers ──


@question_type("math.exp_equal_exponents_m4", display_name={"th": "สมการเลขชี้กำลังฐานเดียวกัน"}, level=LEVEL,
               topic="สมการเลขชี้กำลัง")
class ExpEqualExponentsM4(MathType):
    def expr(self, rng: Random):
        a = rng.randint(1, 4)
        x = rng.randint(-5, 8)
        b = rng.randint(-6, 6)
        c = a * x + b
        base = rng.choice((2, 3, 5))
        right = f"x = {x}"
        wrongs = [f"x = {c}", f"x = {frac_tex(Fraction(c + b, a))}", f"x = {frac_tex(Fraction(c, a))}", f"x = {x + 1}"]
        return MathDraw(f"{base}^{{{poly_tex((a, 'x'), (b, ''))}}} = {base}^{{{c}}}", right, prompt="จงแก้สมการ",
                        distractors=_tk4(*wrongs, answer=right))


@question_type("math.exponent_from_laws_m4", display_name={"th": "หาเลขชี้กำลังด้วยสมบัติเลขยกกำลัง"}, level=LEVEL,
               topic="สมการเลขชี้กำลัง")
class ExponentFromLawsM4(MathType):
    def expr(self, rng: Random):
        m, n, k = rng.randint(2, 6), rng.randint(2, 5), rng.randint(1, 9)
        right = m * n - k
        # The powers added; divided instead of subtracted; m + n − k.
        return MathDraw(rf"\frac{{(a^{{{m}}})^{{{n}}}}}{{a^{{{k}}}}} = a^{{\square}}", str(right),
                        prompt="จำนวนใดเติมใน □ ได้ (a ≠ 0)", distractors=_nk4(m + n - k, m * n + k, m ** n - k, m * n, answer=right))


@question_type("math.doubling_growth_m4", display_name={"th": "การเพิ่มขึ้นเป็นสองเท่าทุกช่วงเวลา"}, level=LEVEL,
               topic="สมการเลขชี้กำลัง")
class DoublingGrowthM4(WordProblem):
    def expr(self, rng: Random):
        start = rng.choice((50, 100, 200, 300, 500))
        h = rng.randint(2, 6)
        k = rng.randint(2, 6)
        right = start * 2 ** k
        prompt = f"แบคทีเรียมี {start} ตัว และเพิ่มเป็นสองเท่าทุก {h} ชั่วโมง เมื่อผ่านไป {h * k} ชั่วโมงจะมีกี่ตัว"
        # Doubled every hour; added instead of doubled; one doubling short.
        return MathDraw("", f"{right:,}".replace(",", "{,}"), prompt=prompt,
                        distractors=[f"{v:,}".replace(",", "{,}") for v in dict.fromkeys(
                            (start * 2 * k, start * (k + 1), start * 2 ** (k - 1), start * 2 ** (k + 1))) if v != right])


@question_type("math.exp_inequality_m4", display_name={"th": "อสมการเลขชี้กำลัง"}, level=LEVEL, topic="สมการเลขชี้กำลัง")
class ExpInequalityM4(MathType):
    def expr(self, rng: Random):
        k = rng.randint(2, 6)
        half = rng.random() < 0.5
        if half:
            lhs, rhs, right = r"\left(\frac{1}{2}\right)^{x}", rf"\frac{{1}}{{{2 ** k}}}", f"x < {k}"
            wrongs = [f"x > {k}", f"x < {-k}", f"x > {-k}"]
        else:
            lhs, rhs, right = "2^{x}", str(2 ** k), f"x > {k}"
            wrongs = [f"x < {k}", f"x > {2 ** k // 2}", f"x > {-k}"]
        return MathDraw(f"{lhs} > {rhs}", right, prompt="จงหาคำตอบของอสมการ", distractors=_tk4(*wrongs, answer=right))


@question_type("math.exp_with_coefficient_m4", display_name={"th": "สมการเลขชี้กำลังที่มีสัมประสิทธิ์"}, level=LEVEL,
               topic="สมการเลขชี้กำลัง")
class ExpWithCoefficientM4(MathType):
    def expr(self, rng: Random):
        a = rng.randint(2, 7)
        base = rng.choice((2, 3))
        x = rng.randint(1, 6)
        right = f"x = {x}"
        wrongs = [f"x = {x + 1}", f"x = {a * x}", f"x = {x - 1}", f"x = {frac_tex(Fraction(a * base ** x, base))}"]
        return MathDraw(rf"{a} \cdot {base}^{{x}} = {a * base ** x}", right, prompt="จงแก้สมการ",
                        distractors=_tk4(*wrongs, answer=right))


@question_type("math.sum_of_equal_powers_m4", display_name={"th": "ผลบวกของเลขยกกำลังที่เท่ากัน"}, level=LEVEL,
               topic="สมการเลขชี้กำลัง")
class SumOfEqualPowersM4(MathType):
    def expr(self, rng: Random):
        base = rng.choice((2, 3))
        k = rng.randint(3, 9)
        terms = " + ".join([f"{base}^{{x}}"] * base)
        right = f"x = {k - 1}"
        wrongs = [f"x = {k}", f"x = {frac_tex(Fraction(k, base))}", f"x = {k + 1}", f"x = {k - base}"]
        return MathDraw(f"{terms} = {base}^{{{k}}}", right, prompt="จงแก้สมการ", distractors=_tk4(*wrongs, answer=right))


ExpEqualExponentsM4.PROVENANCE = Provenance("original")
ExponentFromLawsM4.PROVENANCE = Provenance("original")
DoublingGrowthM4.PROVENANCE = Provenance("original")
ExpInequalityM4.PROVENANCE = Provenance("original")
ExpWithCoefficientM4.PROVENANCE = Provenance("original")
SumOfEqualPowersM4.PROVENANCE = Provenance("original")


def power_one_solutions(b: int, c: int, e: tuple[int, ...]) -> list[int]:
    """Whole x with (x² + bx + c)^E = 1, where E is the polynomial with the coefficients ``e`` (highest first)."""
    out = []
    for x in range(-40, 41):
        base, power = x * x + b * x + c, 0
        for k in e:
            power = power * x + k
        if base == 1 or (power == 0 and base != 0) or (base == -1 and power % 2 == 0):
            out.append(x)
    return out


@question_type("math.power_equals_one_m4", display_name={"th": "สมการที่กำลังของพหุนามเท่ากับ 1"}, level=LEVEL,
               topic="สมการเลขชี้กำลัง")
class PowerEqualsOneM4(QuestionType):
    """aᵇ = 1: the base is 1, the exponent is 0 on a base that is not 0, or the base is −1 with an even exponent.

    The base is (x − p)(x − q) + 1 with q − p = 1, 2 or 3, so it is −1 only for q − p = 3, at p + 1 and p + 2, and
    every real solution is a whole number.
    """
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/upper-secondary/76-PAT1-.-.-53.pdf, ข้อ 29",))

    def build(self, rng: Random) -> GeneratedQuestion:
        p, gap = rng.randint(-5, 5), rng.choice((2, 3, 3, 3))
        q = p + gap
        near = range(p, q + 1)
        if gap == 2:
            # The base is (x − p − 1)², 0 where the exponent is 0: 0⁰ is no solution.
            zeros = (p + 1,)
        else:
            zeros = tuple(rng.sample([u for u in range(p - 6, q + 7) if u not in near], rng.randint(1, 2)))
        power = (1, -zeros[0]) if len(zeros) == 1 else (1, -sum(zeros), zeros[0] * zeros[1])
        b, c = -(p + q), p * q + 1
        found = power_one_solutions(b, c, power)
        right = sum(found)
        minus = [x for x in near if x * x + b * x + c == -1]
        # Only base 1; the base −1 forgotten; both places where it is −1 taken; the wrong one of the two taken.
        wrong = [p + q, p + q + sum(zeros), p + q + sum(zeros) + sum(minus),
                 p + q + sum(zeros) + sum(x for x in minus if x not in found), sum(zeros)]
        below = poly_tex((1, "x^{2}"), (b, "x"), (c, ""))
        above = poly_tex(*zip(power, ("x", "") if len(power) == 2 else ("x^{2}", "x", "")))
        stem = [text("ผลบวกของจำนวนจริง x ทั้งหมดที่สอดคล้องกับสมการ"),
                content_math(rf"\left({below}\right)^{{{above}}} = 1"),
                text("เท่ากับเท่าใด")]
        return _num_maths(stem, str(right), _nk4(*wrong, right + 1, right - 1, answer=right)[:3], self.topic)
