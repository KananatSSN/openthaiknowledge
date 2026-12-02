"""การบวกและการลบ

คณิตศาสตร์ · ป.3 · สสวท. พื้นฐาน
Indicators: ค 1.1 ป.3/5

Sets moved here from: math_gaps_primary.
"""

from __future__ import annotations

from otk.core.provenance import Provenance
from otk.core.registry import question_type
from otk.sets._support.math_gaps_primary import _AddSubLarge, _AddSubWordLarge, _MissingAddSubLarge

PROVENANCE = Provenance("original")


@question_type("math.add_sub_large_p3", display_name={"th": "บวกและลบจำนวนไม่เกิน 100,000"},
               level={"th": "ป.3"}, topic="การบวกและการลบ")
class AddSubLargeP3(_AddSubLarge):
    lo, hi = 1_000, 100_000


@question_type("math.missing_addsub_large_p3",
               display_name={"th": "หาตัวไม่ทราบค่าในประโยคการบวกและการลบ (ไม่เกิน 100,000)"},
               level={"th": "ป.3"}, topic="การบวกและการลบ")
class MissingAddSubLargeP3(_MissingAddSubLarge):
    lo, hi = 1_000, 100_000


@question_type("math.addsub_word_large_p3",
               display_name={"th": "โจทย์ปัญหาการบวกและการลบ (ไม่เกิน 100,000)"},
               level={"th": "ป.3"}, topic="การบวกและการลบ")
class AddSubWordLargeP3(_AddSubWordLarge):
    lo, hi = 1_000, 100_000


# ── More adding and subtracting (2026-11): three four-digit numbers, checking with the opposite operation,
# how many more, a missing digit, the largest result, money left after two buys, and two sums compared ──
from random import Random  # noqa: E402

from otk.core.content import text  # noqa: E402
from otk.core.question import GeneratedQuestion  # noqa: E402

from otk.core.registry import question_type  # noqa: E402
from otk.kit import story as _story  # noqa: E402
from otk.kit.math_problems import ChoiceType, MathDraw, MathType, WordProblem  # noqa: E402
from otk.sets._support.math_p3 import LEVEL  # noqa: E402


def _p3_no_carry(a: int, b: int) -> int:
    out, place = 0, 1
    while a or b:
        out += ((a % 10 + b % 10) % 10) * place
        a, b, place = a // 10, b // 10, place * 10
    return out


@question_type("math.add_three_four_digit_p3", display_name={"th": "บวกจำนวนสี่หลักสามจำนวน"},
               level=LEVEL, topic="การบวกและการลบ")
class AddThreeFourDigitP3(MathType):
    def expr(self, rng: Random):
        a, b, c = (rng.randint(1000, 9999) for _ in range(3))
        right = a + b + c
        # Only two added; carries dropped; a thousand off.
        return MathDraw(f"{a} + {b} + {c}", str(right), prompt="จงหาผลบวก",
                        distractors=_story.keep(a + b, _p3_no_carry(_p3_no_carry(a, b), c), right + 1000,
                                                right - 100, answer=right, lo=1))


@question_type("math.check_addsub_p3", display_name={"th": "ตรวจคำตอบการบวกและการลบ (ไม่เกิน 100,000)"},
               level=LEVEL, topic="การบวกและการลบ")
class CheckAddSubP3(ChoiceType):
    def compose(self, rng: Random):
        a = rng.randint(20000, 90000)
        b = rng.randint(1000, a - 5000)
        d = a - b
        if rng.random() < 0.5:
            return (f"ข้อใดใช้ตรวจคำตอบของ {a} − {b} = {d}", f"{d} + {b} = {a}",
                    [f"{a} + {b} = {a + b}", f"{a} + {d} = {a + d}", f"{d} + {b} = {a + 1000}"])
        return (f"ข้อใดใช้ตรวจคำตอบของ {d} + {b} = {a}", f"{a} − {b} = {d}",
                [f"{a} + {b} = {a + b}", f"{a} + {d} = {a + d}", f"{a} − {b} = {d + 1000}"])


@question_type("math.how_many_more_p3", display_name={"th": "โจทย์ปัญหามากกว่ากันเท่าใด (ไม่เกิน 100,000)"},
               level=LEVEL, topic="การบวกและการลบ")
class HowManyMoreP3(WordProblem):
    def expr(self, rng: Random):
        a = rng.randint(20000, 99000)
        b = rng.randint(10000, a - 1000)
        right = a - b
        what, unit = rng.choice((("ผู้ชมฟุตบอล", "คน"), ("ต้นกล้า", "ต้น"), ("ขวดพลาสติก", "ขวด")))
        x, y = rng.sample(("ปีที่แล้ว", "ปีนี้", "เดือนที่แล้ว", "เดือนนี้"), 2)
        prompt = f"{x}มี{what} {a} {unit} {y}มี {b} {unit} {x}มีมากกว่า{y}กี่{unit}"
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_story.keep(a + b, right + 1000, right - 100, right + 10, answer=right, lo=1))


@question_type("math.missing_digit_add_p3", display_name={"th": "หาเลขโดดที่หายไปในการบวก"},
               level=LEVEL, topic="การบวกและการลบ")
class MissingDigitAddP3(WordProblem):
    def expr(self, rng: Random):
        a, b = rng.randint(1000, 4999), rng.randint(1000, 4999)
        s = a + b
        pos = rng.randrange(4)
        digit = int(str(a)[pos])
        shown = "".join("□" if i == pos else ch for i, ch in enumerate(str(a)))
        prompt = f"{shown} + {b} = {s} เลขโดดใน □ คือเลขใด"
        # A neighbouring digit; the sum's digit in that place; the other number's digit there.
        return MathDraw("", str(digit), prompt=prompt,
                        distractors=_story.keep((digit + 1) % 10, (digit - 1) % 10, int(str(s)[-4 + pos]),
                                                int(str(b)[pos]), answer=digit, lo=0, hi=9))


@question_type("math.largest_result_p3", display_name={"th": "ผลบวกหรือผลลบใดมากที่สุด (ไม่เกิน 100,000)"},
               level=LEVEL, topic="การบวกและการลบ")
class LargestResultP3(ChoiceType):
    def compose(self, rng: Random):
        while True:
            exprs = {}
            for _ in range(4):
                a, b = rng.randint(10000, 50000), rng.randint(1000, 40000)
                if rng.random() < 0.5:
                    exprs[f"{a} + {b}"] = a + b
                else:
                    exprs[f"{a + b} − {b}"] = a
            if len(exprs) == 4 and len(set(exprs.values())) == 4:
                break
        most = rng.random() < 0.5
        right = (max if most else min)(exprs, key=exprs.get)
        return f"ข้อใดมีผลลัพธ์{'มากที่สุด' if most else 'น้อยที่สุด'}", right, [e for e in exprs if e != right]


@question_type("math.money_left_two_buys_p3", display_name={"th": "ซื้อของสองอย่างแล้วเหลือเงินเท่าใด"},
               level=LEVEL, topic="การบวกและการลบ")
class MoneyLeftTwoBuysP3(WordProblem):
    def expr(self, rng: Random):
        have = rng.choice((5000, 10000, 20000))
        a = rng.randint(have // 10, have // 2)
        b = rng.randint(have // 10, have - a - 100)
        right = have - a - b
        x, y = rng.sample(("พัดลม", "หม้อหุงข้าว", "จักรยาน", "โต๊ะ", "เก้าอี้", "ตู้หนังสือ"), 2)
        prompt = f"พ่อมีเงิน {have} บาท ซื้อ{x}ราคา {a} บาท และ{y}ราคา {b} บาท พ่อเหลือเงินกี่บาท"
        # Only one taken off; the two added on; the total spent.
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_story.keep(have - a, have - b, a + b, have - a + b, answer=right, lo=1))


@question_type("math.compare_two_sums_p3", display_name={"th": "ผลบวกสองชุดต่างกันเท่าใด"},
               level=LEVEL, topic="การบวกและการลบ")
class CompareTwoSumsP3(WordProblem):
    def expr(self, rng: Random):
        while True:
            a, b, c, d = (rng.randint(1000, 9000) for _ in range(4))
            if a + b != c + d:
                break
        if a + b < c + d:
            a, b, c, d = c, d, a, b
        right = (a + b) - (c + d)
        x, y = rng.sample(("ร้านแรก", "ร้านที่สอง"), 2)
        prompt = (f"สัปดาห์นี้{x}ขายได้ {a} บาท และ {b} บาท ส่วน{y}ขายได้ {c} บาท และ {d} บาท "
                  f"{x}ขายได้มากกว่า{y}กี่บาท")
        # One pair compared; everything added; a thousand off.
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_story.keep(abs(a - c), a + b + c + d, right + 1000, abs(b - d) + 1,
                                                answer=right, lo=1))


@question_type("math.comparison_amount_large_p3", display_name={"th": "หาจำนวนไม่เกินแสนจากข้อความมากหรือน้อยกว่า"}, level={"th": "ป.3"}, topic="การบวกและการลบ")
class ComparisonAmountLargeP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-3/4354-3-2565-1-3.pdf, ข้อ 5",))

    def compose(self,rng: Random):
        small,gap=rng.randint(10000,45000),rng.randint(1000,35000)
        large=small+gap
        form=rng.randrange(4)
        if form==0:
            stem=f"นาเก็บเงินได้ {small} บาท ธีเก็บได้มากกว่านา {gap} บาท ธีเก็บเงินได้กี่บาท"
            answer=large
        elif form==1:
            stem=f"ธีเก็บเงินได้ {large} บาท นาเก็บได้น้อยกว่าธี {gap} บาท นาเก็บเงินได้กี่บาท"
            answer=small
        elif form==2:
            stem=f"นาเก็บเงินได้น้อยกว่าธี {gap} บาท ถ้านาเก็บได้ {small} บาท ธีเก็บเงินได้กี่บาท"
            answer=large
        else:
            stem=f"ธีเก็บเงินได้มากกว่านา {gap} บาท ถ้าธีเก็บได้ {large} บาท นาเก็บเงินได้กี่บาท"
            answer=small
        # Opposite operation; ten-thousand-place carry errors.
        opposite=abs(small-gap) if answer==large else large+gap
        wrongs=list(dict.fromkeys(str(v) for v in (opposite,answer+10000,answer-10000,answer+1000) if v!=answer))
        return stem,str(answer),wrongs


@question_type("math.three_revenues_large_p3", display_name={"th": "รวมรายรับสามครั้งเมื่อมีจำนวนห้าหลัก"}, level={"th": "ป.3"}, topic="การบวกและการลบ")
class ThreeRevenuesLargeP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-3/4354-3-2565-1-3.pdf, ข้อ 14",))

    def compose(self,rng: Random):
        a,b,c=rng.randint(1000,9999),rng.randint(10000,39999),rng.randint(1000,39999)
        total=a+b+c
        wrongs=list(dict.fromkeys(str(v) for v in (a+b,a+c,b+c,total+10000) if v!=total))
        return (f"ร้านขายของวันแรกได้เงิน {a} บาท วันที่สอง {b} บาท วันที่สาม {c} บาท "
                "รายรับรวมสามวันเป็นกี่บาท",str(total),wrongs)


@question_type("math.bracket_missing_number_p3", display_name={"th": "หาจำนวนที่ขาดในประโยคบวกลบมีวงเล็บ"}, level={"th": "ป.3"}, topic="การบวกและการลบ")
class BracketMissingNumberP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-3/4355-3-2565-1-2.pdf, ข้อ 12",))

    def compose(self,rng: Random):
        a,b=rng.randint(10000,50000),rng.randint(2000,9000)
        x=rng.randint(101,b-1)
        mode=rng.randrange(3)
        if mode==0:
            shown=f"{a} + ({b} − □) = {a+b-x}"
            answer=x
        elif mode==1:
            shown=f"({a} + □) − {b} = {a+x-b}"
            answer=x
        else:
            shown=f"(□ − {b}) + {x} = {a-b+x}"
            answer=a
        # Wrong transfer signs and an unremoved outside term.
        values=(answer+b,abs(answer-b),answer+a,abs(answer-a),answer+a+b)
        wrongs=list(dict.fromkeys(str(v) for v in values if v!=answer))
        return f"จงหาจำนวนที่แทน □ ในประโยค {shown}",str(answer),wrongs


_P3_4360 = "openthaiknowledge-bank/mathematics/level/primary-3/4360-3-2567-2-3.pdf"


def _no_borrow_difference(a: int, b: int) -> int:
    """Column-wise |digit difference|, the borrow never taken: 12756 − 12104 → 652,
    but 4,515 − 1,782 → 3,273 rather than 2,733."""
    out, place = 0, 1
    while a or b:
        out += abs(a % 10 - b % 10) * place
        a, b, place = a // 10, b // 10, place * 10
    return out


# (thing compared, unit, larger-is word, the two objects).
_LARGER = (
    ("เส้นผ่านศูนย์กลาง", "กิโลเมตร", "ใหญ่กว่า", ("โลก", "ดาวศุกร์")),
    ("จำนวนประชากร", "คน", "มีประชากรมากกว่า", ("อำเภอเหนือ", "อำเภอใต้")),
    ("ความสูง", "เมตร", "สูงกว่า", ("ภูเขาลูกแรก", "ภูเขาลูกที่สอง")),
    ("ราคา", "บาท", "แพงกว่า", ("รถจักรยานยนต์", "ตู้เย็น")),
)


@question_type("math.which_larger_by_how_much_p3", display_name={"th": "บอกว่าสิ่งใดมากกว่าและมากกว่ากันเท่าไร"}, level={"th": "ป.3"}, topic="การบวกและการลบ")
class WhichLargerByHowMuchP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(f"{_P3_4360}, ข้อ 7",))
    HINT = "เทียบหลักจากซ้ายเพื่อหาว่าจำนวนใดมากกว่า แล้วนำจำนวนมากลบจำนวนน้อย ระวังการกระจายหลัก"

    def build(self, rng: Random, **params) -> GeneratedQuestion:
        question = super().build(rng, **params)
        question.hint = [text(self.HINT)]
        return question

    def compose(self, rng: Random):
        what, unit, verb, objects = rng.choice(_LARGER)
        while True:
            big = rng.randint(2000, 60000)
            small = big - rng.randint(150, 1999)
            diff = big - small
            slip = _no_borrow_difference(big, small)
            # The borrow mistake must change the answer, so every draw has one.
            if slip != diff and small > 1000:
                break
        winner, loser = rng.sample(objects, 2)
        values = {winner: big, loser: small}
        label = lambda a, b, d: f"{a}{verb} {b} อยู่ {d:,} {unit}"
        # Right winner with the borrow forgotten; the loser named with the
        # right difference or the borrow-free one.
        wrongs = [label(winner, loser, slip), label(loser, winner, diff), label(loser, winner, slip)]
        first, second = objects
        return (f"{first}มี{what} {values[first]:,} {unit} {second}มี{what} {values[second]:,} {unit} "
                f"ข้อใดบอกได้ถูกต้องว่าสิ่งใด{verb}และมากกว่ากันเท่าไร",
                label(winner, loser, diff), wrongs)


@question_type("math.cheaper_then_total_p3", display_name={"th": "หาราคาจากการเปรียบเทียบแล้วรวมสองรายการ"}, level={"th": "ป.3"}, topic="การบวกและการลบ")
class CheaperThenTotalP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(f"{_P3_4360}, ข้อ 14",))
    HINT = "หาราคาแบบ B จากคำว่าถูกกว่าหรือแพงกว่าก่อน แล้วจึงรวมราคาแบบ A กับแบบ B"

    def build(self, rng: Random, **params) -> GeneratedQuestion:
        question = super().build(rng, **params)
        question.hint = [text(self.HINT)]
        return question

    def compose(self, rng: Random):
        name = rng.choice(("บาส", "ฝน", "ต้น", "แพร"))
        item = rng.choice(("คอร์สเรียนออนไลน์", "แพ็กเกจทัวร์", "เครื่องดนตรี"))
        a = rng.randrange(8000, 40000, 100)
        d = rng.randrange(1000, 7000, 100)
        cheaper = rng.choice((True, False))
        b = a - d if cheaper else a + d
        total = a + b
        # Only B's price; A plus the difference (one step); the comparison
        # read the other way round.
        wrongs = [b, a + d if cheaper else a - d, 2 * a + d if cheaper else 2 * a - d]
        word = "ถูกกว่า" if cheaper else "แพงกว่า"
        label = lambda v: f"{v:,} บาท"
        return (f"{name}ดู{item} 2 แบบ แบบ A ราคา {a:,} บาท แบบ B ราคา{word}แบบ A อยู่ {d:,} บาท "
                f"ถ้า{name}ซื้อทั้งสองแบบต้องจ่ายเงินทั้งหมดเท่าไร",
                label(total), [label(v) for v in wrongs if v != total])


@question_type("math.income_then_expense_p3", display_name={"th": "โจทย์บวกลบสามจำนวนที่มีทั้งรับเพิ่มและจ่ายออก"}, level={"th": "ป.3"}, topic="การบวกและการลบ")
class IncomeThenExpenseP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(f"{_P3_4360}, ข้อ 12–13, 15",))
    HINT = "เงินหรือของที่ได้เพิ่มให้บวก ที่จ่ายหรือขายออกไปให้ลบ ทำตามลำดับเหตุการณ์ในโจทย์"

    def build(self, rng: Random, **params) -> GeneratedQuestion:
        question = super().build(rng, **params)
        question.hint = [text(self.HINT)]
        return question

    def compose(self, rng: Random):
        while True:
            stem, right, wrongs = self._compose_once(rng)
            if len({right, *wrongs}) == 4:
                return stem, right, wrongs

    def _compose_once(self, rng: Random):
        a = rng.randrange(5000, 40000, 1)
        b = rng.randrange(1000, 12000, 1)
        c = rng.randrange(1000, min(a, 9000), 1)
        if rng.choice((True, False)):
            # Two incomes, then one payment: a + b − c.
            name = rng.choice(("พลอย", "ป้าแมว", "ลุงชัย"))
            stem = (f"{name}ได้เงินเดือน {a:,} บาท และได้ค่าทำงานล่วงเวลาอีก {b:,} บาท "
                    f"ถ้าจ่ายค่าผ่อนรถไป {c:,} บาท {name}จะมีเงินเหลือเท่าไร")
            right = a + b - c
            # All three added, the payment forgotten, the overtime taken away.
            wrongs = [a + b + c, a + b, a - b - c]
            unit = "บาท"
        else:
            # Stock, sold, then made again: a − c + b.
            stem = (f"โรงงานผลิตแป้ง {a:,} กิโลกรัม ขายไป {c:,} กิโลกรัม แล้วผลิตเพิ่มอีก {b:,} กิโลกรัม "
                    "ขณะนี้โรงงานมีแป้งกี่กิโลกรัม")
            right = a - c + b
            wrongs = [a + b + c, a - c, a - c - b]
            unit = "กิโลกรัม"
        label = lambda v: f"{v:,} {unit}"
        return stem, label(right), [label(v) for v in wrongs if v > 0 and v != right]
