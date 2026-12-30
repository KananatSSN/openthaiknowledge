"""Generators for reviewed POSN camp-selection biology questions (2564)."""

from otk.core.content import image, text
from otk.core.distractors import fixed
from otk.core.mistakes import named
from otk.core.question import GeneratedQuestion
from otk.core.registry import QuestionType, question_type
from otk.sets._support.assay_diagrams import (
    LANE_PLATES, RESULT_PANELS, SORTED_PLATES, SPROUT_PANELS, TUBE_PANELS,
)
from otk.sets._support.bristle_diagrams import (
    CHAIN_PANELS, ENDOSPERM_PANELS, GIANT_PANELS, KIND_PANELS, SECTION_PANELS,
)
from otk.sets._support.canal_diagrams import (
    BREATH_PANELS, CHAMBER_PLATES, GUT_PLATES, STEP_PANELS, VESSEL_PLATES,
)
from otk.sets._support.carrier_diagrams import (
    DEFENDER_PANELS, PEOPLE_PANELS, SON_PANELS, STALK_PANELS, UPTAKE_PANELS,
)
from otk.sheets.posn2564_biology import (
    q01, q02, q03, q04, q05, q06, q07, q08, q09, q10,
    q11, q12, q13, q14, q15, q16, q17, q18, q19, q20,
)

LEVEL = {"th": "โอลิมปิก (สอวน.)"}
SUBJECT = "ชีวะ"
SHEET_ID = "posn2564_biology"
SHEET = "สอวน. ค่าย 1 ชีววิทยา (2564)"


class _Base(QuestionType):
    sheet_id = SHEET_ID
    sheet = SHEET


def _question(number, stem, correct, wrongs, hint, topic, picture=None):
    """``wrongs`` is (mistake suffix, choice) pairs; ``picture`` is (asset id, alt text)."""
    assert len({correct, *(choice for _, choice in wrongs)}) == len(wrongs) + 1
    shown = [image(picture[0], alt=picture[1])] if picture else []
    return GeneratedQuestion(
        stem=[*shown, text(stem)], correct=[text(correct)],
        distractors=fixed(*(
            [text(named(f"biology.posn2564_q{number:02d}_{mistake}", choice))]
            for mistake, choice in wrongs)),
        topic=topic, hint=[text(hint)],
    )


def _panel(number, stem, spec, answer, hint, topic, alt):
    """A question whose choices are the four panels of a plate."""
    return _question(
        number, stem, f"ภาพ {answer}",
        [(f"picks_{part}", f"ภาพ {letter}")
         for letter, part in zip("ABCD", spec.parts) if letter != answer],
        hint, topic, (spec.asset_id, alt))


def _numbered(number, stem, spec, answer, hint, topic, alt):
    """A question whose choices are the four numbers on a plate."""
    return _question(
        number, stem, f"หมายเลข {answer}",
        [(f"picks_{part}", f"หมายเลข {i + 1}")
         for i, part in enumerate(spec.parts) if i + 1 != answer],
        hint, topic, (spec.asset_id, alt))


SORTED_STEMS = {
    "cross": "กราฟแสดงจำนวนเซลล์จากอัณฑะปลา ที่ย้อมดีเอ็นเอด้วยสารเรืองแสง ความเข้มแปรผันตรงกับปริมาณดีเอ็นเอ หมายเลขใดเหมาะต่อการศึกษาครอสซิงโอเวอร์",
    "haploid": "กราฟแสดงจำนวนเซลล์จากอัณฑะปลา ที่ย้อมดีเอ็นเอด้วยสารเรืองแสง ความเข้มแปรผันตรงกับปริมาณดีเอ็นเอ หมายเลขใดคือเซลล์ที่มีโครโมโซมชุดเดียว",
    "before": "กราฟแสดงจำนวนเซลล์จากอัณฑะปลา ที่ย้อมดีเอ็นเอด้วยสารเรืองแสง ความเข้มแปรผันตรงกับปริมาณดีเอ็นเอ หมายเลขใดคือเซลล์ดิพลอยด์ที่ยังไม่จำลองดีเอ็นเอ",
    "during": "กราฟแสดงจำนวนเซลล์จากอัณฑะปลา ที่ย้อมดีเอ็นเอด้วยสารเรืองแสง ความเข้มแปรผันตรงกับปริมาณดีเอ็นเอ หมายเลขใดคือเซลล์ที่กำลังจำลองดีเอ็นเอ",
}


@question_type("biology.posn2564_q01", display_name={"th": "ปริมาณดีเอ็นเอในเซลล์อัณฑะ"},
               level=LEVEL, subject=SUBJECT, topic="การแบ่งเซลล์")
class SortedFishCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SORTED_PLATES), rng.choice(tuple(SORTED_STEMS))
        return _numbered(
            1, SORTED_STEMS[case], spec, q01.solve(case=case, parts=spec.parts),
            "เทียบความเข้มกับสเปิร์มซึ่งมีดีเอ็นเอน้อยที่สุด ครอสซิงโอเวอร์เกิดหลังการจำลองดีเอ็นเอ",
            "การแบ่งเซลล์", "กราฟจำนวนเซลล์ตามความเข้มของสารเรืองแสง มีหมายเลข 1 ถึง 4")


TUBE_STEMS = {
    "enzyme": "กราฟแสดงผลของการเติมกลูโคส ลงในหลอดทดลองสี่หลอด ภาพใดคือหลอดที่มีไซโทพลาซึม และเติมแลกเทตดีไฮโดรจีเนส",
    "stuck": "กราฟแสดงผลของการเติมกลูโคส ลงในหลอดทดลองสี่หลอด ภาพใดคือหลอดที่ไกลโคลิซิสหยุดเพราะ NAD⁺ หมด",
    "poison": "กราฟแสดงผลของการเติมกลูโคส ลงในหลอดทดลองสี่หลอด ภาพใดคือหลอดที่ใส่สารยับยั้งขั้นแรกของไกลโคลิซิส",
    "whole": "กราฟแสดงผลของการเติมกลูโคส ลงในหลอดทดลองสี่หลอด ภาพใดคือหลอดที่มีไมโทคอนเดรียและออกซิเจน",
}


@question_type("biology.posn2564_q02", display_name={"th": "ไกลโคลิซิสต้องใช้ NAD⁺"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class GlucoseTubeCurves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TUBE_PANELS), rng.choice(tuple(TUBE_STEMS))
        return _panel(
            2, TUBE_STEMS[case], spec, q02.solve(case=case, parts=spec.parts),
            "ไกลโคลิซิสต้องมี NAD⁺ การเปลี่ยนไพรูเวตเป็นแลกเทตทำให้ได้ NAD⁺ กลับมา",
            "การหายใจระดับเซลล์", "กราฟปริมาณกลูโคส ไพรูเวต และแลกเทตสี่กราฟ A ถึง D")


SECTION_STEMS = {
    "nine": "ภาพแสดงภาพตัดขวางส่วนต่าง ๆ ของสเปิร์มสัตว์เลี้ยงลูกด้วยนม ภาพใดคือเซนทริโอลซึ่งมีไมโครทูบูลแบบ 9+0",
    "power": "ภาพแสดงภาพตัดขวางส่วนต่าง ๆ ของสเปิร์มสัตว์เลี้ยงลูกด้วยนม ภาพใดคือส่วนที่สร้าง ATP จากการหายใจแบบใช้ออกซิเจน",
    "genes": "ภาพแสดงภาพตัดขวางส่วนต่าง ๆ ของสเปิร์มสัตว์เลี้ยงลูกด้วยนม ภาพใดคือส่วนที่เก็บสารพันธุกรรม",
    "tail": "ภาพแสดงภาพตัดขวางส่วนต่าง ๆ ของสเปิร์มสัตว์เลี้ยงลูกด้วยนม ภาพใดคือส่วนหางที่มีปลอกเส้นใยหุ้ม",
}


@question_type("biology.posn2564_q03", display_name={"th": "ภาพตัดขวางของสเปิร์ม"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของเซลล์")
class SpermCrossCuts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SECTION_PANELS), rng.choice(tuple(SECTION_STEMS))
        return _panel(
            3, SECTION_STEMS[case], spec, q03.solve(case=case, parts=spec.parts),
            "นับไมโครทูบูลตรงกลาง แล้วดูว่าสิ่งใดอยู่ล้อมรอบ",
            "โครงสร้างของเซลล์", "ภาพตัดขวางของสเปิร์มสี่ภาพ A ถึง D")


STOPPER_STEMS = {
    "q": "ภาพแสดงเยื่อหุ้มชั้นในของไมโทคอนเดรียสี่สภาวะ ภาพใดที่อิเล็กตรอนจาก NADH ไปไม่ถึงคอมเพล็กซ์ III",
    "c": "ภาพแสดงเยื่อหุ้มชั้นในของไมโทคอนเดรียสี่สภาวะ ภาพใดที่อิเล็กตรอนไปถึงคอมเพล็กซ์ III แต่ไม่ถึงคอมเพล็กซ์ IV",
    "pile": "ภาพแสดงเยื่อหุ้มชั้นในของไมโทคอนเดรียสี่สภาวะ ภาพใดที่โปรตอนสะสมมากเพราะเอนไซม์สร้าง ATP ไม่ทำงาน",
    "leak": "ภาพแสดงเยื่อหุ้มชั้นในของไมโทคอนเดรียสี่สภาวะ ภาพใดที่โปรตอนไหลกลับโดยไม่สร้าง ATP",
}


@question_type("biology.posn2564_q04", display_name={"th": "การยับยั้งการถ่ายทอดอิเล็กตรอน"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class ChainStoppers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHAIN_PANELS), rng.choice(tuple(STOPPER_STEMS))
        return _panel(
            4, STOPPER_STEMS[case], spec, q04.solve(case=case, parts=spec.parts),
            "ไล่ตามเส้นทางอิเล็กตรอน I, Q, III, c, IV แล้วดูว่าหยุดที่ใด",
            "การหายใจระดับเซลล์", "ภาพเยื่อหุ้มชั้นในของไมโทคอนเดรียสี่สภาวะ A ถึง D")


BLOT_STEMS = {
    "nucleus": "ภาพแสดงแถบโปรตีนจากส่วนต่าง ๆ ของเซลล์สี่ช่อง แถบเข้มคือมีโปรตีนมาก หมายเลขใดคือส่วนที่ได้จากนิวเคลียส",
    "membrane": "ภาพแสดงแถบโปรตีนจากส่วนต่าง ๆ ของเซลล์สี่ช่อง แถบเข้มคือมีโปรตีนมาก หมายเลขใดคือส่วนเยื่อหุ้ม",
    "fluid": "ภาพแสดงแถบโปรตีนจากส่วนต่าง ๆ ของเซลล์สี่ช่อง แถบเข้มคือมีโปรตีนมาก หมายเลขใดคือส่วนของเหลวในไซโทพลาซึม",
    "frame": "ภาพแสดงแถบโปรตีนจากส่วนต่าง ๆ ของเซลล์สี่ช่อง แถบเข้มคือมีโปรตีนมาก หมายเลขใดคือส่วนไซโทสเกเลตัน",
}


@question_type("biology.posn2564_q05", display_name={"th": "แถบโปรตีนกับส่วนของเซลล์"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของเซลล์")
class BlotOfCellParts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LANE_PLATES), rng.choice(tuple(BLOT_STEMS))
        return _numbered(
            5, BLOT_STEMS[case], spec, q05.solve(case=case, parts=spec.parts),
            "หาแถบที่เข้มที่สุดในแต่ละช่อง แล้วดูว่าโปรตีนนั้นอยู่ที่ใด",
            "โครงสร้างของเซลล์", "ภาพแถบโปรตีนสี่แถวในสี่ช่อง หมายเลข 1 ถึง 4")


SPROUT_STEMS = {
    "fast": "ภาพแสดงเมล็ดถั่วที่กำลังงอกที่อุณหภูมิต่างกัน และเวลาที่สารละลายเปลี่ยนสีจากการหายใจ ภาพใดเมล็ดมีอัตราการหายใจสูงที่สุด",
    "slow": "ภาพแสดงเมล็ดถั่วที่กำลังงอกที่อุณหภูมิต่างกัน และเวลาที่สารละลายเปลี่ยนสีจากการหายใจ ภาพใดเมล็ดมีอัตราการหายใจต่ำที่สุด",
    "twice": "ภาพแสดงเมล็ดถั่วที่กำลังงอกที่อุณหภูมิต่างกัน และเวลาที่สารละลายเปลี่ยนสีจากการหายใจ ภาพใดมีอัตราการหายใจเป็นสองเท่าของหลอดที่ช้าที่สุด",
    "over": "ภาพแสดงเมล็ดถั่วที่กำลังงอกที่อุณหภูมิต่างกัน และเวลาที่สารละลายเปลี่ยนสีจากการหายใจ ภาพใดร้อนเกินไปจนเอนไซม์เริ่มเสียสภาพ",
}


@question_type("biology.posn2564_q06", display_name={"th": "อุณหภูมิกับการหายใจของเมล็ด"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class SproutingBeanTubes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SPROUT_PANELS), rng.choice(tuple(SPROUT_STEMS))
        return _panel(
            6, SPROUT_STEMS[case], spec, q06.solve(case=case, parts=spec.parts),
            "เวลายิ่งสั้น อัตราการหายใจยิ่งสูง",
            "การหายใจระดับเซลล์", "ภาพเมล็ดถั่วในหลอดที่อุณหภูมิต่างกันสี่ภาพ A ถึง D")


GIANT_STEMS = {
    "both": "ภาพแสดงสารโมเลกุลใหญ่สี่ชนิด ภาพใดพบทั้งในพืชและสัตว์และเก็บข้อมูลทางพันธุกรรม",
    "store": "ภาพแสดงสารโมเลกุลใหญ่สี่ชนิด ภาพใดคือสารสะสมพลังงานที่มีกลูโคสแตกแขนงมาก",
    "wall": "ภาพแสดงสารโมเลกุลใหญ่สี่ชนิด ภาพใดคือสารที่ทำให้ผนังเซลล์พืชแข็งแรง",
    "gel": "ภาพแสดงสารโมเลกุลใหญ่สี่ชนิด ภาพใดมีแกนโปรตีนและสายคาร์โบไฮเดรต ที่พบในกระดูกอ่อน",
}


@question_type("biology.posn2564_q07", display_name={"th": "สารโมเลกุลใหญ่ในสิ่งมีชีวิต"},
               level=LEVEL, subject=SUBJECT, topic="สารชีวโมเลกุล")
class ChainsAndBrushes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GIANT_PANELS), rng.choice(tuple(GIANT_STEMS))
        return _panel(
            7, GIANT_STEMS[case], spec, q07.solve(case=case, parts=spec.parts),
            "ดูหน่วยย่อยและการแตกแขนงของสาย",
            "สารชีวโมเลกุล", "ภาพสารโมเลกุลใหญ่สี่ชนิด A ถึง D")


KIND_STEMS = {
    "animal": "ภาพแสดงโครงสร้างสี่แบบ ภาพใดมีนิวเคลียสแต่ไม่มีผนังเซลล์",
    "none": "ภาพแสดงโครงสร้างสี่แบบ ภาพใดไม่จัดเป็นเซลล์",
    "simple": "ภาพแสดงโครงสร้างสี่แบบ ภาพใดเป็นเซลล์ที่ไม่มีเยื่อหุ้มนิวเคลียส",
    "plant": "ภาพแสดงโครงสร้างสี่แบบ ภาพใดมีทั้งนิวเคลียสและผนังเซลล์",
}


@question_type("biology.posn2564_q08", display_name={"th": "ไวรัส โพรแคริโอต และยูแคริโอต"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของเซลล์")
class CellOrNot(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(KIND_PANELS), rng.choice(tuple(KIND_STEMS))
        return _panel(
            8, KIND_STEMS[case], spec, q08.solve(case=case, parts=spec.parts),
            "หานิวเคลียสก่อน แล้วดูว่ามีผนังหุ้มด้านนอกหรือไม่",
            "โครงสร้างของเซลล์", "ภาพไวรัสและเซลล์สี่ภาพ A ถึง D")


ENDOSPERM_STEMS = {
    "mixed": "ภาพแสดงแอลลีลในเซลล์เอนโดสเปิร์มของเมล็ดสี่เมล็ด ภาพใดเกิดจากไข่ที่มี A กับสเปิร์มที่มี a",
    "other": "ภาพแสดงแอลลีลในเซลล์เอนโดสเปิร์มของเมล็ดสี่เมล็ด ภาพใดเกิดจากไข่ที่มี a กับสเปิร์มที่มี A",
    "pure": "ภาพแสดงแอลลีลในเซลล์เอนโดสเปิร์มของเมล็ดสี่เมล็ด ภาพใดมีเอ็มบริโอเป็น AA",
    "plain": "ภาพแสดงแอลลีลในเซลล์เอนโดสเปิร์มของเมล็ดสี่เมล็ด ภาพใดมีเอ็มบริโอเป็น aa",
}


@question_type("biology.posn2564_q09", display_name={"th": "แอลลีลในเอนโดสเปิร์ม"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class EndospermAlleles(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ENDOSPERM_PANELS), rng.choice(tuple(ENDOSPERM_STEMS))
        return _panel(
            9, ENDOSPERM_STEMS[case], spec, q09.solve(case=case, parts=spec.parts),
            "เอนโดสเปิร์มได้รับแอลลีลเดียวกันสองชุดจากแม่ และหนึ่งชุดจากพ่อ",
            "พันธุศาสตร์ของเมนเดล", "ภาพแอลลีลในเอนโดสเปิร์มสี่ภาพ A ถึง D")


RESULT_STEMS = {
    "both": "ภาพแสดงผลการทดสอบสารบริสุทธิ์สี่ชนิดด้วยเบเนดิกต์ ไบยูเรต และการถูกระดาษ ภาพใดน่าจะเป็นโปรตีนที่มีน้ำตาลรีดิวซ์ประกอบอยู่",
    "protein": "ภาพแสดงผลการทดสอบสารบริสุทธิ์สี่ชนิดด้วยเบเนดิกต์ ไบยูเรต และการถูกระดาษ ภาพใดคือโปรตีนที่ไม่มีน้ำตาล",
    "sugar": "ภาพแสดงผลการทดสอบสารบริสุทธิ์สี่ชนิดด้วยเบเนดิกต์ ไบยูเรต และการถูกระดาษ ภาพใดคือน้ำตาลรีดิวซ์",
    "oil": "ภาพแสดงผลการทดสอบสารบริสุทธิ์สี่ชนิดด้วยเบเนดิกต์ ไบยูเรต และการถูกระดาษ ภาพใดคือไขมันหรือน้ำมัน",
}


@question_type("biology.posn2564_q10", display_name={"th": "การทดสอบสารชีวโมเลกุล"},
               level=LEVEL, subject=SUBJECT, topic="สารชีวโมเลกุล")
class ThreeFoodTests(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(RESULT_PANELS), rng.choice(tuple(RESULT_STEMS))
        return _panel(
            10, RESULT_STEMS[case], spec, q10.solve(case=case, parts=spec.parts),
            "เบเนดิกต์ใช้ทดสอบน้ำตาลรีดิวซ์ ไบยูเรตใช้ทดสอบพันธะเพปไทด์ กระดาษโปร่งแสงคือไขมัน",
            "สารชีวโมเลกุล", "ภาพผลการทดสอบสารสี่ชนิด A ถึง D")


UPTAKE_STEMS = {
    "pump": "กราฟแสดงปริมาณสารที่เหลืออยู่นอกเซลล์ เมื่อมีและไม่มีสารยับยั้งการสร้าง ATP ภาพใดคือการลำเลียงแบบใช้พลังงานเท่านั้น",
    "free": "กราฟแสดงปริมาณสารที่เหลืออยู่นอกเซลล์ เมื่อมีและไม่มีสารยับยั้งการสร้าง ATP ภาพใดคือการแพร่ซึ่งไม่ใช้พลังงาน",
    "closed": "กราฟแสดงปริมาณสารที่เหลืออยู่นอกเซลล์ เมื่อมีและไม่มีสารยับยั้งการสร้าง ATP ภาพใดคือเซลล์ที่ไม่รับสารนี้",
    "mixed": "กราฟแสดงปริมาณสารที่เหลืออยู่นอกเซลล์ เมื่อมีและไม่มีสารยับยั้งการสร้าง ATP ภาพใดคือเซลล์ที่ใช้ทั้งการแพร่ และการลำเลียงแบบใช้พลังงาน",
}


@question_type("biology.posn2564_q11", display_name={"th": "การลำเลียงสารเมื่อขาด ATP"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงสารผ่านเซลล์")
class UptakeWithPoison(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(UPTAKE_PANELS), rng.choice(tuple(UPTAKE_STEMS))
        return _panel(
            11, UPTAKE_STEMS[case], spec, q11.solve(case=case, parts=spec.parts),
            "ถ้าสารยับยั้งไม่มีผล แสดงว่าไม่ใช้พลังงาน ถ้าหยุดสนิทแสดงว่าต้องใช้พลังงาน",
            "การลำเลียงสารผ่านเซลล์", "กราฟปริมาณสารนอกเซลล์สี่กราฟ A ถึง D")


STALK_STEMS = {
    "mixed": "ความยาวก้านใบควบคุมด้วยยีน 3 คู่ ต้น aabbcc ยาว 30 เซนติเมตร และแอลลีลเด่นแต่ละตัวเพิ่มความยาว 5 เซนติเมตร ภาพใดคือใบของต้น AaBbCc",
    "full": "ความยาวก้านใบควบคุมด้วยยีน 3 คู่ ต้น aabbcc ยาว 30 เซนติเมตร และแอลลีลเด่นแต่ละตัวเพิ่มความยาว 5 เซนติเมตร ภาพใดคือใบของต้น AABBCC",
    "none": "ความยาวก้านใบควบคุมด้วยยีน 3 คู่ ต้น aabbcc ยาว 30 เซนติเมตร และแอลลีลเด่นแต่ละตัวเพิ่มความยาว 5 เซนติเมตร ภาพใดคือใบของต้นที่ไม่มีแอลลีลเด่น",
    "five": "ความยาวก้านใบควบคุมด้วยยีน 3 คู่ ต้น aabbcc ยาว 30 เซนติเมตร และแอลลีลเด่นแต่ละตัวเพิ่มความยาว 5 เซนติเมตร ภาพใดคือใบของต้น AaBBCC",
}


@question_type("biology.posn2564_q12", display_name={"th": "ความยาวก้านใบแบบพอลิยีน"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class LeafStalkLengths(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STALK_PANELS), rng.choice(tuple(STALK_STEMS))
        return _panel(
            12, STALK_STEMS[case], spec, q12.solve(case=case, parts=spec.parts),
            "นับแอลลีลเด่น คูณด้วย 5 แล้วบวก 30",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพใบไม้ที่มีก้านยาวต่างกันสี่ภาพ A ถึง D")


SON_STEMS = {
    "both": "ภาพแสดงโครโมโซมเพศของลูกชายสี่คน โรค Fragile X เกิดจากแอลลีลเด่น โรค ALD เกิดจากแอลลีลด้อย ภาพใดคือลูกชายที่เป็นทั้งสองโรค",
    "well": "ภาพแสดงโครโมโซมเพศของลูกชายสี่คน โรค Fragile X เกิดจากแอลลีลเด่น โรค ALD เกิดจากแอลลีลด้อย ภาพใดคือลูกชายที่ไม่เป็นโรคใดเลย",
    "ald": "ภาพแสดงโครโมโซมเพศของลูกชายสี่คน โรค Fragile X เกิดจากแอลลีลเด่น โรค ALD เกิดจากแอลลีลด้อย ภาพใดคือลูกชายที่เป็นโรค ALD เพียงโรคเดียว",
    "fragile": "ภาพแสดงโครโมโซมเพศของลูกชายสี่คน โรค Fragile X เกิดจากแอลลีลเด่น โรค ALD เกิดจากแอลลีลด้อย ภาพใดคือลูกชายที่เป็นโรค Fragile X เพียงโรคเดียว",
}


@question_type("biology.posn2564_q13", display_name={"th": "ยีนสองตำแหน่งบนโครโมโซม X"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class SonsWithTwoGenes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SON_PANELS), rng.choice(tuple(SON_STEMS))
        return _panel(
            13, SON_STEMS[case], spec, q13.solve(case=case, parts=spec.parts),
            "ลูกชายมีโครโมโซม X เพียงแท่งเดียว แอลลีลบนแท่งนั้นจึงแสดงออกเสมอ",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพโครโมโซมเพศของลูกชายสี่คน A ถึง D")


GUT_STEMS = {
    "absorb": "ภาพแสดงทางเดินอาหารของมนุษย์ หมายเลขใดดูดซึมสารอาหารมากที่สุด",
    "tube": "ภาพแสดงทางเดินอาหารของมนุษย์ หมายเลขใดมีเพอริสทัลซิส เพื่อส่งอาหารลงกระเพาะโดยไม่ย่อย",
    "acid": "ภาพแสดงทางเดินอาหารของมนุษย์ หมายเลขใดบีบตัวคลุกอาหารกับกรด",
    "water": "ภาพแสดงทางเดินอาหารของมนุษย์ หมายเลขใดดูดน้ำกลับจากกากอาหาร",
}


@question_type("biology.posn2564_q14", display_name={"th": "ส่วนต่าง ๆ ของทางเดินอาหาร"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class NumberedGut(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GUT_PLATES), rng.choice(tuple(GUT_STEMS))
        return _numbered(
            14, GUT_STEMS[case], spec, q14.solve(case=case, parts=spec.parts),
            "ไล่จากปากลงไป: หลอดอาหาร กระเพาะ ลำไส้เล็ก ลำไส้ใหญ่",
            "ระบบย่อยอาหาร", "ภาพทางเดินอาหารของมนุษย์ มีหมายเลข 1 ถึง 4")


CHAMBER_STEMS = {
    "microbes": "ภาพแสดงกระเพาะอาหารของวัว หมายเลขใดเป็นส่วนใหญ่ที่สุดที่จุลินทรีย์ย่อยเซลลูโลส",
    "true": "ภาพแสดงกระเพาะอาหารของวัว หมายเลขใดคือกระเพาะจริงที่สร้างกรดและเพปซิน",
    "comb": "ภาพแสดงกระเพาะอาหารของวัว หมายเลขใดมีผนังคล้ายรวงผึ้ง และส่งอาหารกลับไปเคี้ยวเอื้อง",
    "folds": "ภาพแสดงกระเพาะอาหารของวัว หมายเลขใดมีผนังเป็นแผ่นซ้อนกันและดูดซึมน้ำ",
}


@question_type("biology.posn2564_q15", display_name={"th": "กระเพาะของสัตว์เคี้ยวเอื้อง"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class CowStomachChambers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHAMBER_PLATES), rng.choice(tuple(CHAMBER_STEMS))
        return _numbered(
            15, CHAMBER_STEMS[case], spec, q15.solve(case=case, parts=spec.parts),
            "รูเมนใหญ่ที่สุด เรติคูลัมเป็นรวงผึ้ง โอมาซัมเป็นแผ่นซ้อน อะโบมาซัมต่อกับลำไส้เล็ก",
            "ระบบย่อยอาหาร", "ภาพกระเพาะอาหารของวัว มีหมายเลข 1 ถึง 4")


PEOPLE_STEMS = {
    "bald_man": "ภาพแสดงยีนของคนสี่คน ชายที่มี B₁ เพียงตัวเดียวก็ศีรษะล้าน แต่หญิงต้องมี B₁ สองตัว ภาพใดคือชายศีรษะล้าน ตาปกติ",
    "blind_man": "ภาพแสดงยีนของคนสี่คน ชายที่มี B₁ เพียงตัวเดียวก็ศีรษะล้าน แต่หญิงต้องมี B₁ สองตัว ภาพใดคือชายศีรษะไม่ล้าน ตาบอดสี",
    "bald_woman": "ภาพแสดงยีนของคนสี่คน ชายที่มี B₁ เพียงตัวเดียวก็ศีรษะล้าน แต่หญิงต้องมี B₁ สองตัว ภาพใดคือหญิงศีรษะล้าน",
    "carrier": "ภาพแสดงยีนของคนสี่คน ชายที่มี B₁ เพียงตัวเดียวก็ศีรษะล้าน แต่หญิงต้องมี B₁ สองตัว ภาพใดคือหญิงที่เป็นพาหะของตาบอดสี",
}


@question_type("biology.posn2564_q16", display_name={"th": "ศีรษะล้านและตาบอดสี"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class HairAndSightGenes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PEOPLE_PANELS), rng.choice(tuple(PEOPLE_STEMS))
        return _panel(
            16, PEOPLE_STEMS[case], spec, q16.solve(case=case, parts=spec.parts),
            "ดูก่อนว่าเป็น XX หรือ XY แล้วจึงอ่านแอลลีลศีรษะล้านและตาบอดสี",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพยีนของคนสี่คน A ถึง D")


STEP_STEMS = {
    "amylase": "ภาพแสดงการย่อยอาหารสี่ขั้นตอน ภาพใดเป็นการทำงานของอะไมเลส",
    "maltase": "ภาพแสดงการย่อยอาหารสี่ขั้นตอน ภาพใดเป็นการทำงานของมอลเทสที่ผนังลำไส้เล็ก",
    "trypsin": "ภาพแสดงการย่อยอาหารสี่ขั้นตอน ภาพใดเป็นการทำงานของทริปซินจากตับอ่อน",
    "lipase": "ภาพแสดงการย่อยอาหารสี่ขั้นตอน ภาพใดเป็นการทำงานของไลเพส",
}


@question_type("biology.posn2564_q17", display_name={"th": "เอนไซม์กับสารที่ย่อย"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class DigestingSteps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STEP_PANELS), rng.choice(tuple(STEP_STEMS))
        return _panel(
            17, STEP_STEMS[case], spec, q17.solve(case=case, parts=spec.parts),
            "ดูหน่วยย่อยของสารตั้งต้น แล้วดูว่าได้สารใดหลังการย่อย",
            "ระบบย่อยอาหาร", "ภาพการย่อยอาหารสี่ขั้นตอน A ถึง D")


BREATH_STEMS = {
    "push": "ภาพแสดงการนำอากาศเข้าสู่ร่างกายของสัตว์สี่ชนิด ภาพใดหายใจโดยใช้ความดันบวก (positive pressure breathing)",
    "pull": "ภาพแสดงการนำอากาศเข้าสู่ร่างกายของสัตว์สี่ชนิด ภาพใดอาศัยการหดตัวของกะบังลม",
    "sacs": "ภาพแสดงการนำอากาศเข้าสู่ร่างกายของสัตว์สี่ชนิด ภาพใดมีถุงลมช่วยให้อากาศผ่านปอดทางเดียว",
    "tubes": "ภาพแสดงการนำอากาศเข้าสู่ร่างกายของสัตว์สี่ชนิด ภาพใดส่งออกซิเจนถึงเนื้อเยื่อโดยไม่ผ่านเลือด",
}


@question_type("biology.posn2564_q18", display_name={"th": "การหายใจของสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหายใจ")
class HowAirGetsIn(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BREATH_PANELS), rng.choice(tuple(BREATH_STEMS))
        return _panel(
            18, BREATH_STEMS[case], spec, q18.solve(case=case, parts=spec.parts),
            "ดูว่าอากาศถูกดันเข้าไปหรือถูกดึงเข้าไป และผ่านอวัยวะใด",
            "ระบบหายใจ", "ภาพการหายใจของสัตว์สี่ชนิด A ถึง D")


VESSEL_STEMS = {
    "most": "ภาพแสดงการไหลเวียนเลือดของมนุษย์ หมายเลขใดคือหลอดเลือดที่เพิ่งรับออกซิเจนจากปอด",
    "body": "ภาพแสดงการไหลเวียนเลือดของมนุษย์ หมายเลขใดส่งเลือดจากหัวใจไปเลี้ยงร่างกาย",
    "poor": "ภาพแสดงการไหลเวียนเลือดของมนุษย์ หมายเลขใดเป็นหลอดเลือดอาร์เทอรีที่มีออกซิเจนต่ำ",
    "back": "ภาพแสดงการไหลเวียนเลือดของมนุษย์ หมายเลขใดนำเลือดที่มีออกซิเจนต่ำกลับเข้าหัวใจ",
}


@question_type("biology.posn2564_q19", display_name={"th": "หลอดเลือดที่ต่อกับหัวใจ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class VesselsAtTheHeart(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(VESSEL_PLATES), rng.choice(tuple(VESSEL_STEMS))
        return _numbered(
            19, VESSEL_STEMS[case], spec, q19.solve(case=case, parts=spec.parts),
            "ดูลูกศรว่าเลือดไหลเข้าหรือออกจากหัวใจ สีแดงคือเลือดที่มีออกซิเจนสูง",
            "ระบบหมุนเวียนเลือด", "ภาพการไหลเวียนเลือด มีหมายเลข 1 ถึง 4")


DEFENDER_STEMS = {
    "helper": "ภาพแสดงการทำงานของเซลล์ในระบบภูมิคุ้มกันสี่ชนิด ภาพใดคือเซลล์ทีผู้ช่วยที่หลั่งไซโตไคน์กระตุ้นเซลล์บี",
    "killer": "ภาพแสดงการทำงานของเซลล์ในระบบภูมิคุ้มกันสี่ชนิด ภาพใดคือเซลล์ทีที่ทำลายเซลล์ติดเชื้อ",
    "eater": "ภาพแสดงการทำงานของเซลล์ในระบบภูมิคุ้มกันสี่ชนิด ภาพใดคือแมโครฟาจที่กลืนกินเชื้อและนำเสนอแอนติเจน",
    "maker": "ภาพแสดงการทำงานของเซลล์ในระบบภูมิคุ้มกันสี่ชนิด ภาพใดคือเซลล์พลาสมา",
}


@question_type("biology.posn2564_q20", display_name={"th": "เซลล์ในระบบภูมิคุ้มกัน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบภูมิคุ้มกัน")
class FourDefenders(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DEFENDER_PANELS), rng.choice(tuple(DEFENDER_STEMS))
        return _panel(
            20, DEFENDER_STEMS[case], spec, q20.solve(case=case, parts=spec.parts),
            "ดูสิ่งที่เซลล์ปล่อยออกมา และดูว่าเซลล์เป้าหมายเป็นอย่างไร",
            "ระบบภูมิคุ้มกัน", "ภาพเซลล์ในระบบภูมิคุ้มกันสี่ชนิด A ถึง D")
