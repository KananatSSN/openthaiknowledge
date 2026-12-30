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
from otk.sheets.posn2564_biology import (
    q01, q02, q03, q04, q05, q06, q07, q08, q09, q10,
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
