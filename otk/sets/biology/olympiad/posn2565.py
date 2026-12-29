"""Generators for reviewed POSN camp-selection biology questions (2565)."""

from otk.core.content import image, text
from otk.core.distractors import fixed
from otk.core.mistakes import named
from otk.core.question import GeneratedQuestion
from otk.core.registry import QuestionType, question_type
from otk.sets._support.border_diagrams import (
    DOOR_PANELS, DUTY_PANELS, MOLECULE_PLATES, SUGAR_PANELS, WAY_PANELS,
)
from otk.sets._support.ferment_diagrams import (
    COLCHICINE_PANELS, FOUND_PANELS, FUEL_PANELS, KIND_PANELS, LOOP_PLATES,
)
from otk.sheets.posn2565_biology import (
    q01, q02, q03, q04, q05, q06, q07, q08, q09, q10,
)

LEVEL = {"th": "โอลิมปิก (สอวน.)"}
SUBJECT = "ชีวะ"
SHEET_ID = "posn2565_biology"
SHEET = "สอวน. ค่าย 1 ชีววิทยา (2565)"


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
            [text(named(f"biology.posn2565_q{number:02d}_{mistake}", choice))]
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


DUTY_STEMS = {
    "bound": "ภาพแสดงการทำงานของเยื่อหุ้มเซลล์สี่แบบ ภาพใดเยื่อหุ้มเซลล์ขวางกั้นไม่ให้สารผ่าน",
    "control": "ภาพแสดงการทำงานของเยื่อหุ้มเซลล์สี่แบบ ภาพใดเยื่อหุ้มเซลล์เลือกให้สารผ่านเข้าออก",
    "hear": "ภาพแสดงการทำงานของเยื่อหุ้มเซลล์สี่แบบ ภาพใดเยื่อหุ้มเซลล์รับสัญญาณจากภายนอก แล้วส่งต่อเข้าไปในเซลล์",
    "neighbour": "ภาพแสดงการทำงานของเยื่อหุ้มเซลล์สี่แบบ ภาพใดเป็นช่องทางติดต่อกับเซลล์ข้างเคียง",
}


@question_type("biology.posn2565_q01", display_name={"th": "หน้าที่ของเยื่อหุ้มเซลล์"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของเซลล์")
class SurfaceDuties(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DUTY_PANELS), rng.choice(tuple(DUTY_STEMS))
        return _panel(
            1, DUTY_STEMS[case], spec, q01.solve(case=case, parts=spec.parts),
            "ดูว่าสารสะท้อนกลับ ผ่านช่อง จับกับตัวรับ หรือผ่านไปยังอีกเซลล์",
            "โครงสร้างของเซลล์", "ภาพการทำงานของเยื่อหุ้มเซลล์สี่ภาพ A ถึง D")


MOLECULE_STEMS = {
    "receptor": "ภาพแสดงโมเลกุลที่ประกอบกันเป็นเยื่อหุ้มเซลล์ หมายเลขใดคือไกลโคโปรตีน ซึ่งทำหน้าที่เป็นตัวรับสัญญาณ",
    "sheet": "ภาพแสดงโมเลกุลที่ประกอบกันเป็นเยื่อหุ้มเซลล์ หมายเลขใดคือฟอสโฟลิพิด ซึ่งเรียงตัวเป็นสองชั้น",
    "steady": "ภาพแสดงโมเลกุลที่ประกอบกันเป็นเยื่อหุ้มเซลล์ หมายเลขใดคือคอเลสเทอรอล ซึ่งแทรกอยู่ระหว่างหางไขมัน",
    "hole": "ภาพแสดงโมเลกุลที่ประกอบกันเป็นเยื่อหุ้มเซลล์ หมายเลขใดคือโปรตีนที่เป็นช่องให้ไอออนผ่าน",
}


@question_type("biology.posn2565_q02", display_name={"th": "โมเลกุลในเยื่อหุ้มเซลล์"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของเซลล์")
class MembraneMolecules(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MOLECULE_PLATES), rng.choice(tuple(MOLECULE_STEMS))
        return _numbered(
            2, MOLECULE_STEMS[case], spec, q02.solve(case=case, parts=spec.parts),
            "ไกลโคโปรตีนมีสายน้ำตาลยื่นออกไปนอกเซลล์",
            "โครงสร้างของเซลล์", "ภาพเยื่อหุ้มเซลล์ มีหมายเลข 1 ถึง 4")


LOOP_STEMS = {
    "reuse": "ภาพแสดงการสลายกลูโคสของยีสต์ เมื่อไม่มีออกซิเจน หมายเลขใดคือ NAD⁺ ซึ่งถูกนำกลับไปใช้ในไกลโคลิซิส",
    "bubble": "ภาพแสดงการสลายกลูโคสของยีสต์ เมื่อไม่มีออกซิเจน หมายเลขใดคือแก๊สคาร์บอนไดออกไซด์",
    "drink": "ภาพแสดงการสลายกลูโคสของยีสต์ เมื่อไม่มีออกซิเจน หมายเลขใดคือเอทานอล",
    "power": "ภาพแสดงการสลายกลูโคสของยีสต์ เมื่อไม่มีออกซิเจน หมายเลขใดคือ ATP ที่ได้จากไกลโคลิซิส",
}


@question_type("biology.posn2565_q03", display_name={"th": "การหมักแอลกอฮอล์ของยีสต์"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class YeastLoop(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LOOP_PLATES), rng.choice(tuple(LOOP_STEMS))
        return _numbered(
            3, LOOP_STEMS[case], spec, q03.solve(case=case, parts=spec.parts),
            "ตามลูกศรจาก NADH ไปยังปฏิกิริยาสุดท้าย แล้ววนกลับ",
            "การหายใจระดับเซลล์", "ภาพการหมักของยีสต์ มีหมายเลข 1 ถึง 4")


FOUND_STEMS = {
    "nadh": "ภาพแสดงใยกล้ามเนื้อขณะมีออกซิเจนเพียงพอ (ซ้าย) และไม่เพียงพอ (ขวา) สีเหลืองคือสารที่พบ ภาพใดตรงกับการสร้าง NADH จากการสลายกลูโคส",
    "co2": "ภาพแสดงใยกล้ามเนื้อขณะมีออกซิเจนเพียงพอ (ซ้าย) และไม่เพียงพอ (ขวา) สีเหลืองคือสารที่พบ ภาพใดตรงกับการเกิดคาร์บอนไดออกไซด์ จากการหายใจของเซลล์กล้ามเนื้อ",
    "lactate": "ภาพแสดงใยกล้ามเนื้อขณะมีออกซิเจนเพียงพอ (ซ้าย) และไม่เพียงพอ (ขวา) สีเหลืองคือสารที่พบ ภาพใดตรงกับการสะสมกรดแลกติก",
    "ethanol": "ภาพแสดงใยกล้ามเนื้อขณะมีออกซิเจนเพียงพอ (ซ้าย) และไม่เพียงพอ (ขวา) สีเหลืองคือสารที่พบ ภาพใดตรงกับเอทานอล ซึ่งเซลล์กล้ามเนื้อไม่สร้าง",
}


@question_type("biology.posn2565_q04", display_name={"th": "สารในกล้ามเนื้อเมื่อมีและขาดออกซิเจน"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class MuscleWithAir(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FOUND_PANELS), rng.choice(tuple(FOUND_STEMS))
        return _panel(
            4, FOUND_STEMS[case], spec, q04.solve(case=case, parts=spec.parts),
            "ไกลโคลิซิสเกิดทั้งสองสภาวะ วัฏจักรเครบส์ต้องมีออกซิเจน กล้ามเนื้อหมักได้กรดแลกติก",
            "การหายใจระดับเซลล์", "ภาพใยกล้ามเนื้อสี่คู่ A ถึง D")


DOOR_STEMS = {
    "nadh": "ภาพแสดงการผ่านเยื่อหุ้มชั้นในของไมโทคอนเดรียสี่แบบ ภาพใดแสดงการนำอิเล็กตรอนจาก NADH ในไซโทซอลเข้าไป",
    "three": "ภาพแสดงการผ่านเยื่อหุ้มชั้นในของไมโทคอนเดรียสี่แบบ ภาพใดแสดงไพรูเวต ซึ่งมีคาร์บอน 3 อะตอม ผ่านโปรตีนเข้าไปทั้งโมเลกุล",
    "gas": "ภาพแสดงการผ่านเยื่อหุ้มชั้นในของไมโทคอนเดรียสี่แบบ ภาพใดแสดงแก๊สที่แพร่ผ่านชั้นไขมันได้โดยตรง",
    "trade": "ภาพแสดงการผ่านเยื่อหุ้มชั้นในของไมโทคอนเดรียสี่แบบ ภาพใดแสดงการแลกเปลี่ยน ADP กับ ATP",
}


@question_type("biology.posn2565_q05", display_name={"th": "การผ่านเยื่อหุ้มไมโทคอนเดรีย"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class MitochondrionDoors(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DOOR_PANELS), rng.choice(tuple(DOOR_STEMS))
        return _panel(
            5, DOOR_STEMS[case], spec, q05.solve(case=case, parts=spec.parts),
            "ดูว่าโมเลกุลผ่านเข้าไปเอง หรือส่งต่อเฉพาะอิเล็กตรอน",
            "การหายใจระดับเซลล์", "ภาพการผ่านเยื่อหุ้มชั้นในของไมโทคอนเดรียสี่ภาพ A ถึง D")


FUEL_STEMS = {
    "most": "ภาพแสดงโครงสร้างของโมเลกุลที่ให้พลังงานสี่ชนิด (ไม่แสดงไฮโดรเจน) ภาพใดให้ acetyl CoA มากที่สุด",
    "least": "ภาพแสดงโครงสร้างของโมเลกุลที่ให้พลังงานสี่ชนิด (ไม่แสดงไฮโดรเจน) ภาพใดให้ acetyl CoA เพียง 2 โมเลกุล",
    "four": "ภาพแสดงโครงสร้างของโมเลกุลที่ให้พลังงานสี่ชนิด (ไม่แสดงไฮโดรเจน) ภาพใดให้ acetyl CoA 4 โมเลกุล",
    "six": "ภาพแสดงโครงสร้างของโมเลกุลที่ให้พลังงานสี่ชนิด (ไม่แสดงไฮโดรเจน) ภาพใดให้ acetyl CoA 6 โมเลกุล",
}


@question_type("biology.posn2565_q06", display_name={"th": "acetyl CoA จากไขมันและน้ำตาล"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class FuelCarbons(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FUEL_PANELS), rng.choice(tuple(FUEL_STEMS))
        return _panel(
            6, FUEL_STEMS[case], spec, q06.solve(case=case, parts=spec.parts),
            "กรดไขมันถูกตัดทีละ 2 คาร์บอน ส่วนกลูโคสเสียคาร์บอน 2 อะตอมก่อนเป็น acetyl CoA",
            "การหายใจระดับเซลล์", "ภาพโครงสร้างโมเลกุลสี่ชนิด A ถึง D")


COLCHICINE_STEMS = {
    "drug": "ภาพแสดงเซลล์สี่ระยะของการแบ่งแบบไมโทซิส ภาพใดคือเซลล์ที่เลี้ยงในอาหารที่มี colchicine",
    "middle": "ภาพแสดงเซลล์สี่ระยะของการแบ่งแบบไมโทซิส ภาพใดคือระยะเมทาเฟส",
    "apart": "ภาพแสดงเซลล์สี่ระยะของการแบ่งแบบไมโทซิส ภาพใดโครมาทิดกำลังแยกออกจากกัน",
    "done": "ภาพแสดงเซลล์สี่ระยะของการแบ่งแบบไมโทซิส ภาพใดเกิดการแบ่งไซโทพลาซึมแล้ว",
}


@question_type("biology.posn2565_q07", display_name={"th": "ผลของ colchicine ต่อการแบ่งเซลล์"},
               level=LEVEL, subject=SUBJECT, topic="การแบ่งเซลล์")
class ColchicineCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(COLCHICINE_PANELS), rng.choice(tuple(COLCHICINE_STEMS))
        return _panel(
            7, COLCHICINE_STEMS[case], spec, q07.solve(case=case, parts=spec.parts),
            "colchicine ยับยั้งการสร้างเส้นใยสปินเดิล โครโมโซมจึงไม่ถูกดึง",
            "การแบ่งเซลล์", "ภาพเซลล์กำลังแบ่งสี่ภาพ A ถึง D")


KIND_STEMS = {
    "helix": "ภาพแสดงสารชีวโมเลกุลสี่ประเภท ภาพใดคือพอลิเพปไทด์ที่ขดเป็นเกลียวแอลฟา",
    "tails": "ภาพแสดงสารชีวโมเลกุลสี่ประเภท ภาพใดประกอบด้วยกรดไขมันและกลีเซอรอล",
    "ladder": "ภาพแสดงสารชีวโมเลกุลสี่ประเภท ภาพใดคือกรดนิวคลีอิก",
    "sugar": "ภาพแสดงสารชีวโมเลกุลสี่ประเภท ภาพใดคือพอลิแซ็กคาไรด์",
}


@question_type("biology.posn2565_q08", display_name={"th": "ประเภทของสารชีวโมเลกุล"},
               level=LEVEL, subject=SUBJECT, topic="สารอินทรีย์ในสิ่งมีชีวิต")
class BigMolecules(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(KIND_PANELS), rng.choice(tuple(KIND_STEMS))
        return _panel(
            8, KIND_STEMS[case], spec, q08.solve(case=case, parts=spec.parts),
            "ดูหน่วยย่อย และดูว่าเป็นสายเดี่ยว สายคู่ หรือหลายสาย",
            "สารอินทรีย์ในสิ่งมีชีวิต", "ภาพสารชีวโมเลกุลสี่ประเภท A ถึง D")


SUGAR_STEMS = {
    "absent": "ภาพแสดงแหล่งที่พบพอลิแซ็กคาไรด์สี่ชนิด ภาพใดแสดงแหล่งของพอลิแซ็กคาไรด์ ที่ไม่พบในเปลือกกล้วย",
    "glue": "ภาพแสดงแหล่งที่พบพอลิแซ็กคาไรด์สี่ชนิด ภาพใดแสดงเพกทิน (สีส้ม) ซึ่งยึดเซลล์พืชให้ติดกัน",
    "fibre": "ภาพแสดงแหล่งที่พบพอลิแซ็กคาไรด์สี่ชนิด ภาพใดแสดงเส้นใยเซลลูโลสในผนังเซลล์",
    "store": "ภาพแสดงแหล่งที่พบพอลิแซ็กคาไรด์สี่ชนิด ภาพใดแสดงแอไมโลเพกทิน ซึ่งเป็นสายแตกแขนงในเม็ดแป้ง",
}


@question_type("biology.posn2565_q09", display_name={"th": "แหล่งที่พบพอลิแซ็กคาไรด์"},
               level=LEVEL, subject=SUBJECT, topic="สารอินทรีย์ในสิ่งมีชีวิต")
class SugarChainPlaces(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SUGAR_PANELS), rng.choice(tuple(SUGAR_STEMS))
        return _panel(
            9, SUGAR_STEMS[case], spec, q09.solve(case=case, parts=spec.parts),
            "แยกแหล่งที่เป็นพืชออกจากแหล่งที่เป็นสัตว์",
            "สารอินทรีย์ในสิ่งมีชีวิต", "ภาพแหล่งพอลิแซ็กคาไรด์สี่ภาพ A ถึง D")


WAY_STEMS = {
    "supply": "ภาพแสดงวิธีที่เยื่อหุ้มเซลล์ลำเลียงสารสี่แบบ ภาพใดแสดงกอลจิบอดีส่งโปรตีนลำเลียงไปยังเยื่อหุ้มเซลล์",
    "vitamin": "ภาพแสดงวิธีที่เยื่อหุ้มเซลล์ลำเลียงสารสี่แบบ ภาพใดคือวิธีที่วิตามินดีผ่านเยื่อหุ้มเซลล์",
    "downhill": "ภาพแสดงวิธีที่เยื่อหุ้มเซลล์ลำเลียงสารสี่แบบ ภาพใดคือ facilitated diffusion ของกลูโคส ซึ่งไม่ใช้พลังงาน",
    "aqua": "ภาพแสดงวิธีที่เยื่อหุ้มเซลล์ลำเลียงสารสี่แบบ ภาพใดแสดงน้ำผ่านเยื่อหุ้มเซลล์ได้เร็ว โดยอาศัยโปรตีนช่อง",
}


@question_type("biology.posn2565_q10", display_name={"th": "การลำเลียงสารผ่านเยื่อหุ้มเซลล์"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงสารผ่านเซลล์")
class CrossingWays(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WAY_PANELS), rng.choice(tuple(WAY_STEMS))
        return _panel(
            10, WAY_STEMS[case], spec, q10.solve(case=case, parts=spec.parts),
            "ดูชนิดของสาร และดูว่าผ่านชั้นไขมันหรือผ่านโปรตีน",
            "การลำเลียงสารผ่านเซลล์", "ภาพการลำเลียงผ่านเยื่อหุ้มเซลล์สี่ภาพ A ถึง D")
