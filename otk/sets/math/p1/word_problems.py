"""โจทย์ปัญหา

คณิตศาสตร์ · ป.1 · สสวท. พื้นฐาน
Indicators: ค 1.1 ป.1/5

Sets moved here from: math, math_p1.
"""

from __future__ import annotations

from itertools import permutations
from random import Random

from otk.core.content import math as content_math
from otk.core.content import text
from otk.core.distractors import fixed
from otk.core.provenance import Provenance
from otk.core.question import GeneratedQuestion
from otk.core.registry import QuestionType, question_type
from otk.kit import story as _story
from otk.kit.math_problems import ChoiceType, MathDraw, WordProblem, _add_story, _no_carry_sum, _sub_story
from otk.sets._support.math_p1 import LEVEL

PROVENANCE = Provenance("original")


def _no_borrow_diff(a: int, b: int) -> int:
    """a - b taking the smaller digit from the larger in each place: 52 - 17 -> 45."""
    return abs(a // 10 - b // 10) * 10 + abs(a % 10 - b % 10)


def _compare_story(rng: Random, hi: int):
    """A comparison: how many more or fewer, or the other quantity from one.

    Returns ``(prompt, answer, the opposite-operation mistake)``.
    """
    p, q = _story.names(rng)
    t = rng.choice(_story.THINGS)
    big = rng.randint(6, hi)
    small = rng.randint(1, big - 1)
    gap = big - small
    kind = rng.randrange(8)
    if kind == 0:
        return (f"{p}มี{t.noun} {big} {t.cl} {q}มี{t.noun} {small} {t.cl} "
                f"{p}มี{t.noun}มากกว่า{q}กี่{t.cl}", gap, big + small)
    if kind == 1:
        return (f"{p}มี{t.noun} {big} {t.cl} {q}มี{t.noun} {small} {t.cl} "
                f"{q}มี{t.noun}น้อยกว่า{p}กี่{t.cl}", gap, big + small)
    if kind == 2:
        return (f"{p}มี{t.noun} {small} {t.cl} {q}มี{t.noun}มากกว่า{p} {gap} {t.cl} "
                f"{q}มี{t.noun}กี่{t.cl}", big, abs(small - gap))
    if kind == 3:
        return (f"{p}มี{t.noun} {big} {t.cl} {q}มี{t.noun}น้อยกว่า{p} {gap} {t.cl} "
                f"{q}มี{t.noun}กี่{t.cl}", small, big + gap)
    if kind == 4:
        # "ซึ่งมากกว่า" names the *other* person's amount: the classic trap is
        # to add because the sentence says มากกว่า.
        return (f"{p}มี{t.noun} {big} {t.cl} ซึ่งมากกว่า{q} {gap} {t.cl} "
                f"{q}มี{t.noun}กี่{t.cl}", small, big + gap)
    if kind == 5:
        return (f"{p}มี{t.noun} {small} {t.cl} ซึ่งน้อยกว่า{q} {gap} {t.cl} "
                f"{q}มี{t.noun}กี่{t.cl}", big, abs(small - gap))
    if kind == 6:
        c1, c2 = rng.sample(_story.COLOURS, 2)
        return (f"ริบบิ้น{c1}ยาว {big} เซนติเมตร ริบบิ้น{c2}ยาว {small} เซนติเมตร "
                f"ริบบิ้น{c1}ยาวกว่าริบบิ้น{c2}กี่เซนติเมตร", gap, big + small)
    return (f"ห้องเรียนหนึ่งมีนักเรียนหญิง {big} คน นักเรียนชาย {small} คน "
            f"นักเรียนหญิงมากกว่านักเรียนชายกี่คน", gap, big + small)


def _missing_part_story(rng: Random, hi: int):
    """The start or the change is unknown. Returns ``(prompt, answer, sentence,
    opposite-operation mistake)`` where ``sentence`` is the number sentence the
    story describes, with ``\\square`` for the unknown."""
    p, q = _story.names(rng)
    t = rng.choice(_story.THINGS)
    total = rng.randint(8, hi)
    part = rng.randint(2, total - 2)
    rest = total - part
    sq = r"\square"
    kind = rng.randrange(6)
    if kind == 0:     # start unknown, then gave some away
        return (f"{p}แบ่ง{t.noun}ให้{q}ไป {part} {t.cl} {p}ยังเหลือ{t.noun}อีก {rest} {t.cl} "
                f"เดิม{p}มี{t.noun}กี่{t.cl}", total, rf"{sq} - {part} = {rest}",
                abs(part - rest))
    if kind == 1:     # start unknown, then received some
        return (f"{rng.choice(_story.GIVERS)}ให้{t.noun}แก่{p}อีก {part} {t.cl} "
                f"ทำให้ตอนนี้{p}มี{t.noun} {total} {t.cl} เดิม{p}มี{t.noun}กี่{t.cl}",
                rest, rf"{sq} + {part} = {total}", total + part)
    if kind == 2:     # change unknown, received
        return (f"{p}มี{t.noun} {rest} {t.cl} ได้มาเพิ่มอีกจำนวนหนึ่ง "
                f"ตอนนี้มี{t.noun} {total} {t.cl} {p}ได้{t.noun}มาเพิ่มกี่{t.cl}",
                part, rf"{rest} + {sq} = {total}", total + rest)
    if kind == 3:     # change unknown, gave away
        return (f"{p}มี{t.noun} {total} {t.cl} แบ่งให้{q}ไปจำนวนหนึ่ง "
                f"เหลือ{t.noun} {rest} {t.cl} {p}แบ่งให้{q}ไปกี่{t.cl}",
                part, rf"{total} - {sq} = {rest}", total + rest)
    if kind == 4:     # how many more are needed
        return (f"{p}อยากสะสมสติกเกอร์ให้ครบ {total} แผ่น ตอนนี้มีอยู่ {rest} แผ่น "
                f"{p}ต้องสะสมสติกเกอร์เพิ่มอีกกี่แผ่น",
                part, rf"{rest} + {sq} = {total}", total + rest)
    toy = rng.choice(_story.TOYS)
    return (f"{toy}ราคา {total} บาท {p}มีเงินอยู่ {rest} บาท "
            f"{p}ต้องเก็บเงินเพิ่มอีกกี่บาทจึงจะซื้อ{toy}ได้",
            part, rf"{rest} + {sq} = {total}", total + rest)


# The six ways a ป.1 sentence can place two numbers and a box. Each entry
# solves for the box, or returns None when no whole number fits.
_SENTENCE_FORMS = {
    "{a} + {b} = \\square": lambda a, b: a + b,
    "{a} - {b} = \\square": lambda a, b: a - b if a >= b else None,
    "{a} + \\square = {b}": lambda a, b: b - a if b >= a else None,
    "{a} - \\square = {b}": lambda a, b: a - b if a >= b else None,
    "\\square + {a} = {b}": lambda a, b: b - a if b >= a else None,
    "\\square - {a} = {b}": lambda a, b: a + b,
}


def _sentence_distractors(rng: Random, x: int, y: int, answer: int) -> list[str]:
    """Sentences over the story's own two numbers whose box is not the answer.

    An equivalent sentence (□ − 5 = 7 for 5 + 7 = □) solves to the same number
    and is never offered: it would be a second right answer.
    """
    out = []
    for form, solve in _SENTENCE_FORMS.items():
        for a, b in ((x, y), (y, x)):
            value = solve(a, b)
            if value is not None and value != answer:
                out.append(form.format(a=a, b=b))
    rng.shuffle(out)
    return list(dict.fromkeys(out))


@question_type("math.add_word_problem",
               display_name={"th": "โจทย์ปัญหาการบวก"}, level={"th": "ป.1"},
               topic="โจทย์ปัญหา")
class AddWordProblem(WordProblem):
    def expr(self, rng: Random, hi: int = 50):
        a, b = rng.randint(1, hi), rng.randint(1, hi)
        total = a + b
        return MathDraw(
            "", rf"{total}",
            prompt=_add_story(rng, a, b),
            # Subtracting instead of adding, then the forgotten carry.
            distractors=_story.keep(abs(a - b), _no_carry_sum(a, b), total + 10,
                                    total + 1, answer=total, lo=1))


@question_type("math.sub_word_problem",
               display_name={"th": "โจทย์ปัญหาการลบ"}, level={"th": "ป.1"},
               topic="โจทย์ปัญหา")
class SubWordProblem(WordProblem):
    def expr(self, rng: Random, lo: int = 5, hi: int = 100):
        a = rng.randint(lo, hi)
        b = rng.randint(1, a - 1) if a > 1 else 1
        diff = a - b
        return MathDraw(
            "", rf"{diff}",
            prompt=_sub_story(rng, a, b),
            # Adding instead of subtracting, then the smaller-from-larger slip.
            distractors=_story.keep(a + b, _no_borrow_diff(a, b), diff + 1,
                                    diff - 1, answer=diff))


@question_type("math.compare_word_problem",
               display_name={"th": "โจทย์ปัญหาการเปรียบเทียบ (มากกว่า/น้อยกว่า)"},
               level=LEVEL, topic="โจทย์ปัญหา")
class CompareWordProblem(WordProblem):
    def expr(self, rng: Random, hi: int = 60):
        prompt, answer, flipped = _compare_story(rng, max(7, min(int(hi), 99)))
        return MathDraw("", str(answer), prompt=prompt,
                        distractors=_story.keep(flipped, answer + 1, answer - 1,
                                                answer + 10, answer=answer, lo=1))


@question_type("math.word_problem_number_sentence",
               display_name={"th": "เขียนประโยคสัญลักษณ์จากโจทย์ปัญหา"},
               level=LEVEL, topic="โจทย์ปัญหา")
class WordProblemNumberSentence(QuestionType):
    """Pick the ประโยคสัญลักษณ์ a story describes — the step the books ask for
    before any arithmetic."""

    def build(self, rng: Random, hi: int = 50) -> GeneratedQuestion:
        hi = max(10, min(int(hi), 99))
        kind = rng.randrange(3)
        if kind == 0:
            x, y = rng.randint(1, hi), rng.randint(1, hi)
            prompt, sentence, answer = _add_story(rng, x, y), rf"{x} + {y} = \square", x + y
        elif kind == 1:
            x = rng.randint(5, hi)
            y = rng.randint(1, x - 1)
            prompt, sentence, answer = _sub_story(rng, x, y), rf"{x} - {y} = \square", x - y
        else:
            prompt, answer, sentence, _ = _missing_part_story(rng, hi)
            nums = [int(n) for n in sentence.replace("\\square", "").split()
                    if n.isdigit()]
            x, y = nums
        wrongs = [w for w in _sentence_distractors(rng, x, y, answer) if w != sentence]
        return GeneratedQuestion(
            stem=[text(prompt), text("ประโยคสัญลักษณ์ใดตรงกับโจทย์นี้")],
            correct=[content_math(sentence)],
            distractors=fixed(*[[content_math(w)] for w in wrongs]),
            topic=self.topic,
        )


@question_type("math.missing_part_word_problem",
               display_name={"th": "โจทย์ปัญหา: หาจำนวนเดิมหรือจำนวนที่เปลี่ยนไป"},
               level=LEVEL, topic="โจทย์ปัญหา")
class MissingPartWordProblem(WordProblem):
    def expr(self, rng: Random, hi: int = 99):
        prompt, answer, _, flipped = _missing_part_story(rng, max(10, min(int(hi), 100)))
        return MathDraw("", str(answer), prompt=prompt,
                        distractors=_story.keep(flipped, answer + 1, answer - 1,
                                                answer + 10, answer=answer, lo=1))


# ── More word problems (2026-11): money left, how many more are needed, ages, bundles of ten, and a place
# in a line ──


@question_type("math.money_left_p1", display_name={"th": "โจทย์ปัญหาเงินที่เหลือ"},
               level=LEVEL, topic="โจทย์ปัญหา")
class MoneyLeftP1(WordProblem):
    def expr(self, rng: Random):
        p = rng.choice(_story.NAMES)
        have = rng.choice((20, 50, 100))
        cost = rng.randint(5, have - 3)
        right = have - cost
        snack = rng.choice(_story.SNACKS)
        prompt = f"{p}มีเงิน {have} บาท ซื้อ{snack}ราคา {cost} บาท {p}เหลือเงินกี่บาท"
        # Added instead; the digits taken smaller from larger; one off.
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_story.keep(have + cost, _no_borrow_diff(have, cost), right + 1, right - 1,
                                                answer=right, lo=1))


@question_type("math.more_needed_p1", display_name={"th": "โจทย์ปัญหาต้องหามาเพิ่มอีกเท่าใด"},
               level=LEVEL, topic="โจทย์ปัญหา")
class MoreNeededP1(WordProblem):
    def expr(self, rng: Random):
        p = rng.choice(_story.NAMES)
        t = rng.choice(_story.THINGS)
        want = rng.randint(12, 60)
        have = rng.randint(3, want - 2)
        right = want - have
        prompt = (f"{p}ต้องการ{t.noun} {want} {t.cl} ตอนนี้มีอยู่ {have} {t.cl} "
                  f"{p}ต้องหามาเพิ่มอีกกี่{t.cl}")
        # Added instead; what is already there; one off.
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_story.keep(want + have, have, right + 1, right - 1, answer=right, lo=1))


@question_type("math.age_word_p1", display_name={"th": "โจทย์ปัญหาเรื่องอายุ"},
               level=LEVEL, topic="โจทย์ปัญหา")
class AgeWordP1(WordProblem):
    def expr(self, rng: Random):
        p, q = _story.names(rng)
        age = rng.randint(5, 9)
        gap = rng.randint(2, 6)
        kind = rng.randrange(3)
        if kind == 0:
            right = age + gap
            prompt = f"ปีนี้{p}อายุ {age} ปี อีก {gap} ปี {p}จะอายุกี่ปี"
            wrong = age - gap
        elif kind == 1:
            right = age + gap
            prompt = f"{p}อายุ {age} ปี {q}อายุมากกว่า{p} {gap} ปี {q}อายุกี่ปี"
            wrong = age - gap
        else:
            right = age - gap if age > gap else age + gap
            if age > gap:
                prompt = f"{p}อายุ {age} ปี {q}อายุน้อยกว่า{p} {gap} ปี {q}อายุกี่ปี"
                wrong = age + gap
            else:
                prompt = f"{p}อายุ {age} ปี {q}อายุมากกว่า{p} {gap} ปี {q}อายุกี่ปี"
                wrong = age - gap
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_story.keep(wrong, age, gap, right + 1, answer=right, lo=1))


@question_type("math.tens_bundles_word_p1", display_name={"th": "โจทย์ปัญหากล่องละสิบ"},
               level=LEVEL, topic="โจทย์ปัญหา")
class TensBundlesWordP1(WordProblem):
    def expr(self, rng: Random):
        p = rng.choice(_story.NAMES)
        thing, box, cl = rng.choice((("ดินสอ", "กล่อง", "แท่ง"), ("ไข่ไก่", "แผง", "ฟอง"),
                                     ("ลูกอม", "ถุง", "เม็ด"), ("สีเทียน", "กล่อง", "แท่ง")))
        tens = rng.randint(2, 9)
        ones = rng.randint(1, 9)
        right = 10 * tens + ones
        prompt = (f"{p}มี{thing} {tens} {box} {box}ละ 10 {cl} และมีอีก {ones} {cl} "
                  f"{p}มี{thing}ทั้งหมดกี่{cl}")
        # The counts added as they stand; tens and ones swapped; the boxes only.
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_story.keep(tens + ones, 10 * ones + tens, 10 * tens, tens + 10 + ones,
                                                answer=right, lo=1))


@question_type("math.line_position_p1", display_name={"th": "โจทย์ปัญหาลำดับที่ในแถว"},
               level=LEVEL, topic="โจทย์ปัญหา")
class LinePositionP1(WordProblem):
    def expr(self, rng: Random):
        p = rng.choice(_story.NAMES)
        place = rng.randint(2, 9)
        behind = rng.randint(2, 9)
        right = place + behind
        prompt = (f"นักเรียนเข้าแถวตอนเรียงหนึ่ง {p}อยู่ลำดับที่ {place} นับจากหัวแถว "
                  f"ข้างหลัง{p}มีนักเรียนอีก {behind} คน แถวนี้มีนักเรียนทั้งหมดกี่คน")
        # Forgetting the child counted; counting them twice; only those behind.
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_story.keep(right - 1, right + 1, behind, place, answer=right, lo=1))


@question_type("math.dozen_change_p1", display_name={"th": "โจทย์ปัญหาหนึ่งโหล: เพิ่มหรือใช้ไป"},
               level=LEVEL, topic="โจทย์ปัญหา")
class DozenChangeP1(WordProblem):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-1/3999-1-2564-1-3.pdf, ตอนที่ 1 ข้อ 2, 15",))

    def expr(self, rng: Random):
        change = rng.randint(1, 11)
        what, unit = rng.choice((("ดินสอ", "แท่ง"), ("ปากกา", "ด้าม"), ("ไข่ไก่", "ฟอง")))
        adding = rng.choice((True, False))
        right = 12 + change if adding else 12 - change
        action = f"ได้มาเพิ่ม {change} {unit}" if adding else f"ใช้ไป {change} {unit}"
        ask = "มีทั้งหมด" if adding else "เหลือ"
        wrong_operation = 12 - change if adding else 12 + change
        return MathDraw("", str(right),
                        prompt=f"มี{what}หนึ่งโหล {action} {ask}กี่{unit}",
                        # A dozen treated as ten; reverse operation; report only the change.
                        distractors=_story.keep(10 + change if adding else abs(10 - change),
                                                wrong_operation, change, 12, right + 1, answer=right, lo=0),
                        hint=rf"12 {'+' if adding else '-'} {change} = {right}")


@question_type("math.equal_amount_total_p1", display_name={"th": "รวมจำนวนสองกลุ่มที่เท่ากัน"},
               level=LEVEL, topic="โจทย์ปัญหา")
class EqualAmountTotalP1(WordProblem):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-1/3999-1-2564-1-3.pdf, ตอนที่ 1 ข้อ 4",
        "openthaiknowledge-bank/mathematics/level/primary-1/4017-1-2567-2-3.pdf, ตอนที่ 1 ข้อ 7",
        "openthaiknowledge-bank/mathematics/level/primary-1/4020-1-2567-2-3.pdf, ตอนที่ 1 ข้อ 8"))

    def expr(self, rng: Random):
        amount = rng.randint(3, 49)
        right = amount + amount
        if rng.choice((True, False)):
            prompt = f"กล่อง ก มีลูกแก้ว {amount} ลูก กล่อง ข มีลูกแก้วเท่ากับกล่อง ก รวมทั้งสองกล่องมีลูกแก้วกี่ลูก"
        else:
            prompt = f"สมุดราคาเล่มละ {amount} บาท ซื้อสมุด 2 เล่ม ต้องจ่ายเงินกี่บาท"
        return MathDraw("", str(right), prompt=prompt,
                        # One group only; add group count; count a third group.
                        distractors=[str(amount), str(amount + 2), str(3 * amount)],
                        hint=rf"{amount} + {amount} = {right}")


@question_type("math.calendar_date_shift_p1", display_name={"th": "หาวันที่จากจำนวนวันที่ผ่านไป"},
               level=LEVEL, topic="โจทย์ปัญหา")
class CalendarDateShiftP1(WordProblem):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-1/4020-1-2567-2-3.pdf, ตอนที่ 1 ข้อ 9",))

    def expr(self, rng: Random):
        day, elapsed = rng.randint(3, 20), rng.randint(1, 7)
        later = day + elapsed
        if rng.choice((True, False)):
            right = later
            prompt = f"เมื่อ {elapsed} วันที่แล้วเป็นวันที่ {day} วันนี้เป็นวันที่เท่าไร (ยังอยู่ในเดือนเดียวกัน)"
            wrong = abs(day - elapsed)
        else:
            right = day
            prompt = f"อีก {elapsed} วันจะเป็นวันที่ {later} วันนี้เป็นวันที่เท่าไร (ยังอยู่ในเดือนเดียวกัน)"
            wrong = later + elapsed
        return MathDraw("", str(right), prompt=prompt,
                        # Reverse time direction; count the starting date as a passed day.
                        distractors=_story.keep(wrong, right - 1, right + 1, elapsed, answer=right, lo=1))


@question_type("math.compare_spending_totals_p1", display_name={"th": "เปรียบเทียบค่าใช้จ่ายรวมของแต่ละคน"},
               level=LEVEL, topic="โจทย์ปัญหา")
class CompareSpendingTotalsP1(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-1/4020-1-2567-2-3.pdf, ตอนที่ 1 ข้อ 10",))

    def compose(self, rng: Random):
        totals = rng.sample(range(5, 20), 4)
        people = ("ก", "ข", "ค", "ง")
        rows = []
        for name, total in zip(people, totals):
            first = rng.randint(1, total - 1)
            rows.append(f"คน {name} ซื้อขนม {first} บาท และซื้อน้ำ {total - first} บาท")
        least = people[totals.index(min(totals))]
        return ("\n".join(rows) + "\nใครจ่ายเงินรวมสองอย่างน้อยที่สุด",
                f"คน {least}",
                # Every other person has a strictly larger combined spend;
                # choosing by just one item's price can select a wrong person.
                [f"คน {name}" for name in people if name != least])


@question_type("math.purchase_from_balance_p1", display_name={"th": "หาของที่ซื้อจากเงินที่เหลือ"},
               level=LEVEL, topic="โจทย์ปัญหา")
class PurchaseFromBalanceP1(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-1/4020-1-2567-2-3.pdf, ตอนที่ 1 ข้อ 20",))

    def compose(self, rng: Random):
        goods = rng.sample(("ดินสอ", "สมุด", "ยางลบ", "ไม้บรรทัด", "กาว", "สีเทียน"), 4)
        prices = rng.sample(range(2, 20), 4)
        have = rng.randint(max(prices) + 1, 50)
        chosen = rng.randrange(4)
        left = have - prices[chosen]
        listed = " ".join(f"{g}ราคา {price} บาท" for g, price in zip(goods, prices))
        return (f"มีเงิน {have} บาท {listed} ซื้อของเพียง 1 อย่างแล้วเหลือเงิน {left} บาท ซื้ออะไร",
                goods[chosen], [g for i, g in enumerate(goods) if i != chosen])


@question_type("math.budget_conclusion_p1", display_name={"th": "สรุปว่าเงินพอ ขาด หรือเหลือ"},
               level=LEVEL, topic="โจทย์ปัญหา")
class BudgetConclusionP1(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-1/4017-1-2567-2-3.pdf, ตอนที่ 1 ข้อ 20",))

    def compose(self, rng: Random):
        price = rng.randint(10, 79)
        gap = rng.randint(1, 9)
        kind = rng.randrange(3)
        have = price + (-gap, 0, gap)[kind]
        labels = [f"เงินไม่พอ ต้องหาเพิ่ม {gap} บาท", "เงินพอดี ซื้อแล้วไม่เหลือเงิน",
                  f"เงินพอ ซื้อแล้วเหลือ {gap} บาท"]
        right = labels[kind]
        # Reverse shortage/surplus; assume exact payment; be off by one baht.
        wrong_gap = (f"เงินไม่พอ ต้องหาเพิ่ม {gap + 1} บาท" if kind == 0
                     else f"เงินพอ ซื้อแล้วเหลือ {gap + 1} บาท")
        return (f"มีเงิน {have} บาท ต้องการซื้อสมุดราคา {price} บาท ข้อใดสรุปได้ถูกต้อง",
                right, [label for label in labels if label != right] + [wrong_gap])


@question_type("math.multi_dozen_total_p1", display_name={"th": "รวมของหลายโหลกับของที่เพิ่มมา"},
               level=LEVEL, topic="โจทย์ปัญหา")
class MultiDozenTotalP1(WordProblem):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-1/3993-1-2564-2-3.pdf, ตอนที่ 1 ข้อ 2",))

    def expr(self, rng: Random):
        dozens, loose = rng.randint(2, 6), rng.randint(1, 11)
        total = sum([12] * dozens) + loose
        what, unit = rng.choice((("ดินสอ", "แท่ง"), ("ไข่ไก่", "ฟอง"), ("ขวดน้ำ", "ขวด")))
        return MathDraw("", str(total),
                        prompt=f"มี{what} {dozens} โหล ได้มาเพิ่มอีก {loose} {unit} มี{what}ทั้งหมดกี่{unit}",
                        # Treat each dozen as ten; use just one dozen; add group count.
                        distractors=_story.keep(dozens * 10 + loose, 12 + loose, dozens + loose,
                                                total - loose, answer=total, lo=1),
                        hint=" + ".join(["12"] * dozens + [str(loose)]) + f" = {total}")


@question_type("math.story_matches_sentence_p1", display_name={"th": "เลือกโจทย์ปัญหาที่ตรงกับประโยคสัญลักษณ์"},
               level=LEVEL, topic="โจทย์ปัญหา")
class StoryMatchesSentenceP1(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-1/4021-1-2567-2-2.pdf, ข้อ 11, 12, 15, 16",))

    def compose(self, rng: Random):
        a = rng.randint(5, 49)
        b = rng.randint(2, a - 2)
        adding = rng.choice((True, False))

        def story(add, change):
            if add:
                return f"มีสมุด {a} เล่ม ได้เพิ่ม {change} เล่ม ตอนนี้มีสมุดทั้งหมดกี่เล่ม"
            return f"มีสมุด {a} เล่ม แจกไป {change} เล่ม ตอนนี้เหลือสมุดกี่เล่ม"

        right = story(adding, b)
        return (f"โจทย์ปัญหาข้อใดตรงกับ {a} {'+' if adding else '−'} {b} = □",
                right,
                # Wrong operation; wrong change; both operation and change wrong.
                [story(not adding, b), story(adding, b + 1), story(not adding, b + 1)])


@question_type("math.ordered_sharing_p1", display_name={"th": "นับวิธีแบ่งของโดยผู้โตกว่าได้มากกว่า"}, level={"th": "ป.1"}, topic="โจทย์ปัญหา")
class OrderedSharingP1(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-1/10257-LPMC-Math-G1-No26-2568.pdf, ข้อ 6",))

    def compose(self, rng: Random):
        total = rng.randint(7, 24)
        ways = [(a, b, total-a-b) for a in range(1,total) for b in range(a+1,total)
                if b < total-a-b]
        answer = len(ways)
        # Include a zero share, forget ordering, or miss a valid case.
        zero = sum(1 for a in range(total) for b in range(a+1,total) if b < total-a-b)
        pool = [zero, answer * 6, answer - 1, answer + 1, total]
        wrongs = [str(x) for x in dict.fromkeys(pool) if x >= 0 and x != answer]
        return (f"แบ่งขนม {total} ห่อทั้งหมดให้เด็ก 3 คนที่อายุไม่เท่ากัน ทุกคนต้องได้อย่างน้อย 1 ห่อ "
                "คนที่โตกว่าต้องได้มากกว่าเสมอ แบ่งได้กี่แบบ", str(answer), wrongs)


@question_type("math.grid_relative_position_p1", display_name={"th": "หาตำแหน่งในแถวจากจำนวนคนรอบตัว"}, level={"th": "ป.1"}, topic="โจทย์ปัญหา")
class GridRelativePositionP1(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-1/10257-LPMC-Math-G1-No26-2568.pdf, ข้อ 7",))

    def compose(self, rng: Random):
        rows, cols = rng.choice((4,5)), rng.choice((4,5))
        front_more, left_more = rng.choice((False,True)), rng.choice((False,True))
        positions = [(r,c) for r in range(2,rows) for c in range(2,cols)
                     if ((r-1 > rows-r) if front_more else (r-1 < rows-r))
                     and ((c-1 > cols-c) if left_more else (c-1 < cols-c))]
        row,col = positions[0]
        answer = (row-1)*cols+col
        # Reverse front/back, left/right, or both.
        wrongs = [(rows-row)*cols+col, (row-1)*cols+cols-col+1,
                  (rows-row)*cols+cols-col+1]
        return (f"นักเรียนยืน {rows} แถว แถวละ {cols} คน ทุกคนหันหน้าไปด้านบนของผัง "
                "ใส่หมายเลขจากซ้ายไปขวา เริ่มแถวหน้าสุด แล้วต่อแถวถัดไป "
                "มีคนอยู่ทั้งสี่ด้านในแนวเดียวกัน "
                f"คนด้านหน้ามี{'มาก' if front_more else 'น้อย'}กว่าด้านหลัง "
                f"และคนด้านซ้ายมี{'มาก' if left_more else 'น้อย'}กว่าด้านขวา "
                "นักเรียนคนนั้นมีหมายเลขใด", str(answer), [str(n) for n in wrongs])


@question_type("math.pair_absence_p1", display_name={"th": "หาจำนวนคนมาเรียนเมื่อคู่ต่างกลุ่มไม่ครบ"}, level={"th": "ป.1"}, topic="โจทย์ปัญหา")
class PairAbsenceP1(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-1/10257-LPMC-Math-G1-No26-2568.pdf, ข้อ 8",))

    def compose(self, rng: Random):
        each = rng.randint(5, 20)
        absent = 2 * rng.randint(1,(each-1)//2)
        answer = each-absent
        return (f"ห้องเรียนมีนักเรียน {each*2} คน ชายหญิงเท่ากัน ปกติจับคู่ชายกับหญิงได้ครบ "
                f"วันนี้ผู้หญิงมาครบแต่ผู้ชายบางคนขาด ทำให้ผู้หญิง {absent} คนต้องจับคู่กันเอง "
                "วันนี้มีผู้ชายมาเรียนกี่คน", str(answer),
                [str(each), str(each-absent//2), str(each*2-absent)])


@question_type("math.balance_ball_swaps_p1", display_name={"th": "แลกลูกบอลให้น้ำหนักผลรวมเท่ากัน"}, level={"th": "ป.1"}, topic="โจทย์ปัญหา")
class BalanceBallSwapsP1(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-1/10257-LPMC-Math-G1-No26-2568.pdf, ข้อ 9",))

    def compose(self, rng: Random):
        n = rng.randint(5, 12)
        low = rng.randint(0,n-2)
        high = rng.choice(list(range(low+2,n+1,2)))
        first = [1]*(n-low)+[2]*low
        second = [1]*(n-high)+[2]*high
        gap = sum(second)-sum(first)
        answer = gap//2
        return (f"ถุง ก มีลูกบอลหมายเลข 1 จำนวน {n-low} ลูก หมายเลข 2 จำนวน {low} ลูก "
                f"ถุง ข มีลูกบอลหมายเลข 1 จำนวน {n-high} ลูก หมายเลข 2 จำนวน {high} ลูก "
                "แต่ละครั้งแลกลูกบอลจากแต่ละถุงถุงละหนึ่งลูก ต้องแลกอย่างน้อยกี่ครั้งจึงมีผลรวมหมายเลขเท่ากัน",
                str(answer), [str(x) for x in dict.fromkeys((gap, answer+1, 0, n)) if x != answer])


@question_type("math.overlap_circle_sums_p1", display_name={"th": "หาผลรวมส่วนไม่ซ้อนของวงกลมสามวง"}, level={"th": "ป.1"}, topic="โจทย์ปัญหา")
class OverlapCircleSumsP1(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-1/10257-LPMC-Math-G1-No26-2568.pdf, ข้อ 10",))

    def compose(self, rng: Random):
        left, right = rng.sample(range(1, 6), 2)
        total = left+right+rng.randint(1, 8)
        a,b,c = total-left, total-left-right, total-right
        answer = a+b+c
        values = [3*total-left-right, 3*total, total-left-right, answer+left+right]
        return (f"วงกลมสามวงเรียงซ้าย กลาง ขวา ซ้อนเฉพาะวงติดกัน "
                f"ส่วนซ้ายอย่างเดียวใส่ A ส่วนซ้ายกับกลางใส่ {left} ส่วนกลางอย่างเดียวใส่ B "
                f"ส่วนกลางกับขวาใส่ {right} ส่วนขวาอย่างเดียวใส่ C แต่ละวงรวมได้ {total} "
                "A + B + C เท่ากับเท่าใด", str(answer),
                [str(x) for x in dict.fromkeys(values) if x != answer])


@question_type("math.knockout_matches_p1", display_name={"th": "นับการแข่งขันแพ้คัดออก"}, level={"th": "ป.1"}, topic="โจทย์ปัญหา")
class KnockoutMatchesP1(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-1/10257-LPMC-Math-G1-No26-2568.pdf, ข้อ 21",))

    def compose(self, rng: Random):
        players = rng.randint(5,40)
        answer = players-1
        return (f"มีผู้เล่น {players} คน แข่งขันแบบแพ้คัดออกจนเหลือผู้ชนะคนเดียว "
                "แต่ละคู่แข่งจนมีผู้แพ้หนึ่งคน การเสมอไม่นับเป็นอีกคู่ ต้องมีคู่แข่งขันทั้งหมดกี่คู่",
                str(answer), [str(players),str(players//2),str(players+1)])


@question_type("math.reverse_double_balance_p1", display_name={"th": "ย้อนหาเงินเดิมเมื่อเงินที่เหลือเพิ่มเป็นสองเท่า"}, level={"th": "ป.1"}, topic="โจทย์ปัญหา")
class ReverseDoubleBalanceP1(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-1/10257-LPMC-Math-G1-No26-2568.pdf, ข้อ 29",))

    def compose(self, rng: Random):
        first, after_first = rng.randint(5,40), rng.randint(10,40)
        last = rng.randint(5,2*after_first-1)
        final = 2*after_first-last
        answer = first+after_first
        return (f"มีเงินจำนวนหนึ่ง ซื้อของเล่น {first} บาท พ่อให้เงินเพิ่มเท่ากับเงินที่เหลือขณะนั้น "
                f"จากนั้นซื้อขนม {last} บาท สุดท้ายเหลือ {final} บาท เดิมมีเงินกี่บาท",
                str(answer), [str(x) for x in dict.fromkeys((final+last+first,final+last,after_first,answer+last)) if x != answer])


@question_type("math.post_interval_distance_p1", display_name={"th": "หาระยะระหว่างเสาที่มีช่องห่างเท่ากัน"}, level=LEVEL, topic="โจทย์ปัญหา")
class PostIntervalDistanceP1(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=('openthaiknowledge-bank/mathematics/level/primary-1/11167-LPMC-Math-G1-No25-2567.pdf, ข้อ 3',))

    def compose(self, rng: Random):
        first = rng.randint(1, 7)
        last = first + rng.randint(2, 10)
        gap = rng.randint(2, 5)
        total = (last - first) * gap
        return (f"เสาเรียงแนวตรงจากต้นที่ 1 แต่ละคู่ที่ติดกันห่าง {gap} เมตร "
                f"เสาต้นที่ {first} ถึงต้นที่ {last} ห่างกี่เมตร", str(total),
                [str(n) for n in dict.fromkeys(((last - first + 1) * gap, (last - first - 1) * gap, last * gap, (last + 1) * gap)) if n != total])


@question_type("math.rank_both_ends_p1", display_name={"th": "หาจำนวนคนจากอันดับซ้ายและขวาของคนเดียวกัน"}, level=LEVEL, topic="โจทย์ปัญหา")
class RankBothEndsP1(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=('openthaiknowledge-bank/mathematics/level/primary-1/11167-LPMC-Math-G1-No25-2567.pdf, ข้อ 7',))

    def compose(self, rng: Random):
        left, right = rng.randint(2, 12), rng.randint(2, 12)
        total = left + right - 1
        return (f"เด็กยืนเรียงแถวเดียว นิดอยู่ลำดับที่ {left} จากซ้าย และลำดับที่ {right} จากขวา "
                "แถวนี้มีเด็กทั้งหมดกี่คน", str(total),
                [str(left + right), str(left + right + 1), str(left + right - 2)])


@question_type("math.possible_nth_weekday_p1", display_name={"th": "หาวันที่เป็นไปได้ของวันในสัปดาห์ครั้งที่กำหนด"}, level=LEVEL, topic="โจทย์ปัญหา")
class PossibleNthWeekdayP1(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=('openthaiknowledge-bank/mathematics/level/primary-1/11167-LPMC-Math-G1-No25-2567.pdf, ข้อ 9',))

    def compose(self, rng: Random):
        nth = rng.randint(1, 4)
        weekday = rng.choice(("จันทร์", "อังคาร", "พุธ", "พฤหัสบดี", "ศุกร์", "เสาร์", "อาทิตย์"))
        lo, hi = 7 * (nth - 1) + 1, 7 * nth
        day = rng.randint(lo, hi)
        wrongs = rng.sample([d for d in range(1, 29) if not lo <= d <= hi], 3)
        return (f"ยังไม่ทราบว่าวันที่ 1 ของเดือนตรงกับวันใด วันที่ใดอาจเป็นวัน{weekday}ครั้งที่ {nth} ของเดือน", str(day),
                [str(d) for d in wrongs])


@question_type("math.minimum_coins_p1", display_name={"th": "หาเหรียญน้อยที่สุดเพื่อรวมเงินได้พอดี"}, level=LEVEL, topic="โจทย์ปัญหา")
class MinimumCoinsP1(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=('openthaiknowledge-bank/mathematics/level/primary-1/11167-LPMC-Math-G1-No25-2567.pdf, ข้อ 12',))

    def compose(self, rng: Random):
        coins = sorted([1] + rng.sample((2, 5, 10), rng.randint(1, 3)))
        amount = rng.randint(20, 100)
        best = [0] + [amount + 1] * amount
        for n in range(1, amount + 1):
            best[n] = 1 + min(best[n - c] for c in coins if c <= n)
        answer = best[amount]
        # Round the count down, use an extra coin, or pay entirely in one-baht coins.
        pool = (amount // coins[-1], answer - 1, answer + 1, amount, answer + 2)
        return (f"มีเหรียญชนิดราคา {', '.join(map(str, coins))} บาท แต่ละชนิดมีไม่จำกัด "
                f"ไม่จำเป็นต้องใช้ครบทุกชนิด ต้องรวมให้ได้ {amount} บาทพอดี ใช้เหรียญน้อยที่สุดกี่เหรียญ", str(answer),
                [str(n) for n in dict.fromkeys(pool) if n != answer])


@question_type("math.minimum_bags_p1", display_name={"th": "หาจำนวนถุงน้อยที่สุดเมื่อถุงสุดท้ายใส่ไม่เต็มได้"}, level=LEVEL, topic="โจทย์ปัญหา")
class MinimumBagsP1(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=('openthaiknowledge-bank/mathematics/level/primary-1/11167-LPMC-Math-G1-No25-2567.pdf, ข้อ 16',))

    def compose(self, rng: Random):
        capacity = rng.randint(3, 9)
        full = rng.randint(2, 9)
        remainder = rng.randrange(capacity)
        total = capacity * full + remainder
        answer = (total + capacity - 1) // capacity
        pool = (full, answer - 1, answer + 1, total, remainder, answer + 2)
        return (f"ถุงแต่ละใบใส่ขนมได้มากที่สุด {capacity} ห่อ มีขนม {total} ห่อ "
                "ต้องใส่ขนมทั้งหมด ถุงสุดท้ายใส่ไม่เต็มได้ ใช้ถุงอย่างน้อยกี่ใบ", str(answer),
                [str(n) for n in dict.fromkeys(pool) if n != answer])


@question_type("math.distinct_fruit_assignment_p1", display_name={"th": "ใช้เงื่อนไขตัดตัวเลือกเมื่อแต่ละคนเลือกผลไม้ต่างกัน"}, level=LEVEL, topic="โจทย์ปัญหา")
class DistinctFruitAssignmentP1(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=('openthaiknowledge-bank/mathematics/level/primary-1/11167-LPMC-Math-G1-No25-2567.pdf, ข้อ 21',))

    def compose(self, rng: Random):
        people = rng.sample(("เอ", "บี", "ซี", "ดี"), 4)
        fruits = rng.sample(("ส้ม", "มะม่วง", "องุ่น", "เงาะ"), 4)
        a, b, c, d = people
        f, g, h, j = fruits
        clues = (f"{a}ไม่เลือก{f}และ{g}", f"{b}ไม่เลือก{f} {h} และ{j}", f"{c}ไม่เลือก{f} {g} และ{j}")
        target = rng.choice(people)
        allocations = [dict(zip(people, p)) for p in permutations(fruits)]
        valid = [p for p in allocations if p[a] not in (f, g) and p[b] not in (f, h, j) and p[c] not in (f, g, j)]
        answer = valid[0][target]
        return (f"{', '.join(people)} เลือกผลไม้คนละหนึ่งชนิด ไม่ซ้ำกันจาก {', '.join(fruits)} "
                + ' · '.join(clues) + f" {target}เลือกผลไม้ชนิดใด", answer, [x for x in fruits if x != answer])


@question_type("math.equalize_piles_p1", display_name={"th": "ย้ายสิ่งของน้อยที่สุดให้ทุกกองเท่ากัน"}, level=LEVEL, topic="โจทย์ปัญหา")
class EqualizePilesP1(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=('openthaiknowledge-bank/mathematics/level/primary-1/11167-LPMC-Math-G1-No25-2567.pdf, ข้อ 22',))

    def compose(self, rng: Random):
        mean = rng.randint(8, 12)
        a, b = rng.randint(1, 4), rng.randint(1, 4)
        c = rng.randint(1, a + b - 1)
        counts = [mean + a, mean + b, mean - c, mean - (a + b - c)]
        rng.shuffle(counts)
        target = sum(counts) // len(counts)
        answer = sum(n - target for n in counts if n > target)
        pool = (2 * answer, max(counts) - min(counts), max(counts) - target, answer + 1, sum(counts))
        return (f"ขนมในจานที่ 1 ถึง 4 มีจำนวน {', '.join(map(str, counts))} ชิ้นตามลำดับ "
                "หนึ่งครั้งย้ายขนมหนึ่งชิ้นจากจานหนึ่งไปอีกจาน ต้องย้ายน้อยที่สุดกี่ครั้งจึงเท่ากันทุกจาน", str(answer),
                [str(n) for n in dict.fromkeys(pool) if n != answer])


# ── Salesian ป.1 word-problem midterms 4008 (2/2565) and 4014 (1/2565), 2026-12 ──
from otk.core import content as _content  # noqa: E402
from otk.kit import math_problems as _mp  # noqa: E402

_P1_4008 = "openthaiknowledge-bank/mathematics/level/primary-1/4008-1-2565-2-3.pdf"


class _Hinted(_mp.ChoiceType):
    HINT = ""

    def build(self, rng, **params):
        question = super().build(rng, **params)
        question.hint = [_content.text(self.HINT)]
        return question


@question_type("math.amount_before_using_p1", display_name={"th": "หาจำนวนเดิมเมื่อรู้ส่วนที่ใช้ไปและส่วนที่เหลือ"}, level={"th": "ป.1"}, topic="โจทย์ปัญหา")
class AmountBeforeUsingP1(_Hinted):
    PROVENANCE = Provenance("adapted", sources=(f"{_P1_4008}, ข้อ 3, 5, 10",))
    HINT = "ของเดิม = ส่วนที่ใช้หรือขายไปแล้ว + ส่วนที่ยังเหลือ"

    def compose(self, rng):
        stories = (
            ("พี่กินลำไยไปแล้ว {a} ผล เหลืออีก {b} ผล เดิมมีลำไยทั้งหมดกี่ผล", "ผล"),
            ("ฉันอ่านการ์ตูนไปแล้ว {a} หน้า เหลือที่ยังไม่ได้อ่านอีก {b} หน้า การ์ตูนเล่มนี้มีกี่หน้า", "หน้า"),
            ("ร้านค้าขายรองเท้าไป {a} คู่ ยังเหลือรองเท้าอีก {b} คู่ เดิมร้านค้ามีรองเท้ากี่คู่", "คู่"),
        )
        story, unit = rng.choice(stories)
        while True:
            a, b = rng.randint(11, 59), rng.randint(11, 39)
            total = a + b
            # Subtracted instead of added; the carry forgotten; only one part.
            no_carry = (a // 10 + b // 10) * 10 + total % 10
            wrongs = [abs(a - b), no_carry, max(a, b)]
            if total <= 99 and len({total, *wrongs}) == 4:
                break
        label = lambda v: f"{v} {unit}"
        return story.format(a=a, b=b), label(total), [label(v) for v in wrongs]


@question_type("math.age_years_ago_p1", display_name={"th": "หาอายุเมื่อหลายปีที่แล้ว"}, level={"th": "ป.1"}, topic="โจทย์ปัญหา")
class AgeYearsAgoP1(_Hinted):
    PROVENANCE = Provenance("adapted", sources=(f"{_P1_4008}, ข้อ 20",))
    HINT = "เมื่อหลายปีที่แล้วอายุน้อยลง ให้ลบ อีกหลายปีข้างหน้าอายุมากขึ้น ให้บวก"

    def compose(self, rng):
        name = rng.choice(("โต๋", "ปู่", "ลุงชัย", "ป้านิด"))
        while True:
            now, years = rng.randint(25, 89), rng.choice((5, 10, 12, 15, 20, 21))
            past = now - years
            # Added instead of subtracted; the tens taken away but not the
            # ones (for years that are not whole tens, one ten too few); the
            # years themselves.
            wrongs = [now + years, past + 10, years]
            if past > 0 and now + years <= 99 and len({past, *wrongs}) == 4:
                break
        label = lambda v: f"{v} ปี"
        return (f"{name}อายุ {now} ปี เมื่อ {years} ปีที่แล้ว {name}อายุกี่ปี", label(past),
                [label(v) for v in wrongs])


# ── Salesian ป.1 word-problem midterm 3996 (2/2564), 2026-12 ──
_P1_3996 = "openthaiknowledge-bank/mathematics/level/primary-1/3996-1-2564-2-3.pdf"


@question_type("math.twin_ages_total_p1", display_name={"th": "อายุรวมของฝาแฝด"}, level={"th": "ป.1"}, topic="โจทย์ปัญหา")
class TwinAgesTotalP1(_Hinted):
    PROVENANCE = Provenance("adapted", sources=(f"{_P1_3996}, ข้อ 2",))
    HINT = "ฝาแฝดเกิดพร้อมกัน จึงอายุเท่ากัน อายุรวม = อายุของคนหนึ่ง + อายุของอีกคน"

    def compose(self, rng):
        pair = rng.choice((("แก้ม", "กุ้ง"), ("ต้นข้าว", "ต้นกล้า"), ("ปุยฝ้าย", "ปุยเมฆ"), ("ภูผา", "ภูฟ้า")))
        first, second = pair if rng.random() < 0.5 else pair[::-1]
        age = rng.randint(11, 32)
        total = age + age
        # Only one twin counted; the carry dropped (or an extra ten carried when
        # none was due); a third person counted.
        carry_slip = total - 10 if age % 10 >= 5 else total + 10
        wrongs = [age, carry_slip, 3 * age]
        label = lambda v: f"{v} ปี"
        return (f"{first}กับ{second}เป็นฝาแฝดกัน {first}อายุ {age} ปี สองคนรวมกันอายุกี่ปี",
                label(total), [label(v) for v in wrongs])


@question_type("math.one_dozen_and_more_p1", display_name={"th": "หนึ่งโหลกับจำนวนสองหลัก"}, level={"th": "ป.1"}, topic="โจทย์ปัญหา")
class OneDozenAndMoreP1(_Hinted):
    PROVENANCE = Provenance("adapted", sources=(f"{_P1_3996}, ข้อ 4",))
    HINT = "1 โหล = 12 เปลี่ยนโหลเป็น 12 ก่อน แล้วจึงบวกหรือลบ"

    def compose(self, rng):
        thing, unit = rng.choice((("จาน", "ใบ"), ("ไข่ไก่", "ฟอง"), ("ดินสอ", "แท่ง"), ("แก้วน้ำ", "ใบ")))
        if rng.random() < 0.5:
            more = rng.randint(13, 75)
            answer = 12 + more
            prompt = f"แม่มี{thing} 1 โหล ซื้อมาเพิ่มอีก {more} {unit} แม่มี{thing}ทั้งหมดกี่{unit}"
            # A dozen read as ten, as one, or counted twice.
            wrongs = [10 + more, 1 + more, 24 + more]
        else:
            have = rng.randint(30, 99)
            answer = have - 12
            prompt = f"ร้านมี{thing} {have} {unit} ขายไป 1 โหล ร้านเหลือ{thing}กี่{unit}"
            wrongs = [have - 10, have - 1, have - 24]
        label = lambda v: f"{v} {unit}"
        return prompt, label(answer), [label(v) for v in wrongs]


# ── ASMOPSS Thailand 2022 ป.1 national selection round (3538), 2026-12 ──
_P1_3538 = "openthaiknowledge-bank/mathematics/level/primary-1/3538-ASMOPSS-2565-.1.pdf"


def _balanced(rng, answer, below, above):
    """Three wrong choices, some below and some above the answer, so the
    answer does not sit at a fixed rank among the choices."""
    below = [v for v in dict.fromkeys(below) if v != answer and v >= 0]
    above = [v for v in dict.fromkeys(above) if v != answer and v not in below]
    counts = [k for k in (0, 1, 2, 3) if k <= len(below) and 3 - k <= len(above)]
    k = rng.choice(counts)
    return below[:k] + above[:3 - k]


@question_type("math.related_amounts_total_p1", display_name={"th": "หาจำนวนรวมของสามคนจากการเปรียบเทียบ"}, level={"th": "ป.1"}, topic="โจทย์ปัญหา")
class RelatedAmountsTotalP1(_Hinted):
    PROVENANCE = Provenance("adapted", sources=(f"{_P1_3538}, ข้อ 26",))
    HINT = "หาเงินของแต่ละคนก่อน: มากกว่าให้บวก น้อยกว่าคนอื่นแปลว่าคนอื่นมีมากกว่า จากนั้นนำเงินของทั้งสามคนมารวมกัน"

    def compose(self, rng):
        first, second, third = rng.sample(("ต้น", "ฝน", "ข้าว", "ภู", "ใบเตย", "ปลา"), 3)
        a, b, c = rng.randint(5, 20), rng.randint(2, 9), rng.randint(2, 9)
        answer = a + (a + b) + (a + c)
        # One child left out; "less than" taken as subtract; "more than" taken
        # as subtract; only the printed numbers added; a ten lost or added in
        # the carry.
        below = [answer - a, answer - 2 * c, answer - 2 * b, a + b + c, answer - 10]
        above = [answer + 10, answer + a]
        rng.shuffle(below)
        wrongs = _balanced(rng, answer, below, above)
        label = lambda v: f"{v} บาท"
        return (f"แม่แบ่งเงินให้ลูก 3 คน จนหมด {first}ได้ {a} บาท {second}ได้มากกว่า{first} {b} บาท "
                f"และ{first}ได้น้อยกว่า{third} {c} บาท ตอนแรกแม่มีเงินกี่บาท", label(answer), [label(v) for v in wrongs])


@question_type("math.digit_sum_count_p1", display_name={"th": "นับจำนวนสองหลักจากผลบวกของเลขโดด"}, level={"th": "ป.1"}, topic="โจทย์ปัญหา")
class DigitSumCountP1(_Hinted):
    PROVENANCE = Provenance("adapted", sources=(f"{_P1_3538}, ข้อ 29",))
    HINT = "เขียนจำนวนสองหลักที่ผลบวกของเลขโดดเท่ากับที่กำหนดทีละจำนวน แล้วนับเฉพาะจำนวนที่ตรงเงื่อนไข"

    def compose(self, rng):
        while True:
            total = rng.randint(6, 17)
            bound = rng.choice(range(10, 90, 10))
            matches = [n for n in range(10, 100) if n // 10 + n % 10 == total]
            answer = sum(n > bound for n in matches)
            if 1 <= answer < len(matches):
                break
        # Off by one in the listing, or the bound ignored.
        below = [answer - 1, answer - 2]
        above = [len(matches), answer + 1, answer + 2]
        wrongs = _balanced(rng, answer, below, above)
        return (f"จำนวนสองหลักที่มากกว่า {bound} และผลบวกของเลขโดดทั้งสองหลักเท่ากับ {total} มีกี่จำนวน",
                str(answer), [str(v) for v in wrongs])


@question_type("math.double_plus_equation_p1", display_name={"th": "หาค่าตัวอักษรที่บวกตัวเองสองครั้ง"}, level={"th": "ป.1"}, topic="โจทย์ปัญหา")
class DoublePlusEquationP1(_Hinted):
    PROVENANCE = Provenance("adapted", sources=(f"{_P1_3538}, ข้อ 18",))
    HINT = "นำจำนวนที่บวกเพิ่มไปลบออกจากผลลัพธ์ก่อน ส่วนที่เหลือคือ A สองตัวรวมกัน จึงแบ่งครึ่ง"

    def compose(self, rng):
        letter = rng.choice("ABKM")
        value, extra = rng.randint(2, 9), rng.randint(1, 9)
        result = 2 * value + extra
        # The halving forgotten; the extra added instead of taken away; the
        # extra ignored; an off-by-one in the subtraction.
        above = [result - extra, (result + extra) // 2 if (result + extra) % 2 == 0 else None, value + 1]
        below = [result // 2 if result % 2 == 0 else None, value - 1]
        above = [v for v in above if v is not None and v != value]
        below = [v for v in below if v is not None and v < value]
        above += [v for v in [value + 2] if v not in above]
        wrongs = _balanced(rng, value, below, above)
        return (f"ถ้า {letter} + {letter} + {extra} = {result} แล้ว {letter} มีค่าเท่าใด", str(value),
                [str(v) for v in wrongs])
