"""ห.ร.ม. และ ค.ร.น.

คณิตศาสตร์ · ป.6 · สสวท. พื้นฐาน
Indicators: ค 1.1 ป.6/*

Sets moved here from: math, math_gaps_indicators, math_number, math_p6.
"""

from __future__ import annotations

import math
import math as _math
from random import Random

from otk.core.provenance import Provenance
from otk.core.registry import question_type
from otk.kit import story as _story
from otk.kit.math_problems import MathDraw, WordProblem
from otk.sets._support.math_p6 import LEVEL

PROVENANCE = Provenance("original")


@question_type("math.gcd",
               display_name={"th": "ตัวหารร่วมมาก (ห.ร.ม.)"}, level={"th": "ป.6"},
               topic="ห.ร.ม. และ ค.ร.น.")
class GCD(WordProblem):
    def expr(self, rng: Random):
        # Two random numbers share no factor more often than not, which made
        # 1 the answer to most items. Build the pair from a common factor
        # instead, and keep a coprime pair as the occasional case.
        while True:
            g = 1 if rng.random() < 0.1 else rng.randint(2, 12)
            m, n = rng.sample(range(2, 100 // g + 1), 2)
            a, b = g * m, g * n
            if math.gcd(m, n) == 1 and 12 <= min(a, b) and max(a, b) <= 100:
                break
        prompt = rng.choice((
            f"ห.ร.ม. ของ {a} และ {b} เท่ากับเท่าใด?",
            f"มีดินสอ {a} แท่ง และยางลบ {b} ก้อน แบ่งใส่ถุงให้ทุกถุงมีดินสอเท่ากันและยางลบเท่ากัน"
            f"โดยไม่เหลือเศษ แบ่งได้มากที่สุดกี่ถุง",
            f"ตัดริบบิ้นสองเส้นยาว {a} ซม. และ {b} ซม. เป็นชิ้นยาวเท่ากันให้ยาวที่สุดโดยไม่เหลือเศษ "
            f"แต่ละชิ้นยาวกี่เซนติเมตร",
        ))
        return MathDraw("", str(g), prompt=prompt,
                        distractors=[str(math.lcm(a, b)), str(abs(a - b)),
                                     str(g * 2)])


@question_type("math.lcm",
               display_name={"th": "ผลคูณร่วมน้อย (ค.ร.น.)"}, level={"th": "ป.6"},
               topic="ห.ร.ม. และ ค.ร.น.")
class LCM(WordProblem):
    def expr(self, rng: Random):
        a, b = rng.randint(4, 30), rng.randint(4, 30)
        prompt = rng.choice((
            f"ค.ร.น. ของ {a} และ {b} เท่ากับเท่าใด?",
            f"ไฟดวงหนึ่งกะพริบทุก {a} วินาที อีกดวงหนึ่งกะพริบทุก {b} วินาที ถ้าเพิ่งกะพริบพร้อมกัน "
            f"อีกกี่วินาทีจึงจะกะพริบพร้อมกันอีกครั้ง",
            f"รถโดยสารสายหนึ่งออกทุก {a} นาที อีกสายหนึ่งออกทุก {b} นาที ถ้าเพิ่งออกพร้อมกัน "
            f"อีกกี่นาทีจึงจะออกพร้อมกันอีกครั้ง",
        ))
        return MathDraw("", str(math.lcm(a, b)), prompt=prompt,
                        distractors=[str(math.gcd(a, b)), str(a * b),
                                     str(math.lcm(a, b) + a)])


@question_type("math.lcm_word", display_name={"th": "โจทย์ปัญหา ค.ร.น."},
               level={"th": "ป.6"}, topic="ห.ร.ม. และ ค.ร.น.")
class LcmWord(WordProblem):
    def expr(self, rng: Random, lo: int = 3, hi: int = 15):
        a, b = rng.sample(range(lo, hi + 1), 2)
        lcm = a * b // _math.gcd(a, b)
        p, q = rng.sample(("ต้นกล้า", "ใบเตย", "ภูผา", "น้ำฝน", "ก้องภพ", "แพรวา"), 2)
        prompt = rng.choice((
            f"ระฆังใบแรกตีทุก {a} นาที ใบที่สองตีทุก {b} นาที ถ้าตีพร้อมกันครั้งแรกตอนนี้ "
            f"อีกกี่นาทีจะตีพร้อมกันอีกครั้ง",
            f"ไฟกะพริบดวงแรกกะพริบทุก {a} วินาที ดวงที่สองทุก {b} วินาที ถ้ากะพริบพร้อมกันตอนนี้ "
            f"อีกอย่างน้อยกี่วินาทีจะกะพริบพร้อมกันอีกครั้ง",
            f"{p}ไปห้องสมุดทุก {a} วัน {q}ไปทุก {b} วัน วันนี้ทั้งสองคนไปพร้อมกัน "
            f"อีกอย่างน้อยกี่วันจะไปพร้อมกันอีก",
            f"รถเมล์สายแรกออกจากป้ายทุก {a} นาที สายที่สองทุก {b} นาที ถ้าออกพร้อมกันตอนนี้ "
            f"อีกอย่างน้อยกี่นาทีจะออกพร้อมกันอีกครั้ง",
            f"ต้องการจัดส้มเป็นกองละ {a} ผล หรือกองละ {b} ผล ได้พอดีทั้งสองแบบ "
            f"ต้องมีส้มอย่างน้อยกี่ผล",
        ))
        # The product, ห.ร.ม. instead of ค.ร.น., and the sum.
        return MathDraw("", str(lcm), prompt=prompt,
                        distractors=[str(x) for x in dict.fromkeys(
                            (a * b, _math.gcd(a, b), a + b, 2 * lcm)) if x != lcm])


@question_type("math.gcd_word_problem_p6",
               display_name={"th": "โจทย์ปัญหา ห.ร.ม."},
               level=LEVEL, topic="ห.ร.ม. และ ค.ร.น.")
class GcdWordProblemP6(WordProblem):
    def expr(self, rng: Random):
        g = rng.randint(3, 15)
        a, b = rng.sample(range(2, 10), 2)
        while math.gcd(a, b) != 1:
            a, b = rng.sample(range(2, 10), 2)
        x, y = g * a, g * b
        kind = rng.randrange(6)
        if kind == 3:
            ans = g
            prompt = (f"แม่ค้ามีส้ม {x} ผล และมังคุด {y} ผล ต้องการแบ่งใส่ถุง ถุงละเท่า ๆ กัน "
                      f"โดยแต่ละถุงมีผลไม้ชนิดเดียวและไม่เหลือเศษ ใส่ได้ถุงละมากที่สุดกี่ผล")
        elif kind == 4:
            ans = g
            prompt = (f"พื้นห้องรูปสี่เหลี่ยมผืนผ้ากว้าง {x} เดซิเมตร ยาว {y} เดซิเมตร ต้องการปูกระเบื้อง"
                      f"รูปสี่เหลี่ยมจัตุรัสขนาดเท่ากันที่ใหญ่ที่สุดให้เต็มพอดี กระเบื้องยาวด้านละกี่เดซิเมตร")
        elif kind == 5:
            ans = a * b
            prompt = (f"พื้นห้องรูปสี่เหลี่ยมผืนผ้ากว้าง {x} เดซิเมตร ยาว {y} เดซิเมตร ปูกระเบื้อง"
                      f"รูปสี่เหลี่ยมจัตุรัสขนาดเท่ากันที่ใหญ่ที่สุดให้เต็มพอดี ต้องใช้กระเบื้องกี่แผ่น")
        elif kind == 0:
            ans = g
            prompt = (f"มีเชือกสองเส้นยาว {x} เมตร และ {y} เมตร ต้องการตัดเป็นท่อนยาวเท่า ๆ กัน "
                      f"ให้ยาวที่สุดโดยไม่เหลือเศษ แต่ละท่อนยาวกี่เมตร")
        elif kind == 1:
            ans = g
            prompt = (f"ครูมีดินสอ {x} แท่ง และยางลบ {y} ก้อน ต้องการแบ่งให้นักเรียนกลุ่มละเท่า ๆ กัน "
                      f"ทั้งดินสอและยางลบโดยไม่เหลือเศษ จะแบ่งได้มากที่สุดกี่กลุ่ม")
        else:
            ans = a + b
            prompt = (f"มีเชือกสองเส้นยาว {x} เมตร และ {y} เมตร ตัดเป็นท่อนยาวเท่า ๆ กันให้ยาวที่สุด "
                      f"โดยไม่เหลือเศษ จะได้เชือกทั้งหมดกี่ท่อน")
        lcm = x * y // g
        # ค.ร.น. in place of ห.ร.ม. is the mistake the books warn about.
        return MathDraw("", str(ans), prompt=prompt,
                        distractors=_story.keep(lcm, g if ans != g else a + b, x + y, g // 2 or g + 1,
                                                x * y // (g * g) + a if ans == a * b else a + b + 1,
                                                answer=ans, lo=1))


@question_type("math.gcd_lcm_three_p6", display_name={"th": "ห.ร.ม. และ ค.ร.น. ของจำนวนนับสามจำนวน"},
               level={"th": "ป.6"}, topic="ห.ร.ม. และ ค.ร.น.")
class GcdLcmThreeP6(WordProblem):
    def expr(self, rng: Random):
        if rng.random() < 0.5:
            g = rng.randint(2, 12)
            while True:
                ms = rng.sample(range(2, 10), 3)
                if math.gcd(*ms) == 1 and max(ms) * g <= 120:
                    break
            nums = [g * m for m in ms]
            value = math.gcd(*nums)
            two = math.gcd(nums[0], nums[1])
            if rng.random() < 0.5:
                prompt = f"ห.ร.ม. ของ {nums[0]}, {nums[1]} และ {nums[2]} เท่ากับเท่าใด"
            else:
                prompt = (f"มีเชือกสามเส้นยาว {nums[0]}, {nums[1]} และ {nums[2]} เซนติเมตร ต้องการตัดทุกเส้นเป็น"
                          f"ท่อนยาวเท่ากันให้ยาวที่สุดโดยไม่เหลือเศษ แต่ละท่อนยาวกี่เซนติเมตร")
            # Stopping after two numbers, a common factor that is not the
            # greatest, and the ค.ร.น. instead.
            smaller = max(d for d in range(1, value) if value % d == 0) if value > 1 else value + 1
            wrongs = [two, smaller, math.lcm(*nums)]
        else:
            while True:
                nums = rng.sample(range(2, 16), 3)
                value = math.lcm(*nums)
                if value <= 360 and value != max(nums) and value < nums[0] * nums[1] * nums[2]:
                    break
            if rng.random() < 0.5:
                prompt = f"ค.ร.น. ของ {nums[0]}, {nums[1]} และ {nums[2]} เท่ากับเท่าใด"
            else:
                prompt = (f"ไฟสามดวงกะพริบทุก {nums[0]}, {nums[1]} และ {nums[2]} วินาที ถ้าเพิ่งกะพริบพร้อมกัน "
                          f"อีกกี่วินาทีจึงจะกะพริบพร้อมกันทั้งสามดวงอีกครั้ง")
            wrongs = [math.lcm(nums[0], nums[1]), nums[0] * nums[1] * nums[2], math.gcd(*nums), 2 * value]
        return MathDraw("", str(value), prompt=prompt,
                        distractors=_story.keep(*wrongs, answer=value, lo=1)[:3])


@question_type("math.gcd_lcm_relation_p6",
               display_name={"th": "ความสัมพันธ์ของ ห.ร.ม. และ ค.ร.น."},
               level=LEVEL, topic="ห.ร.ม. และ ค.ร.น.")
class GcdLcmRelationP6(WordProblem):
    def expr(self, rng: Random):
        g = rng.randint(2, 12)
        a, b = rng.sample(range(2, 9), 2)
        while math.gcd(a, b) != 1:
            a, b = rng.sample(range(2, 9), 2)
        x, y = g * a, g * b
        lcm = g * a * b
        return MathDraw("", str(y),
                        prompt=(f"จำนวนสองจำนวนมี ห.ร.ม. เท่ากับ {g} และ ค.ร.น. เท่ากับ {lcm} "
                                f"ถ้าจำนวนหนึ่งคือ {x} อีกจำนวนหนึ่งคืออะไร "
                                f"(ผลคูณของสองจำนวนเท่ากับผลคูณของ ห.ร.ม. และ ค.ร.น.)"),
                        distractors=_story.keep(lcm // x if lcm % x == 0 and lcm // x != y else y + g,
                                                lcm - x, g * lcm, lcm // g, answer=y, lo=1))

from fractions import Fraction  # noqa: E402
from math import gcd  # noqa: E402

from otk.core.content import text as _text_block  # noqa: E402
from otk.core.registry import QuestionType, question_type  # noqa: E402
from otk.kit.math_problems import ChoiceType, WordProblem  # noqa: E402
from otk.sets._support.math_p2 import _maths as _fixed_maths  # noqa: E402
from otk.sets._support.math_p4 import as_mixed  # noqa: E402
from otk.sets._support.math_p6 import LEVEL  # noqa: E402


def _g6(n: int) -> str:
    """A whole number in TeX with grouped thousands: 4{,}572{,}318."""
    return f"{n:,}".replace(",", "{,}")


def _gk6(*values: int, answer: int, lo: int = 0, hi: int | None = None) -> list[str]:
    """``story.keep`` for grouped numbers."""
    return [_g6(int(v)) for v in _story.keep(*values, answer=answer, lo=lo, hi=hi)]


def _d6(value: int, places: int) -> str:
    """An integer count of 10**-places as a decimal, trailing zeros dropped: (2350, 3) -> 2.35."""
    sign = "-" if value < 0 else ""
    whole, frac = divmod(abs(value), 10 ** places)
    digits = str(frac).rjust(places, "0").rstrip("0") if places else ""
    return f"{sign}{whole}.{digits}" if digits else f"{sign}{whole}"


def _dk6(*values: int, answer: int, places: int, lo: int = 0) -> list[str]:
    """``story.keep`` for decimals held as integer counts of 10**-places."""
    return [_d6(int(v), places) for v in _story.keep(*values, answer=answer, lo=lo)]


def _fk6(*values: Fraction, answer: Fraction) -> list[str]:
    """Distinct fraction distractors as TeX, the answer and non-positive values left out."""
    out: list[str] = []
    for v in values:
        if v > 0 and v != answer and as_mixed(v) not in out:
            out.append(as_mixed(v))
    return out


# ── More ห.ร.ม. and ค.ร.น. (2026-11): how many common factors, a common multiple, the smallest square of
# tiles, and buses leaving together ──


@question_type("math.common_factors_count_p6", display_name={"th": "นับตัวประกอบร่วม"},
               level=LEVEL, topic="ห.ร.ม. และ ค.ร.น.")
class CommonFactorsCountP6(WordProblem):
    def expr(self, rng: Random):
        while True:
            g = rng.choice((4, 6, 8, 9, 10, 12, 15, 16, 18, 20, 24))
            a, b = g * rng.randint(1, 6), g * rng.randint(1, 6)
            if a != b and gcd(a, b) == g:
                break
        right = sum(1 for k in range(1, g + 1) if g % k == 0)
        prompt = f"{a} และ {b} มีตัวประกอบร่วมทั้งหมดกี่จำนวน"
        # The ห.ร.ม. itself; one left out (1 or itself); the prime factors of the ห.ร.ม. only.
        primes = sum(1 for p in range(2, g + 1) if g % p == 0 and all(p % q for q in range(2, p)))
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_story.keep(g, right - 1, primes, right + 1, answer=right, lo=1))


@question_type("math.common_multiple_p6", display_name={"th": "จำนวนใดเป็นพหุคูณร่วม"},
               level=LEVEL, topic="ห.ร.ม. และ ค.ร.น.")
class CommonMultipleP6(QuestionType):
    """Fixed choices: a number from another draw could also be a common multiple."""

    def build(self, rng: Random, **params):
        while True:
            a, b = rng.sample((2, 3, 4, 5, 6, 8, 9, 10, 12), 2)
            if a % b and b % a:
                break
        lcm = a * b // gcd(a, b)
        right = lcm * rng.randint(1, 4)
        # A multiple of one only, the product's neighbour, and a multiple of one near the answer.
        only_a = next(v for v in range(right + a, right + 50 * a, a) if v % b)
        only_b = next(v for v in range(right + b, right + 50 * b, b) if v % a)
        wrongs = [only_a, only_b, right + 1 if (right + 1) % a or (right + 1) % b else right + 2]
        return _fixed_maths([_text_block(f"จำนวนใดเป็นพหุคูณร่วมของ {a} และ {b}")], str(right),
                            [str(w) for w in dict.fromkeys(wrongs) if w != right], self.topic)


@question_type("math.tiles_to_square_p6", display_name={"th": "เรียงกระเบื้องเป็นรูปสี่เหลี่ยมจัตุรัสที่เล็กที่สุด"},
               level=LEVEL, topic="ห.ร.ม. และ ค.ร.น.")
class TilesToSquareP6(WordProblem):
    def expr(self, rng: Random):
        while True:
            a, b = rng.sample(range(2, 13), 2)
            if a * b // gcd(a, b) <= 60:
                break
        side = a * b // gcd(a, b)
        right = (side // a) * (side // b)
        prompt = (f"นำกระเบื้องรูปสี่เหลี่ยมผืนผ้ากว้าง {a} ซม. ยาว {b} ซม. มาเรียงให้เป็นรูปสี่เหลี่ยมจัตุรัส"
                  "ที่เล็กที่สุดโดยไม่ตัดกระเบื้อง ต้องใช้กระเบื้องกี่แผ่น")
        # The side of the square; the tiles along one side; the product of the sides as the side.
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_story.keep(side, side // a, side // b + side // a, a * b,
                                                answer=right, lo=1))


@question_type("math.buses_together_p6", display_name={"th": "รถออกพร้อมกันอีกครั้งเวลาใด"},
               level=LEVEL, topic="ห.ร.ม. และ ค.ร.น.")
class BusesTogetherP6(ChoiceType):
    def compose(self, rng: Random):
        while True:
            a, b = rng.sample((6, 8, 9, 10, 12, 15, 18, 20, 24, 30), 2)
            lcm = a * b // gcd(a, b)
            if 30 <= lcm <= 120 and lcm not in (a, b):
                break
        start = rng.randint(6, 9)

        def at(minutes: int) -> str:
            h, m = divmod(start * 60 + minutes, 60)
            return f"{h}.{m:02d} น."

        right = at(lcm)
        wrongs = [at(a * b) if a * b != lcm else at(lcm + a), at(a + b), at(lcm - gcd(a, b)), at(lcm + gcd(a, b))]
        stem = (f"รถสายแรกออกทุก {a} นาที รถสายที่สองออกทุก {b} นาที ถ้าออกพร้อมกันเวลา {start}.00 น. "
                "จะออกพร้อมกันอีกครั้งเวลาใด")
        return stem, right, [w for w in dict.fromkeys(wrongs) if w != right][:3]


@question_type("math.gcd_lcm_product_model_p6", display_name={"th": "เลือกผลคูณตัวประกอบเฉพาะจากโจทย์ห.ร.ม.หรือค.ร.น."}, level={"th": "ป.6"}, topic="ห.ร.ม. และ ค.ร.น.")
class GcdLcmProductModelP6(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-6/4907-6-2567-2-2.pdf, ข้อ 1–4",))

    def compose(self,rng: Random):
        primes=(2,3,5,7)
        factors=sorted(rng.choices(primes,k=3))
        while len(set(factors))==1:
            factors=sorted(rng.choices(primes,k=3))
        target=math.prod(factors)
        wrongs={}
        for i in range(3):
            for prime in primes:
                changed=factors[:]
                changed[i]=prime
                changed.sort()
                value=math.prod(changed)
                if value!=target:
                    wrongs[value]=" × ".join(map(str,changed))
        if rng.choice((False,True)):
            multipliers=rng.sample(primes,3)
            a,b,c=(target*m for m in multipliers)
            prompt=(f"เชือกยาว {a}, {b} และ {c} เมตร แบ่งทุกเส้นให้ยาวเท่ากัน "
                    "ยาวที่สุดโดยไม่เหลือเศษ เลือกผลคูณตัวประกอบเฉพาะที่ใช้หาคำตอบ")
        else:
            a,b,c=(target//p for p in factors)
            prompt=(f"นักวิ่งใช้เวลาต่อรอบ {a}, {b} และ {c} นาที เริ่มที่จุดเดียวกันพร้อมกัน "
                    "อีกกี่นาทีจึงถึงจุดเริ่มต้นพร้อมกันอีกครั้งเป็นครั้งแรก เลือกผลคูณตัวประกอบเฉพาะที่ใช้หาคำตอบ")
        return prompt," × ".join(map(str,factors)),rng.sample(list(wrongs.values()),3)


@question_type("math.count_multiples_either_p6", display_name={"th": "นับจำนวนที่หารด้วย a หรือ b ลงตัวในช่วง"},
               level={"th": "ป.6"}, topic="ห.ร.ม. และ ค.ร.น.")
class CountMultiplesEitherP6(ChoiceType):
    """Multiples of a, plus multiples of b, minus the multiples of ค.ร.น.(a, b) counted twice."""
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/exam-venue/samsen-wittayalai/31202-Pre-test-.1-2567.pdf, ข้อ 1",
        "openthaiknowledge-bank/mathematics/exam-venue/stri-siriket/29648-2566-.1.pdf, ตอนที่ 2 ข้อ 2"))

    def compose(self, rng: Random):
        from math import lcm
        a, b = rng.sample((2, 3, 4, 5, 6, 8, 9, 10, 12, 15), 2)
        lo, hi = rng.randint(10, 100), rng.randint(200, 600)
        count = lambda d: hi // d - (lo - 1) // d
        both = rng.random() < 0.4
        answer = count(lcm(a, b)) if both else count(a) + count(b) - count(lcm(a, b))
        # The overlap not taken away; the product used instead of the ค.ร.น.; the range from 0.
        pool = (count(a) + count(b), count(a) + count(b) - count(a * b), hi // a + hi // b - hi // lcm(a, b),
                count(a * b), count(a) + count(b) - count(lcm(a, b)), count(lcm(a, b)))
        wrongs = [w for w in dict.fromkeys(pool) if w != answer]
        for extra in (answer + 1, answer - 1, answer + 2):
            if len(wrongs) >= 3:
                break
            if extra not in wrongs and extra != answer:
                wrongs.append(extra)
        how = "ทั้ง" if both else ""
        cond = f"หารด้วย {a} และ {b} ลงตัวทั้งคู่" if both else f"หารด้วย {a} หรือ {b} ลงตัว (อย่างน้อยหนึ่งจำนวน)"
        stem = f"จำนวนนับตั้งแต่ {lo} ถึง {hi} ที่{cond} มี{how}กี่จำนวน"
        return stem, str(answer), [str(w) for w in wrongs][:4]


# ── Pairs from their ห.ร.ม. and ค.ร.น. (2026-12) ──

def coprime_splits(k: int) -> list[tuple[int, int]]:
    """(m, n) with m < n, m·n = k and (m, n) = 1 (or m = n = 1 when k = 1)."""
    return [(m, k // m) for m in range(1, math.isqrt(k) + 1)
            if k % m == 0 and math.gcd(m, k // m) == 1 and (m < k // m or k == 1)]


def pairs_with_digits(g: int, lcm: int, digits: int) -> list[tuple[int, int]]:
    """The pairs a < b with ห.ร.ม. g and ค.ร.น. lcm whose members both have ``digits`` digits."""
    lo, hi = 10 ** (digits - 1), 10 ** digits - 1
    return [(g * m, g * n) for m, n in coprime_splits(lcm // g)
            if lo <= g * m <= hi and lo <= g * n <= hi]


def lcm_from_product_and_gap(product: int, gap: int) -> list[int]:
    """Every ค.ร.น. L with ab = product and L − ห.ร.ม. = gap.

    With g = (a, b) and L = gk: g²k = product and g(k − 1) = gap, so g² divides the product."""
    out = []
    for g in range(1, math.isqrt(product) + 1):
        if product % (g * g) == 0:
            k = product // (g * g)
            if g * (k - 1) == gap:
                out.append(g * k)
    return out


def _pool_pair_digits() -> list[tuple[int, int, int]]:
    """(g, lcm, digits) with exactly one pair of ``digits``-digit numbers, and a decoy pair that breaks it."""
    out = []
    for digits in (2, 3):
        for g in range(2, 10 ** (digits - 1)):
            for k in range(6, 200):
                splits = coprime_splits(k)
                if len(splits) >= 2 and len(pairs_with_digits(g, g * k, digits)) == 1:
                    out.append((g, g * k, digits))
    return out


def _pool_product_gap() -> list[tuple[int, int]]:
    """(ab, L − g) with exactly one ค.ร.น., from L = g·k, L ≤ 300."""
    out = []
    for g in range(2, 16):
        for k in range(2, 300 // g + 1):
            product, gap = g * g * k, g * (k - 1)
            if lcm_from_product_and_gap(product, gap) == [g * k]:
                out.append((product, gap))
    return out


_PAIR_DIGITS = _pool_pair_digits()
_PRODUCT_GAP = _pool_product_gap()


@question_type("math.gcd_lcm_pair_p6", display_name={"th": "หาจำนวนสองจำนวนจาก ห.ร.ม. และ ค.ร.น."},
               level=LEVEL, topic="ห.ร.ม. และ ค.ร.น.")
class GcdLcmPairP6(WordProblem):
    """Write a = gm and b = gn with (m, n) = 1; then ค.ร.น. = gmn and ab = g²mn. The splits of
    mn into coprime m, n are the candidate pairs, and the other condition picks one."""
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/upper-secondary/19995-2563-1-PDF-30-Rathcenter.pdf, ข้อ 2 และ 13",))

    def expr(self, rng: Random):
        if rng.random() < 0.5:
            g, lcm, digits = rng.choice(_PAIR_DIGITS)
            (a, b), = pairs_with_digits(g, lcm, digits)
            answer = a + b
            prompt = (f"กำหนดให้ a, b เป็นจำนวนเต็มบวก ซึ่งเป็นเลข {digits} หลักทั้งคู่ ถ้า ห.ร.ม. และ ค.ร.น. "
                      f"ของ a, b คือ {g} และ {lcm} ตามลำดับ แล้ว a + b มีค่าเท่าใด")
            # A split that breaks the digit condition; the ห.ร.ม. and ค.ร.น. added; a split
            # whose parts share a factor (so its ห.ร.ม. is not g).
            k = lcm // g
            others = [g * (m + n) for m, n in coprime_splits(k) if g * (m + n) != answer]
            shared = [g * (m + k // m) for m in range(2, math.isqrt(k) + 1)
                      if k % m == 0 and math.gcd(m, k // m) > 1]
            pool = (*others, g + lcm, *shared)
        else:
            product, gap = rng.choice(_PRODUCT_GAP)
            (answer,) = lcm_from_product_and_gap(product, gap)
            g = answer - gap
            prompt = (f"กำหนดให้ a, b เป็นจำนวนเต็มบวก ถ้า ab = {product} และ ค.ร.น. ของ a, b "
                      f"ลบด้วย ห.ร.ม. ของ a, b เท่ากับ {gap} แล้ว ค.ร.น. ของ a, b เท่ากับเท่าใด")
            # The ห.ร.ม. given instead; ค.ร.น. + ห.ร.ม.; mn (the ค.ร.น. divided by the ห.ร.ม.).
            pool = (g, answer + g, answer // g, gap)
        return MathDraw("", str(answer), prompt=prompt,
                        distractors=_story.keep(*pool, answer=answer, lo=1)[:3])



def quotient_makers(n: int) -> list[int]:
    """The whole numbers m < n for which n/(n − m) is a whole number: n − m runs over the divisors of n below n."""
    return [n - d for d in range(1, n) if n % d == 0]


_QUOTIENT_N = [n for n in range(12, 201) if len(quotient_makers(n)) >= 5]


@question_type("math.divisor_quotient_p6", display_name={"th": "จำนวนที่ทำให้ผลหารเป็นจำนวนนับ"},
               level=LEVEL, topic="ห.ร.ม. และ ค.ร.น.")
class DivisorQuotientP6(WordProblem):
    """n/(n − m) is a whole number exactly when n − m divides n, so n − m runs over the divisors of n
    smaller than n and m = n − d. Summing gives (number of such divisors)·n − (their sum)."""
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/upper-secondary/20001-2559-1-PDF-30-Rathcenter.pdf, ข้อ 28",))

    def expr(self, rng: Random):
        n = rng.choice(_QUOTIENT_N)
        ms = quotient_makers(n)
        proper = [n - m for m in ms]                     # the divisors d = n − m
        if rng.random() < 0.6:
            answer = sum(ms)
            prompt = (f"ให้ S เป็นเซตของจำนวนนับ m ที่น้อยกว่า {n} ซึ่งทำให้ "
                      f"{n} ÷ ({n} − m) เป็นจำนวนนับ ผลบวกของสมาชิกทั้งหมดใน S เท่ากับเท่าใด")
            # Added the divisors n − m instead of m; let m = n in too (÷ 0); left out m = n − 1 (d = 1).
            pool = (sum(proper), answer + n, answer - (n - 1))
        else:
            answer = len(ms)
            prompt = (f"ให้ S เป็นเซตของจำนวนนับ m ที่น้อยกว่า {n} ซึ่งทำให้ "
                      f"{n} ÷ ({n} − m) เป็นจำนวนนับ S มีสมาชิกกี่ตัว")
            # Counted every divisor of n (m = 0 too); dropped d = 1 as well; counted divisor pairs.
            pool = (answer + 1, answer - 1, (answer + 2) // 2)
        return MathDraw("", str(answer), prompt=prompt,
                        distractors=_story.keep(*pool, answer=answer, lo=1)[:3])
