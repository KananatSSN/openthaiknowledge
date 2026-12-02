"""การหาร

คณิตศาสตร์ · ป.2 · สสวท. พื้นฐาน
Indicators: ค 1.1 ป.2/*

Sets moved here from: math_p2, math_pictures_p2.
"""

from __future__ import annotations

from random import Random

from otk.core.content import text
from otk.core.provenance import Provenance
from otk.core.question import GeneratedQuestion
from otk.core.registry import QuestionType, question_type
from otk.kit import story as _story
from otk.kit.math_problems import MathDraw, MathType, WordProblem
from otk.sets._support.math_diagrams import _math_q
from otk.sets._support.math_p2 import _LEGS, LEVEL
from otk.sets._support.math_pictures import BY_KEY, _img, _near
from otk.sets._support.math_pictures_p2 import GROUPS, P2

PROVENANCE = Provenance("original")


def _division_story(rng: Random, total: int, per: int, share: bool) -> str:
    p = rng.choice(_story.NAMES)
    t = rng.choice(_story.THINGS)
    if share:
        return rng.choice((
            f"แบ่ง{t.noun} {total} {t.cl} ให้เด็ก {per} คน คนละเท่า ๆ กัน "
            f"เด็กแต่ละคนได้{t.noun}กี่{t.cl}",
            f"{p}มีเงิน {total} บาท แบ่งใส่กระปุกออมสิน {per} ใบ ใบละเท่า ๆ กัน "
            f"แต่ละใบมีเงินกี่บาท",
            f"ครูมีดินสอสี {total} แท่ง แจกให้นักเรียน {per} กลุ่ม กลุ่มละเท่า ๆ กัน "
            f"แต่ละกลุ่มได้ดินสอสีกี่แท่ง",
        ))
    animal, legs = rng.choice([x for x in _LEGS if x[1] == per] or [(None, 0)])
    stories = [
        f"จัด{t.noun} {total} {t.cl} ใส่ถุง ถุงละ {per} {t.cl} จะได้กี่ถุง",
        f"นักเรียน {total} คน แบ่งเป็นกลุ่ม กลุ่มละ {per} คน ได้กี่กลุ่ม",
        f"{p}มีเงิน {total} บาท ซื้อขนมชิ้นละ {per} บาท ได้กี่ชิ้น",
    ]
    if animal:
        stories.append(f"นับขา{animal}ได้ {total} ขา มี{animal}กี่ตัว")
    return rng.choice(stories)


@question_type("math.division_facts_p2",
               display_name={"th": "การหารลงตัว (ผลหารหนึ่งหลัก)"},
               level=LEVEL, topic="การหาร")
class DivisionFactsP2(MathType):
    def expr(self, rng: Random):
        b, q = rng.randint(2, 9), rng.randint(1, 9)
        a = b * q
        return MathDraw(rf"{a} \div {b}", str(q), prompt="จงหาผลหาร",
                        distractors=_story.keep(q + 1, q - 1, b, a - b, answer=q, lo=0))


@question_type("math.division_picture_p2", display_name={"th": "การหารจากภาพ"},
               level=P2, topic="การหาร")
class DivisionPictureP2(QuestionType):
    def build(self, rng: Random) -> GeneratedQuestion:
        g = rng.choice(GROUPS)
        kind = BY_KEY[g.kind]
        img = _img(g.asset_id, [g.kind])
        total = g.groups * g.size
        ask = rng.randrange(3)
        if ask == 0:
            # Sharing: how many each.
            return _math_q([text(f"แบ่ง{kind.thai} {total} {kind.unit} ใส่จาน {g.groups} ใบ "
                                 f"ใบละเท่า ๆ กัน ได้จานละกี่{kind.unit}"), img],
                           str(g.size), _near(g.size, g.groups, total - g.groups, lo=1), self.topic)
        if ask == 1:
            # Grouping: how many groups.
            return _math_q([text(f"จัด{kind.thai} {total} {kind.unit} ใส่จาน จานละ {g.size} "
                                 f"{kind.unit} ได้กี่จาน"), img],
                           str(g.groups), _near(g.groups, g.size, total - g.size, lo=1), self.topic)
        correct = f"{total} \\div {g.groups} = {g.size}"
        wrongs = [f"{total} - {g.groups} = {total - g.groups}",
                  f"{total} \\div {g.groups} = {g.size + 1}",
                  f"{g.groups} \\times {g.size} = {total + g.size}"]
        return _math_q([text(f"แบ่ง{kind.thai}ใส่จาน {g.groups} ใบ ใบละเท่า ๆ กัน "
                             "ประโยคสัญลักษณ์ใดตรงกับภาพ"), img], correct, wrongs, self.topic)


@question_type("math.division_remainder_p2",
               display_name={"th": "การหารไม่ลงตัว: ผลหารและเศษ"},
               level=LEVEL, topic="การหาร")
class DivisionRemainderP2(MathType):
    def expr(self, rng: Random):
        b = rng.randint(2, 9)
        q = rng.randint(1, 9)
        r = rng.randint(1, b - 1)
        a = b * q + r
        if rng.random() < 0.5:
            return MathDraw(rf"{a} \div {b}", str(q), prompt="ผลหารเท่ากับเท่าใด",
                            # The remainder read as the quotient; one too many.
                            distractors=_story.keep(r, q + 1, q - 1, answer=q, lo=0))
        return MathDraw(rf"{a} \div {b}", str(r), prompt="เศษเท่ากับเท่าใด",
                        distractors=_story.keep(q, b - r, r + b, r + 1, answer=r, lo=0))


@question_type("math.multiply_divide_relation_p2",
               display_name={"th": "ความสัมพันธ์ของการคูณและการหาร"},
               level=LEVEL, topic="การหาร")
class MultiplyDivideRelationP2(MathType):
    def expr(self, rng: Random):
        b, q = rng.randint(2, 9), rng.randint(2, 9)
        a = b * q
        sq = r"\square"
        kind = rng.randrange(3)
        if kind == 0:
            return MathDraw(rf"{q} \times {b} = {a} \quad\Rightarrow\quad {a} \div {b} = {sq}",
                            str(q), prompt="ใช้ความสัมพันธ์ของการคูณและการหาร หาจำนวนที่แทนใน □",
                            distractors=_story.keep(a, b, q + 1, a - b, answer=q))
        if kind == 1:
            return MathDraw(rf"{a} \div {sq} = {q}", str(b), prompt="จงหาจำนวนที่แทนใน □",
                            distractors=_story.keep(a * q if a * q <= 999 else a + q, a - q,
                                                    b + 1, q, answer=b))
        return MathDraw(rf"{sq} \div {b} = {q}", str(a), prompt="จงหาจำนวนที่แทนใน □",
                        distractors=_story.keep(q, b + q, a + b, a - b, answer=a))


@question_type("math.division_word_problem_p2",
               display_name={"th": "โจทย์ปัญหาการหาร (แบ่งเท่า ๆ กัน และจัดกลุ่ม)"},
               level=LEVEL, topic="การหาร")
class DivisionWordProblemP2(WordProblem):
    def expr(self, rng: Random):
        per, q = rng.randint(2, 9), rng.randint(2, 9)
        total = per * q
        share = rng.random() < 0.5
        return MathDraw("", str(q), prompt=_division_story(rng, total, per, share),
                        # Subtracting or multiplying instead of dividing.
                        distractors=_story.keep(total - per, total * per if total * per <= 999
                                                else q + 2, q + 1, q - 1, answer=q, lo=1))


# ── More dividing (2026-11): checking with multiplication, what is left over in a story, the missing
# dividend, the fact family, and the largest quotient ──
from otk.core.registry import question_type  # noqa: E402
from otk.kit.math_problems import ChoiceType, MathType, WordProblem  # noqa: E402
from otk.sets._support.math_p2 import LEVEL  # noqa: E402


@question_type("math.division_check_p2", display_name={"th": "ตรวจคำตอบการหารด้วยการคูณ"},
               level=LEVEL, topic="การหาร")
class DivisionCheckP2(ChoiceType):
    def compose(self, rng: Random):
        b, q = rng.randint(2, 9), rng.randint(2, 9)
        n = b * q
        right = f"{q} × {b} = {n}"
        # Sums of the same numbers, a product of the dividend, and a product with the wrong total.
        wrongs = [f"{n} × {b} = {n * b}", f"{q} + {b} = {q + b}", f"{q} × {b} = {n + b}"]
        return f"ข้อใดใช้ตรวจคำตอบของ {n} ÷ {b} = {q}", right, wrongs


@question_type("math.division_leftover_word_p2", display_name={"th": "โจทย์ปัญหาการหาร: เหลือเศษเท่าใด"},
               level=LEVEL, topic="การหาร")
class DivisionLeftoverWordP2(WordProblem):
    def expr(self, rng: Random):
        b = rng.randint(3, 9)
        q = rng.randint(2, 9)
        r = rng.randint(1, b - 1)
        n = b * q + r
        thing, cl = rng.choice((("ส้ม", "ผล"), ("ลูกอม", "เม็ด"), ("ดินสอ", "แท่ง"), ("ไข่ไก่", "ฟอง")))
        prompt = f"มี{thing} {n} {cl} จัดใส่ถุง ถุงละ {b} {cl} จะเหลือ{thing}ที่ไม่ได้ใส่ถุงกี่{cl}"
        # The number of bags instead; the bag size; what a full bag still needs.
        return MathDraw("", str(r), prompt=prompt,
                        distractors=_story.keep(q, b, b - r, r + 1, answer=r, lo=0))


@question_type("math.missing_dividend_p2", display_name={"th": "หาตัวตั้งในประโยคการหาร"},
               level=LEVEL, topic="การหาร")
class MissingDividendP2(MathType):
    def expr(self, rng: Random):
        b, q = rng.randint(2, 9), rng.randint(2, 9)
        right = b * q
        # Divided instead of multiplied (rounded); added; one table off.
        return MathDraw(rf"\square \div {b} = {q}", str(right), prompt="จำนวนใดเติมใน □ แล้วทำให้ประโยคเป็นจริง",
                        distractors=_story.keep(b + q, b * (q + 1), (b - 1) * q, q, answer=right, lo=1))


@question_type("math.fact_family_p2", display_name={"th": "ความสัมพันธ์ของการคูณและการหาร: ข้อใดไม่อยู่ในกลุ่ม"},
               level=LEVEL, topic="การหาร")
class FactFamilyP2(ChoiceType):
    def compose(self, rng: Random):
        a, b = rng.sample(range(2, 10), 2)
        n = a * b
        family = [f"{a} × {b} = {n}", f"{b} × {a} = {n}", f"{n} ÷ {a} = {b}", f"{n} ÷ {b} = {a}"]
        odd = rng.choice((f"{n} ÷ {a + b} = {a}", f"{a} ÷ {n} = {b}", f"{a} + {b} = {n}"))
        return f"ข้อใดไม่ได้อยู่ในกลุ่มความสัมพันธ์เดียวกับ {a}, {b} และ {n}", odd, rng.sample(family, 3)


@question_type("math.largest_quotient_p2", display_name={"th": "ผลหารใดมากที่สุดหรือน้อยที่สุด"},
               level=LEVEL, topic="การหาร")
class LargestQuotientP2(ChoiceType):
    def compose(self, rng: Random):
        while True:
            exprs = {}
            for _ in range(4):
                b, q = rng.randint(2, 9), rng.randint(2, 9)
                exprs[f"{b * q} ÷ {b}"] = q
            if len(exprs) == 4 and len(set(exprs.values())) == 4:
                break
        most = rng.random() < 0.5
        right = (max if most else min)(exprs, key=exprs.get)
        return f"ข้อใดมีผลหาร{'มากที่สุด' if most else 'น้อยที่สุด'}", right, [e for e in exprs if e != right]


@question_type("math.equal_packs_p2", display_name={"th": "หาจำนวนแพ็คจากจำนวนสิ่งของทั้งหมด"},
               level=LEVEL, topic="การหาร")
class EqualPacksP2(WordProblem):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-2/4178-2-2567-2-3.pdf, ข้อ 6",))

    def expr(self, rng: Random):
        each, packs = rng.randint(101, 199), rng.randint(2, 5)
        total = each * packs
        right = total // each
        return MathDraw("", str(right),
                        prompt=f"ถุงกระดาษ 1 แพ็ค มี {each} ใบ ต้องการใช้ {total} ใบ ต้องซื้อกี่แพ็คจึงจะได้จำนวนพอดี",
                        # Subtract just one pack; give objects per pack; give total objects.
                        distractors=[str(total - each), str(each), str(total)],
                        hint=rf"{total} \div {each} = {right}")


@question_type("math.unit_price_p2", display_name={"th": "หาราคาต่อชิ้นจากยอดเงินรวม"},
               level=LEVEL, topic="การหาร")
class UnitPriceP2(WordProblem):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-2/4163-2-2565-2-3.pdf, ตอนที่ 1 ข้อ 2, 7, 8",
        "openthaiknowledge-bank/mathematics/level/primary-2/4175-2-2567-2-3.pdf, ตอนที่ 1 ข้อ 6"))

    def expr(self, rng: Random):
        price = rng.randint(3, 99)
        half_dozen = rng.choice((True, False))
        count = 6 if half_dozen else rng.randint(2, 9)
        total = count * price
        answer = total // count
        quantity = "ครึ่งโหล" if half_dozen else f" {count} ใบ"
        return MathDraw("", str(answer),
                        prompt=f"ซื้อแก้วน้ำ{quantity} จ่ายเงินรวม {total} บาท แก้วน้ำราคาใบละกี่บาท",
                        # Wrong group size; subtract rather than divide; give the whole payment.
                        distractors=_story.keep(total // 12, total * count, total - count, total,
                                                answer=answer, lo=1),
                        hint=rf"{total} \div {count} = {answer}")


@question_type("math.quotient_remainder_story_p2", display_name={"th": "ตอบทั้งผลหารและเศษจากเรื่องราว"},
               level=LEVEL, topic="การหาร")
class QuotientRemainderStoryP2(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-2/4163-2-2565-2-3.pdf, ตอนที่ 1 ข้อ 9–15",
        "openthaiknowledge-bank/mathematics/level/primary-2/4175-2-2567-2-3.pdf, ตอนที่ 1 ข้อ 9–11, 13–14"))

    def compose(self, rng: Random):
        people, each = rng.randint(2, 9), rng.randint(2, 12)
        left = rng.randint(1, people - 1)
        total = people * each + left
        quotient, remainder = divmod(total, people)
        label = lambda q, r: f"คนละ {q} ชิ้น เหลือ {r} ชิ้น"
        right = label(quotient, remainder)
        wrongs = [label(quotient + 1, remainder), label(quotient, remainder + people),
                  label(remainder, quotient), label(quotient - 1, remainder + people)]
        return (f"มีขนม {total} ชิ้น แบ่งให้เพื่อน {people} คน คนละเท่า ๆ กัน "
                "ให้แต่ละคนมากที่สุดโดยไม่แบ่งชิ้นขนม จะได้คนละกี่ชิ้นและเหลือกี่ชิ้น",
                right, list(dict.fromkeys(wrongs)))


@question_type("math.least_remainder_p2", display_name={"th": "เลือกวิธีแบ่งที่เหลือเศษน้อยที่สุด"},
               level=LEVEL, topic="การหาร")
class LeastRemainderP2(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(
        "openthaiknowledge-bank/mathematics/level/primary-2/4175-2-2567-2-3.pdf, ตอนที่ 1 ข้อ 12",))

    def compose(self, rng: Random):
        while True:
            total = rng.randint(20, 99)
            by_remainder = {}
            for divisor in range(2, 10):
                by_remainder.setdefault(total % divisor, []).append(divisor)
            if len(by_remainder) >= 4:
                break
        remainders = rng.sample(sorted(by_remainder), 4)
        people = [rng.choice(by_remainder[r]) for r in remainders]
        best = people[remainders.index(min(remainders))]
        return (f"มีลูกอม {total} เม็ด แบ่งให้เพื่อนคนละเท่า ๆ กันและมากที่สุด "
                "เลือกแบ่งให้กี่คนจึงเหลือเศษน้อยที่สุด",
                f"{best} คน", [f"{n} คน" for n in people if n != best])

# ── Salesian ป.2 word-problem papers 4166 (2/2565) and 4169 (1/2565), 2026-12 ──
from otk.core import content as _content  # noqa: E402
from otk.kit import math_problems as _mp  # noqa: E402


class _Hinted(_mp.ChoiceType):
    HINT = ""

    def build(self, rng, **params):
        question = super().build(rng, **params)
        question.hint = [_content.text(self.HINT)]
        return question


@question_type("math.groups_and_leftover_p2", display_name={"th": "จัดเป็นกลุ่มเท่า ๆ กันแล้วบอกจำนวนกลุ่มและเศษ"}, level={"th": "ป.2"}, topic="การหาร")
class GroupsAndLeftoverP2(_Hinted):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-2/4166-2-2565-2-3.pdf, ข้อ 6–10",))
    HINT = "หาว่ากลุ่มละเท่านี้ได้กี่กลุ่มโดยใช้สูตรคูณ ที่เหลือซึ่งไม่ครบหนึ่งกลุ่มคือเศษ และเศษต้องน้อยกว่าขนาดกลุ่ม"

    def compose(self, rng):
        while True:
            size = rng.randint(3, 9)
            groups = rng.randint(4, 9)
            left = rng.randint(1, size - 1)
            total = size * groups + left
            # One group too many (and the leftover forced negative is skipped);
            # one group too few, so the leftover is a whole group too big; the
            # leftover miscounted by one.
            wrongs = [(groups - 1, left + size), (groups, left + 1 if left + 1 < size else left - 1),
                      (groups + 1, left)]
            if len({(groups, left), *wrongs}) == 4:
                break
        thing, cl, box = rng.choice((("น้อยหน่า", "ผล", "ถุง"), ("ดอกบัว", "ดอก", "กำ"),
                                     ("ขนม", "ชิ้น", "ถุง"), ("นักเรียน", "คน", "กลุ่ม")))
        label = lambda g, r: f"{g} {box} เหลือ {r} {cl}"
        return (f"มี{thing} {total} {cl} จัดเป็น{box} {box}ละ {size} {cl} "
                f"จะได้กี่{box} และเหลือ{thing}กี่{cl}",
                label(groups, left), [label(g, r) for g, r in wrongs])


@question_type("math.pool_then_pack_p2", display_name={"th": "รวมของสองกองแล้วจัดใส่ถุงเท่า ๆ กัน"}, level={"th": "ป.2"}, topic="การหาร")
class PoolThenPackP2(_Hinted):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-2/4151-2-2564-2-3.pdf, ข้อ 17",))
    HINT = "รวมของทั้งสองตะกร้าก่อน แล้วจึงหารด้วยจำนวนต่อถุง ถุงที่ไม่เต็มไม่นับ"

    def compose(self, rng):
        while True:
            size = rng.randint(3, 9)
            a, b = rng.randint(11, 60), rng.randint(11, 60)
            if (a + b > 99 or a % size == 0 or b % size == 0 or a % size + b % size < size
                    or a % 10 + b % 10 < 10):
                continue
            bags = (a + b) // size
            separate = a // size + b // size
            # Below: each basket packed on its own with both leftovers thrown
            # away; only the bigger basket packed; the carry dropped when adding
            # the baskets. Above: each basket packed on its own with a bag for
            # each leftover; an extra ten carried when adding.
            below = [separate, max(a, b) // size, (a + b - 10) // size]
            above = [separate + 2, (a + b + 10) // size]
            below = [v for v in dict.fromkeys(below) if v < bags]
            above = [v for v in dict.fromkeys(above) if v > bags]
            counts = [k for k in (1, 2, 3) if k <= len(below) and 3 - k <= len(above)]
            if counts:
                k = rng.choice(counts)
                wrongs = below[:k] + above[:3 - k]
                break
        thing, cl = rng.choice((("มังคุด", "ผล"), ("ส้ม", "ผล"), ("ไข่ไก่", "ฟอง"), ("มะนาว", "ลูก")))
        label = lambda v: f"{v} ถุง"
        return (f"ตะกร้าแรกมี{thing} {a} {cl} ตะกร้าที่สองมี {b} {cl} นำมารวมกันแล้วจัดใส่ถุง "
                f"ถุงละ {size} {cl} จะจัดได้เต็มถุงกี่ถุง", label(bags), [label(v) for v in wrongs])
