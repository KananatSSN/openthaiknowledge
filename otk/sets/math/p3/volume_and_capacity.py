"""ปริมาตรและความจุ

คณิตศาสตร์ · ป.3 · สสวท. พื้นฐาน
Indicators: ค 2.1 ป.3/*

Sets moved here from: math, math_measure_pictures, math_p3.
"""

from __future__ import annotations

from random import Random

from otk.core.content import image, text
from otk.core.provenance import Provenance
from otk.core.question import GeneratedQuestion
from otk.core.registry import QuestionType, question_type
from otk.kit import story as _story
from otk.kit.math_problems import MathDraw, WordProblem
from otk.sets._support.math_diagrams import _math_q
from otk.sets._support.math_measure_pictures import JUGS
from otk.sets._support.math_p3 import LEVEL
from otk.sets._support.math_pictures import _near

PROVENANCE = Provenance("original")


JUG_ALT = "ภาพเหยือกตวงที่มีขีดบอกปริมาตรเป็นมิลลิลิตร และมีน้ำอยู่"


_CAPACITY_TOPIC = "ปริมาตรและความจุ"


@question_type("math.convert_volume_p3",
               display_name={"th": "แปลงลิตรเป็นมิลลิลิตร"}, level={"th": "ป.3"},
               topic="ปริมาตรและความจุ")
class ConvertVolumeP3(WordProblem):
    def expr(self, rng: Random):
        lit = rng.randint(1, 20)
        p = rng.choice(_story.NAMES)
        prompt = rng.choice((
            f"{lit} ลิตร เท่ากับกี่มิลลิลิตร?",
            f"ถังใบหนึ่งจุน้ำได้ {lit} ลิตร ถังใบนี้จุน้ำได้กี่มิลลิลิตร",
            f"{p}ซื้อนมมา {lit} ลิตร เป็นนมกี่มิลลิลิตร",
        ))
        return MathDraw("", str(1000 * lit), prompt=prompt,
                        distractors=[str(100 * lit), str(10 * lit), str(500 * lit)])


@question_type("math.jug_picture_p3", display_name={"th": "อ่านปริมาตรจากเหยือกตวง"},
               level={"th": "ป.3"}, topic="ปริมาตรและความจุ")
class JugPictureP3(QuestionType):
    def build(self, rng: Random) -> GeneratedQuestion:
        j = rng.choice(JUGS)
        marks = j.level // j.step
        # One mark off either way; counting marks; reading each mark as 100.
        wrongs = [j.level + j.step, j.level - j.step, marks, marks * 100 if j.step != 100 else marks * 50]
        return _math_q([text("ในเหยือกมีน้ำกี่มิลลิลิตร"), image(j.asset_id, alt=JUG_ALT)],
                       str(j.level), _near(j.level, *wrongs, lo=1), self.topic)


@question_type("math.kitchen_measures_p3",
               display_name={"th": "ช้อนชา ช้อนโต๊ะ ถ้วยตวง และมิลลิลิตร"},
               level=LEVEL, topic=_CAPACITY_TOPIC)
class KitchenMeasuresP3(WordProblem):
    def expr(self, rng: Random):
        kind = rng.randrange(4)
        if kind == 0:
            n = rng.randint(2, 9)
            return MathDraw("", str(3 * n),
                            prompt=(f"กำหนดให้ 1 ช้อนโต๊ะ เท่ากับ 3 ช้อนชา "
                                    f"{n} ช้อนโต๊ะ เท่ากับกี่ช้อนชา"),
                            distractors=_story.keep(n + 3, n, 3 * n + 3, answer=3 * n))
        if kind == 1:
            n = rng.randint(2, 12)
            return MathDraw("", str(5 * n),
                            prompt=f"กำหนดให้ 1 ช้อนชา เท่ากับ 5 มิลลิลิตร ยาน้ำ {n} ช้อนชา เท่ากับกี่มิลลิลิตร",
                            distractors=_story.keep(n + 5, 15 * n, 5 * n + 5, answer=5 * n))
        if kind == 2:
            n = rng.randint(2, 8)
            return MathDraw("", str(15 * n),
                            prompt=(f"กำหนดให้ 1 ช้อนโต๊ะ เท่ากับ 15 มิลลิลิตร น้ำปลา {n} ช้อนโต๊ะ "
                                    f"เท่ากับกี่มิลลิลิตร"),
                            distractors=_story.keep(5 * n, n + 15, 15 * n + 15, answer=15 * n))
        cups = rng.randint(2, 6)
        return MathDraw("", str(16 * cups),
                        prompt=(f"กำหนดให้ 1 ถ้วยตวง เท่ากับ 16 ช้อนโต๊ะ แป้ง {cups} ถ้วยตวง "
                                f"เท่ากับกี่ช้อนโต๊ะ"),
                        distractors=_story.keep(cups + 16, 3 * 16 * cups, 16 * cups + 16,
                                                answer=16 * cups))


@question_type("math.capacity_word_problem_p3",
               display_name={"th": "โจทย์ปัญหาปริมาตรและความจุ (ลิตร มิลลิลิตร)"},
               level=LEVEL, topic=_CAPACITY_TOPIC)
class CapacityWordProblemP3(WordProblem):
    def expr(self, rng: Random):
        p = rng.choice(_story.NAMES)
        kind = rng.randrange(4)
        if kind == 0:
            length, ml = rng.randint(1, 9), rng.randrange(50, 1000, 50)
            ans = 1000 * length + ml
            return MathDraw("", str(ans),
                            prompt=f"น้ำ {length} ลิตร {ml} มิลลิลิตร เท่ากับกี่มิลลิลิตร",
                            distractors=_story.keep(100 * length + ml, length + ml, 10 * length + ml, answer=ans))
        if kind == 1:
            n, each = rng.randint(2, 8), rng.choice((150, 200, 250, 300, 350))
            ans = n * each
            return MathDraw("", str(ans),
                            prompt=f"{p}เทนมใส่แก้ว {n} ใบ ใบละ {each} มิลลิลิตร ใช้นมทั้งหมดกี่มิลลิลิตร",
                            distractors=_story.keep(n + each, ans + each, ans - each, answer=ans))
        if kind == 2:
            tank = rng.randint(2, 20)
            used_l, used_ml = rng.randint(0, tank - 1), rng.randrange(100, 1000, 100)
            used = 1000 * used_l + used_ml
            ans = 1000 * tank - used
            return MathDraw("", str(ans),
                            prompt=(f"ถังมีน้ำ {tank} ลิตร ใช้รดน้ำต้นไม้ไป {used_l} ลิตร {used_ml} "
                                    f"มิลลิลิตร เหลือน้ำในถังกี่มิลลิลิตร" if used_l else
                                    f"ถังมีน้ำ {tank} ลิตร ใช้รดน้ำต้นไม้ไป {used_ml} มิลลิลิตร "
                                    f"เหลือน้ำในถังกี่มิลลิลิตร"),
                            distractors=_story.keep(1000 * tank + used, ans + 1000, ans - 100,
                                                    answer=ans, lo=1))
        bottle = rng.choice((250, 500, 750))
        litres = rng.randint(1, 6)
        total = 1000 * litres
        n = total // bottle
        total = n * bottle
        length, ml = divmod(total, 1000)
        said = f"{length} ลิตร" + (f" {ml} มิลลิลิตร" if ml else "")
        return MathDraw("", str(n),
                        prompt=f"น้ำผลไม้ {said} แบ่งใส่ขวด ขวดละ {bottle} มิลลิลิตร ได้กี่ขวด",
                        distractors=_story.keep(n + 1, n * 2, n - 1, length, answer=n, lo=1))


# ── More volume and capacity (2026-11): bottles together, litres and millilitres as millilitres, pours to
# fill a tank, the largest capacity, what is left after pouring, and choosing the unit ──
from otk.core.registry import question_type  # noqa: E402
from otk.kit.concept_bank import Concept, ConceptBankType  # noqa: E402
from otk.kit.math_problems import ChoiceType, WordProblem  # noqa: E402
from otk.sets._support.math_p3 import LEVEL  # noqa: E402


def _l_ml(ml: int) -> str:
    litres, rest = divmod(ml, 1000)
    if litres and rest:
        return f"{litres} ลิตร {rest} มิลลิลิตร"
    return f"{litres} ลิตร" if litres else f"{rest} มิลลิลิตร"


@question_type("math.bottles_total_ml_p3", display_name={"th": "ปริมาตรรวมของน้ำหลายขวด"},
               level=LEVEL, topic="ปริมาตรและความจุ")
class BottlesTotalMlP3(WordProblem):
    def expr(self, rng: Random):
        n, each = rng.randint(2, 9), rng.choice((150, 200, 250, 300, 350, 500, 600, 750))
        right = n * each
        drink = rng.choice(("น้ำดื่ม", "นม", "น้ำผลไม้"))
        prompt = f"{drink} {n} ขวด ขวดละ {each} มิลลิลิตร รวมกันกี่มิลลิลิตร"
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_story.keep(n + each, (n + 1) * each, (n - 1) * each, right + 100, answer=right, lo=1))


@question_type("math.l_ml_to_ml_p3", display_name={"th": "เปลี่ยนลิตรและมิลลิลิตรเป็นมิลลิลิตร"},
               level=LEVEL, topic="ปริมาตรและความจุ")
class LMlToMlP3(WordProblem):
    def expr(self, rng: Random):
        litres, ml = rng.randint(1, 9), rng.choice((50, 100, 150, 250, 300, 400, 500, 750, 900))
        right = 1000 * litres + ml
        return MathDraw("", str(right), prompt=f"{litres} ลิตร {ml} มิลลิลิตร เท่ากับกี่มิลลิลิตร",
                        distractors=_story.keep(100 * litres + ml, 1000 * litres, litres + ml, 10 * litres + ml,
                                                answer=right, lo=1))


@question_type("math.pours_to_fill_p3", display_name={"th": "ต้องเทกี่ครั้งจึงเต็ม"},
               level=LEVEL, topic="ปริมาตรและความจุ")
class PoursToFillP3(WordProblem):
    def expr(self, rng: Random):
        jug = rng.choice((2, 3, 4, 5))
        times = rng.randint(3, 12)
        tank = jug * times
        prompt = f"ถังใบหนึ่งจุน้ำ {tank} ลิตร ใช้เหยือกขนาด {jug} ลิตรตักน้ำเทใส่ จะต้องเทกี่ครั้งน้ำจึงเต็มถัง"
        # Multiplied instead; one pour too many or too few.
        return MathDraw("", str(times), prompt=prompt,
                        distractors=_story.keep(tank * jug, times + 1, times - 1, tank - jug, answer=times, lo=1))


@question_type("math.largest_capacity_p3", display_name={"th": "ภาชนะใดจุได้มากที่สุดหรือน้อยที่สุด"},
               level=LEVEL, topic="ปริมาตรและความจุ")
class LargestCapacityP3(ChoiceType):
    def compose(self, rng: Random):
        values = rng.sample(range(5, 60), 4)
        texts = [(_l_ml(v * 100) if rng.random() < 0.5 else f"{v * 100} มิลลิลิตร") for v in values]
        most = rng.random() < 0.5
        pick = (max if most else min)(range(4), key=lambda i: values[i])
        return (f"ความจุใด{'มากที่สุด' if most else 'น้อยที่สุด'}", texts[pick],
                [t for i, t in enumerate(texts) if i != pick])


@question_type("math.pour_left_p3", display_name={"th": "เทน้ำใส่แก้วแล้วเหลือเท่าใด"},
               level=LEVEL, topic="ปริมาตรและความจุ")
class PourLeftP3(WordProblem):
    def expr(self, rng: Random):
        litres = rng.randint(1, 3)
        cup = rng.choice((150, 200, 250, 300))
        cups = rng.randint(2, 1000 * litres // cup - 1)
        right = 1000 * litres - cups * cup
        prompt = (f"เหยือกมีน้ำ {litres} ลิตร เทใส่แก้ว {cups} ใบ ใบละ {cup} มิลลิลิตร "
                  f"เหยือกเหลือน้ำกี่มิลลิลิตร")
        # A litre taken as 100 millilitres; one cup more or fewer; the water poured.
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_story.keep(abs(100 * litres - cups * cup), right - cup, right + cup, cups * cup,
                                                answer=right, lo=1))


@question_type("math.capacity_unit_p3", display_name={"th": "เลือกหน่วยปริมาตรให้เหมาะสม"},
               level=LEVEL, topic="ปริมาตรและความจุ")
class CapacityUnitP3(ConceptBankType):
    ITEMS = [
        Concept("น้ำในถังน้ำใบใหญ่ควรบอกเป็นหน่วยใด", "ลิตร", ("มิลลิลิตร", "ช้อนชา", "กิโลกรัม")),
        Concept("ยาน้ำหนึ่งช้อนควรบอกเป็นหน่วยใด", "มิลลิลิตร", ("ลิตร", "กิโลกรัม", "เมตร")),
        Concept("น้ำมันในถังรถยนต์ควรบอกเป็นหน่วยใด", "ลิตร", ("มิลลิลิตร", "กรัม", "เซนติเมตร")),
        Concept("นมหนึ่งกล่องเล็กควรบอกเป็นหน่วยใด", "มิลลิลิตร", ("ลิตร", "กิโลกรัม", "เมตร")),
        Concept("น้ำในสระว่ายน้ำควรบอกเป็นหน่วยใด", "ลิตร", ("มิลลิลิตร", "ช้อนโต๊ะ", "กรัม")),
    ]


@question_type("math.capacity_comparison_statement_p3", display_name={"th": "เลือกข้อความเปรียบเทียบความจุทศนิยม"}, level={"th": "ป.3"}, topic="ปริมาตรและความจุ")
class CapacityComparisonStatementP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-3/4352-3-2565-1-2.pdf, ข้อ 19",))

    def compose(self, rng: Random):
        a,b=rng.sample(range(10,100),2)
        large,small=("ถังน้ำ","กระป๋อง") if a>b else ("กระป๋อง","ถังน้ำ")
        gap=abs(a-b)
        def litres(value):
            return f"{value//10}.{value%10}"
        right=f"{large}จุได้มากกว่า{small} {litres(gap)} ลิตร"
        return (f"ถังน้ำจุได้ {litres(a)} ลิตร กระป๋องจุได้ {litres(b)} ลิตร ข้อใดสรุปได้ถูกต้อง",right,
                [f"{small}จุได้มากกว่า{large} {litres(gap)} ลิตร",
                 f"{large}จุได้มากกว่า{small} {litres(gap+1)} ลิตร",
                 f"{small}จุได้มากกว่า{large} {litres(gap+1)} ลิตร"])


@question_type("math.capacity_estimation_error_p3", display_name={"th": "หาความคลาดเคลื่อนความจุเป็นมิลลิลิตร"}, level={"th": "ป.3"}, topic="ปริมาตรและความจุ")
class CapacityEstimationErrorP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-3/4352-3-2565-1-2.pdf, ข้อ 20",))

    def compose(self, rng: Random):
        estimate,actual=rng.sample(range(10,61),2)
        gap=abs(estimate-actual)*100
        return (f"คาดคะเนความจุกระติก {estimate//10}.{estimate%10} ลิตร ตวงจริงได้ {actual//10}.{actual%10} ลิตร "
                "คาดคะเนคลาดเคลื่อนไปกี่มิลลิลิตร",str(gap),
                [str((estimate+actual)*100),str(gap+100),str(gap-100)])


@question_type("math.share_decimal_litres_p3", display_name={"th": "แบ่งลิตรที่เขียนเป็นทศนิยมแล้วตอบมิลลิลิตร"}, level={"th": "ป.3"}, topic="ปริมาตรและความจุ")
class ShareDecimalLitresP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-3/4352-3-2565-1-2.pdf, ข้อ 17",))

    def compose(self, rng: Random):
        cups,each=rng.randint(3,9),50*rng.randint(1,10)
        total=cups*each
        litres=f"{total//1000}.{total%1000//10:02d}"
        return (f"น้ำส้ม {litres} ลิตร แบ่งใส่แก้ว {cups} ใบเท่า ๆ กัน หมดพอดี "
                "แต่ละแก้วมีน้ำส้มกี่มิลลิลิตร",str(total//cups),
                [str(total),str(each*10),str(each//10)])


_P3_4351 = "openthaiknowledge-bank/mathematics/level/primary-3/4351-3-2565-1-3.pdf"


def _l_ml(ml: int) -> str:
    litres, rest = divmod(ml, 1000)
    if not litres:
        return f"{rest} มิลลิลิตร"
    return f"{litres} ลิตร {rest} มิลลิลิตร" if rest else f"{litres} ลิตร"


@question_type("math.mixed_capacity_sum_p3", display_name={"th": "รวมปริมาตรลิตรมิลลิลิตรที่มีการทด"}, level={"th": "ป.3"}, topic="ปริมาตรและความจุ")
class MixedCapacitySumP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(f"{_P3_4351}, ข้อ 6, 9",))
    HINT = "บวกมิลลิลิตรก่อน ถ้าเกิน 1,000 มิลลิลิตรให้ทดเป็น 1 ลิตร แล้วจึงบวกลิตร"

    def build(self, rng: Random, **params) -> GeneratedQuestion:
        question = super().build(rng, **params)
        question.hint = [text(self.HINT)]
        return question

    def compose(self, rng: Random):
        while True:
            a = rng.randint(1, 40) * 1000 + rng.randrange(10, 1000, 10)
            b = rng.randint(1, 30) * 1000 + rng.randrange(10, 1000, 10)
            if a % 1000 + b % 1000 > 1000:
                break
        total = a + b
        litres, rest = divmod(total, 1000)
        # Carry forgotten, carried twice, and the leftover มิลลิลิตร written one
        # place too high (20 read as 200).
        candidates = [total - 1000, total + 1000]
        candidates.append(litres * 1000 + (rest * 10 if rest < 100 else rest // 10))
        wrongs = [_l_ml(v) for v in candidates if v != total]
        if rng.choice((False, True)):
            stem = (f"โอ่งใบหนึ่งใส่น้ำครั้งแรก {_l_ml(a)} ครั้งที่สอง {_l_ml(b)} "
                    "แล้วน้ำเต็มโอ่งพอดี โอ่งใบนี้มีความจุกี่ลิตร กี่มิลลิลิตร")
        else:
            stem = (f"ผสมน้ำองุ่น {_l_ml(a)} กับน้ำส้ม {_l_ml(b)} ลงในภาชนะใบเดียวกัน "
                    "ภาชนะต้องมีความจุอย่างน้อยกี่ลิตร กี่มิลลิลิตร")
        return stem, _l_ml(total), wrongs


@question_type("math.capacity_top_up_p3", display_name={"th": "หาปริมาตรที่ต้องเติมให้เต็มภาชนะ"}, level={"th": "ป.3"}, topic="ปริมาตรและความจุ")
class CapacityTopUpP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(f"{_P3_4351}, ข้อ 7–8, 10",))
    HINT = "ความจุ − ปริมาตรที่มีอยู่ = ส่วนที่ต้องเติม ถ้ามิลลิลิตรลบไม่พอให้กระจาย 1 ลิตรเป็น 1,000 มิลลิลิตร"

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
        form = rng.choice(("mixed", "half", "ml"))
        if form == "ml":
            capacity = rng.randint(1, 2) * 1000
            have = rng.choice((150, 200, 250, 300, 400, 450))
            said = f"{have} มิลลิลิตร"
        else:
            while True:
                capacity = rng.randint(4, 15) * 1000 + rng.randrange(100, 500, 100)
                have = (rng.randint(2, capacity // 1000 - 1) * 1000
                        + (500 if form == "half" else rng.randrange(600, 1000, 100)))
                if have < capacity and have % 1000 > capacity % 1000:
                    break
            said = (f"{have // 1000} ลิตรครึ่ง" if form == "half" else _l_ml(have))
        need = capacity - have
        # Borrow forgotten (parts subtracted the other way), a whole litre too
        # many, and the two amounts added (or, for a bare มิลลิลิตร amount, the
        # given amount read back as the answer).
        no_borrow = (capacity // 1000 - have // 1000) * 1000 + abs(capacity % 1000 - have % 1000)
        candidates = [no_borrow, need + 1000, capacity + have if form != "ml" else have]
        wrongs = [_l_ml(v) for v in candidates if v > 0 and v != need]
        if form == "ml":
            return (f"ขวดใบใหญ่จุนม {_l_ml(capacity)} ขวดใบเล็กจุนม {said} "
                    "ขวดทั้งสองใบมีความจุต่างกันเท่าไร", _l_ml(need), wrongs)
        return (f"ถังใบหนึ่งมีน้ำอยู่ {said} ถังมีความจุ {_l_ml(capacity)} "
                "ต้องเติมน้ำอีกเท่าไรน้ำจึงจะเต็มถัง", _l_ml(need), wrongs)


# ── Salesian ป.3 word-problem final 4339 (1/2564), 2026-12 ──
_P3_4339 = "openthaiknowledge-bank/mathematics/level/primary-3/4339-3-2564-1-3.pdf"


@question_type("math.litre_ml_difference_p3", display_name={"th": "ผลต่างของปริมาตรเป็นลิตรและมิลลิลิตร"}, level={"th": "ป.3"}, topic="ปริมาตรและความจุ")
class LitreMlDifferenceP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(f"{_P3_4339}, ข้อ 7",))
    HINT = "ลบมิลลิลิตรก่อน ถ้าลบไม่พอให้กระจาย 1 ลิตรเป็น 1,000 มิลลิลิตร แล้วจึงลบลิตรที่เหลือ"

    def build(self, rng: Random, **params) -> GeneratedQuestion:
        question = super().build(rng, **params)
        question.hint = [text(self.HINT)]
        return question

    def compose(self, rng: Random):
        while True:
            a = rng.randint(8, 40) * 1000 + rng.randrange(10, 1000, 10)
            b = rng.randint(1, a // 1000 - 2) * 1000 + rng.randrange(10, 1000, 10)
            if a % 1000 >= b % 1000:
                continue
            answer = a - b
            # Below: a litre borrowed twice; only the litres written. Above:
            # the smaller มิลลิลิตร taken from the larger with no borrowing; the
            # borrowed litre never taken off.
            no_borrow = (a // 1000 - b // 1000) * 1000 + (b % 1000 - a % 1000)
            below = [v for v in (answer - 1000, answer // 1000 * 1000) if 0 < v < answer]
            above = [v for v in (no_borrow, answer + 1000) if v > answer]
            below, above = list(dict.fromkeys(below)), list(dict.fromkeys(above))
            counts = [k for k in (1, 2) if k <= len(below) and 3 - k <= len(above)]
            if counts:
                k = rng.choice(counts)
                wrongs = below[:k] + above[:3 - k]
                break
        story = rng.choice((
            "ตวงแป้งครั้งแรกได้ {a} ตวงครั้งที่สองได้ {b} ครั้งแรกได้มากกว่าครั้งที่สองเท่าไร",
            "ถังใบแรกมีน้ำ {a} ถังใบที่สองมีน้ำ {b} ถังใบแรกมีน้ำมากกว่าถังใบที่สองเท่าไร",
            "วันจันทร์ขายน้ำมะพร้าวได้ {a} วันอังคารขายได้ {b} วันจันทร์ขายได้มากกว่าวันอังคารเท่าไร",
        ))
        return story.format(a=_l_ml(a), b=_l_ml(b)), _l_ml(answer), [_l_ml(v) for v in wrongs]
