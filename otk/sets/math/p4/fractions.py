"""เศษส่วน

คณิตศาสตร์ · ป.4 · สสวท. พื้นฐาน
Indicators: ค 1.1 ป.4/*

Sets moved here from: math_gaps_primary, math_p4, math_pictures_extra.
"""

from __future__ import annotations

from fractions import Fraction
from random import Random

from otk.core.content import image, text
from otk.core.content import math as content_math
from otk.core.provenance import Provenance
from otk.core.question import GeneratedQuestion
from otk.core.registry import QuestionType, question_type
from otk.kit import story as _story
from otk.kit.math_problems import MathDraw, WordProblem
from otk.sets._support.math_diagrams import _math_q
from otk.sets._support.math_p2 import _maths
from otk.sets._support.math_p4 import LEVEL, _not_equal, as_mixed, fr, mixed
from otk.sets._support.math_pictures_extra import BARS, _fr

PROVENANCE = Provenance("original")


def _frac_tex(f: Fraction) -> str:
    whole, rest = divmod(f.numerator, f.denominator)
    if rest == 0:
        return str(whole)
    return (f"{whole}" if whole else "") + rf"\frac{{{rest}}}{{{f.denominator}}}"


_FR_TOPIC = "เศษส่วน"


def _mixed(w: int, n: int, d: int) -> str:
    if n == 0:
        return str(w)
    return rf"{w}\frac{{{n}}}{{{d}}}" if w else _fr(n, d)


BARS_ALT = "ภาพแถบที่แบ่งเป็นส่วนเท่า ๆ กัน บางส่วนแรเงา"


@question_type("math.fraction_kinds_p4",
               display_name={"th": "เศษส่วนแท้ เศษส่วนเกิน และจำนวนคละ"},
               level=LEVEL, topic=_FR_TOPIC)
class FractionKindsP4(QuestionType):
    def build(self, rng: Random) -> GeneratedQuestion:
        d = rng.randint(3, 9)
        proper = fr(rng.randint(1, d - 1), d)
        improper = fr(rng.randint(d + 1, 3 * d), d)
        mixed_n = mixed(rng.randint(1, 5), rng.randint(1, d - 1), d)
        whole_like = fr(d, d)
        kind = rng.randrange(3)
        if kind == 0:
            return _maths([text("ข้อใดเป็นเศษส่วนแท้")], proper,
                          [improper, whole_like, mixed_n], self.topic)
        if kind == 1:
            # d/d is เศษส่วนเกิน too, so it is never a wrong choice here.
            return _maths([text("ข้อใดเป็นเศษส่วนเกิน")], improper,
                          [proper, mixed_n, fr(rng.randint(1, d - 1), d + 1)], self.topic)
        others = [improper, proper, fr(d + rng.randint(1, d - 1), d),
                  fr(rng.randint(1, d), d + 1), whole_like]
        return _maths([text("ข้อใดเป็นจำนวนคละ")], mixed_n,
                      [w for w in dict.fromkeys(others)], self.topic)


@question_type("math.improper_mixed_p4",
               display_name={"th": "เขียนเศษส่วนเกินเป็นจำนวนคละ และจำนวนคละเป็นเศษส่วนเกิน"},
               level=LEVEL, topic=_FR_TOPIC)
class ImproperMixedP4(QuestionType):
    def build(self, rng: Random) -> GeneratedQuestion:
        d = rng.randint(3, 9)
        whole, n = rng.randint(1, 6), rng.randint(1, d - 1)
        top = whole * d + n
        if rng.random() < 0.5:
            # Quotient and remainder swapped, the remainder over the numerator.
            wrongs = [mixed(n, whole, d) if whole < d else mixed(whole + 1, n, d),
                      mixed(whole, n, top), mixed(whole + 1, n, d),
                      mixed(whole - 1 or whole + 2, n, d), mixed(whole, d - n, d)]
            return _maths([text("เขียนเศษส่วนเกินนี้เป็นจำนวนคละ"), content_math(fr(top, d))],
                          mixed(whole, n, d), [w for w in dict.fromkeys(wrongs)
                                               if w != mixed(whole, n, d)], self.topic)
        # whole × n, whole + n, and forgetting to add the numerator.
        wrongs = [fr(whole * n, d), fr(whole + n, d), fr(whole * d, d), fr(top, d * whole)
                  if whole > 1 else fr(top + d, d), fr(top + 1, d), fr(top - 1, d)]
        return _maths([text("เขียนจำนวนคละนี้เป็นเศษส่วนเกิน"), content_math(mixed(whole, n, d))],
                      fr(top, d), [w for w in dict.fromkeys(wrongs) if w != fr(top, d)],
                      self.topic)


@question_type("math.fraction_bars_p4", display_name={"th": "จำนวนคละและเศษเกินจากภาพแถบ"},
               level={"th": "ป.4"}, topic="เศษส่วน")
class FractionBarsP4(QuestionType):
    def build(self, rng: Random) -> GeneratedQuestion:
        b = rng.choice(BARS)
        w, p, d = b.wholes, b.part, b.d
        img = image(b.asset_id, alt=BARS_ALT)
        lead = text("แต่ละแถบแทน 1 ส่วนที่แรเงาแทนจำนวนใด")
        if rng.random() < 0.5:
            # The unshaded part; the bars counted as the whole; the last bar alone.
            wrongs = [_mixed(w, d - p, d), _fr(w * d + p, (w + 1) * d), _mixed(w + 1, p, d), _fr(p, d)]
            return _math_q([lead, text("(ตอบเป็นจำนวนคละ)"), img], _mixed(w, p, d), wrongs, self.topic)
        n = w * d + p
        wrongs = [_fr(n, (w + 1) * d), _fr(w + p, d), _fr(n + d, d), _fr(n - 1, d)]
        return _math_q([lead, text("(ตอบเป็นเศษเกิน)"), img], _fr(n, d), wrongs, self.topic)


@question_type("math.compare_fractions_multiple_p4",
               display_name={"th": "เปรียบเทียบเศษส่วนและจำนวนคละที่ตัวส่วนเป็นพหุคูณกัน"},
               level={"th": "ป.4"}, topic="เศษส่วน")
class CompareFractionsMultipleP4(WordProblem):
    """Four numbers, one denominator a multiple of the other. Every choice is
    one of the four numbers shown."""

    def expr(self, rng: Random):
        while True:
            d, m = rng.choice((2, 3, 4, 5)), rng.choice((2, 3, 4))
            big = d * m
            fs = [Fraction(rng.randint(1, d - 1), d)] + [
                Fraction(rng.randint(1, big - 1), big) for _ in range(3)]
            if rng.random() < 0.4:      # make one a mixed number
                fs[rng.randrange(4)] += rng.randint(1, 2)
            # Lowest terms can break the multiple (5/15 is 1/3 next to fifths),
            # so check the denominators as they will be shown.
            dens = sorted({f.denominator for f in fs if f.denominator > 1})
            chain = all(b % a == 0 for a in dens for b in dens if b >= a)
            if len(set(fs)) == 4 and chain:
                break
        most = rng.random() < 0.5
        target = max(fs) if most else min(fs)
        return MathDraw(r",\ ".join(_frac_tex(f) for f in fs), _frac_tex(target),
                        prompt=f"จำนวนใดมีค่า{'มากที่สุด' if most else 'น้อยที่สุด'}",
                        distractors=[_frac_tex(f) for f in fs if f != target])


@question_type("math.fraction_addsub_multiple_p4",
               display_name={"th": "บวกลบเศษส่วนที่ตัวส่วนตัวหนึ่งเป็นพหุคูณของอีกตัวหนึ่ง"},
               level=LEVEL, topic=_FR_TOPIC)
class FractionAddSubMultipleP4(QuestionType):
    """a/d ± b/(dk): the answer is written over dk, the books' common
    denominator, as a proper fraction or จำนวนคละ."""

    def build(self, rng: Random) -> GeneratedQuestion:
        d, k = rng.randint(2, 6), rng.randint(2, 4)
        big = d * k
        a, b = rng.randint(1, d - 1), rng.randint(1, big - 1)
        while a * k == b:
            b = rng.randint(1, big - 1)
        add = rng.random() < 0.5
        if add:
            terms = [fr(a, d), fr(b, big)]
            rng.shuffle(terms)
            num = a * k + b
        elif a * k > b:
            terms, num = [fr(a, d), fr(b, big)], a * k - b
        else:
            terms, num = [fr(b, big), fr(a, d)], b - a * k
        whole, rem = divmod(num, big)
        answer = mixed(whole, rem, big) if whole else fr(rem, big)
        value = Fraction(num, big)
        # Adding tops and bottoms; not converting a/d; one sixth-of-a-step off.
        raw = a + b if add else abs(a - b)
        wrongs = [fr(raw, d + big), fr(raw, big), fr(num + 1, big), fr(num - 1, big)
                  if num > 1 else fr(num + 2, big), fr(raw, d), fr(num + 2, big),
                  fr(num + big, big)]
        return _maths([text("จงหาผลลัพธ์"),
                       content_math(f" {'+' if add else '-'} ".join(terms))],
                      answer, _not_equal(value, wrongs, answer), self.topic)


@question_type("math.fraction_word_problem_p4",
               display_name={"th": "โจทย์ปัญหาการบวกลบเศษส่วนและจำนวนคละ"},
               level=LEVEL, topic=_FR_TOPIC)
class FractionWordProblemP4(QuestionType):
    def build(self, rng: Random) -> GeneratedQuestion:
        p = rng.choice(_story.NAMES)
        d = rng.choice((2, 3, 4))
        big = d * rng.choice((2, 3))
        while True:
            x = Fraction(rng.randint(1, d - 1), d) + rng.randint(0, 2)
            y = Fraction(rng.randint(1, big - 1), big) + rng.randint(0, 2)
            if x != y:
                break
        kind = rng.randrange(6)
        takes = kind in (1, 3, 4)          # the situations that subtract
        if takes and x < y:
            x, y = y, x
        tx, ty = as_mixed(x), as_mixed(y)
        if kind == 0:
            stem = [text(f"{p}ใช้แป้งทำขนมครั้งแรก"), content_math(tx),
                    text("ถ้วยตวง ครั้งที่สอง"), content_math(ty),
                    text("ถ้วยตวง ใช้แป้งทั้งหมดกี่ถ้วยตวง")]
            value = x + y
        elif kind == 1:
            stem = [text(f"{p}มีเชือกยาว"), content_math(tx), text("เมตร ตัดไปใช้"),
                    content_math(ty), text("เมตร เหลือเชือกยาวกี่เมตร")]
            value = x - y
        elif kind == 2:
            stem = [text(f"{p}วิ่งวันแรก"), content_math(tx), text("กิโลเมตร วันที่สองวิ่ง"),
                    content_math(ty), text("กิโลเมตร สองวันวิ่งได้รวมกี่กิโลเมตร")]
            value = x + y
        elif kind == 3:
            stem = [text(f"{p}มีน้ำ"), content_math(tx), text("ลิตร ดื่มไป"),
                    content_math(ty), text("ลิตร เหลือน้ำกี่ลิตร")]
            value = x - y
        elif kind == 4:
            stem = [text("ถนนสายหนึ่งยาว"), content_math(tx), text("กิโลเมตร ซ่อมแล้ว"),
                    content_math(ty), text("กิโลเมตร ยังไม่ได้ซ่อมอีกกี่กิโลเมตร")]
            value = x - y
        else:
            stem = [text(f"{p}อ่านหนังสือวันเสาร์"), content_math(tx), text("ชั่วโมง วันอาทิตย์"),
                    content_math(ty), text("ชั่วโมง สองวันอ่านหนังสือรวมกี่ชั่วโมง")]
            value = x + y
        answer = as_mixed(value)
        step = Fraction(1, big)
        wrongs = [as_mixed(abs(x - y)) if not takes else as_mixed(x + y),
                  as_mixed(value + step), as_mixed(value + 1),
                  as_mixed(value - step) if value > step else as_mixed(value + 2)]
        return _maths(stem, answer, _not_equal(value, wrongs, answer), self.topic)


# ── More fractions (2026-11): a fraction of an amount, the missing numerator, what is left of an amount,
# and what makes a whole ──

from otk.core.registry import QuestionType, question_type  # noqa: E402
from otk.kit.math_problems import ChoiceType, MathType, WordProblem  # noqa: E402
from otk.sets._support.math_p4 import LEVEL  # noqa: E402


def _g(n: int) -> str:
    """A whole number in TeX with grouped thousands: 4{,}572{,}318."""
    return f"{n:,}".replace(",", "{,}")


def _gk(*values: int, answer: int, lo: int = 0, hi: int | None = None) -> list[str]:
    """``story.keep`` for grouped numbers."""
    return [_g(int(v)) for v in _story.keep(*values, answer=answer, lo=lo, hi=hi)]


@question_type("math.fraction_of_amount_p4", display_name={"th": "เศษส่วนของจำนวน"},
               level=LEVEL, topic="เศษส่วน")
class FractionOfAmountP4(WordProblem):
    def expr(self, rng: Random):
        d = rng.choice((3, 4, 5, 6, 8, 10))
        n = rng.randint(2, d - 1)
        unit = rng.randint(3, 30)
        total = d * unit
        right = n * unit
        prompt = f"{n}/{d} ของ {total} เท่ากับเท่าใด"
        # One part only; the remaining parts; the whole multiplied by the numerator.
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_story.keep(unit, total - right, total * n, right + unit, answer=right, lo=1))


@question_type("math.equivalent_missing_p4", display_name={"th": "หาตัวเศษที่หายไปของเศษส่วนที่เท่ากัน"},
               level=LEVEL, topic="เศษส่วน")
class EquivalentMissingP4(MathType):
    def expr(self, rng: Random):
        d = rng.randint(2, 9)
        n = rng.randint(1, d - 1)
        k = rng.randint(2, 6)
        right = n * k
        # The factor added instead of multiplied; the new denominator; the old numerator.
        return MathDraw(rf"\frac{{{n}}}{{{d}}} = \frac{{\square}}{{{d * k}}}", str(right),
                        prompt="จำนวนใดเติมใน □ แล้วทำให้ประโยคเป็นจริง",
                        distractors=_story.keep(n + (d * k - d), d * k, n, right + 1, answer=right, lo=1))


@question_type("math.amount_left_fraction_p4", display_name={"th": "ใช้ไปเป็นเศษส่วนแล้วเหลือเท่าใด"},
               level=LEVEL, topic="เศษส่วน")
class AmountLeftFractionP4(WordProblem):
    def expr(self, rng: Random):
        d = rng.choice((3, 4, 5, 6, 8, 10))
        n = rng.randint(1, d - 1)
        unit = rng.randint(10, 100) * 2
        total = d * unit
        right = total - n * unit
        p = rng.choice(_story.NAMES)
        prompt = f"{p}มีเงิน {total} บาท ใช้ไป {n}/{d} ของเงินทั้งหมด {p}เหลือเงินกี่บาท"
        # The part spent; one part; the fraction's numbers taken off.
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_story.keep(n * unit, unit, total - n, total - d, answer=right, lo=1))


@question_type("math.make_one_whole_p4", display_name={"th": "เศษส่วนใดบวกแล้วได้ 1"},
               level=LEVEL, topic="เศษส่วน")
class MakeOneWholeP4(ChoiceType):
    def compose(self, rng: Random):
        d = rng.randint(3, 12)
        n = rng.randint(1, d - 1)
        right = f"{d - n}/{d}"
        # The same fraction again; the numbers turned over; one part off.
        wrongs = [f"{n}/{d}", f"{d}/{d - n}", f"{d - n + 1}/{d}", f"{d - n - 1}/{d}" if d - n > 1 else f"{d - n}/{d + 1}"]
        return f"{n}/{d} + □ = 1 จำนวนใดเติมใน □ ได้", right, [w for w in dict.fromkeys(wrongs) if w != right][:3]


# ── Salesian ป.4 word-problem midterm 4530 (2/2565), 2026-12 ──
_P4_4530 = "openthaiknowledge-bank/mathematics/level/primary-4/4530-4-2565-2-3.pdf"


@question_type("math.fraction_three_step_p4", display_name={"th": "โจทย์เศษส่วนสามจำนวนตัวส่วนเท่ากัน"}, level={"th": "ป.4"}, topic="เศษส่วน")
class FractionThreeStepP4(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(f"{_P4_4530}, ข้อ 8, 10",))
    HINT = "ตัวส่วนเท่ากัน ให้บวกหรือลบเฉพาะตัวเศษตามลำดับเหตุการณ์ ตัวส่วนคงเดิม"

    def build(self, rng: Random, **params) -> GeneratedQuestion:
        question = super().build(rng, **params)
        question.hint = [text(self.HINT)]
        return question

    def compose(self, rng: Random):
        while True:
            d = rng.randint(7, 15)
            a, b, c = rng.randint(3, d - 1), rng.randint(1, d - 2), rng.randint(1, d - 2)
            gave_first = rng.random() < 0.5
            s1, s2 = (-1, 1) if gave_first else (1, -1)
            answer = Fraction(a + s1 * b + s2 * c, d)
            if not (0 < a + s1 * b and 0 < answer < 1):
                continue
            # Below or above, by the draw: the last step left out; the last step
            # done the wrong way; the first step done the wrong way; every amount
            # added; the denominators added on the adding step; one part
            # miscounted either way.
            pool = [Fraction(a + s1 * b, d), Fraction(a + s1 * b - s2 * c, d),
                    Fraction(a - s1 * b + s2 * c, d), Fraction(a + b + c, d),
                    Fraction(a + s1 * b + s2 * c, 2 * d), answer - Fraction(1, d), answer + Fraction(1, d)]
            below = [v for v in dict.fromkeys(pool) if 0 < v < answer]
            above = [v for v in dict.fromkeys(pool) if v > answer]
            counts = [k for k in (1, 2, 3) if k <= len(below) and 3 - k <= len(above)]
            if counts:
                k = rng.choice(counts)
                wrongs = below[:k] + above[:3 - k]
                break
        # Show each value over the story's denominator where it can be (the
        # added-denominators slip keeps its own).
        show = lambda v: f"{v.numerator * (d // v.denominator)}/{d}" if d % v.denominator == 0 else \
            f"{v.numerator * (2 * d // v.denominator)}/{2 * d}"
        p = rng.choice(_story.NAMES)
        thing, unit = rng.choice((("ส้ม", "กิโลกรัม"), ("ที่ดิน", "ไร่"), ("ผ้า", "เมตร")))
        if gave_first:
            stem = (f"{p}มี{thing} {a}/{d} {unit} แบ่งให้น้อง {b}/{d} {unit} "
                    f"แล้วได้มาเพิ่มอีก {c}/{d} {unit} ตอนนี้{p}มี{thing}กี่{unit}")
        else:
            stem = (f"{p}มี{thing} {a}/{d} {unit} ได้มาเพิ่มอีก {b}/{d} {unit} "
                    f"แล้วแบ่งให้น้อง {c}/{d} {unit} {p}เหลือ{thing}กี่{unit}")
        label = lambda v: f"{show(v)} {unit}"
        return stem, label(answer), [label(v) for v in wrongs]
