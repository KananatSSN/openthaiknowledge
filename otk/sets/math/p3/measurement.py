"""การวัด

คณิตศาสตร์ · ป.3 · สสวท. พื้นฐาน
Indicators: ค 2.1 ป.3/*

Sets moved here from: math, math_gaps_primary, math_p3.
"""

from __future__ import annotations

from random import Random

from otk.core.content import text
from otk.core.provenance import Provenance
from otk.core.question import GeneratedQuestion
from otk.core.registry import QuestionType, question_type
from otk.kit import story as _story
from otk.kit.math_problems import ChoiceType, MathDraw, WordProblem
from otk.sets._support.math_gaps_primary import _c, _choices, _cs
from otk.sets._support.math_p3 import LEVEL

PROVENANCE = Provenance("original")


# (object, typical amount, unit, kind of quantity). Each amount is what a
# ป.3 book would accept as a sensible estimate. The wrong choices keep the
# number and change the unit, so the question is about the size of a unit.
_ESTIMATES = (
    ("ความยาวของดินสอ", 18, "เซนติเมตร", "ยาว"),
    ("ความสูงของประตูห้องเรียน", 2, "เมตร", "ยาว"),
    ("ความหนาของเหรียญหนึ่งบาท", 2, "มิลลิเมตร", "ยาว"),
    ("ความยาวของมดตัวหนึ่ง", 5, "มิลลิเมตร", "ยาว"),
    ("ความสูงของโต๊ะนักเรียน", 70, "เซนติเมตร", "ยาว"),
    ("ความยาวของสนามฟุตบอล", 100, "เมตร", "ยาว"),
    ("ระยะทางจากกรุงเทพฯ ถึงเชียงใหม่", 700, "กิโลเมตร", "ยาว"),
    ("ความยาวของสมุดเล่มหนึ่ง", 25, "เซนติเมตร", "ยาว"),
    ("น้ำหนักของไข่ไก่หนึ่งฟอง", 60, "กรัม", "หนัก"),
    ("น้ำหนักของแตงโมหนึ่งผล", 3, "กิโลกรัม", "หนัก"),
    ("น้ำหนักของช้างหนึ่งตัว", 4, "เมตริกตัน", "หนัก"),
    ("น้ำหนักของนักเรียนชั้น ป.3 หนึ่งคน", 30, "กิโลกรัม", "หนัก"),
    ("น้ำหนักของยางลบหนึ่งก้อน", 20, "กรัม", "หนัก"),
    ("น้ำหนักของรถยนต์หนึ่งคัน", 1, "เมตริกตัน", "หนัก"),
    ("ความจุของแก้วน้ำหนึ่งใบ", 250, "มิลลิลิตร", "จุ"),
    ("ความจุของถังน้ำหนึ่งใบ", 10, "ลิตร", "จุ"),
    ("ความจุของช้อนชาหนึ่งช้อน", 5, "มิลลิลิตร", "จุ"),
    ("ความจุของอ่างอาบน้ำหนึ่งอ่าง", 200, "ลิตร", "จุ"),
)


_UNITS = {
    "ยาว": ("มิลลิเมตร", "เซนติเมตร", "เมตร", "กิโลเมตร"),
    "หนัก": ("กรัม", "กิโลกรัม", "เมตริกตัน", "ขีด"),
    "จุ": ("มิลลิลิตร", "ลิตร"),
}


# (what is measured, the tool, the kind of quantity). The wrong tools measure
# a different quantity, so exactly one choice can do the job.
_TOOLS = (
    ("ความยาวของดินสอ", "ไม้บรรทัด", "ยาว"),
    ("ความยาวของห้องเรียน", "ตลับเมตร", "ยาว"),
    ("รอบเอวของนักเรียน", "สายวัด", "ยาว"),
    ("น้ำหนักของผลไม้ที่ตลาด", "เครื่องชั่งสปริง", "หนัก"),
    ("น้ำหนักตัวของนักเรียน", "เครื่องชั่งน้ำหนักตัว", "หนัก"),
    ("น้ำหนักของรถบรรทุกที่บรรทุกข้าวสาร", "เครื่องชั่งรถบรรทุก", "หนัก"),
    ("ปริมาณน้ำ 2 ลิตร สำหรับทำอาหาร", "เหยือกตวง", "จุ"),
    ("ปริมาณยาน้ำ 5 มิลลิลิตร", "ช้อนตวง", "จุ"),
)


@question_type("math.convert_length_p3",
               display_name={"th": "แปลงหน่วยความยาว"}, level={"th": "ป.3"}, topic="การวัด")
class ConvertLengthP3(WordProblem):
    _UNITS = [("กิโลเมตร", "เมตร", 1000), ("เมตร", "เซนติเมตร", 100),
              ("เซนติเมตร", "มิลลิเมตร", 10)]

    def expr(self, rng: Random):
        src, dst, k = rng.choice(self._UNITS)
        x = rng.randint(1, 20)
        return MathDraw("", str(x * k),
                        prompt=f"{x} {src} เท่ากับกี่{dst}?",
                        distractors=[str(x * k // 10), str(x * k * 10), str(x)])


@question_type("math.estimate_measure_p3",
               display_name={"th": "คาดคะเนความยาว น้ำหนัก และปริมาตร"},
               level={"th": "ป.3"}, topic="การวัด")
class EstimateMeasureP3(QuestionType):
    def build(self, rng: Random, **params) -> GeneratedQuestion:
        thing, amount, unit, kind = rng.choice(_ESTIMATES)
        wrongs = [f"ประมาณ {amount} {u}" for u in _UNITS[kind] if u != unit]
        if kind == "จุ":
            # Two units only, so also offer amounts a hundred and a thousand times off.
            wrongs += [f"ประมาณ {amount * 100} {unit}", f"ประมาณ {amount * 1000} {unit}"]
        return _choices([text(f"เมื่อคาดคะเน {thing}น่าจะเป็นเท่าใด")],
                        f"ประมาณ {amount} {unit}", wrongs, self.topic)


@question_type("math.measuring_tool_p3",
               display_name={"th": "เลือกเครื่องมือวัดที่เหมาะสม"},
               level={"th": "ป.3"}, topic="การวัด")
class MeasuringToolP3(QuestionType):
    def build(self, rng: Random, **params) -> GeneratedQuestion:
        what, tool, kind = rng.choice(_TOOLS)
        wrongs = [t for _, t, k in _TOOLS if k != kind]
        rng.shuffle(wrongs)
        return _choices([text(f"ถ้าต้องการวัด{what} ควรใช้เครื่องมือใด")], tool, wrongs, self.topic)


@question_type("math.convert_weight_p3",
               display_name={"th": "แปลงกิโลกรัมเป็นกรัม"}, level={"th": "ป.3"}, topic="การวัด")
class ConvertWeightP3(WordProblem):
    def expr(self, rng: Random):
        kg = rng.randint(1, 20)
        p = rng.choice(_story.NAMES)
        goods = rng.choice(("ข้าวสาร", "น้ำตาลทราย", "ส้ม", "แป้ง"))
        prompt = rng.choice((
            f"{kg} กิโลกรัม เท่ากับกี่กรัม?",
            f"{p}ซื้อ{goods}หนัก {kg} กิโลกรัม {goods}หนักกี่กรัม",
            f"กระเป๋าเดินทางใบหนึ่งหนัก {kg} กิโลกรัม คิดเป็นกี่กรัม",
        ))
        return MathDraw("", str(1000 * kg), prompt=prompt,
                        distractors=[str(100 * kg), str(10 * kg),
                                     str(1000 * kg + 100)])


@question_type("math.metric_ton_p3",
               display_name={"th": "เมตริกตันและกิโลกรัม"},
               level={"th": "ป.3"}, topic="การวัด")
class MetricTonP3(WordProblem):
    def expr(self, rng: Random):
        kind = rng.randrange(4)
        t = rng.randint(2, 9)
        if kind == 0:
            return MathDraw("", _c(t * 1000), prompt=f"{t} เมตริกตัน เท่ากับกี่กิโลกรัม",
                            distractors=[_c(t * 100), _c(t * 10), _c(t * 10000)])
        if kind == 1:
            kg = rng.choice(range(50, 1000, 50))
            total = t * 1000 + kg
            return MathDraw("", _c(total), prompt=f"{t} เมตริกตัน {kg} กิโลกรัม เท่ากับกี่กิโลกรัม",
                            distractors=_cs(t * 100 + kg, t + kg, t * 1000 + kg * 10, answer=total))
        if kind == 2:
            sold = rng.choice(range(250, 1000, 50))
            left = t * 1000 - sold
            return MathDraw("", _c(left), prompt=(
                f"รถบรรทุกบรรทุกข้าวสาร {t} เมตริกตัน นำไปส่งร้านค้า {sold} กิโลกรัม "
                f"บนรถเหลือข้าวสารกี่กิโลกรัม"),
                distractors=_cs(t * 1000 + sold, t * 100 + sold, left + 100, answer=left))
        per, n = rng.choice((250, 400, 500)), rng.randint(3, 8)
        if per * n == 1000:
            n += 1
        total = per * n
        more = "มากกว่า" if total > 1000 else "น้อยกว่า"
        diff = abs(total - 1000)
        return MathDraw("", _c(diff), prompt=(
            f"ลังผลไม้ {n} ลัง หนักลังละ {per} กิโลกรัม ผลไม้ทั้งหมดหนัก{more} 1 เมตริกตัน "
            f"อยู่กี่กิโลกรัม"),
            distractors=_cs(total, abs(total - 100), diff + per, answer=diff))


@question_type("math.length_word_problem_p3",
               display_name={"th": "โจทย์ปัญหาความยาว (กิโลเมตร เมตร เซนติเมตร มิลลิเมตร)"},
               level=LEVEL, topic="การวัด")
class LengthWordProblemP3(WordProblem):
    def expr(self, rng: Random):
        p = rng.choice(_story.NAMES)
        kind = rng.randrange(4)
        if kind == 0:
            km, m = rng.randint(1, 9), rng.randrange(50, 1000, 50)
            ans = 1000 * km + m
            return MathDraw("", str(ans),
                            prompt=(f"ระยะทางจากบ้าน{p}ถึงโรงเรียน {km} กิโลเมตร {m} เมตร "
                                    f"คิดเป็นกี่เมตร"),
                            distractors=_story.keep(100 * km + m, km + m, 10000 * km + m,
                                                    answer=ans))
        if kind == 1:
            walk = rng.randrange(150, 1000, 50)
            km, m = rng.randint(1, 5), rng.randrange(100, 1000, 100)
            ans = walk + 1000 * km + m
            return MathDraw("", str(ans),
                            prompt=(f"{p}เดินไปป้ายรถ {walk} เมตร แล้วนั่งรถต่ออีก {km} "
                                    f"กิโลเมตร {m} เมตร {p}เดินทางทั้งหมดกี่เมตร"),
                            distractors=_story.keep(walk + km + m, walk + 100 * km + m,
                                                    ans - walk, answer=ans))
        if kind == 2:
            cm, mm = rng.randint(5, 30), rng.randint(1, 9)
            ans = 10 * cm + mm
            thing = rng.choice(("ดินสอ", "ตะปู", "ใบไม้", "ยางลบ", "กิ่งไม้"))
            return MathDraw("", str(ans),
                            prompt=f"{thing}ยาว {cm} เซนติเมตร {mm} มิลลิเมตร คิดเป็นกี่มิลลิเมตร",
                            distractors=_story.keep(100 * cm + mm, cm + mm, 10 * cm, answer=ans))
        piece = rng.choice((20, 25, 50))
        metres = rng.randint(2, 9)
        ans = 100 * metres // piece
        return MathDraw("", str(ans),
                        prompt=(f"ริบบิ้นยาว {metres} เมตร ตัดเป็นเส้นละ {piece} เซนติเมตร "
                                f"ได้ริบบิ้นกี่เส้น"),
                        # Dividing metres by centimetres without converting.
                        distractors=_story.keep(10 * metres // piece or metres, piece * metres,
                                                ans + 1, ans // 2, answer=ans, lo=1))


@question_type("math.weight_word_problem_p3",
               display_name={"th": "โจทย์ปัญหาน้ำหนัก (กิโลกรัม กรัม)"},
               level=LEVEL, topic="การวัด")
class WeightWordProblemP3(WordProblem):
    def expr(self, rng: Random):
        p = rng.choice(_story.NAMES)
        kind = rng.randrange(4)
        if kind == 0:
            k1, g1 = rng.randint(1, 4), rng.randrange(100, 1000, 50)
            k2, g2 = rng.randint(1, 4), rng.randrange(100, 1000, 50)
            x, y = rng.sample(("ส้ม", "มะม่วง", "องุ่น", "มังคุด", "เงาะ"), 2)
            ans = 1000 * (k1 + k2) + g1 + g2
            return MathDraw("", str(ans),
                            prompt=(f"แม่ซื้อ{x} {k1} กิโลกรัม {g1} กรัม และ{y} {k2} กิโลกรัม "
                                    f"{g2} กรัม รวมหนักกี่กรัม"),
                            distractors=_story.keep(100 * (k1 + k2) + g1 + g2,
                                                    1000 * (k1 + k2) + g1 + g2 - 1000,
                                                    k1 + k2 + g1 + g2, answer=ans))
        if kind == 1:
            bag = rng.randint(1, 5)
            used = rng.randrange(150, 1000 * bag, 50)
            ans = 1000 * bag - used
            return MathDraw("", str(ans),
                            prompt=f"{p}มีน้ำตาล {bag} กิโลกรัม ใช้ทำขนมไป {used} กรัม เหลือน้ำตาลกี่กรัม",
                            distractors=_story.keep(1000 * bag + used, abs(100 * bag - used),
                                                    ans + 100, answer=ans, lo=1))
        if kind == 2:
            n, g = rng.randint(3, 12), rng.randrange(150, 900, 50)
            ans = n * g
            return MathDraw("", str(ans),
                            prompt=f"กล่องใส่ขนมหนักกล่องละ {g} กรัม {n} กล่องหนักกี่กรัม",
                            distractors=_story.keep(n + g, ans + g, ans - g, answer=ans))
        a, b = sorted(rng.sample(range(1200, 9000, 50), 2), reverse=True)
        ka, ga = divmod(a, 1000)
        return MathDraw("", str(a - b),
                        prompt=(f"แตงโมผลแรกหนัก {ka} กิโลกรัม {ga} กรัม ผลที่สองหนัก {b} กรัม "
                                f"ผลแรกหนักกว่าผลที่สองกี่กรัม"),
                        distractors=_story.keep(a + b, abs(ka * 100 + ga - b), a - b + 1000,
                                                answer=a - b, lo=1))


# ── More measuring (2026-11): kilometres and metres as metres, centimetres and millimetres as millimetres,
# and a two-leg route ──
from otk.core.registry import question_type  # noqa: E402
from otk.kit.math_problems import WordProblem  # noqa: E402
from otk.sets._support.math_p3 import LEVEL  # noqa: E402


@question_type("math.km_m_to_m_p3", display_name={"th": "เปลี่ยนกิโลเมตรและเมตรเป็นเมตร"},
               level=LEVEL, topic="การวัด")
class KmMToMP3(WordProblem):
    def expr(self, rng: Random):
        km, m = rng.randint(1, 9), rng.randint(5, 995)
        right = 1000 * km + m
        # A kilometre taken as 100 metres; the metres left out; the numbers added.
        return MathDraw("", str(right), prompt=f"{km} กิโลเมตร {m} เมตร เท่ากับกี่เมตร",
                        distractors=_story.keep(100 * km + m, 1000 * km, km + m, 10 * km + m, answer=right, lo=1))


@question_type("math.cm_mm_to_mm_p3", display_name={"th": "เปลี่ยนเซนติเมตรและมิลลิเมตรเป็นมิลลิเมตร"},
               level=LEVEL, topic="การวัด")
class CmMmToMmP3(WordProblem):
    def expr(self, rng: Random):
        cm, mm = rng.randint(2, 40), rng.randint(1, 9)
        right = 10 * cm + mm
        # A centimetre taken as 100 millimetres; the millimetres left out; the numbers added.
        return MathDraw("", str(right), prompt=f"{cm} เซนติเมตร {mm} มิลลิเมตร เท่ากับกี่มิลลิเมตร",
                        distractors=_story.keep(100 * cm + mm, 10 * cm, cm + mm, right + 10, answer=right, lo=1))


@question_type("math.route_distance_p3", display_name={"th": "ระยะทางสองช่วง"},
               level=LEVEL, topic="การวัด")
class RouteDistanceP3(WordProblem):
    def expr(self, rng: Random):
        a, b = rng.randint(350, 1800), rng.randint(350, 1800)
        x, y, z = rng.sample(("บ้าน", "โรงเรียน", "ตลาด", "วัด", "สวนสาธารณะ"), 3)
        if rng.random() < 0.5:
            right = a + b
            prompt = f"จาก{x}ถึง{y}ไกล {a} เมตร จาก{y}ถึง{z}ไกล {b} เมตร เดินจาก{x}ผ่าน{y}ไปถึง{z}ไกลกี่เมตร"
            wrong = abs(a - b)
        else:
            if a == b:
                b = a - 50
            right = abs(a - b)
            prompt = (f"จาก{x}ถึง{y}ไกล {a} เมตร จาก{x}ถึง{z}ไกล {b} เมตร "
                      f"{'ไป' + y + 'ไกลกว่าไป' + z if a > b else 'ไป' + z + 'ไกลกว่าไป' + y}กี่เมตร")
            wrong = a + b
        return MathDraw("", str(right), prompt=prompt,
                        distractors=_story.keep(wrong, right + 100, right - 10, max(a, b), answer=right, lo=1))


@question_type("math.weight_comparison_statement_p3", display_name={"th": "เปรียบเทียบน้ำหนักกิโลกรัมขีดกับกรัมเป็นข้อความ"}, level={"th": "ป.3"}, topic="การวัด")
class WeightComparisonStatementP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-3/4352-3-2565-1-2.pdf, ข้อ 12",))

    def compose(self, rng: Random):
        a,b=rng.sample(range(5,101),2)
        first,second=a*100,b*100
        kg,khit=divmod(a,10)
        large,small=("เป็ด","ปลา") if first>second else ("ปลา","เป็ด")
        gap=abs(first-second)
        right=f"{large}หนักกว่า{small} {gap} กรัม"
        return (f"เป็ดหนัก {kg} กิโลกรัม {khit} ขีด ปลาหนัก {second} กรัม ข้อใดสรุปได้ถูกต้อง",right,
                [f"{small}หนักกว่า{large} {gap} กรัม",f"{large}หนักกว่า{small} {gap+100} กรัม",
                 f"{small}หนักกว่า{large} {gap+100} กรัม"])


@question_type("math.weight_estimation_error_p3", display_name={"th": "หาความคลาดเคลื่อนของน้ำหนักที่คาดคะเน"}, level={"th": "ป.3"}, topic="การวัด")
class WeightEstimationErrorP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-3/4352-3-2565-1-2.pdf, ข้อ 14–15",))

    def compose(self, rng: Random):
        estimated,actual=(100*n for n in rng.sample(range(5,901),2))
        kg,q=divmod(estimated//100,10)
        ak,ag=divmod(actual,1000)
        gap=abs(estimated-actual)
        grams=rng.choice((False,True))
        def label(value):
            return f"{value} กรัม" if grams else f"{value//1000} กิโลกรัม {value%1000} กรัม"
        return (f"คาดคะเนน้ำหนักลังเป็น {kg} กิโลกรัม {q} ขีด แต่ชั่งจริงได้ {ak} กิโลกรัม {ag} กรัม "
                "คาดคะเนคลาดเคลื่อนไปเท่าใด",label(gap),
                [label(estimated+actual),label(gap+100),label(gap-100)])


@question_type("math.mixed_length_result_p3", display_name={"th": "บวกหรือลบความยาวแล้วตอบหน่วยผสม"}, level={"th": "ป.3"}, topic="การวัด")
class MixedLengthResultP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-3/4354-3-2565-1-3.pdf, ข้อ 16–20",))

    def compose(self,rng: Random):
        factor,major,minor=rng.choice(((100,"เมตร","เซนติเมตร"),(1000,"กิโลเมตร","เมตร")))
        a,b=rng.randint(3,9),rng.randint(1,2)
        x,y=rng.randint(1,factor-1),rng.randint(1,factor-1)
        add=rng.choice((False,True))
        total=a*factor+x+(b*factor+y if add else -(b*factor+y))
        def label(value):
            q,r=divmod(value,factor)
            return f"{q} {major} {r} {minor}"
        # Wrong conversion factor, failed carry/borrow, and opposite operation.
        candidates=[a*factor+x-(b*factor+y) if add else a*factor+x+b*factor+y,
                    total+factor,total-factor,total+1]
        wrongs=list(dict.fromkeys(label(v) for v in candidates if v>=0 and v!=total))
        ask="รวมกันยาว" if add else "เส้นแรกยาวกว่าเส้นที่สอง"
        return (f"เชือกเส้นแรกยาว {a} {major} {x} {minor} เส้นที่สองยาว {b} {major} {y} {minor} "
                f"{ask}กี่{major} กี่{minor}",label(total),wrongs)


@question_type("math.longer_than_reference_p3", display_name={"th": "เลือกความยาวมิลลิเมตรที่เกินความยาวเซนติเมตร"}, level={"th": "ป.3"}, topic="การวัด")
class LongerThanReferenceP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-3/4355-3-2565-1-2.pdf, ข้อ 19",))

    def compose(self,rng: Random):
        cm=rng.randint(5,90)
        baseline=cm*10
        shorter=rng.sample(range(1,baseline),2)
        values=[baseline+rng.randint(1,99),baseline,*shorter]
        objects=("กรรไกร","ยางลบ","ดินสอ","ริบบิ้น")
        rng.shuffle(values)
        right=next(i for i,v in enumerate(values) if v>baseline)
        labels=[f"{obj}ยาว {v} มิลลิเมตร" for obj,v in zip(objects,values)]
        return (f"หลอดยาว {cm} เซนติเมตร สิ่งใดยาวกว่าหลอด",labels[right],
                [label for i,label in enumerate(labels) if i!=right])


@question_type("math.length_estimation_error_p3", display_name={"th": "หาความคลาดเคลื่อนความยาวเป็นหน่วยผสม"}, level={"th": "ป.3"}, topic="การวัด")
class LengthEstimationErrorP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=("openthaiknowledge-bank/mathematics/level/primary-3/4355-3-2565-1-2.pdf, ข้อ 20",))

    def compose(self,rng: Random):
        estimate=rng.randint(5,20)
        delta=rng.choice([n for n in range(-195,196) if n])
        actual=estimate*100+delta
        m,cm=divmod(actual,100)
        error=abs(estimate*100-actual)
        def label(value):
            q,r=divmod(value,100)
            return f"{q} เมตร {r} เซนติเมตร"
        values=(abs(estimate-m),estimate*100+actual,error+100,error*100)
        wrongs=list(dict.fromkeys(label(v) for v in values if v!=error))
        return (f"คาดคะเนเชือกยาว {estimate} เมตร วัดจริงได้ {m} เมตร {cm} เซนติเมตร "
                "คาดคะเนคลาดเคลื่อนไปเท่าใด",label(error),wrongs)


_P3_4351 = "openthaiknowledge-bank/mathematics/level/primary-3/4351-3-2565-1-3.pdf"


def _kg_g(grams: int) -> str:
    kg, g = divmod(grams, 1000)
    return f"{kg} กิโลกรัม {g} กรัม" if g else f"{kg} กิโลกรัม"


@question_type("math.mixed_weight_result_p3", display_name={"th": "บวกหรือลบน้ำหนักกิโลกรัมกรัมแล้วตอบหน่วยผสม"}, level={"th": "ป.3"}, topic="การวัด")
class MixedWeightResultP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(f"{_P3_4351}, ข้อ 1, 4–5",))
    HINT = "เปลี่ยนน้ำหนักทั้งหมดเป็นกรัมก่อน (1 กิโลกรัม = 1,000 กรัม) คำนวณ แล้วแยกกลับเป็นกิโลกรัมกับกรัม"

    def build(self, rng: Random, **params) -> GeneratedQuestion:
        question = super().build(rng, **params)
        question.hint = [text(self.HINT)]
        return question

    def compose(self, rng: Random):
        first, second = rng.sample(("ถั่วลิสง", "เนื้อหมู", "ไก่", "ข้าวสาร", "แป้ง", "น้ำตาล"), 2)
        add = rng.choice((False, True))
        while True:
            a = rng.randint(2, 8) * 1000 + rng.randrange(100, 1000, 50)
            b = rng.randint(1, 3) * 1000 + rng.randrange(100, 1000, 50)
            # Every draw needs a carry or a borrow across กิโลกรัม/กรัม.
            if a - b > 1500 and ((a % 1000 + b % 1000 >= 1000) if add else (a % 1000 < b % 1000)):
                break
        total = a + b if add else a - b
        # Carry/borrow forgotten, the opposite operation, and the carry or
        # borrow applied the wrong way (one กิโลกรัม too many).
        candidates = (total - 1000 if add else total + 1000, a - b if add else a + b,
                      total + 1000 if add else total - 1000)
        wrongs = [_kg_g(v) for v in candidates if v > 0 and v != total]
        if add:
            stem = (f"{first}หนัก {_kg_g(a)} {second}หนัก {_kg_g(b)} "
                    "ทั้งสองอย่างหนักรวมกันกี่กิโลกรัม กี่กรัม")
        else:
            stem = (f"ซื้อ{first}และ{second}หนักรวม {_kg_g(a)} {second}หนัก {_kg_g(b)} "
                    f"{first}หนักกี่กิโลกรัม กี่กรัม")
        return stem, _kg_g(total), wrongs


@question_type("math.khit_gram_total_p3", display_name={"th": "รวมหรือเปรียบเทียบน้ำหนักที่ใช้ขีด กรัม และกิโลกรัม"}, level={"th": "ป.3"}, topic="การวัด")
class KhitGramTotalP3(ChoiceType):
    PROVENANCE = Provenance("adapted", sources=(f"{_P3_4351}, ข้อ 2–3",))
    HINT = "จำว่า 1 ขีด = 100 กรัม และ 1 กิโลกรัม = 10 ขีด เปลี่ยนให้เป็นหน่วยเดียวกันก่อนคำนวณ"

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
        if rng.choice((False, True)):
            khit = rng.sample(range(1, 10), 2)
            grams = rng.randrange(100, 1000, 100)
            names = rng.sample(("เกลือ", "พริกไทย", "กระเทียม", "น้ำตาล", "หอมแดง"), 3)
            total = 100 * sum(khit) + grams
            # ขีด taken as 10 กรัม or 1,000 กรัม, or the กรัม item left out.
            wrongs = [10 * sum(khit) + grams, 1000 * sum(khit) + grams, 100 * sum(khit)]
            stem = (f"แม่ใช้{names[0]} {khit[0]} ขีด {names[1]} {grams} กรัม "
                    f"และ{names[2]} {khit[1]} ขีด ชั่งรวมกันได้กี่กรัม")
            label = lambda v: f"{v:,} กรัม"
            return stem, label(total), [label(v) for v in wrongs if v != total]
        big, small = sorted(rng.sample(range(2, 10), 2), reverse=True)
        half = rng.choice((0, 5))
        # Both weights share the decimal part, so the difference is whole kg.
        diff = (big - small) * 10
        # Answered in กิโลกรัม, 1 กิโลกรัม taken as 100 ขีด, or the weights added.
        wrongs = [big - small, (big - small) * 100, (big + small) * 10 + (10 if half else 0)]
        label = lambda v: f"{v} ขีด"
        a, b = (f"{big}.{half}", f"{small}.{half}") if half else (str(big), str(small))
        return (f"ปลาทูหนัก {a} กิโลกรัม กุ้งหนัก {b} กิโลกรัม ปลาทูหนักกว่ากุ้งกี่ขีด",
                label(diff), [label(v) for v in wrongs if v != diff and v > 0])
