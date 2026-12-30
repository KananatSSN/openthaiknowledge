"""Generators for reviewed POSN camp-selection biology questions (2561)."""

from otk.core.content import image, text
from otk.core.distractors import fixed
from otk.core.mistakes import named
from otk.core.question import GeneratedQuestion
from otk.core.registry import QuestionType, question_type
from otk.sets._support.cilium_diagrams import (
    AIRWAY_PLATES, EVENT_PANELS, LINE_PLATES, PILE_PANELS, POLLEN_PANELS,
)
from otk.sets._support.refuel_diagrams import (
    BLOCK_PANELS, DRINK_PANELS, FUEL_PLATES, ROAD_PLATES, STEP_PANELS,
)
from otk.sets._support.cellophane_diagrams import (
    BAG_PANELS, CHART_PANELS, COUPLE_PANELS, HAIR_PANELS, HEAD_PANELS, SEX_PANELS,
)
from otk.sets._support.thirst_diagrams import (
    AXIS_PANELS, LOBE_PLATES, WATER_PANELS, WORK_PANELS,
)
from otk.sheets.posn2561_biology import (
    q01, q02, q03, q04, q05, q06, q07, q08, q09, q10,
    q11, q12, q13, q14, q15, q16, q17, q18, q19, q20,
)

LEVEL = {"th": "โอลิมปิก (สอวน.)"}
SUBJECT = "ชีวะ"
SHEET_ID = "posn2561_biology"
SHEET = "สอวน. ค่าย 1 ชีววิทยา (2561)"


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
            [text(named(f"biology.posn2561_q{number:02d}_{mistake}", choice))]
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


AIRWAY_STEMS = {
    "tubes": "ภาพแสดงเซลล์บุผิวของหลอดลม ที่ผ่าให้เห็นภายใน หมายเลขใดมีไมโครทูบูล เป็นแกนและโบกพัดได้",
    "actin": "ภาพแสดงเซลล์บุผิวของหลอดลม ที่ผ่าให้เห็นภายใน หมายเลขใดคือไมโครวิลไล ซึ่งโบกพัดเองไม่ได้",
    "seal": "ภาพแสดงเซลล์บุผิวของหลอดลม ที่ผ่าให้เห็นภายใน หมายเลขใดกันไม่ให้สาร รั่วผ่านช่องระหว่างเซลล์",
    "power": "ภาพแสดงเซลล์บุผิวของหลอดลม ที่ผ่าให้เห็นภายใน หมายเลขใดสร้าง ATP ให้กับการโบกพัด",
}


@question_type("biology.posn2561_q01", display_name={"th": "เซลล์ที่มีซิเลีย"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของเซลล์")
class AirwayCellParts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(AIRWAY_PLATES), rng.choice(tuple(AIRWAY_STEMS))
        return _numbered(
            1, AIRWAY_STEMS[case], spec, q01.solve(case=case, parts=spec.parts),
            "ดูแกนสีน้ำเงินที่ยาวตลอดเส้น แล้วเทียบกับส่วนที่สั้นและไม่มีแกนนี้",
            "โครงสร้างของเซลล์", "ภาพเซลล์บุผิวหลอดลม มีหมายเลข 1 ถึง 4")


EVENT_STEMS = {
    "lysosome": "ภาพแสดงเหตุการณ์สี่แบบในเซลล์ ภาพใดแสดงกอลจิบอดี กำลังสร้างไลโซโซม",
    "endocytosis": "ภาพแสดงเหตุการณ์สี่แบบในเซลล์ ภาพใดคือเอนโดไซโทซิส",
    "transcription": "ภาพแสดงเหตุการณ์สี่แบบในเซลล์ ภาพใดคือการถอดรหัส",
    "exocytosis": "ภาพแสดงเหตุการณ์สี่แบบในเซลล์ ภาพใดคือเอกโซไซโทซิส",
}


@question_type("biology.posn2561_q02", display_name={"th": "เหตุการณ์ในเซลล์กับออร์แกเนลล์"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของเซลล์")
class EventsAndOrganelles(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EVENT_PANELS), rng.choice(tuple(EVENT_STEMS))
        return _panel(
            2, EVENT_STEMS[case], spec, q02.solve(case=case, parts=spec.parts),
            "ดูทิศของลูกศร และดูว่าเกิดที่เยื่อหุ้มเซลล์ นิวเคลียส หรือกอลจิบอดี",
            "โครงสร้างของเซลล์", "ภาพเหตุการณ์ในเซลล์สี่แบบ A ถึง D")


FUEL_STEMS = {
    "fat": "ภาพแสดงสารอาหารสี่ชนิด ที่เข้าสู่การหายใจระดับเซลล์ หมายเลขใดคือกรดไขมัน",
    "amino": "ภาพแสดงสารอาหารสี่ชนิด ที่เข้าสู่การหายใจระดับเซลล์ หมายเลขใดต้องแยกหมู่อะมิโนออกก่อน",
    "glycerol": "ภาพแสดงสารอาหารสี่ชนิด ที่เข้าสู่การหายใจระดับเซลล์ หมายเลขใดคือกลีเซอรอล ที่เข้าไกลโคลิซิสกลางทาง",
    "sugar": "ภาพแสดงสารอาหารสี่ชนิด ที่เข้าสู่การหายใจระดับเซลล์ หมายเลขใดผ่านไกลโคลิซิสครบทุกขั้น",
}


@question_type("biology.posn2561_q03", display_name={"th": "สารอาหารกับการหายใจระดับเซลล์"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class FuelsAndEntryPoints(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FUEL_PLATES), rng.choice(tuple(FUEL_STEMS))
        return _numbered(
            3, FUEL_STEMS[case], spec, q03.solve(case=case, parts=spec.parts),
            "นับคาร์บอน แล้วดูว่ามีไนโตรเจนหรือไม่ จากนั้นตามลูกศรไปยังจุดที่สารเข้าร่วม",
            "การหายใจระดับเซลล์", "ภาพสารอาหารสี่ชนิดเข้าสู่การหายใจ มีหมายเลข 1 ถึง 4")


STEP_STEMS = {
    "mitochondrion": "ภาพแสดงปฏิกิริยาสี่แบบในการสลายกลูโคส ภาพใดคือปฏิกิริยาในวัฏจักรเครบส์",
    "gain": "ภาพแสดงปฏิกิริยาสี่แบบในการสลายกลูโคส ภาพใดได้ ATP โดยตรง",
    "spend": "ภาพแสดงปฏิกิริยาสี่แบบในการสลายกลูโคส ภาพใดต้องใช้ ATP",
    "shift": "ภาพแสดงปฏิกิริยาสี่แบบในการสลายกลูโคส ภาพใดเพียงย้ายตำแหน่งหมู่ฟอสเฟต",
}


@question_type("biology.posn2561_q04", display_name={"th": "ปฏิกิริยาในไซโทซอลและไมโทคอนเดรีย"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class CarbonStepKinds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STEP_PANELS), rng.choice(tuple(STEP_STEMS))
        return _panel(
            4, STEP_STEMS[case], spec, q04.solve(case=case, parts=spec.parts),
            "นับคาร์บอนของสารตั้งต้น กรดในวัฏจักรเครบส์ที่ให้ NADH ขั้นสุดท้ายมี 4 คาร์บอน",
            "การหายใจระดับเซลล์", "ภาพปฏิกิริยาสี่แบบ A ถึง D")


ROAD_STEMS = {
    "stops": "ภาพแสดงการสลายกลูโคส ในเซลล์กล้ามเนื้อที่ขาดออกซิเจน หมายเลขใดคือขั้นที่หยุด",
    "spends": "ภาพแสดงการสลายกลูโคส ในเซลล์กล้ามเนื้อที่ขาดออกซิเจน หมายเลขใดคือขั้นที่ใช้ ATP",
    "pays": "ภาพแสดงการสลายกลูโคส ในเซลล์กล้ามเนื้อที่ขาดออกซิเจน หมายเลขใดคือขั้นที่สร้าง ATP",
    "nadh": "ภาพแสดงการสลายกลูโคส ในเซลล์กล้ามเนื้อที่ขาดออกซิเจน หมายเลขใดยังสร้าง NADH ได้",
}


@question_type("biology.posn2561_q05", display_name={"th": "เซลล์ที่ขาดออกซิเจน"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class StepThatStopsWithoutOxygen(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ROAD_PLATES), rng.choice(tuple(ROAD_STEMS))
        return _numbered(
            5, ROAD_STEMS[case], spec, q05.solve(case=case, parts=spec.parts),
            "ขั้นในไซโทซอลยังเดินต่อได้ เพราะการสร้างแลกเตตให้ NAD+ กลับคืน",
            "การหายใจระดับเซลล์", "ภาพการสลายกลูโคสเมื่อไม่มีออกซิเจน มีหมายเลข 1 ถึง 4")


PILE_STEMS = {
    "makes": "ภาพแสดงไมโทคอนเดรียสี่อัน ในของเหลวที่ต่างกัน ภาพใดสร้าง ATP ได้",
    "level": "ภาพแสดงไมโทคอนเดรียสี่อัน ในของเหลวที่ต่างกัน ภาพใดไม่มีความต่างของ pH ระหว่างสองด้าน",
    "reversed": "ภาพแสดงไมโทคอนเดรียสี่อัน ในของเหลวที่ต่างกัน ภาพใดมีเมทริกซ์เป็นกรด มากกว่าช่องระหว่างเยื่อหุ้ม",
    "plugged": "ภาพแสดงไมโทคอนเดรียสี่อัน ในของเหลวที่ต่างกัน ภาพใดมีความต่างของ pH ที่เหมาะสม แต่ยังสร้าง ATP ไม่ได้",
}


@question_type("biology.posn2561_q06", display_name={"th": "ความต่างของ pH กับการสร้าง ATP"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class ProtonPileAndATP(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PILE_PANELS), rng.choice(tuple(PILE_STEMS))
        return _panel(
            6, PILE_STEMS[case], spec, q06.solve(case=case, parts=spec.parts),
            "โปรตอนต้องไหลจากช่องระหว่างเยื่อหุ้มเข้าสู่เมทริกซ์ ผ่านเอนไซม์ที่ไม่ถูกอุด",
            "การหายใจระดับเซลล์", "ภาพไมโทคอนเดรียสี่อัน A ถึง D")


POLLEN_STEMS = {
    "oocyte": "ภาพแสดงเซลล์ที่กำลังสร้างไมโครสปอร์ สี่ระยะ ภาพใดเทียบได้กับระยะ ของโอโอไซต์คนที่พร้อมปฏิสนธิ",
    "metaphase": "ภาพแสดงเซลล์ที่กำลังสร้างไมโครสปอร์ สี่ระยะ ภาพใดคือเมทาเฟส I",
    "anaphase": "ภาพแสดงเซลล์ที่กำลังสร้างไมโครสปอร์ สี่ระยะ ภาพใดคือแอนาเฟส I",
    "tetrad": "ภาพแสดงเซลล์ที่กำลังสร้างไมโครสปอร์ สี่ระยะ ภาพใดได้ไมโครสปอร์แล้ว",
}


@question_type("biology.posn2561_q07", display_name={"th": "ไมโอซิสในการสร้างไมโครสปอร์"},
               level=LEVEL, subject=SUBJECT, topic="การแบ่งเซลล์")
class PollenMotherCellStages(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(POLLEN_PANELS), rng.choice(tuple(POLLEN_STEMS))
        return _panel(
            7, POLLEN_STEMS[case], spec, q07.solve(case=case, parts=spec.parts),
            "นับจำนวนเซลล์ก่อน แล้วดูว่าโครโมโซมยังเรียงเป็นคู่หรือไม่",
            "การแบ่งเซลล์", "ภาพเซลล์สี่ระยะ A ถึง D")


LINE_STEMS = {
    "parting": "กราฟแสดงปริมาณ DNA ในเซลล์หนึ่งเซลล์ ระหว่างวัฏจักรเซลล์ หมายเลขใดตรงกับแอนาเฟส",
    "daughter": "กราฟแสดงปริมาณ DNA ในเซลล์หนึ่งเซลล์ ระหว่างวัฏจักรเซลล์ หมายเลขใดคือเซลล์ลูกหลังแบ่งไซโทพลาซึม",
    "copying": "กราฟแสดงปริมาณ DNA ในเซลล์หนึ่งเซลล์ ระหว่างวัฏจักรเซลล์ หมายเลขใดตรงกับระยะ S",
    "young": "กราฟแสดงปริมาณ DNA ในเซลล์หนึ่งเซลล์ ระหว่างวัฏจักรเซลล์ หมายเลขใดตรงกับระยะ G1 ก่อนจำลอง DNA",
}


@question_type("biology.posn2561_q08", display_name={"th": "ปริมาณ DNA ในวัฏจักรเซลล์"},
               level=LEVEL, subject=SUBJECT, topic="การแบ่งเซลล์")
class DnaLineOfOneCell(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LINE_PLATES), rng.choice(tuple(LINE_STEMS))
        return _numbered(
            8, LINE_STEMS[case], spec, q08.solve(case=case, parts=spec.parts),
            "ปริมาณ DNA ต่อเซลล์ลดลงเมื่อเซลล์แยกเป็นสองเซลล์ ไม่ใช่เมื่อโครมาทิดแยกกัน",
            "การแบ่งเซลล์", "กราฟปริมาณ DNA ต่อเซลล์ มีหมายเลข 1 ถึง 4")


BLOCK_STEMS = {
    "nochain": "ภาพแสดงสารชีวโมเลกุลสี่ชนิด ภาพใดไม่ใช่พอลิเมอร์",
    "glucose": "ภาพแสดงสารชีวโมเลกุลสี่ชนิด ภาพใดมีกลูโคสเป็นมอนอเมอร์",
    "amino": "ภาพแสดงสารชีวโมเลกุลสี่ชนิด ภาพใดคือโปรตีนโกลบิน",
    "nucleotide": "ภาพแสดงสารชีวโมเลกุลสี่ชนิด ภาพใดมีนิวคลีโอไทด์เป็นมอนอเมอร์",
}


@question_type("biology.posn2561_q09", display_name={"th": "หน่วยย่อยของสารชีวโมเลกุล"},
               level=LEVEL, subject=SUBJECT, topic="สารชีวโมเลกุล")
class MoleculesAndTheirPieces(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BLOCK_PANELS), rng.choice(tuple(BLOCK_STEMS))
        return _panel(
            9, BLOCK_STEMS[case], spec, q09.solve(case=case, parts=spec.parts),
            "พอลิเมอร์คือหน่วยย่อยแบบเดียวกันต่อเป็นสายยาว",
            "สารชีวโมเลกุล", "ภาพสารชีวโมเลกุลสี่ชนิด A ถึง D")


DRINK_STEMS = {
    "longest": "ภาพแสดงเครื่องดื่มสี่แก้ว พร้อมภาพขยายของสารในแก้ว ภาพใดต้องใช้เวลาย่อยโปรตีนนานที่สุด",
    "ready": "ภาพแสดงเครื่องดื่มสี่แก้ว พร้อมภาพขยายของสารในแก้ว ภาพใดดูดซึมได้โดยไม่ต้องย่อย",
    "partly": "ภาพแสดงเครื่องดื่มสี่แก้ว พร้อมภาพขยายของสารในแก้ว ภาพใดมีโปรตีนที่ถูกย่อยมาแล้วบางส่วน",
    "galactose": "ภาพแสดงเครื่องดื่มสี่แก้ว พร้อมภาพขยายของสารในแก้ว ภาพใดย่อยแล้วได้กาแลกโทส",
}


@question_type("biology.posn2561_q10", display_name={"th": "เครื่องดื่มโปรตีนกับการย่อย"},
               level=LEVEL, subject=SUBJECT, topic="สารชีวโมเลกุล")
class ProteinDrinksDigested(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DRINK_PANELS), rng.choice(tuple(DRINK_STEMS))
        return _panel(
            10, DRINK_STEMS[case], spec, q10.solve(case=case, parts=spec.parts),
            "สายยิ่งยาวยิ่งต้องตัดหลายครั้ง สารที่เป็นหน่วยเดี่ยวแล้วไม่ต้องตัดอีก",
            "สารชีวโมเลกุล", "ภาพเครื่องดื่มสี่แก้ว A ถึง D")


BAG_STEMS = {
    "whole": "ภาพแสดงถุงเซลโลเฟนในน้ำ หลังทิ้งไว้หนึ่งชั่วโมง เริ่มจากใส่แป้งและกรดอะมิโนในถุงที่ไม่รั่ว ภาพใดถูกต้อง",
    "torn": "ภาพแสดงถุงเซลโลเฟนในน้ำ หลังทิ้งไว้หนึ่งชั่วโมง ภาพใดคือถุงที่รั่ว",
    "sealed": "ภาพแสดงถุงเซลโลเฟนในน้ำ หลังทิ้งไว้หนึ่งชั่วโมง ภาพใดใช้ถุงพลาสติก ที่ไม่ยอมให้สารใดผ่าน",
    "swapped": "ภาพแสดงถุงเซลโลเฟนในน้ำ หลังทิ้งไว้หนึ่งชั่วโมง ภาพใดใส่กรดอะมิโนในถุง แล้วแช่ในน้ำแป้ง",
}


@question_type("biology.posn2561_q11", display_name={"th": "การแพร่ผ่านถุงเซลโลเฟน"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงสารผ่านเซลล์")
class BagLetsSmallThrough(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BAG_PANELS), rng.choice(tuple(BAG_STEMS))
        return _panel(
            11, BAG_STEMS[case], spec, q11.solve(case=case, parts=spec.parts),
            "รูของเซลโลเฟนให้โมเลกุลเล็กผ่านได้ แต่สายแป้งใหญ่เกินไป",
            "การลำเลียงสารผ่านเซลล์", "ภาพถุงเซลโลเฟนในน้ำสี่แบบ A ถึง D")


HAIR_STEMS = {
    "later": "ภาพแสดงเซลล์ขนราก และเซลล์ข้างเคียง ในดินสี่แบบ ภาพใดคือช่วงที่เซลล์ขนราก เสียน้ำไปมากและเซลล์ข้างเคียงเริ่มเสียน้ำตาม",
    "watered": "ภาพแสดงเซลล์ขนราก และเซลล์ข้างเคียง ในดินสี่แบบ ภาพใดคือดินที่รดด้วยน้ำเปล่า",
    "first": "ภาพแสดงเซลล์ขนราก และเซลล์ข้างเคียง ในดินสี่แบบ ภาพใดเพิ่งรดปุ๋ยยูเรียเข้มข้น และมีเพียงเซลล์ขนรากที่เสียน้ำ",
    "last": "ภาพแสดงเซลล์ขนราก และเซลล์ข้างเคียง ในดินสี่แบบ ภาพใดแสดงว่าทั้งสองเซลล์เสียน้ำมากเท่ากัน",
}


@question_type("biology.posn2561_q12", display_name={"th": "ขนรากในสารละลายเข้มข้น"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงสารผ่านเซลล์")
class RootHairInUrea(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(HAIR_PANELS), rng.choice(tuple(HAIR_STEMS))
        return _panel(
            12, HAIR_STEMS[case], spec, q12.solve(case=case, parts=spec.parts),
            "น้ำออกจากเซลล์ที่สัมผัสดินก่อน แล้วเซลล์ถัดไปจึงเสียน้ำตาม เทียบขนาดแวคิวโอล",
            "การลำเลียงสารผ่านเซลล์", "ภาพเซลล์ขนรากในดินสี่แบบ A ถึง D")


SEX_STEMS = {
    "one_enough": "ภาพแสดงโครโมโซมเพศของคนสี่คน แอลลีล a ทำให้เกิดลักษณะด้อย ภาพใดแสดงลักษณะด้อยได้ ด้วยแอลลีลด้อยเพียงแอลลีลเดียว",
    "carrier": "ภาพแสดงโครโมโซมเพศของคนสี่คน แอลลีล a ทำให้เกิดลักษณะด้อย ภาพใดคือพาหะ",
    "daughter": "ภาพแสดงโครโมโซมเพศของคนสี่คน แอลลีล a ทำให้เกิดลักษณะด้อย ภาพใดคือหญิงที่แสดงลักษณะด้อย",
    "clear": "ภาพแสดงโครโมโซมเพศของคนสี่คน แอลลีล a ทำให้เกิดลักษณะด้อย ภาพใดคือชายที่ไม่แสดงลักษณะด้อย",
}


@question_type("biology.posn2561_q13", display_name={"th": "ลักษณะด้อยบนโครโมโซม X"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์")
class OneGeneOnTheX(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SEX_PANELS), rng.choice(tuple(SEX_STEMS))
        return _panel(
            13, SEX_STEMS[case], spec, q13.solve(case=case, parts=spec.parts),
            "ชายมีโครโมโซม X แท่งเดียว จึงไม่มีแอลลีลเด่นมาบดบัง",
            "พันธุศาสตร์", "ภาพโครโมโซมเพศของคนสี่คน A ถึง D")


CHART_STEMS = {
    "polygene": "กราฟแสดงจำนวนลูก แยกตามลักษณะที่ปรากฏ สี่ลักษณะ ภาพใดคือลักษณะที่ควบคุมด้วยพอลิยีน",
    "dominant": "กราฟแสดงจำนวนลูก แยกตามลักษณะที่ปรากฏ สี่ลักษณะ ภาพใดคือยีนเดียว ที่แอลลีลหนึ่งข่มอีกแอลลีลหนึ่งได้สมบูรณ์",
    "blend": "กราฟแสดงจำนวนลูก แยกตามลักษณะที่ปรากฏ สี่ลักษณะ ภาพใดคือการข่มไม่สมบูรณ์",
    "alleles": "กราฟแสดงจำนวนลูก แยกตามลักษณะที่ปรากฏ สี่ลักษณะ ภาพใดคือยีนเดียวที่มีแอลลีลสามแบบในประชากร",
}


@question_type("biology.posn2561_q14", display_name={"th": "พอลิยีนกับการกระจายของลักษณะ"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์")
class ChartOfManyGenes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHART_PANELS), rng.choice(tuple(CHART_STEMS))
        return _panel(
            14, CHART_STEMS[case], spec, q14.solve(case=case, parts=spec.parts),
            "นับจำนวนแบบของลักษณะ ถ้าไล่ระดับต่อเนื่องแสดงว่ามีหลายยีนร่วมกัน",
            "พันธุศาสตร์", "กราฟจำนวนลูกสี่ลักษณะ A ถึง D")


HEAD_STEMS = {
    "BB": "แอลลีล B ทำให้ศีรษะล้าน ชายมี B หนึ่งแอลลีลก็ล้าน แต่หญิงต้องมีสองแอลลีล คนในภาพใดต้องมีจีโนไทป์ BB",
    "bb": "แอลลีล B ทำให้ศีรษะล้าน ชายมี B หนึ่งแอลลีลก็ล้าน แต่หญิงต้องมีสองแอลลีล คนในภาพใดต้องมีจีโนไทป์ bb",
    "BB_Bb": "แอลลีล B ทำให้ศีรษะล้าน ชายมี B หนึ่งแอลลีลก็ล้าน แต่หญิงต้องมีสองแอลลีล คนในภาพใดมีจีโนไทป์ BB หรือ Bb ก็ได้",
    "Bb_bb": "แอลลีล B ทำให้ศีรษะล้าน ชายมี B หนึ่งแอลลีลก็ล้าน แต่หญิงต้องมีสองแอลลีล คนในภาพใดมีจีโนไทป์ Bb หรือ bb ก็ได้",
}


@question_type("biology.posn2561_q15", display_name={"th": "ลักษณะที่อยู่ใต้อิทธิพลของเพศ"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์")
class HairByGenesAndSex(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(HEAD_PANELS), rng.choice(tuple(HEAD_STEMS))
        return _panel(
            15, HEAD_STEMS[case], spec, q15.solve(case=case, parts=spec.parts),
            "นับแอลลีล B ที่ต้องใช้ในแต่ละเพศ แล้วไล่ทีละจีโนไทป์",
            "พันธุศาสตร์", "ภาพคนสี่คน A ถึง D")


COUPLE_STEMS = {
    "quarter": "ภาพแสดงลูกที่เป็นไปได้ ของคู่สมรสสี่คู่ โดยยีนตาบอดสีอยู่บนโครโมโซม X คู่ใดมีโอกาส 1 ใน 4 ที่ลูกเป็นชายตาบอดสี และไม่มีลูกสาวตาบอดสี",
    "sons": "ภาพแสดงลูกที่เป็นไปได้ ของคู่สมรสสี่คู่ โดยยีนตาบอดสีอยู่บนโครโมโซม X คู่ใดมีลูกชายตาบอดสีทุกคน",
    "none": "ภาพแสดงลูกที่เป็นไปได้ ของคู่สมรสสี่คู่ โดยยีนตาบอดสีอยู่บนโครโมโซม X คู่ใดไม่มีลูกตาบอดสีเลย",
    "either": "ภาพแสดงลูกที่เป็นไปได้ ของคู่สมรสสี่คู่ โดยยีนตาบอดสีอยู่บนโครโมโซม X คู่ใดอาจมีลูกสาวตาบอดสีได้",
}


@question_type("biology.posn2561_q16", display_name={"th": "โอกาสมีลูกตาบอดสี"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์")
class ColourSightCouples(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(COUPLE_PANELS), rng.choice(tuple(COUPLE_STEMS))
        return _panel(
            16, COUPLE_STEMS[case], spec, q16.solve(case=case, parts=spec.parts),
            "ลูกชายได้โครโมโซม X จากแม่ ลูกสาวได้จากทั้งพ่อและแม่ นับช่องที่เป็นลูกตาบอดสี",
            "พันธุศาสตร์", "ภาพตารางลูกของคู่สมรสสี่คู่ A ถึง D")


WATER_STEMS = {
    "dry": "ภาพแสดงความเข้มข้นของเลือด ระดับ ADH และปริมาณปัสสาวะ ของคนสี่คน ภาพใดคือคนปกติที่ขาดน้ำ",
    "soaked": "ภาพแสดงความเข้มข้นของเลือด ระดับ ADH และปริมาณปัสสาวะ ของคนสี่คน ภาพใดคือคนปกติที่เพิ่งดื่มน้ำมาก",
    "lacking": "ภาพแสดงความเข้มข้นของเลือด ระดับ ADH และปริมาณปัสสาวะ ของคนสี่คน ภาพใดหลั่ง ADH ไม่ได้แม้เลือดเข้มข้น",
    "flooded": "ภาพแสดงความเข้มข้นของเลือด ระดับ ADH และปริมาณปัสสาวะ ของคนสี่คน ภาพใดหลั่ง ADH มากเกินไปทั้งที่เลือดเจือจาง",
}


@question_type("biology.posn2561_q17", display_name={"th": "ADH กับสมดุลน้ำ"},
               level=LEVEL, subject=SUBJECT, topic="การรักษาดุลยภาพ")
class WaterBalanceDials(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WATER_PANELS), rng.choice(tuple(WATER_STEMS))
        return _panel(
            17, WATER_STEMS[case], spec, q17.solve(case=case, parts=spec.parts),
            "ในคนปกติ ADH เปลี่ยนตามความเข้มข้นของเลือด และ ADH มากทำให้ปัสสาวะน้อย",
            "การรักษาดุลยภาพ", "ภาพหน้าปัดและหลอดปัสสาวะของคนสี่คน A ถึง D")


AXIS_STEMS = {
    "tsh": "ภาพแสดงการควบคุมต่อมไทรอยด์ของคนสี่คน ภาพใดคือคนที่ต่อมใต้สมองสร้าง TSH ไม่ได้",
    "trh": "ภาพแสดงการควบคุมต่อมไทรอยด์ของคนสี่คน ภาพใดคือคนที่ไฮโพทาลามัสสร้าง TRH ไม่ได้",
    "goitre": "ภาพแสดงการควบคุมต่อมไทรอยด์ของคนสี่คน ภาพใดคือคนที่เป็นคอพอก เพราะต่อมไทรอยด์ถูกกระตุ้นตลอดเวลา",
    "usual": "ภาพแสดงการควบคุมต่อมไทรอยด์ของคนสี่คน ภาพใดคือคนที่ต่อมไทรอยด์ทำงานปกติ",
}


@question_type("biology.posn2561_q18", display_name={"th": "ผลของการขาด TSH"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class ThyroidLineGaps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(AXIS_PANELS), rng.choice(tuple(AXIS_STEMS))
        return _panel(
            18, AXIS_STEMS[case], spec, q18.solve(case=case, parts=spec.parts),
            "ไล่จากบนลงล่าง หาจุดแรกที่ฮอร์โมนขาดหาย",
            "ระบบต่อมไร้ท่อ", "ภาพการควบคุมต่อมไทรอยด์สี่แบบ A ถึง D")


WORK_STEMS = {
    "pineal": "ภาพแสดงผลของฮอร์โมนสี่ชนิด ภาพใดเป็นผลของฮอร์โมนจากต่อมไพเนียล",
    "thyroid": "ภาพแสดงผลของฮอร์โมนสี่ชนิด ภาพใดเป็นผลของฮอร์โมนจากต่อมไทรอยด์",
    "pancreas": "ภาพแสดงผลของฮอร์โมนสี่ชนิด ภาพใดเป็นผลของฮอร์โมนจากตับอ่อน",
    "pituitary": "ภาพแสดงผลของฮอร์โมนสี่ชนิด ภาพใดเป็นผลของฮอร์โมน จากต่อมใต้สมองส่วนหน้า",
}


@question_type("biology.posn2561_q19", display_name={"th": "แหล่งสร้างและหน้าที่ของฮอร์โมน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class HormonesAtWork(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WORK_PANELS), rng.choice(tuple(WORK_STEMS))
        return _panel(
            19, WORK_STEMS[case], spec, q19.solve(case=case, parts=spec.parts),
            "บอกชื่อฮอร์โมนจากผลที่เห็นก่อน แล้วนึกถึงต่อมที่สร้าง",
            "ระบบต่อมไร้ท่อ", "ภาพผลของฮอร์โมนสี่ชนิด A ถึง D")


LOBE_STEMS = {
    "adh": "ภาพแสดงอวัยวะที่รับฮอร์โมน จากต่อมใต้สมอง หมายเลขใดคืออวัยวะเป้าหมายของ ADH",
    "birth": "ภาพแสดงอวัยวะที่รับฮอร์โมน จากต่อมใต้สมอง หมายเลขใดหดตัวขณะคลอด เมื่อได้รับออกซิโทซิน",
    "milk": "ภาพแสดงอวัยวะที่รับฮอร์โมน จากต่อมใต้สมอง หมายเลขใดบีบน้ำนมออก เมื่อได้รับออกซิโทซิน",
    "front": "ภาพแสดงอวัยวะที่รับฮอร์โมน จากต่อมใต้สมอง หมายเลขใดรับฮอร์โมนจากต่อมใต้สมองส่วนหน้า",
}


@question_type("biology.posn2561_q20", display_name={"th": "อวัยวะเป้าหมายของฮอร์โมนต่อมใต้สมอง"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class BackLobeTargets(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LOBE_PLATES), rng.choice(tuple(LOBE_STEMS))
        return _numbered(
            20, LOBE_STEMS[case], spec, q20.solve(case=case, parts=spec.parts),
            "ตามสีของลูกศรไปว่ามาจากส่วนหน้าหรือส่วนหลัง แล้วดูชนิดของอวัยวะ",
            "ระบบต่อมไร้ท่อ", "ภาพต่อมใต้สมองกับอวัยวะสี่แห่ง มีหมายเลข 1 ถึง 4")
