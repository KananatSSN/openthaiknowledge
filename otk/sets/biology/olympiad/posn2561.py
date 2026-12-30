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
from otk.sets._support.letdown_diagrams import (
    ARM_PANELS, MILK_PLATES, NEPHRON_PLATES, SUGAR_PLATES, TISSUE_PANELS,
)
from otk.sets._support.disguise_diagrams import (
    FRAME_PANELS, GUISE_PANELS, ORIGIN_PANELS, PORE_PANELS, WALL_PANELS,
)
from otk.sets._support.oxalate_diagrams import (
    EYE_PLATES, KEEPER_PANELS, SIGN_PANELS, STONE_PLATES, TONGUE_PANELS,
)
from otk.sets._support.gateway_diagrams import (
    CHAIN_PLATES, DRUG_PANELS, KEY_PANELS, MOMENT_PANELS, NEURON_PANELS,
)
from otk.sets._support.zoospore_diagrams import (
    ANIMAL_PANELS, CELL_PANELS, HOME_PANELS, SLICE_PANELS, SPORE_PANELS,
)
from otk.sets._support.conifer_diagrams import (
    KEY_PLATES, ORGAN_PANELS, PLANT_PANELS, TREE_PLATES, TWIG_PLATES,
)
from otk.sets._support.carpel_diagrams import (
    CYCLE_PLATES, FRUIT_PANELS, HORMONE_PANELS, MOVE_PANELS, OVULE_PLATES,
)
from otk.sets._support.waterweed_diagrams import (
    FIELD_PANELS, JAR_PANELS, LAMP_PANELS, PIPE_PLATES, TRADE_PLATES,
)
from otk.sets._support.lignin_diagrams import (
    CHAIN_PANELS, GROWTH_PANELS, LEAF_PANELS, LIGNIN_PANELS, STAGE_PANELS,
)
from otk.sets._support.follicle_diagrams import (
    EGG_PLATES, HELP_PANELS, MONTH_PLATES, OVARY_PANELS, PLACENTA_PLATES,
)
from otk.sets._support.sulphur_diagrams import (
    COUNT_PANELS, MAP_PANELS, SOURCE_PANELS, STORE_PLATES, TRAVEL_PANELS,
)
from otk.sets._support.peapod_diagrams import (
    CROSS_PANELS, LOCUS_PANELS, MENDEL_PANELS, PEA_PANELS, SIGNAL_PANELS,
)
from otk.sets._support.helix_diagrams import (
    CODON_PANELS, ENZYME_PANELS, RABBIT_PANELS, STRAND_PLATES, TUBE_PANELS,
)
from otk.sets._support.snapdragon_diagrams import (
    DRIFT_PANELS, GAMETE_PANELS, LIMB_PANELS, PETAL_PANELS, SQUARE_PANELS,
)
from otk.sets._support.giraffe_diagrams import (
    GAS_PANELS, GUT_PANELS, IDEA_PANELS, LOOP_PANELS, POOL_PANELS,
)
from otk.sets._support.plasma_diagrams import (
    FLUID_PANELS, MAKER_PLATES, MUCUS_PANELS, RH_PANELS, SAC_PLATES,
)
from otk.sheets.posn2561_biology import (
    q01, q02, q03, q04, q05, q06, q07, q08, q09, q10,
    q11, q12, q13, q14, q15, q16, q17, q18, q19, q20,
    q21, q22, q23, q24, q25, q26, q27, q28, q29, q30,
    q31, q32, q33, q34, q35, q36, q37, q38, q39, q40,
    q41, q42, q43, q44, q45, q46, q47, q48, q49, q50,
    q51, q52, q53, q54, q55, q56, q57, q58, q59, q60,
    q61, q62, q63, q64, q65, q66, q67, q68, q69, q70,
    q71, q72, q73, q74, q75, q76, q77, q78, q79, q80,
    q81, q82, q83, q84, q85, q86, q87, q88, q89, q90,
    q91, q92, q93, q94, q95, q96, q97, q98, q99, q100,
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


MILK_STEMS = {
    "nerve": "ภาพแสดงการหลั่งน้ำนม เมื่อทารกดูดนม หมายเลขใดส่งข่าวด้วยกระแสประสาท ไปยังไฮโพทาลามัส",
    "axon": "ภาพแสดงการหลั่งน้ำนม เมื่อทารกดูดนม หมายเลขใดคือการลำเลียงออกซิโทซิน ในเซลล์ประสาท",
    "blood": "ภาพแสดงการหลั่งน้ำนม เมื่อทารกดูดนม หมายเลขใดคือออกซิโทซิน ที่ทำหน้าที่เป็นฮอร์โมนในเลือด",
    "squeeze": "ภาพแสดงการหลั่งน้ำนม เมื่อทารกดูดนม หมายเลขใดหดตัวแล้วบีบน้ำนมออกมา",
}


@question_type("biology.posn2561_q21", display_name={"th": "การหลั่งน้ำนมเมื่อทารกดูดนม"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class MilkLetdownSteps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MILK_PLATES), rng.choice(tuple(MILK_STEMS))
        return _numbered(
            21, MILK_STEMS[case], spec, q21.solve(case=case, parts=spec.parts),
            "แยกสามเส้นทาง คือเส้นประสาทขาเข้า ใยประสาทลงสู่ต่อมใต้สมอง และหลอดเลือด",
            "ระบบต่อมไร้ท่อ", "ภาพวงจรการหลั่งน้ำนม มีหมายเลข 1 ถึง 4")


FRAME_STEMS = {
    "inner": "ภาพแสดงโครงสร้างค้ำจุนของสัตว์สี่ชนิด ภาพใดมีโครงร่างแข็งภายใน แต่ไม่มีกระดูกสันหลัง",
    "moult": "ภาพแสดงโครงสร้างค้ำจุนของสัตว์สี่ชนิด ภาพใดต้องลอกคราบเมื่อเติบโต",
    "fluid": "ภาพแสดงโครงสร้างค้ำจุนของสัตว์สี่ชนิด ภาพใดใช้แรงดันของของเหลว ค้ำจุนร่างกาย",
    "backbone": "ภาพแสดงโครงสร้างค้ำจุนของสัตว์สี่ชนิด ภาพใดมีกระดูกสันหลัง",
}


@question_type("biology.posn2561_q22", display_name={"th": "โครงร่างค้ำจุนของสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสิ่งมีชีวิต")
class BodySupports(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FRAME_PANELS), rng.choice(tuple(FRAME_STEMS))
        return _panel(
            22, FRAME_STEMS[case], spec, q22.solve(case=case, parts=spec.parts),
            "ดูว่าส่วนแข็งอยู่ใต้ผิว หุ้มอยู่ข้างนอก หรือไม่มีเลย",
            "การเคลื่อนที่ของสิ่งมีชีวิต", "ภาพสัตว์สี่ชนิด A ถึง D")


ARM_STEMS = {
    "bend": "ภาพแสดงแบบจำลองแขน ลูกโป่งที่สั้นและป่องแทนกล้ามเนื้อที่หดตัว ภาพใดถูกต้องขณะงอแขน",
    "straight": "ภาพแสดงแบบจำลองแขน ลูกโป่งที่สั้นและป่องแทนกล้ามเนื้อที่หดตัว ภาพใดถูกต้องขณะเหยียดแขน",
    "false_bend": "ภาพแสดงแบบจำลองแขน ลูกโป่งที่สั้นและป่องแทนกล้ามเนื้อที่หดตัว ภาพใดผิด เพราะแขนงอทั้งที่ไบเซพคลายตัว",
    "false_straight": "ภาพแสดงแบบจำลองแขน ลูกโป่งที่สั้นและป่องแทนกล้ามเนื้อที่หดตัว ภาพใดผิด เพราะแขนเหยียดทั้งที่ไบเซพหดตัว",
}


@question_type("biology.posn2561_q23", display_name={"th": "ไบเซพและไตรเซพ"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสิ่งมีชีวิต")
class BalloonArms(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ARM_PANELS), rng.choice(tuple(ARM_STEMS))
        return _panel(
            23, ARM_STEMS[case], spec, q23.solve(case=case, parts=spec.parts),
            "ดูท่าของแขนก่อน แล้วดูว่าลูกโป่งสีใดสั้นและป่อง",
            "การเคลื่อนที่ของสิ่งมีชีวิต", "ภาพแบบจำลองแขนสี่แบบ A ถึง D")


TISSUE_STEMS = {
    "will": "ภาพแสดงเนื้อเยื่อสี่ชนิด จากกล้องจุลทรรศน์ ภาพใดคือกล้ามเนื้อที่สั่งให้ทำงานได้ตามใจ",
    "gut": "ภาพแสดงเนื้อเยื่อสี่ชนิด จากกล้องจุลทรรศน์ ภาพใดคือกล้ามเนื้อที่พบในผนังลำไส้",
    "heart": "ภาพแสดงเนื้อเยื่อสี่ชนิด จากกล้องจุลทรรศน์ ภาพใดคือกล้ามเนื้อหัวใจ",
    "tendon": "ภาพแสดงเนื้อเยื่อสี่ชนิด จากกล้องจุลทรรศน์ ภาพใดไม่ใช่กล้ามเนื้อ แต่เป็นเอ็นยึดกล้ามเนื้อกับกระดูก",
}


@question_type("biology.posn2561_q24", display_name={"th": "กล้ามเนื้อสามชนิด"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสิ่งมีชีวิต")
class MuscleTissuesCompared(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TISSUE_PANELS), rng.choice(tuple(TISSUE_STEMS))
        return _panel(
            24, TISSUE_STEMS[case], spec, q24.solve(case=case, parts=spec.parts),
            "ดูลายตามขวาง จำนวนนิวเคลียสต่อเซลล์ และการแตกแขนง",
            "การเคลื่อนที่ของสิ่งมีชีวิต", "ภาพเนื้อเยื่อสี่ชนิด A ถึง D")


GUISE_STEMS = {
    "root": "ภาพแสดงส่วนของพืชสี่ชนิด ที่เปลี่ยนไปทำหน้าที่พิเศษ ภาพใดเป็นส่วนของราก ไม่ใช่ลำต้น",
    "float": "ภาพแสดงส่วนของพืชสี่ชนิด ที่เปลี่ยนไปทำหน้าที่พิเศษ ภาพใดมีลำต้นที่ช่วยให้ลอยน้ำ",
    "thorn": "ภาพแสดงส่วนของพืชสี่ชนิด ที่เปลี่ยนไปทำหน้าที่พิเศษ ภาพใดมีลำต้นที่กลายเป็นหนาม",
    "hook": "ภาพแสดงส่วนของพืชสี่ชนิด ที่เปลี่ยนไปทำหน้าที่พิเศษ ภาพใดมีลำต้นที่กลายเป็นมือเกาะ",
}


@question_type("biology.posn2561_q25", display_name={"th": "ลำต้นที่เปลี่ยนไปทำหน้าที่พิเศษ"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของพืชดอก")
class StemsInDisguise(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GUISE_PANELS), rng.choice(tuple(GUISE_STEMS))
        return _panel(
            25, GUISE_STEMS[case], spec, q25.solve(case=case, parts=spec.parts),
            "ดูว่าส่วนนั้นมีข้อ มีใบ หรืองอกจากซอกใบหรือไม่ ถ้าไม่มีเลยอาจเป็นราก",
            "โครงสร้างของพืชดอก", "ภาพส่วนของพืชสี่ชนิด A ถึง D")


WALL_STEMS = {
    "thin": "ภาพแสดงเซลล์พืชสี่ชนิด ภาพใดมีผนังเซลล์บางที่สุด",
    "cork": "ภาพแสดงเซลล์พืชสี่ชนิด ภาพใดคือเซลล์คอร์ก ซึ่งตายแล้วและเรียงเป็นแถว",
    "fibre": "ภาพแสดงเซลล์พืชสี่ชนิด ภาพใดคือไฟเบอร์",
    "stone": "ภาพแสดงเซลล์พืชสี่ชนิด ภาพใดมีผนังเซลล์หนาที่สุด",
}


@question_type("biology.posn2561_q26", display_name={"th": "ความหนาของผนังเซลล์พืช"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของพืชดอก")
class WallsByThickness(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WALL_PANELS), rng.choice(tuple(WALL_STEMS))
        return _panel(
            26, WALL_STEMS[case], spec, q26.solve(case=case, parts=spec.parts),
            "เทียบความหนาของผนังกับช่องว่างตรงกลางของเซลล์",
            "โครงสร้างของพืชดอก", "ภาพเซลล์พืชสี่ชนิด A ถึง D")


ORIGIN_STEMS = {
    "side": "ภาพแสดงจุดกำเนิดของโครงสร้างสี่แบบ ภาพใดคือรากแขนงที่เกิดจากเพริไซเคิล",
    "prop": "ภาพแสดงจุดกำเนิดของโครงสร้างสี่แบบ ภาพใดคือรากค้ำจุนที่แตกจากข้อ",
    "bundle": "ภาพแสดงจุดกำเนิดของโครงสร้างสี่แบบ ภาพใดคือรากฝอยขนาดเท่า ๆ กัน จากโคนต้น",
    "hair": "ภาพแสดงจุดกำเนิดของโครงสร้างสี่แบบ ภาพใดคือขนราก ซึ่งเป็นส่วนของเซลล์ผิว",
}


@question_type("biology.posn2561_q27", display_name={"th": "จุดกำเนิดของราก"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของพืชดอก")
class WhereRootsStart(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ORIGIN_PANELS), rng.choice(tuple(ORIGIN_STEMS))
        return _panel(
            27, ORIGIN_STEMS[case], spec, q27.solve(case=case, parts=spec.parts),
            "ตามโครงสร้างย้อนกลับไปว่าเริ่มจากชั้นใด หรือจากส่วนใดของต้น",
            "โครงสร้างของพืชดอก", "ภาพจุดกำเนิดของโครงสร้างสี่แบบ A ถึง D")


PORE_STEMS = {
    "mangrove": "ภาพแสดงระดับของปากใบ ในใบพืชสี่ชนิด ภาพใดมีปากใบระดับ − โดยไม่มีขนปกคลุม",
    "usual": "ภาพแสดงระดับของปากใบ ในใบพืชสี่ชนิด ภาพใดมีปากใบระดับ 0 แบบพืชทั่วไป",
    "wet": "ภาพแสดงระดับของปากใบ ในใบพืชสี่ชนิด ภาพใดมีปากใบระดับ + แบบพืชในที่ชื้นมาก",
    "pit": "ภาพแสดงระดับของปากใบ ในใบพืชสี่ชนิด ภาพใดมีปากใบในหลุมลึกที่มีขน ช่วยกักไอน้ำ",
}


@question_type("biology.posn2561_q28", display_name={"th": "ระดับของปากใบ"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของพืชดอก")
class PoreHeights(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PORE_PANELS), rng.choice(tuple(PORE_STEMS))
        return _panel(
            28, PORE_STEMS[case], spec, q28.solve(case=case, parts=spec.parts),
            "เทียบเซลล์คุมกับเส้นประสีแดงซึ่งเป็นระดับของผิวใบ",
            "โครงสร้างของพืชดอก", "ภาพระดับปากใบสี่แบบ A ถึง D")


SUGAR_STEMS = {
    "urine": "ภาพแสดงร่างกายของผู้ป่วยเบาหวาน ที่มีน้ำตาลในเลือดสูงเป็นเวลานาน หมายเลขใดคือสาเหตุที่ปัสสาวะบ่อย",
    "thirst": "ภาพแสดงร่างกายของผู้ป่วยเบาหวาน ที่มีน้ำตาลในเลือดสูงเป็นเวลานาน หมายเลขใดทำให้รู้สึกกระหายน้ำ",
    "pressure": "ภาพแสดงร่างกายของผู้ป่วยเบาหวาน ที่มีน้ำตาลในเลือดสูงเป็นเวลานาน หมายเลขใดเกี่ยวข้องกับความดันเลือดสูง",
    "insulin": "ภาพแสดงร่างกายของผู้ป่วยเบาหวาน ที่มีน้ำตาลในเลือดสูงเป็นเวลานาน หมายเลขใดมีเซลล์ที่สร้างอินซูลิน",
}


@question_type("biology.posn2561_q29", display_name={"th": "ผลของน้ำตาลในเลือดสูง"},
               level=LEVEL, subject=SUBJECT, topic="ระบบขับถ่าย")
class HighSugarHarms(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SUGAR_PLATES), rng.choice(tuple(SUGAR_STEMS))
        return _numbered(
            29, SUGAR_STEMS[case], spec, q29.solve(case=case, parts=spec.parts),
            "น้ำตาลที่เหลือในท่อไตดึงน้ำไว้ ร่างกายเสียน้ำจึงกระหาย ส่วนผนังหลอดเลือดค่อย ๆ แข็งขึ้น",
            "ระบบขับถ่าย", "ภาพร่างกายคน มีหมายเลข 1 ถึง 4")


NEPHRON_STEMS = {
    "adh": "ภาพแสดงหน่วยไตกับหลอดเลือด หมายเลขใดดูดน้ำกลับได้มากขึ้นเมื่อมี ADH",
    "thick": "ภาพแสดงหน่วยไตกับหลอดเลือด หมายเลขใดปั๊มเกลือออก แต่ไม่ยอมให้น้ำผ่าน",
    "glucose": "ภาพแสดงหน่วยไตกับหลอดเลือด หมายเลขใดดูดกลูโคสกลับจนหมดในคนปกติ",
    "filter": "ภาพแสดงหน่วยไตกับหลอดเลือด หมายเลขใดกรองเลือด",
}


@question_type("biology.posn2561_q30", display_name={"th": "หน้าที่ของส่วนต่าง ๆ ในหน่วยไต"},
               level=LEVEL, subject=SUBJECT, topic="ระบบขับถ่าย")
class NephronWithVessels(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(NEPHRON_PLATES), rng.choice(tuple(NEPHRON_STEMS))
        return _numbered(
            30, NEPHRON_STEMS[case], spec, q30.solve(case=case, parts=spec.parts),
            "ไล่ตามทางน้ำปัสสาวะ จากกระจุกหลอดเลือดฝอย ผ่านท่อขด ห่วง แล้วลงท่อรวม",
            "ระบบขับถ่าย", "ภาพหน่วยไตกับหลอดเลือด มีหมายเลข 1 ถึง 4")


STONE_STEMS = {
    "source": "ภาพแสดงเส้นทางของออกซาเลต จากผักจนกลายเป็นนิ่ว หมายเลขใดคือแหล่งของออกซาเลตในอาหาร",
    "gather": "ภาพแสดงเส้นทางของออกซาเลต จากผักจนกลายเป็นนิ่ว หมายเลขใดคือที่ที่ผลึกเริ่มรวมกัน เพราะปัสสาวะเข้มข้นขึ้น",
    "stuck": "ภาพแสดงเส้นทางของออกซาเลต จากผักจนกลายเป็นนิ่ว หมายเลขใดคือที่ที่ก้อนนิ่วอุดท่อแคบ จนปวดมาก",
    "bind": "ภาพแสดงเส้นทางของออกซาเลต จากผักจนกลายเป็นนิ่ว หมายเลขใดคือที่ที่แคลเซียมในอาหาร จับออกซาเลตไว้ไม่ให้ถูกดูดซึม",
}


@question_type("biology.posn2561_q31", display_name={"th": "ออกซาเลตกับนิ่วในไต"},
               level=LEVEL, subject=SUBJECT, topic="ระบบขับถ่าย")
class OxalateToStone(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STONE_PLATES), rng.choice(tuple(STONE_STEMS))
        return _numbered(
            31, STONE_STEMS[case], spec, q31.solve(case=case, parts=spec.parts),
            "ตามผลึกรูปข้าวหลามตัดตั้งแต่ใบผัก ลำไส้ เลือด ไต จนถึงท่อไต",
            "ระบบขับถ่าย", "ภาพเส้นทางของออกซาเลต มีหมายเลข 1 ถึง 4")


KEEPER_STEMS = {
    "annelid": "ภาพแสดงอวัยวะที่รักษาสมดุลน้ำและเกลือ ของสัตว์สี่ชนิด ภาพใดคือเนฟริเดียมของไส้เดือนดิน",
    "flat": "ภาพแสดงอวัยวะที่รักษาสมดุลน้ำและเกลือ ของสัตว์สี่ชนิด ภาพใดคือเฟลมเซลล์",
    "insect": "ภาพแสดงอวัยวะที่รักษาสมดุลน้ำและเกลือ ของสัตว์สี่ชนิด ภาพใดคือท่อมัลพิเกียนของแมลง",
    "fish": "ภาพแสดงอวัยวะที่รักษาสมดุลน้ำและเกลือ ของสัตว์สี่ชนิด ภาพใดขับเกลือส่วนเกินออกทางเหงือก",
}


@question_type("biology.posn2561_q32", display_name={"th": "อวัยวะรักษาสมดุลของสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบขับถ่าย")
class KeepersOfBalance(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(KEEPER_PANELS), rng.choice(tuple(KEEPER_STEMS))
        return _panel(
            32, KEEPER_STEMS[case], spec, q32.solve(case=case, parts=spec.parts),
            "ดูว่าอวัยวะเป็นเซลล์ที่มีซิเลียโบก ท่อขดในปล้อง หรือท่อที่ต่อกับทางเดินอาหาร",
            "ระบบขับถ่าย", "ภาพอวัยวะของสัตว์สี่ชนิด A ถึง D")


NEURON_STEMS = {
    "ten": "ภาพแสดงเซลล์ประสาทสี่เซลล์ ภาพใดมีแขนงทั้งหมด 10 แขนง",
    "five": "ภาพแสดงเซลล์ประสาทสี่เซลล์ ภาพใดมีแอกซอน 1 แขนง และเดนไดรต์ 4 แขนง",
    "two": "ภาพแสดงเซลล์ประสาทสี่เซลล์ ภาพใดคือเซลล์ประสาทสองขั้ว",
    "stalk": "ภาพแสดงเซลล์ประสาทสี่เซลล์ ภาพใดคือเซลล์ประสาทขั้วเดียว",
}


@question_type("biology.posn2561_q33", display_name={"th": "แอกซอนและเดนไดรต์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาทและอวัยวะรับความรู้สึก")
class ArmsOfANeuron(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(NEURON_PANELS), rng.choice(tuple(NEURON_STEMS))
        return _panel(
            33, NEURON_STEMS[case], spec, q33.solve(case=case, parts=spec.parts),
            "เซลล์ประสาทหนึ่งเซลล์มีแอกซอนเพียงแขนงเดียว ที่เหลือคือเดนไดรต์",
            "ระบบประสาทและอวัยวะรับความรู้สึก", "ภาพเซลล์ประสาทสี่เซลล์ A ถึง D")


MOMENT_STEMS = {
    "depolarise": "ภาพแสดงช่องไอออนที่เยื่อหุ้มแอกซอน สี่ช่วงเวลา ภาพใดคือช่วงดีโพลาไรเซชัน",
    "repolarise": "ภาพแสดงช่องไอออนที่เยื่อหุ้มแอกซอน สี่ช่วงเวลา ภาพใดคือช่วงรีโพลาไรเซชัน",
    "rest": "ภาพแสดงช่องไอออนที่เยื่อหุ้มแอกซอน สี่ช่วงเวลา ภาพใดคือระยะพัก",
    "dip": "ภาพแสดงช่องไอออนที่เยื่อหุ้มแอกซอน สี่ช่วงเวลา ภาพใดคือช่วงไฮเพอร์โพลาไรเซชัน",
}


@question_type("biology.posn2561_q34", display_name={"th": "ช่องไอออนระหว่างแอกชันโพเทนเชียล"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาทและอวัยวะรับความรู้สึก")
class GatesThroughASpike(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MOMENT_PANELS), rng.choice(tuple(MOMENT_STEMS))
        return _panel(
            34, MOMENT_STEMS[case], spec, q34.solve(case=case, parts=spec.parts),
            "ดูว่าช่องของไอออนใดเปิด และอ่านศักย์ไฟฟ้าเทียบกับ −70 mV",
            "ระบบประสาทและอวัยวะรับความรู้สึก", "ภาพช่องไอออนสี่ช่วงเวลา A ถึง D")


DRUG_STEMS = {
    "lower": "กราฟแสดงศักย์ไฟฟ้าของเยื่อหุ้มแอกซอน ก่อนและหลังได้รับสารสี่ชนิด ภาพใดคือสารที่ปิดช่อง Na+ เพียงบางส่วน",
    "longer": "กราฟแสดงศักย์ไฟฟ้าของเยื่อหุ้มแอกซอน ก่อนและหลังได้รับสารสี่ชนิด ภาพใดคือสารที่ปิดช่อง K+",
    "deeper": "กราฟแสดงศักย์ไฟฟ้าของเยื่อหุ้มแอกซอน ก่อนและหลังได้รับสารสี่ชนิด ภาพใดคือสารที่ทำให้ช่อง K+ เปิดมากกว่าปกติ",
    "none": "กราฟแสดงศักย์ไฟฟ้าของเยื่อหุ้มแอกซอน ก่อนและหลังได้รับสารสี่ชนิด ภาพใดคือสารที่ปิดช่อง Na+ ทุกช่อง",
}


@question_type("biology.posn2561_q35", display_name={"th": "ผลของสารต่อช่องไอออน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาทและอวัยวะรับความรู้สึก")
class SpikesUnderDrugs(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DRUG_PANELS), rng.choice(tuple(DRUG_STEMS))
        return _panel(
            35, DRUG_STEMS[case], spec, q35.solve(case=case, parts=spec.parts),
            "Na+ ที่ไหลเข้ากำหนดความสูงของยอด K+ ที่ไหลออกกำหนดช่วงขาลง",
            "ระบบประสาทและอวัยวะรับความรู้สึก", "กราฟศักย์ไฟฟ้าภายใต้สารสี่ชนิด A ถึง D")


SIGN_STEMS = {
    "other": "ภาพแสดงการเปลี่ยนแปลงของร่างกายสี่แบบ หลังได้รับยา ภาพใดไม่ใช่ผลของยา ที่กระตุ้นระบบประสาทซิมพาเทติก",
    "sweat": "ภาพแสดงการเปลี่ยนแปลงของร่างกายสี่แบบ หลังได้รับยา ภาพใดคือผลต่อต่อมเหงื่อ",
    "heart": "ภาพแสดงการเปลี่ยนแปลงของร่างกายสี่แบบ หลังได้รับยา ภาพใดคือผลต่ออัตราการเต้นของหัวใจ",
    "gauge": "ภาพแสดงการเปลี่ยนแปลงของร่างกายสี่แบบ หลังได้รับยา ภาพใดคือผลจากหลอดเลือดแดงหดตัว",
}


@question_type("biology.posn2561_q36", display_name={"th": "ผลของระบบประสาทซิมพาเทติก"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาทและอวัยวะรับความรู้สึก")
class SignsAfterAPill(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SIGN_PANELS), rng.choice(tuple(SIGN_STEMS))
        return _panel(
            36, SIGN_STEMS[case], spec, q36.solve(case=case, parts=spec.parts),
            "เทียบก่อนกับหลัง แล้วนึกถึงร่างกายที่เตรียมสู้หรือหนี",
            "ระบบประสาทและอวัยวะรับความรู้สึก", "ภาพก่อนและหลังได้รับยาสี่แบบ A ถึง D")


CHAIN_STEMS = {
    "artery": "ภาพแสดงเซลล์ประสาทของระบบประสาทอัตโนวัติ หมายเลขใดสั่งให้กล้ามเนื้อเรียบ ของหลอดเลือดแดงหดตัวโดยตรง",
    "s_first": "ภาพแสดงเซลล์ประสาทของระบบประสาทอัตโนวัติ หมายเลขใดคือเซลล์ก่อนปมประสาท ของระบบซิมพาเทติก",
    "p_first": "ภาพแสดงเซลล์ประสาทของระบบประสาทอัตโนวัติ หมายเลขใดคือเซลล์ก่อนปมประสาท ของระบบพาราซิมพาเทติก",
    "p_second": "ภาพแสดงเซลล์ประสาทของระบบประสาทอัตโนวัติ หมายเลขใดส่งสัญญาณถึงผนังลำไส้โดยตรง",
}


@question_type("biology.posn2561_q37", display_name={"th": "เซลล์ประสาทของระบบอัตโนวัติ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาทและอวัยวะรับความรู้สึก")
class ChainsFromTheCord(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHAIN_PLATES), rng.choice(tuple(CHAIN_STEMS))
        return _numbered(
            37, CHAIN_STEMS[case], spec, q37.solve(case=case, parts=spec.parts),
            "ดูสีเพื่อแยกระบบ แล้วดูว่าเส้นนั้นอยู่ก่อนหรือหลังปมประสาท",
            "ระบบประสาทและอวัยวะรับความรู้สึก", "ภาพเซลล์ประสาทสองสาย มีหมายเลข 1 ถึง 4")


EYE_STEMS = {
    "blind": "ภาพแสดงตาคนที่ผ่าตามแนวนอน หมายเลขใดคือจุดบอด",
    "fovea": "ภาพแสดงตาคนที่ผ่าตามแนวนอน หมายเลขใดมองเห็นได้ชัดที่สุด",
    "sclera": "ภาพแสดงตาคนที่ผ่าตามแนวนอน หมายเลขใดคือสเคลอรา",
    "retina": "ภาพแสดงตาคนที่ผ่าตามแนวนอน หมายเลขใดคือจอตา",
}


@question_type("biology.posn2561_q38", display_name={"th": "จุดบอดและส่วนอื่นของตา"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาทและอวัยวะรับความรู้สึก")
class WhereTheNerveLeaves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EYE_PLATES), rng.choice(tuple(EYE_STEMS))
        return _numbered(
            38, EYE_STEMS[case], spec, q38.solve(case=case, parts=spec.parts),
            "หาจุดที่เส้นประสาทออกจากลูกตา บริเวณนั้นไม่มีเซลล์รับแสง",
            "ระบบประสาทและอวัยวะรับความรู้สึก", "ภาพตาผ่าตามแนวนอน มีหมายเลข 1 ถึง 4")


KEY_STEMS = {
    "own": "ภาพแสดงสารสี่ชนิด ที่จับกับตัวรับบนเซลล์เป้าหมาย ภาพใดคือสารลดปวดที่ร่างกายสร้างเอง",
    "drug": "ภาพแสดงสารสี่ชนิด ที่จับกับตัวรับบนเซลล์เป้าหมาย ภาพใดคือยาที่จับกับตัวรับเดียวกับเอนดอร์ฟิน",
    "muscle": "ภาพแสดงสารสี่ชนิด ที่จับกับตัวรับบนเซลล์เป้าหมาย ภาพใดคือแอซีทิลโคลีน",
    "heart": "ภาพแสดงสารสี่ชนิด ที่จับกับตัวรับบนเซลล์เป้าหมาย ภาพใดคือนอร์เอพิเนฟริน",
}


@question_type("biology.posn2561_q39", display_name={"th": "สารที่ลดความเจ็บปวด"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาทและอวัยวะรับความรู้สึก")
class MessengersOnLocks(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(KEY_PANELS), rng.choice(tuple(KEY_STEMS))
        return _panel(
            39, KEY_STEMS[case], spec, q39.solve(case=case, parts=spec.parts),
            "ดูว่าสารมาจากปลายประสาทหรือจากเม็ดยา แล้วดูผลที่เซลล์เป้าหมาย",
            "ระบบประสาทและอวัยวะรับความรู้สึก", "ภาพสารสี่ชนิดกับตัวรับ A ถึง D")


TONGUE_STEMS = {
    "true": "ภาพแสดงบริเวณที่รับรสได้ บนลิ้นสี่แบบ ภาพใดตรงกับลิ้นของคนปกติ",
    "old": "ภาพแสดงบริเวณที่รับรสได้ บนลิ้นสี่แบบ ภาพใดคือแผนที่ลิ้นแบบเก่า ที่ปัจจุบันถือว่าผิด",
    "front": "ภาพแสดงบริเวณที่รับรสได้ บนลิ้นสี่แบบ ภาพใดคือคนที่เส้นประสาทของลิ้นส่วนหน้าเสีย",
    "back": "ภาพแสดงบริเวณที่รับรสได้ บนลิ้นสี่แบบ ภาพใดคือคนที่เส้นประสาทของลิ้นส่วนหลังเสีย",
}


@question_type("biology.posn2561_q40", display_name={"th": "การรับรสบนลิ้น"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาทและอวัยวะรับความรู้สึก")
class TongueMaps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TONGUE_PANELS), rng.choice(tuple(TONGUE_STEMS))
        return _panel(
            40, TONGUE_STEMS[case], spec, q40.solve(case=case, parts=spec.parts),
            "คนปกติรับรสได้ครบทุกรสในทุกบริเวณที่มีตุ่มรับรส",
            "ระบบประสาทและอวัยวะรับความรู้สึก", "ภาพลิ้นสี่แบบ A ถึง D")


CELL_STEMS = {
    "eukaryote": "ภาพแสดงเซลล์ของสิ่งมีชีวิตเซลล์เดียวสี่ชนิด ภาพใดไม่ใช่สิ่งมีชีวิตในอาณาจักรมอเนอรา",
    "no_wall": "ภาพแสดงเซลล์ของสิ่งมีชีวิตเซลล์เดียวสี่ชนิด ภาพใดคือแบคทีเรียที่ไม่มีผนังเซลล์",
    "green": "ภาพแสดงเซลล์ของสิ่งมีชีวิตเซลล์เดียวสี่ชนิด ภาพใดคือไซยาโนแบคทีเรีย",
    "rod": "ภาพแสดงเซลล์ของสิ่งมีชีวิตเซลล์เดียวสี่ชนิด ภาพใดคือแบคทีเรียที่มีผนังเซลล์ แต่ไม่มีเยื่อสำหรับสังเคราะห์ด้วยแสง",
}


@question_type("biology.posn2561_q41", display_name={"th": "ลักษณะของมอเนอรา"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class WhoHasANucleus(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CELL_PANELS), rng.choice(tuple(CELL_STEMS))
        return _panel(
            41, CELL_STEMS[case], spec, q41.solve(case=case, parts=spec.parts),
            "หานิวเคลียสที่มีเยื่อหุ้มก่อน แล้วดูผนังเซลล์และเยื่อสีเขียว",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพเซลล์สี่ชนิด A ถึง D")


HOME_STEMS = {
    "free": "ภาพแสดงโพรทิสต์สี่ชนิดในที่ที่มันอยู่ ภาพใดดำรงชีวิตเป็นอิสระได้",
    "malaria": "ภาพแสดงโพรทิสต์สี่ชนิดในที่ที่มันอยู่ ภาพใดคือพลาสโมเดียมที่ทำให้เกิดโรคมาลาเรีย",
    "sleep": "ภาพแสดงโพรทิสต์สี่ชนิดในที่ที่มันอยู่ ภาพใดคือทริพาโนโซมา",
    "gut": "ภาพแสดงโพรทิสต์สี่ชนิดในที่ที่มันอยู่ ภาพใดคือไกอาร์เดียที่ทำให้ท้องเสีย",
}


@question_type("biology.posn2561_q42", display_name={"th": "โพรทิสต์ที่ดำรงชีวิตอิสระ"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class WhereProtistsLive(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(HOME_PANELS), rng.choice(tuple(HOME_STEMS))
        return _panel(
            42, HOME_STEMS[case], spec, q42.solve(case=case, parts=spec.parts),
            "ดูว่ารอบตัวมันเป็นน้ำในบ่อ เม็ดเลือดแดง หรือผนังลำไส้",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพโพรทิสต์สี่ชนิด A ถึง D")


SPORE_STEMS = {
    "swims": "ภาพแสดงการสร้างสปอร์ของราสี่กลุ่ม ภาพใดมีเซลล์สืบพันธุ์ที่เคลื่อนที่ได้",
    "zygo": "ภาพแสดงการสร้างสปอร์ของราสี่กลุ่ม ภาพใดคือราในไฟลัมไซโกไมโคตา",
    "asco": "ภาพแสดงการสร้างสปอร์ของราสี่กลุ่ม ภาพใดคือราในไฟลัมแอสโคไมโคตา",
    "basidio": "ภาพแสดงการสร้างสปอร์ของราสี่กลุ่ม ภาพใดคือราในไฟลัมเบสิดิโอไมโคตา",
}


@question_type("biology.posn2561_q43", display_name={"th": "สปอร์ของราแต่ละไฟลัม"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class SporesThatSwim(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SPORE_PANELS), rng.choice(tuple(SPORE_STEMS))
        return _panel(
            43, SPORE_STEMS[case], spec, q43.solve(case=case, parts=spec.parts),
            "ดูว่าสปอร์มีหาง อยู่ในถุงกลม เรียงในถุงยาว หรือติดบนก้านรูปกระบอง",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพสปอร์ของราสี่กลุ่ม A ถึง D")


PLANT_STEMS = {
    "naked": "ภาพแสดงอวัยวะที่ใช้สืบพันธุ์ของพืชสี่กลุ่ม ภาพใดคือพืชเมล็ดเปลือย",
    "sorus": "ภาพแสดงอวัยวะที่ใช้สืบพันธุ์ของพืชสี่กลุ่ม ภาพใดมีซอรัสสำหรับสร้างสปอร์",
    "fruit": "ภาพแสดงอวัยวะที่ใช้สืบพันธุ์ของพืชสี่กลุ่ม ภาพใดมีผนังรังไข่ที่เจริญเป็นผล",
    "false_leaf": "ภาพแสดงอวัยวะที่ใช้สืบพันธุ์ของพืชสี่กลุ่ม ภาพใดมีเพียงส่วนคล้ายราก ส่วนคล้ายลำต้น และส่วนคล้ายใบ",
}


@question_type("biology.posn2561_q44", display_name={"th": "ลักษณะของพืชเมล็ดเปลือย"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class SignsOfPlantGroups(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PLANT_PANELS), rng.choice(tuple(PLANT_STEMS))
        return _panel(
            44, PLANT_STEMS[case], spec, q44.solve(case=case, parts=spec.parts),
            "ดูว่ามีเมล็ดหรือไม่ และเมล็ดมีผลห่อหุ้มหรือไม่",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพพืชสี่กลุ่ม A ถึง D")


PATH_STEMS = {
    "moss": "ภาพแสดงไดโคโตมัสคีย์ของพืช หมายเลขใดคือพืชที่ไม่มีท่อลำเลียง",
    "whisk": "ภาพแสดงไดโคโตมัสคีย์ของพืช หมายเลขใดมีท่อลำเลียงเฉพาะในลำต้น",
    "pine": "ภาพแสดงไดโคโตมัสคีย์ของพืช หมายเลขใดมีเมล็ดแต่ไม่มีดอก",
    "bloom": "ภาพแสดงไดโคโตมัสคีย์ของพืช หมายเลขใดมีเมล็ดอยู่ในผล",
}


@question_type("biology.posn2561_q45", display_name={"th": "ไดโคโตมัสคีย์ของพืช"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class WalkThroughTheKey(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(KEY_PLATES), rng.choice(tuple(PATH_STEMS))
        return _numbered(
            45, PATH_STEMS[case], spec, q45.solve(case=case, parts=spec.parts),
            "เริ่มจากคำถามบนสุด แล้วตอบใช่หรือไม่ใช่ทีละข้อ",
            "ความหลากหลายของสิ่งมีชีวิต", "แผนผังไดโคโตมัสคีย์ มีหมายเลข 1 ถึง 4")


SLICE_STEMS = {
    "false": "ภาพแสดงลำตัวสัตว์สี่แบบที่ตัดตามขวาง ภาพใดมีโพรงลำตัวเทียม",
    "true": "ภาพแสดงลำตัวสัตว์สี่แบบที่ตัดตามขวาง ภาพใดมีโพรงลำตัวที่แท้จริง",
    "none": "ภาพแสดงลำตัวสัตว์สี่แบบที่ตัดตามขวาง ภาพใดมีเนื้อเยื่อสามชั้น แต่ไม่มีโพรงลำตัว",
    "two": "ภาพแสดงลำตัวสัตว์สี่แบบที่ตัดตามขวาง ภาพใดมีเนื้อเยื่อเพียงสองชั้น",
}


@question_type("biology.posn2561_q46", display_name={"th": "โพรงลำตัวของสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class BodiesCutAcross(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SLICE_PANELS), rng.choice(tuple(SLICE_STEMS))
        return _panel(
            46, SLICE_STEMS[case], spec, q46.solve(case=case, parts=spec.parts),
            "ดูว่าเนื้อเยื่อชั้นกลางสีแดง บุรอบโพรงทุกด้านหรือเพียงด้านนอก",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพตัดขวางลำตัวสัตว์สี่แบบ A ถึง D")


ANIMAL_STEMS = {
    "cnidaria": "ภาพแสดงสัตว์ทะเลและสัตว์ในทรายสี่ชนิด ภาพใดอยู่ในไฟลัมไนดาเรีย",
    "annelida": "ภาพแสดงสัตว์ทะเลและสัตว์ในทรายสี่ชนิด ภาพใดอยู่ในไฟลัมแอนเนลิดา",
    "nematoda": "ภาพแสดงสัตว์ทะเลและสัตว์ในทรายสี่ชนิด ภาพใดอยู่ในไฟลัมนีมาโทดา",
    "echino": "ภาพแสดงสัตว์ทะเลและสัตว์ในทรายสี่ชนิด ภาพใดอยู่ในไฟลัมเอไคโนเดอร์มาตา",
}


@question_type("biology.posn2561_q47", display_name={"th": "ไฟลัมของสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class AnimalsOfTheShore(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ANIMAL_PANELS), rng.choice(tuple(ANIMAL_STEMS))
        return _panel(
            47, ANIMAL_STEMS[case], spec, q47.solve(case=case, parts=spec.parts),
            "ดูว่าลำตัวเป็นปล้อง เรียบ มีหนวดห้อย หรือมีหนามและสมมาตรห้าแฉก",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพสัตว์สี่ชนิด A ถึง D")


TREE_STEMS = {
    "kin": "ภาพแสดงแผนภาพสายวิวัฒนาการของสัตว์ หมายเลขใดเป็นญาติใกล้ชิดที่สุด กับสัตว์มีกระดูกสันหลัง",
    "moult": "ภาพแสดงแผนภาพสายวิวัฒนาการของสัตว์ หมายเลขใดต้องลอกคราบเพื่อเติบโต",
    "shell": "ภาพแสดงแผนภาพสายวิวัฒนาการของสัตว์ หมายเลขใดมีเนื้อเยื่อสามชั้น บลาสโทพอร์เจริญเป็นปาก และไม่ลอกคราบ",
    "early": "ภาพแสดงแผนภาพสายวิวัฒนาการของสัตว์ หมายเลขใดแยกสายออกไปก่อนกลุ่มอื่น",
}


@question_type("biology.posn2561_q48", display_name={"th": "สายวิวัฒนาการของสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class AnimalTree(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TREE_PLATES), rng.choice(tuple(TREE_STEMS))
        return _numbered(
            48, TREE_STEMS[case], spec, q48.solve(case=case, parts=spec.parts),
            "ลากเส้นจากสัตว์สองชนิดลงมาจนพบกัน จุดที่พบกันยิ่งสูงยิ่งใกล้ชิด",
            "ความหลากหลายของสิ่งมีชีวิต", "แผนภาพสายวิวัฒนาการของสัตว์ มีหมายเลข 1 ถึง 4")


TWIG_STEMS = {
    "longer": "ภาพแสดงกิ่งไม้ที่ผ่าตามยาว หมายเลขใดทำให้กิ่งยาวขึ้น",
    "thicker": "ภาพแสดงกิ่งไม้ที่ผ่าตามยาว หมายเลขใดสร้างเนื้อไม้เข้าด้านใน และสร้างท่ออาหารออกด้านนอก",
    "wood": "ภาพแสดงกิ่งไม้ที่ผ่าตามยาว หมายเลขใดคือเนื้อไม้ที่ลำเลียงน้ำ",
    "cork": "ภาพแสดงกิ่งไม้ที่ผ่าตามยาว หมายเลขใดสร้างคอร์กให้เปลือกไม้",
}


@question_type("biology.posn2561_q49", display_name={"th": "การเติบโตของกิ่งไม้"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของพืชดอก")
class TwigCutLengthways(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TWIG_PLATES), rng.choice(tuple(TWIG_STEMS))
        return _numbered(
            49, TWIG_STEMS[case], spec, q49.solve(case=case, parts=spec.parts),
            "ปลายยอดทำให้ยาวขึ้น ชั้นบางระหว่างเนื้อไม้กับท่ออาหารทำให้หนาขึ้น",
            "โครงสร้างของพืชดอก", "ภาพกิ่งไม้ผ่าตามยาว มีหมายเลข 1 ถึง 4")


ORGAN_STEMS = {
    "ring": "ภาพแสดงลำต้นและรากของพืชดอกที่ตัดตามขวาง ภาพใดคือลำต้นพืชใบเลี้ยงคู่",
    "scatter": "ภาพแสดงลำต้นและรากของพืชดอกที่ตัดตามขวาง ภาพใดคือลำต้นพืชใบเลี้ยงเดี่ยว",
    "star": "ภาพแสดงลำต้นและรากของพืชดอกที่ตัดตามขวาง ภาพใดคือรากพืชใบเลี้ยงคู่",
    "circle": "ภาพแสดงลำต้นและรากของพืชดอกที่ตัดตามขวาง ภาพใดคือรากพืชใบเลี้ยงเดี่ยว",
}


@question_type("biology.posn2561_q50", display_name={"th": "ท่อลำเลียงในลำต้นและราก"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของพืชดอก")
class StemsAndRootsCutAcross(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ORGAN_PANELS), rng.choice(tuple(ORGAN_STEMS))
        return _panel(
            50, ORGAN_STEMS[case], spec, q50.solve(case=case, parts=spec.parts),
            "ดูขนรากเพื่อแยกรากกับลำต้น แล้วดูการเรียงของท่อลำเลียง",
            "โครงสร้างของพืชดอก", "ภาพตัดขวางลำต้นและราก A ถึง D")


CYCLE_STEMS = {
    "join": "ภาพแสดงวัฏจักรชีวิตของพืช หมายเลขใดคือการปฏิสนธิ",
    "halve": "ภาพแสดงวัฏจักรชีวิตของพืช หมายเลขใดคือไมโอซิส",
    "sprout": "ภาพแสดงวัฏจักรชีวิตของพืช หมายเลขใดคือการที่สปอร์แบ่งไมโทซิส จนเป็นแกมีโทไฟต์",
    "make": "ภาพแสดงวัฏจักรชีวิตของพืช หมายเลขใดคือการสร้างเซลล์สืบพันธุ์ ด้วยไมโทซิส",
}


@question_type("biology.posn2561_q51", display_name={"th": "วัฏจักรชีวิตของพืช"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืช")
class RoundTheLifeCycle(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CYCLE_PLATES), rng.choice(tuple(CYCLE_STEMS))
        return _numbered(
            51, CYCLE_STEMS[case], spec, q51.solve(case=case, parts=spec.parts),
            "ดูว่าลูกศรข้ามจากฝั่ง 2n ไป n หรือจาก n กลับไป 2n",
            "การสืบพันธุ์ของพืช", "แผนภาพวัฏจักรชีวิตของพืช มีหมายเลข 1 ถึง 4")


OVULE_STEMS = {
    "embryo": "ภาพแสดงออวุลขณะที่หลอดละอองเรณูมาถึง หมายเลขใดผสมกับสเปิร์ม แล้วเจริญเป็นเอ็มบริโอ",
    "store": "ภาพแสดงออวุลขณะที่หลอดละอองเรณูมาถึง หมายเลขใดผสมกับสเปิร์ม แล้วเจริญเป็นเอนโดสเปิร์ม",
    "coat": "ภาพแสดงออวุลขณะที่หลอดละอองเรณูมาถึง หมายเลขใดเจริญเป็นเปลือกเมล็ด",
    "tube": "ภาพแสดงออวุลขณะที่หลอดละอองเรณูมาถึง หมายเลขใดนำสเปิร์มเข้าสู่ถุงเอ็มบริโอ",
}


@question_type("biology.posn2561_q52", display_name={"th": "ที่เกิดการปฏิสนธิในพืชดอก"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืช")
class OvuleAsTheTubeArrives(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(OVULE_PLATES), rng.choice(tuple(OVULE_STEMS))
        return _numbered(
            52, OVULE_STEMS[case], spec, q52.solve(case=case, parts=spec.parts),
            "เซลล์ไข่อยู่ใกล้รูที่หลอดละอองเรณูเข้า โพลาร์นิวคลีไออยู่กลางถุง",
            "การสืบพันธุ์ของพืช", "ภาพออวุลผ่าซีก มีหมายเลข 1 ถึง 4")


FRUIT_STEMS = {
    "group": "ภาพแสดงดอกและผลของพืชสี่ชนิด ภาพใดคือผลกลุ่ม",
    "many": "ภาพแสดงดอกและผลของพืชสี่ชนิด ภาพใดคือผลรวม",
    "one_seed": "ภาพแสดงดอกและผลของพืชสี่ชนิด ภาพใดคือผลเดี่ยวที่มีเมล็ดเดียว",
    "pod": "ภาพแสดงดอกและผลของพืชสี่ชนิด ภาพใดคือผลเดี่ยวที่มีหลายเมล็ด",
}


@question_type("biology.posn2561_q53", display_name={"th": "ชนิดของผล"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืช")
class FromFlowerToFruit(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FRUIT_PANELS), rng.choice(tuple(FRUIT_STEMS))
        return _panel(
            53, FRUIT_STEMS[case], spec, q53.solve(case=case, parts=spec.parts),
            "นับจำนวนดอกก่อน แล้วนับจำนวนรังไข่ในดอกหนึ่งดอก",
            "การสืบพันธุ์ของพืช", "ภาพดอกและผลสี่ชนิด A ถึง D")


HORMONE_STEMS = {
    "cytokinin": "ภาพแสดงพืชปกติเทียบกับพืช ที่ได้รับสารควบคุมการเจริญเติบโต ภาพใดคือผลของไซโทไคนิน",
    "auxin": "ภาพแสดงพืชปกติเทียบกับพืช ที่ได้รับสารควบคุมการเจริญเติบโต ภาพใดคือผลของออกซินในการปักชำ",
    "gibberellin": "ภาพแสดงพืชปกติเทียบกับพืช ที่ได้รับสารควบคุมการเจริญเติบโต ภาพใดคือผลของจิบเบอเรลลิน",
    "ethylene": "ภาพแสดงพืชปกติเทียบกับพืช ที่ได้รับสารควบคุมการเจริญเติบโต ภาพใดคือผลของเอทิลีน",
}


@question_type("biology.posn2561_q54", display_name={"th": "ผลของฮอร์โมนพืช"},
               level=LEVEL, subject=SUBJECT, topic="การตอบสนองของพืช")
class PlainAndTreated(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(HORMONE_PANELS), rng.choice(tuple(HORMONE_STEMS))
        return _panel(
            54, HORMONE_STEMS[case], spec, q54.solve(case=case, parts=spec.parts),
            "เทียบต้นปกติกับต้นที่ได้รับสาร ว่าต่างกันที่ตาข้าง ราก ความสูง หรือผล",
            "การตอบสนองของพืช", "ภาพพืชปกติและพืชที่ได้รับสาร A ถึง D")


MOVE_STEMS = {
    "wind": "ภาพแสดงการเคลื่อนไหวของพืชสี่แบบ ภาพใดคือการเจริญที่ตอบสนองต่อการสัมผัส",
    "snap": "ภาพแสดงการเคลื่อนไหวของพืชสี่แบบ ภาพใดคือการหุบอย่างรวดเร็วเมื่อถูกสัมผัส",
    "light": "ภาพแสดงการเคลื่อนไหวของพืชสี่แบบ ภาพใดตอบสนองต่อแสง",
    "down": "ภาพแสดงการเคลื่อนไหวของพืชสี่แบบ ภาพใดตอบสนองต่อแรงโน้มถ่วงของโลก",
}


@question_type("biology.posn2561_q55", display_name={"th": "การเคลื่อนไหวของพืช"},
               level=LEVEL, subject=SUBJECT, topic="การตอบสนองของพืช")
class WhatMakesPlantsMove(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MOVE_PANELS), rng.choice(tuple(MOVE_STEMS))
        return _panel(
            55, MOVE_STEMS[case], spec, q55.solve(case=case, parts=spec.parts),
            "ดูว่าสิ่งใดอยู่รอบพืช เช่น หลัก แมลง หน้าต่าง หรือดิน",
            "การตอบสนองของพืช", "ภาพการเคลื่อนไหวของพืชสี่แบบ A ถึง D")


LAMP_STEMS = {
    "least_seen": "ภาพแสดงใบไม้ใต้หลอดไฟสี่สี ที่มีความเข้มแสงเท่ากัน ภาพใดคือแสงที่ทำให้เห็นใบเป็นสีเขียว",
    "energy": "ภาพแสดงใบไม้ใต้หลอดไฟสี่สี ที่มีความเข้มแสงเท่ากัน ภาพใดโฟตอนมีพลังงานสูงที่สุด",
    "red": "ภาพแสดงใบไม้ใต้หลอดไฟสี่สี ที่มีความเข้มแสงเท่ากัน ภาพใดคือแสงสีแดง ที่ใบดูดกลืนได้ดี",
    "none": "ภาพแสดงใบไม้ใต้หลอดไฟสี่สี ที่มีความเข้มแสงเท่ากัน ภาพใดทำให้เกิดการสังเคราะห์ด้วยแสงน้อยที่สุด",
}


@question_type("biology.posn2561_q56", display_name={"th": "สีของแสงกับการสังเคราะห์ด้วยแสง"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class OneLeafFourLamps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LAMP_PANELS), rng.choice(tuple(LAMP_STEMS))
        return _panel(
            56, LAMP_STEMS[case], spec, q56.solve(case=case, parts=spec.parts),
            "ความยาวคลื่นสั้นมีพลังงานสูง และใบต้องดูดกลืนแสงก่อนจึงจะใช้ได้",
            "การสังเคราะห์ด้วยแสง", "ภาพใบไม้ใต้แสงสี่สี A ถึง D")


TRADE_STEMS = {
    "carbon": "ภาพแสดงสารที่เข้าและออกจากใบไม้ ขณะได้รับแสงแดด หมายเลขใดคือคาร์บอนไดออกไซด์",
    "oxygen": "ภาพแสดงสารที่เข้าและออกจากใบไม้ ขณะได้รับแสงแดด หมายเลขใดคือออกซิเจนที่เกิดขึ้น",
    "water": "ภาพแสดงสารที่เข้าและออกจากใบไม้ ขณะได้รับแสงแดด หมายเลขใดคือน้ำที่ลำเลียงมายังใบ",
    "sugar": "ภาพแสดงสารที่เข้าและออกจากใบไม้ ขณะได้รับแสงแดด หมายเลขใดคือน้ำตาลที่ส่งออกจากใบ",
}


@question_type("biology.posn2561_q57", display_name={"th": "สารที่เข้าและออกจากใบ"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class LeafTakesAndGives(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TRADE_PLATES), rng.choice(tuple(TRADE_STEMS))
        return _numbered(
            57, TRADE_STEMS[case], spec, q57.solve(case=case, parts=spec.parts),
            "ดูทิศของลูกศร และรูปโมเลกุลที่อยู่ใกล้ลูกศร",
            "การสังเคราะห์ด้วยแสง", "ภาพใบไม้กลางแดด มีหมายเลข 1 ถึง 4")


FIELD_STEMS = {
    "most": "ภาพแสดงพืชในสี่พื้นที่ ภาพใดสังเคราะห์ด้วยแสงได้มากที่สุด",
    "dry": "ภาพแสดงพืชในสี่พื้นที่ ภาพใดปากใบปิดเพราะขาดน้ำ",
    "bare": "ภาพแสดงพืชในสี่พื้นที่ ภาพใดทิ้งใบเพื่อลดการเสียน้ำ",
    "shade": "ภาพแสดงพืชในสี่พื้นที่ ภาพใดมีน้ำพอแต่ขาดแสง",
}


@question_type("biology.posn2561_q58", display_name={"th": "ปัจจัยของการสังเคราะห์ด้วยแสง"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class WhichPlantWorksHardest(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FIELD_PANELS), rng.choice(tuple(FIELD_STEMS))
        return _panel(
            58, FIELD_STEMS[case], spec, q58.solve(case=case, parts=spec.parts),
            "ตรวจสามอย่าง คือ น้ำในดิน แสงที่ถึงใบ และใบที่ทำงานได้",
            "การสังเคราะห์ด้วยแสง", "ภาพพืชในสี่พื้นที่ A ถึง D")


JAR_STEMS = {
    "most": "ภาพแสดงการทดลองกับสาหร่ายหางกระรอก ภาพใดปล่อยออกซิเจนได้มากที่สุด",
    "light": "ภาพแสดงการทดลองกับสาหร่ายหางกระรอก ภาพใดถูกจำกัดด้วยความเข้มแสงที่น้อย",
    "dark": "ภาพแสดงการทดลองกับสาหร่ายหางกระรอก ภาพใดมีแต่การหายใจ ไม่มีการสังเคราะห์ด้วยแสง",
    "carbon": "ภาพแสดงการทดลองกับสาหร่ายหางกระรอก ภาพใดถูกจำกัดด้วยคาร์บอนไดออกไซด์",
}


@question_type("biology.posn2561_q59", display_name={"th": "ความเข้มแสงกับฟองแก๊ส"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class WaterweedBubbles(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(JAR_PANELS), rng.choice(tuple(JAR_STEMS))
        return _panel(
            59, JAR_STEMS[case], spec, q59.solve(case=case, parts=spec.parts),
            "ดูระยะของหลอดไฟ สารที่เติมในน้ำ และจำนวนฟอง",
            "การสังเคราะห์ด้วยแสง", "ภาพโถสาหร่ายสี่โถ A ถึง D")


PIPE_STEMS = {
    "water": "ภาพแสดงเซลล์ในเนื้อเยื่อลำเลียงของพืช หมายเลขใดลำเลียงน้ำ และไม่มีไมโทคอนเดรีย",
    "sugar": "ภาพแสดงเซลล์ในเนื้อเยื่อลำเลียงของพืช หมายเลขใดลำเลียงน้ำตาล มีชีวิตแต่ไม่มีนิวเคลียส",
    "helper": "ภาพแสดงเซลล์ในเนื้อเยื่อลำเลียงของพืช หมายเลขใดมีนิวเคลียส และช่วยการทำงานของเซลล์ข้างเคียง",
    "prop": "ภาพแสดงเซลล์ในเนื้อเยื่อลำเลียงของพืช หมายเลขใดมีผนังหนา ทำหน้าที่ให้ความแข็งแรงเท่านั้น",
}


@question_type("biology.posn2561_q60", display_name={"th": "เซลล์ของเนื้อเยื่อลำเลียง"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class LivingAndDeadPipes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PIPE_PLATES), rng.choice(tuple(PIPE_STEMS))
        return _numbered(
            60, PIPE_STEMS[case], spec, q60.solve(case=case, parts=spec.parts),
            "หานิวเคลียสและไมโทคอนเดรียก่อน แล้วดูความหนาของผนัง",
            "การลำเลียงของพืช", "ภาพเซลล์ของเนื้อเยื่อลำเลียง มีหมายเลข 1 ถึง 4")


LIGNIN_STEMS = {
    "cave": "ภาพแสดงท่อลำเลียงน้ำสี่แบบ ขณะน้ำถูกดึงขึ้น ภาพใดคือท่อที่ไม่มีลิกนินสะสม",
    "stretch": "ภาพแสดงท่อลำเลียงน้ำสี่แบบ ขณะน้ำถูกดึงขึ้น ภาพใดคือท่อที่แข็งแรงแต่ยังยืดตัวได้",
    "firm": "ภาพแสดงท่อลำเลียงน้ำสี่แบบ ขณะน้ำถูกดึงขึ้น ภาพใดคือท่อที่ลิกนินหนาเกือบทั่วผนัง และยังลำเลียงน้ำได้",
    "air": "ภาพแสดงท่อลำเลียงน้ำสี่แบบ ขณะน้ำถูกดึงขึ้น ภาพใดคือท่อที่ลำเลียงน้ำไม่ได้ ทั้งที่ผนังไม่ยุบ",
}


@question_type("biology.posn2561_q61", display_name={"th": "ลิกนินในผนังท่อลำเลียงน้ำ"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class PipeWallsUnderSuction(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LIGNIN_PANELS), rng.choice(tuple(LIGNIN_STEMS))
        return _panel(
            61, LIGNIN_STEMS[case], spec, q61.solve(case=case, parts=spec.parts),
            "สีแดงคือลิกนิน ดูว่ามีมากเพียงใดและผนังยุบหรือไม่",
            "การลำเลียงของพืช", "ภาพท่อลำเลียงน้ำสี่แบบ A ถึง D")


LEAF_STEMS = {
    "most": "ภาพแสดงการเสียน้ำของใบไม้ในสี่สภาวะ ภาพใดคายน้ำเร็วที่สุด",
    "damp": "ภาพแสดงการเสียน้ำของใบไม้ในสี่สภาวะ ภาพใดปากใบเปิด แต่คายน้ำช้าเพราะอากาศชื้นและลมสงบ",
    "night": "ภาพแสดงการเสียน้ำของใบไม้ในสี่สภาวะ ภาพใดยังมีไอน้ำออกบ้าง แม้ปากใบปิดในเวลากลางคืน",
    "drops": "ภาพแสดงการเสียน้ำของใบไม้ในสี่สภาวะ ภาพใดคือกัตเตชัน",
}


@question_type("biology.posn2561_q62", display_name={"th": "ปัจจัยของการคายน้ำ"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class LeavesLosingWater(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LEAF_PANELS), rng.choice(tuple(LEAF_STEMS))
        return _panel(
            62, LEAF_STEMS[case], spec, q62.solve(case=case, parts=spec.parts),
            "ดูปากใบ ลม และดูว่าน้ำออกมาเป็นไอหรือเป็นหยด",
            "การลำเลียงของพืช", "ภาพใบไม้ในสี่สภาวะ A ถึง D")


MONTH_STEMS = {
    "lh": "กราฟแสดงระดับฮอร์โมนสี่ชนิด ในรอบประจำเดือน หมายเลขใดคือ LH ซึ่งกระตุ้นการตกไข่",
    "fsh": "กราฟแสดงระดับฮอร์โมนสี่ชนิด ในรอบประจำเดือน หมายเลขใดคือ FSH ซึ่งกระตุ้นการเติบโตของฟอลลิเคิล",
    "oestrogen": "กราฟแสดงระดับฮอร์โมนสี่ชนิด ในรอบประจำเดือน หมายเลขใดคือเอสโทรเจน",
    "progesterone": "กราฟแสดงระดับฮอร์โมนสี่ชนิด ในรอบประจำเดือน หมายเลขใดคือโพรเจสเทอโรน",
}


@question_type("biology.posn2561_q63", display_name={"th": "ฮอร์โมนในรอบประจำเดือน"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และการเจริญของสัตว์")
class HormonesOfTheMonth(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MONTH_PLATES), rng.choice(tuple(MONTH_STEMS))
        return _numbered(
            63, MONTH_STEMS[case], spec, q63.solve(case=case, parts=spec.parts),
            "หายอดของแต่ละเส้น ว่าอยู่ก่อนวันที่ 14 ตรงวันที่ 14 หรือหลังจากนั้น",
            "การสืบพันธุ์และการเจริญของสัตว์", "กราฟระดับฮอร์โมนสี่ชนิด มีหมายเลข 1 ถึง 4")


HELP_STEMS = {
    "icsi": "ภาพแสดงเทคโนโลยีช่วยการเจริญพันธุ์สี่วิธี ภาพใดใช้ได้กับสเปิร์มที่ว่ายไม่ได้",
    "ai": "ภาพแสดงเทคโนโลยีช่วยการเจริญพันธุ์สี่วิธี ภาพใดคือการผสมเทียม (AI)",
    "gift": "ภาพแสดงเทคโนโลยีช่วยการเจริญพันธุ์สี่วิธี ภาพใดคือ GIFT",
    "zift": "ภาพแสดงเทคโนโลยีช่วยการเจริญพันธุ์สี่วิธี ภาพใดคือ ZIFT",
}


@question_type("biology.posn2561_q64", display_name={"th": "เทคโนโลยีช่วยการเจริญพันธุ์"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และการเจริญของสัตว์")
class SpermMeetsEggWithHelp(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(HELP_PANELS), rng.choice(tuple(HELP_STEMS))
        return _panel(
            64, HELP_STEMS[case], spec, q64.solve(case=case, parts=spec.parts),
            "ดูว่าใส่อะไรเข้าไป และใส่ที่ใด เซลล์ไข่ ท่อนำไข่ หรือมดลูก",
            "การสืบพันธุ์และการเจริญของสัตว์", "ภาพวิธีช่วยการเจริญพันธุ์สี่วิธี A ถึง D")


OVARY_STEMS = {
    "cat_before": "ภาพแสดงรังไข่ของสัตว์เลี้ยงลูกด้วยน้ำนมสี่รัง ภาพใดคือรังไข่แมวก่อนตกไข่",
    "monkey_before": "ภาพแสดงรังไข่ของสัตว์เลี้ยงลูกด้วยน้ำนมสี่รัง ภาพใดคือรังไข่ลิงแสมก่อนตกไข่",
    "cat_after": "ภาพแสดงรังไข่ของสัตว์เลี้ยงลูกด้วยน้ำนมสี่รัง ภาพใดคือรังไข่แมวหลังตกไข่",
    "monkey_after": "ภาพแสดงรังไข่ของสัตว์เลี้ยงลูกด้วยน้ำนมสี่รัง ภาพใดคือรังไข่ลิงแสมหลังตกไข่",
}


@question_type("biology.posn2561_q65", display_name={"th": "จำนวนไข่ที่ตกกับจำนวนลูก"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และการเจริญของสัตว์")
class OvariesAndLitters(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(OVARY_PANELS), rng.choice(tuple(OVARY_STEMS))
        return _panel(
            65, OVARY_STEMS[case], spec, q65.solve(case=case, parts=spec.parts),
            "แมวออกลูกหลายตัว ลิงแสมออกลูกตัวเดียว ฟอลลิเคิลที่ตกไข่แล้วจะกลายเป็นคอร์ปัสลูเทียม",
            "การสืบพันธุ์และการเจริญของสัตว์", "ภาพรังไข่สี่รัง A ถึง D")


STAGE_STEMS = {
    "cleavage": "ภาพแสดงการเจริญของเอ็มบริโอสี่ระยะ ภาพใดที่อัตราส่วนพื้นที่ผิวต่อปริมาตรของเซลล์ เพิ่มขึ้นมากที่สุด",
    "gastrula": "ภาพแสดงการเจริญของเอ็มบริโอสี่ระยะ ภาพใดคือแกสทรูเลชัน",
    "organ": "ภาพแสดงการเจริญของเอ็มบริโอสี่ระยะ ภาพใดคือการเกิดอวัยวะ เห็นท่อประสาท",
    "shape": "ภาพแสดงการเจริญของเอ็มบริโอสี่ระยะ ภาพใดคือการเกิดรูปร่างที่เห็นหัวและหาง",
}


@question_type("biology.posn2561_q66", display_name={"th": "ระยะการเจริญของเอ็มบริโอ"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และการเจริญของสัตว์")
class EarlyEmbryoStages(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STAGE_PANELS), rng.choice(tuple(STAGE_STEMS))
        return _panel(
            66, STAGE_STEMS[case], spec, q66.solve(case=case, parts=spec.parts),
            "ดูว่าเซลล์เล็กลงเรื่อย ๆ เคลื่อนเข้าด้านใน หรือเรียงเป็นอวัยวะแล้ว",
            "การสืบพันธุ์และการเจริญของสัตว์", "ภาพเอ็มบริโอสี่ระยะ A ถึง D")


GROWTH_STEMS = {
    "none": "ภาพแสดงการเติบโตของสัตว์สี่ชนิด ภาพใดเติบโตคล้ายสัตว์เลี้ยงลูกด้วยน้ำนม คือไม่มีเมทามอร์โฟซิส",
    "part": "ภาพแสดงการเติบโตของสัตว์สี่ชนิด ภาพใดคือแมลงที่ปีกค่อย ๆ เจริญ โดยไม่มีระยะดักแด้",
    "full": "ภาพแสดงการเติบโตของสัตว์สี่ชนิด ภาพใดมีระยะดักแด้",
    "pond": "ภาพแสดงการเติบโตของสัตว์สี่ชนิด ภาพใดคือสัตว์มีกระดูกสันหลังที่เปลี่ยนรูปร่าง",
}


@question_type("biology.posn2561_q67", display_name={"th": "เมทามอร์โฟซิส"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และการเจริญของสัตว์")
class SmallToGrown(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GROWTH_PANELS), rng.choice(tuple(GROWTH_STEMS))
        return _panel(
            67, GROWTH_STEMS[case], spec, q67.solve(case=case, parts=spec.parts),
            "เทียบตัวอ่อนกับตัวเต็มวัยว่าต่างกันแค่ขนาด หรือรูปร่างเปลี่ยนด้วย",
            "การสืบพันธุ์และการเจริญของสัตว์", "ภาพการเติบโตของสัตว์สี่ชนิด A ถึง D")


PLACENTA_STEMS = {
    "cross": "ภาพแสดงลูกสุนัขในมดลูก หมายเลขใดคือคอเรียน ที่ยูเรียแพร่ผ่านออกไป",
    "cord": "ภาพแสดงลูกสุนัขในมดลูก หมายเลขใดนำเลือดระหว่างตัวอ่อนกับรก",
    "mother": "ภาพแสดงลูกสุนัขในมดลูก หมายเลขใดคือเลือดแม่ที่รับยูเรียไปขับออก",
    "bag": "ภาพแสดงลูกสุนัขในมดลูก หมายเลขใดคือน้ำคร่ำที่กันกระแทก",
}


@question_type("biology.posn2561_q68", display_name={"th": "การขับของเสียของเอ็มบริโอในมดลูก"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และการเจริญของสัตว์")
class AcrossThePlacenta(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PLACENTA_PLATES), rng.choice(tuple(PLACENTA_STEMS))
        return _numbered(
            68, PLACENTA_STEMS[case], spec, q68.solve(case=case, parts=spec.parts),
            "ตามก้อนสีเหลืองจากตัวอ่อน ผ่านสายสะดือ จนถึงเลือดแม่",
            "การสืบพันธุ์และการเจริญของสัตว์", "ภาพลูกสุนัขในมดลูก มีหมายเลข 1 ถึง 4")


EGG_STEMS = {
    "cushion": "ภาพแสดงเอ็มบริโอในไข่ไก่ หมายเลขใดกันกระแทก และกันไม่ให้เอ็มบริโอเสียน้ำ",
    "outer": "ภาพแสดงเอ็มบริโอในไข่ไก่ หมายเลขใดคือคอเรียน",
    "food": "ภาพแสดงเอ็มบริโอในไข่ไก่ หมายเลขใดคือถุงไข่แดง",
    "waste": "ภาพแสดงเอ็มบริโอในไข่ไก่ หมายเลขใดเก็บของเสียของเอ็มบริโอ",
}


@question_type("biology.posn2561_q69", display_name={"th": "เยื่อหุ้มเอ็มบริโอในไข่ไก่"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และการเจริญของสัตว์")
class InsideAHenEgg(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EGG_PLATES), rng.choice(tuple(EGG_STEMS))
        return _numbered(
            69, EGG_STEMS[case], spec, q69.solve(case=case, parts=spec.parts),
            "ดูสิ่งที่อยู่ในแต่ละถุง เช่น น้ำรอบตัว ไข่แดง หรือของเสียสีเหลือง",
            "การสืบพันธุ์และการเจริญของสัตว์", "ภาพเอ็มบริโอในไข่ไก่ มีหมายเลข 1 ถึง 4")


LINK_STEMS = {
    "detritus": "ภาพแสดงโซ่อาหารสี่สาย ภาพใดคือโซ่อาหารแบบดีไทรทัส",
    "land": "ภาพแสดงโซ่อาหารสี่สาย ภาพใดเริ่มจากผู้ผลิตบนบก",
    "water": "ภาพแสดงโซ่อาหารสี่สาย ภาพใดเริ่มจากผู้ผลิตในน้ำ",
    "parasite": "ภาพแสดงโซ่อาหารสี่สาย ภาพใดคือโซ่อาหารแบบปรสิต",
}


@question_type("biology.posn2561_q70", display_name={"th": "ชนิดของโซ่อาหาร"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class FoodChainsToSort(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHAIN_PANELS), rng.choice(tuple(LINK_STEMS))
        return _panel(
            70, LINK_STEMS[case], spec, q70.solve(case=case, parts=spec.parts),
            "ดูข้อแรกของโซ่ ว่าเป็นซากพืช พืชที่ยังมีชีวิต หรือสัตว์",
            "ระบบนิเวศ", "ภาพโซ่อาหารสี่สาย A ถึง D")


COUNT_STEMS = {
    "kinds": "ภาพแสดงบันทึกการสำรวจนกในป่าสี่แบบ ภาพใดเป็นลักษณะของกลุ่มสิ่งมีชีวิต ไม่ใช่ของประชากร",
    "ages": "ภาพแสดงบันทึกการสำรวจนกในป่าสี่แบบ ภาพใดแสดงโครงสร้างอายุ",
    "births": "ภาพแสดงบันทึกการสำรวจนกในป่าสี่แบบ ภาพใดแสดงอัตราการเกิดและการตาย",
    "places": "ภาพแสดงบันทึกการสำรวจนกในป่าสี่แบบ ภาพใดแสดงการแพร่กระจายของประชากร",
}


@question_type("biology.posn2561_q71", display_name={"th": "ลักษณะของกลุ่มสิ่งมีชีวิต"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class WaysToCountLife(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(COUNT_PANELS), rng.choice(tuple(COUNT_STEMS))
        return _panel(
            71, COUNT_STEMS[case], spec, q71.solve(case=case, parts=spec.parts),
            "นับว่าภาพนั้นมีนกกี่ชนิด ประชากรมีเพียงชนิดเดียว",
            "ระบบนิเวศ", "ภาพบันทึกการสำรวจนก A ถึง D")


MAP_STEMS = {
    "rivals": "ภาพแสดงตำแหน่งรังนกที่มองจากด้านบน ภาพใดเกิดจากการแก่งแย่งพื้นที่ทำรัง",
    "food": "ภาพแสดงตำแหน่งรังนกที่มองจากด้านบน ภาพใดเกิดจากอาหารที่อยู่เป็นหย่อม",
    "chance": "ภาพแสดงตำแหน่งรังนกที่มองจากด้านบน ภาพใดคือการแพร่กระจายแบบสุ่ม",
    "bank": "ภาพแสดงตำแหน่งรังนกที่มองจากด้านบน ภาพใดเกิดจากทุกรังต้องอยู่ใกล้น้ำ",
}


@question_type("biology.posn2561_q72", display_name={"th": "การแพร่กระจายของประชากร"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class NestsFromAbove(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MAP_PANELS), rng.choice(tuple(MAP_STEMS))
        return _panel(
            72, MAP_STEMS[case], spec, q72.solve(case=case, parts=spec.parts),
            "ดูระยะห่างระหว่างรัง และดูว่ารังอยู่ใกล้สิ่งใด",
            "ระบบนิเวศ", "ภาพตำแหน่งรังนก A ถึง D")


TRAVEL_STEMS = {
    "carbon": "ภาพแสดงการเดินทางของธาตุสี่ชนิดในธรรมชาติ ภาพใดคือคาร์บอน",
    "nitrogen": "ภาพแสดงการเดินทางของธาตุสี่ชนิดในธรรมชาติ ภาพใดคือไนโตรเจน",
    "phosphorus": "ภาพแสดงการเดินทางของธาตุสี่ชนิดในธรรมชาติ ภาพใดคือธาตุที่ไม่มีช่วงเป็นแก๊ส",
    "sulphur": "ภาพแสดงการเดินทางของธาตุสี่ชนิดในธรรมชาติ ภาพใดคือธาตุที่ตกกลับมาเป็นฝนกรด",
}


@question_type("biology.posn2561_q73", display_name={"th": "ขอบเขตของวัฏจักรสาร"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class HowFarElementsGo(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TRAVEL_PANELS), rng.choice(tuple(TRAVEL_STEMS))
        return _panel(
            73, TRAVEL_STEMS[case], spec, q73.solve(case=case, parts=spec.parts),
            "ดูรูปโมเลกุล และดูว่าธาตุนั้นเดินทางในอากาศหรือในน้ำ",
            "ระบบนิเวศ", "ภาพการเดินทางของธาตุสี่ชนิด A ถึง D")


STORE_STEMS = {
    "least": "ภาพแสดงแหล่งสะสมของซัลเฟอร์ หมายเลขใดมีซัลเฟอร์สะสมน้อยที่สุด",
    "most": "ภาพแสดงแหล่งสะสมของซัลเฟอร์ หมายเลขใดมีซัลเฟอร์สะสมมากที่สุด",
    "dissolved": "ภาพแสดงแหล่งสะสมของซัลเฟอร์ หมายเลขใดเก็บซัลเฟอร์ในรูปซัลเฟตที่ละลายน้ำ",
    "protein": "ภาพแสดงแหล่งสะสมของซัลเฟอร์ หมายเลขใดเก็บซัลเฟอร์ไว้ในโปรตีน",
}


@question_type("biology.posn2561_q74", display_name={"th": "แหล่งสะสมของซัลเฟอร์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class WhereSulphurIsKept(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STORE_PLATES), rng.choice(tuple(STORE_STEMS))
        return _numbered(
            74, STORE_STEMS[case], spec, q74.solve(case=case, parts=spec.parts),
            "แก๊สที่มีซัลเฟอร์อยู่ในอากาศเพียงไม่กี่วันก็ตกลงมากับฝน",
            "ระบบนิเวศ", "ภาพแหล่งสะสมซัลเฟอร์ มีหมายเลข 1 ถึง 4")


SOURCE_STEMS = {
    "methane": "ภาพแสดงแหล่งปล่อยแก๊สเรือนกระจกสี่แหล่ง ภาพใดปล่อยมีเทนจากจุลินทรีย์ในดินที่ขาดออกซิเจน",
    "carbon": "ภาพแสดงแหล่งปล่อยแก๊สเรือนกระจกสี่แหล่ง ภาพใดปล่อยคาร์บอนไดออกไซด์จากเชื้อเพลิง",
    "cfc": "ภาพแสดงแหล่งปล่อยแก๊สเรือนกระจกสี่แหล่ง ภาพใดปล่อยคลอโรฟลูออโรคาร์บอน",
    "nitrous": "ภาพแสดงแหล่งปล่อยแก๊สเรือนกระจกสี่แหล่ง ภาพใดปล่อยไนตรัสออกไซด์จากปุ๋ย",
}


@question_type("biology.posn2561_q75", display_name={"th": "แหล่งของแก๊สเรือนกระจก"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class SourcesOfWarmingGas(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SOURCE_PANELS), rng.choice(tuple(SOURCE_STEMS))
        return _panel(
            75, SOURCE_STEMS[case], spec, q75.solve(case=case, parts=spec.parts),
            "ดูสถานที่ก่อน แล้วดูว่าโมเลกุลมีอะตอมอะไรบ้าง",
            "ระบบนิเวศ", "ภาพแหล่งแก๊สเรือนกระจกสี่แหล่ง A ถึง D")


SIGNAL_STEMS = {
    "sound": "ภาพแสดงการสื่อสารของสัตว์สี่ชนิด ภาพใดใช้เสียงซึ่งเดินทางได้ไกลในน้ำ",
    "scent": "ภาพแสดงการสื่อสารของสัตว์สี่ชนิด ภาพใดใช้ฟีโรโมน",
    "light": "ภาพแสดงการสื่อสารของสัตว์สี่ชนิด ภาพใดใช้แสงเรียกคู่",
    "dance": "ภาพแสดงการสื่อสารของสัตว์สี่ชนิด ภาพใดใช้ท่าทางบอกทิศทางของอาหาร",
}


@question_type("biology.posn2561_q76", display_name={"th": "การสื่อสารของสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="พฤติกรรมของสัตว์")
class SignalsBetweenAnimals(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SIGNAL_PANELS), rng.choice(tuple(SIGNAL_STEMS))
        return _panel(
            76, SIGNAL_STEMS[case], spec, q76.solve(case=case, parts=spec.parts),
            "ดูที่อยู่ของสัตว์ แล้วคิดว่าสัญญาณแบบใดไปถึงผู้รับได้ดี",
            "พฤติกรรมของสัตว์", "ภาพการสื่อสารของสัตว์สี่ชนิด A ถึง D")


MENDEL_STEMS = {
    "pure": "ภาพแสดงขั้นตอนการทดลองของเมนเดล ภาพใดคือการเตรียมพันธุ์แท้",
    "cross": "ภาพแสดงขั้นตอนการทดลองของเมนเดล ภาพใดคือการผสมข้ามในรุ่น P",
    "selfing": "ภาพแสดงขั้นตอนการทดลองของเมนเดล ภาพใดคือการให้รุ่น F1 ผสมตัวเอง",
    "tally": "ภาพแสดงขั้นตอนการทดลองของเมนเดล ภาพใดคือการนับลูกรุ่น F2",
}


@question_type("biology.posn2561_q77", display_name={"th": "ขั้นตอนการทดลองของเมนเดล"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class MendelsSteps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MENDEL_PANELS), rng.choice(tuple(MENDEL_STEMS))
        return _panel(
            77, MENDEL_STEMS[case], spec, q77.solve(case=case, parts=spec.parts),
            "ดูว่าละอองเรณูย้ายไปดอกอื่นหรืออยู่ในดอกเดิม และดูจำนวนลูก",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ภาพขั้นตอนการทดลองของเมนเดล A ถึง D")


LOCUS_STEMS = {
    "mixed": "ภาพแสดงแอลลีลบนโครโมโซมในเซลล์ ภาพใดคือเฮเทอโรไซกัสของยีนหนึ่งตำแหน่ง",
    "alike": "ภาพแสดงแอลลีลบนโครโมโซมในเซลล์ ภาพใดคือฮอมอไซกัส",
    "parted": "ภาพแสดงแอลลีลบนโครโมโซมในเซลล์ ภาพใดแสดงการแยกของแอลลีลในเซลล์สืบพันธุ์",
    "two": "ภาพแสดงแอลลีลบนโครโมโซมในเซลล์ ภาพใดแสดงยีนสองตำแหน่ง",
}


@question_type("biology.posn2561_q78", display_name={"th": "แอลลีลและตำแหน่งยีน"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class AllelesOnTheirPlaces(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LOCUS_PANELS), rng.choice(tuple(LOCUS_STEMS))
        return _panel(
            78, LOCUS_STEMS[case], spec, q78.solve(case=case, parts=spec.parts),
            "นับตำแหน่งบนโครโมโซมหนึ่งแท่ง แล้วเทียบตัวอักษรบนแท่งคู่กัน",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ภาพแอลลีลบนโครโมโซม A ถึง D")


PEA_STEMS = {
    "second": "ภาพแสดงเมล็ดถั่วลันเตา 16 เมล็ดในสี่ถาด ภาพใดคือลูกรุ่น F2 จากการผสมสองลักษณะ",
    "first": "ภาพแสดงเมล็ดถั่วลันเตา 16 เมล็ดในสี่ถาด ภาพใดคือลูกรุ่น F1",
    "parents": "ภาพแสดงเมล็ดถั่วลันเตา 16 เมล็ดในสี่ถาด ภาพใดคือพ่อแม่พันธุ์แท้",
    "test": "ภาพแสดงเมล็ดถั่วลันเตา 16 เมล็ดในสี่ถาด ภาพใดคือลูกจากการผสมทดสอบของรุ่น F1",
}


@question_type("biology.posn2561_q79", display_name={"th": "อัตราส่วนจากการผสมสองลักษณะ"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class SixteenPeasSorted(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PEA_PANELS), rng.choice(tuple(PEA_STEMS))
        return _panel(
            79, PEA_STEMS[case], spec, q79.solve(case=case, parts=spec.parts),
            "นับเมล็ดเป็นสี่กลุ่ม คือ เหลืองกลม เหลืองย่น เขียวกลม และเขียวย่น",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ภาพเมล็ดถั่วลันเตาในสี่ถาด A ถึง D")


CROSS_STEMS = {
    "both": "ภาพแสดงลูก 16 ต้นจากการผสมถั่วลันเตาสี่คู่ โดย T คือต้นสูง และ P คือดอกสีม่วง ภาพใดเป็นลูกของ TtPp กับ TtPp",
    "pure": "ภาพแสดงลูก 16 ต้นจากการผสมถั่วลันเตาสี่คู่ โดย T คือต้นสูง และ P คือดอกสีม่วง ภาพใดเป็นลูกของ TTPP กับ ttpp",
    "back": "ภาพแสดงลูก 16 ต้นจากการผสมถั่วลันเตาสี่คู่ โดย T คือต้นสูง และ P คือดอกสีม่วง ภาพใดเป็นลูกของ TtPp กับ ttpp",
    "half": "ภาพแสดงลูก 16 ต้นจากการผสมถั่วลันเตาสี่คู่ โดย T คือต้นสูง และ P คือดอกสีม่วง ภาพใดเป็นลูกของ Ttpp กับ ttpp",
}


@question_type("biology.posn2561_q80", display_name={"th": "ผลการผสมถั่วลันเตาสองลักษณะ"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class PeaPlantsFromACross(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CROSS_PANELS), rng.choice(tuple(CROSS_STEMS))
        return _panel(
            80, CROSS_STEMS[case], spec, q80.solve(case=case, parts=spec.parts),
            "คิดความสูงกับสีดอกทีละลักษณะ แล้วนับต้นในภาพ",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ภาพลูก 16 ต้นจากการผสมสี่คู่ A ถึง D")


GAMETE_STEMS = {
    "two": "ภาพแสดงเซลล์สืบพันธุ์ทุกแบบ ที่ถั่วลันเตาต้นหนึ่งสร้างได้ ภาพใดมาจากต้นที่มีจีโนไทป์ TtPPRRYY",
    "four": "ภาพแสดงเซลล์สืบพันธุ์ทุกแบบ ที่ถั่วลันเตาต้นหนึ่งสร้างได้ ภาพใดมาจากต้นที่มีจีโนไทป์ TtPpRRYY",
    "eight": "ภาพแสดงเซลล์สืบพันธุ์ทุกแบบ ที่ถั่วลันเตาต้นหนึ่งสร้างได้ ภาพใดมาจากต้นที่มีจีโนไทป์ TtPpRrYY",
    "sixteen": "ภาพแสดงเซลล์สืบพันธุ์ทุกแบบ ที่ถั่วลันเตาต้นหนึ่งสร้างได้ ภาพใดมาจากต้นที่มีจีโนไทป์ TtPpRrYy",
}


@question_type("biology.posn2561_q81", display_name={"th": "จำนวนแบบของเซลล์สืบพันธุ์"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class KindsOfSexCell(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GAMETE_PANELS), rng.choice(tuple(GAMETE_STEMS))
        return _panel(
            81, GAMETE_STEMS[case], spec, q81.solve(case=case, parts=spec.parts),
            "นับยีนที่เป็นเฮเทอโรไซกัส แล้วคูณสองตามจำนวนยีนนั้น",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ภาพเซลล์สืบพันธุ์สี่กลุ่ม A ถึง D")


SQUARE_STEMS = {
    "three": "ภาพแสดงตารางพันเนตต์ของยีนทีละตำแหน่ง ภาพใดได้ลูกสามจีโนไทป์",
    "one": "ภาพแสดงตารางพันเนตต์ของยีนทีละตำแหน่ง ภาพใดได้ลูกจีโนไทป์เดียว",
    "hidden": "ภาพแสดงตารางพันเนตต์ของยีนทีละตำแหน่ง ภาพใดได้ลูกสองจีโนไทป์ แต่ฟีโนไทป์เดียว",
    "half": "ภาพแสดงตารางพันเนตต์ของยีนทีละตำแหน่ง ภาพใดได้ลูกสองจีโนไทป์ และสองฟีโนไทป์",
}


@question_type("biology.posn2561_q82", display_name={"th": "การคิดทีละยีนในการผสมหลายยีน"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class FourGeneSquares(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SQUARE_PANELS), rng.choice(tuple(SQUARE_STEMS))
        return _panel(
            82, SQUARE_STEMS[case], spec, q82.solve(case=case, parts=spec.parts),
            "นับตัวอักษรคู่ที่ต่างกันในตาราง แล้วดูว่าคู่ใดมีลักษณะเด่น",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ตารางพันเนตต์สี่ตาราง A ถึง D")


PETAL_STEMS = {
    "blend": "ภาพแสดงดอกของลูก 16 ต้น จากการผสมพันธุ์สี่แบบ ภาพใดคือความเด่นไม่สมบูรณ์",
    "both": "ภาพแสดงดอกของลูก 16 ต้น จากการผสมพันธุ์สี่แบบ ภาพใดคือความเด่นร่วม",
    "helpers": "ภาพแสดงดอกของลูก 16 ต้น จากการผสมพันธุ์สี่แบบ ภาพใดต้องมีแอลลีลเด่นของยีนสองตำแหน่งร่วมกัน จึงเกิดสี",
    "blocker": "ภาพแสดงดอกของลูก 16 ต้น จากการผสมพันธุ์สี่แบบ ภาพใดมียีนหนึ่งข่มการแสดงออกของอีกยีน",
}


@question_type("biology.posn2561_q83", display_name={"th": "ความเด่นไม่สมบูรณ์และแบบอื่น"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class FlowersFromACross(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PETAL_PANELS), rng.choice(tuple(PETAL_STEMS))
        return _panel(
            83, PETAL_STEMS[case], spec, q83.solve(case=case, parts=spec.parts),
            "นับดอกแต่ละสี แล้วดูว่ามีสีกลางหรือมีสองสีในดอกเดียว",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ภาพดอกของลูก 16 ต้นสี่แบบ A ถึง D")


RABBIT_STEMS = {
    "many": "ภาพแสดงกระต่ายสี่กลุ่ม แถบสีบนอกคือแอลลีลของยีนหนึ่งตำแหน่ง ภาพใดคือมัลติเพิลแอลลีลในสัตว์ดิพลอยด์",
    "couple": "ภาพแสดงกระต่ายสี่กลุ่ม แถบสีบนอกคือแอลลีลของยีนหนึ่งตำแหน่ง ภาพใดมีแอลลีลสองแบบในประชากร",
    "single": "ภาพแสดงกระต่ายสี่กลุ่ม แถบสีบนอกคือแอลลีลของยีนหนึ่งตำแหน่ง ภาพใดไม่มีความหลากหลายของยีนนี้เลย",
    "triple": "ภาพแสดงกระต่ายสี่กลุ่ม แถบสีบนอกคือแอลลีลของยีนหนึ่งตำแหน่ง ภาพใดไม่ใช่ดิพลอยด์ เพราะแต่ละตัวมีแอลลีลสามชุด",
}


@question_type("biology.posn2561_q84", display_name={"th": "มัลติเพิลแอลลีล"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class RabbitsAndAlleles(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(RABBIT_PANELS), rng.choice(tuple(RABBIT_STEMS))
        return _panel(
            84, RABBIT_STEMS[case], spec, q84.solve(case=case, parts=spec.parts),
            "นับจำนวนสีทั้งกลุ่ม แล้วนับจำนวนแถบในกระต่ายหนึ่งตัว",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ภาพกระต่ายสี่กลุ่ม A ถึง D")


STRAND_STEMS = {
    "sugar": "ภาพแสดงส่วนหนึ่งของโมเลกุลดีเอ็นเอ หมายเลขใดคือน้ำตาลดีออกซีไรโบส",
    "phosphate": "ภาพแสดงส่วนหนึ่งของโมเลกุลดีเอ็นเอ หมายเลขใดคือหมู่ฟอสเฟต",
    "purine": "ภาพแสดงส่วนหนึ่งของโมเลกุลดีเอ็นเอ หมายเลขใดคือเบสพิวรีน",
    "pyrimidine": "ภาพแสดงส่วนหนึ่งของโมเลกุลดีเอ็นเอ หมายเลขใดคือเบสไพริมิดีน",
}


@question_type("biology.posn2561_q85", display_name={"th": "โครงสร้างของดีเอ็นเอ"},
               level=LEVEL, subject=SUBJECT, topic="สารพันธุกรรมและเทคโนโลยีทางดีเอ็นเอ")
class ShortPieceOfDna(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STRAND_PLATES), rng.choice(tuple(STRAND_STEMS))
        return _numbered(
            85, STRAND_STEMS[case], spec, q85.solve(case=case, parts=spec.parts),
            "รูปห้าเหลี่ยมที่สายหลักคือน้ำตาล วงกลมคือฟอสเฟต แล้วนับวงของเบส",
            "สารพันธุกรรมและเทคโนโลยีทางดีเอ็นเอ", "ภาพโครงสร้างดีเอ็นเอ มีหมายเลข 1 ถึง 4")


CODON_STEMS = {
    "begin": "ภาพแสดงโคดอนบน mRNA และสิ่งที่โคดอนกำหนด ภาพใดคือโคดอนเริ่มต้น",
    "end": "ภาพแสดงโคดอนบน mRNA และสิ่งที่โคดอนกำหนด ภาพใดคือโคดอนที่ไม่กำหนดกรดอะมิโน",
    "twins": "ภาพแสดงโคดอนบน mRNA และสิ่งที่โคดอนกำหนด ภาพใดแสดงว่ากรดอะมิโนหนึ่งชนิด มีได้หลายโคดอน",
    "only": "ภาพแสดงโคดอนบน mRNA และสิ่งที่โคดอนกำหนด ภาพใดคือทริปโตเฟนซึ่งมีโคดอนเดียว",
}


@question_type("biology.posn2561_q86", display_name={"th": "โคดอน"},
               level=LEVEL, subject=SUBJECT, topic="สารพันธุกรรมและเทคโนโลยีทางดีเอ็นเอ")
class CodonsAndMeanings(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CODON_PANELS), rng.choice(tuple(CODON_STEMS))
        return _panel(
            86, CODON_STEMS[case], spec, q86.solve(case=case, parts=spec.parts),
            "อ่านตัวอักษรทีละสามตัว แล้วดูสิ่งที่อยู่ปลายลูกศร",
            "สารพันธุกรรมและเทคโนโลยีทางดีเอ็นเอ", "ภาพโคดอนสี่แบบ A ถึง D")


ENZYME_STEMS = {
    "cut": "ภาพแสดงเอนไซม์สี่ชนิดที่ทำงานกับดีเอ็นเอ ภาพใดคือเอนไซม์ตัดจำเพาะ",
    "join": "ภาพแสดงเอนไซม์สี่ชนิดที่ทำงานกับดีเอ็นเอ ภาพใดคือ DNA ligase",
    "unzip": "ภาพแสดงเอนไซม์สี่ชนิดที่ทำงานกับดีเอ็นเอ ภาพใดคือ helicase",
    "copy": "ภาพแสดงเอนไซม์สี่ชนิดที่ทำงานกับดีเอ็นเอ ภาพใดคือ DNA polymerase",
}


@question_type("biology.posn2561_q87", display_name={"th": "เอนไซม์ที่ทำงานกับดีเอ็นเอ"},
               level=LEVEL, subject=SUBJECT, topic="สารพันธุกรรมและเทคโนโลยีทางดีเอ็นเอ")
class EnzymesOnDna(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ENZYME_PANELS), rng.choice(tuple(ENZYME_STEMS))
        return _panel(
            87, ENZYME_STEMS[case], spec, q87.solve(case=case, parts=spec.parts),
            "ดูว่าสายดีเอ็นเอถูกตัด ถูกเชื่อม ถูกคลาย หรือยาวขึ้น",
            "สารพันธุกรรมและเทคโนโลยีทางดีเอ็นเอ", "ภาพเอนไซม์สี่ชนิด A ถึง D")


TUBE_STEMS = {
    "works": "ภาพแสดงสิ่งที่ใส่ในหลอด PCR สี่หลอด ภาพใดเพิ่มจำนวนดีเอ็นเอได้",
    "primer": "ภาพแสดงสิ่งที่ใส่ในหลอด PCR สี่หลอด ภาพใดไม่มีจุดเริ่มต้นให้เอนไซม์ต่อสาย",
    "enzyme": "ภาพแสดงสิ่งที่ใส่ในหลอด PCR สี่หลอด ภาพใดไม่มีเอนไซม์ที่สร้างสายใหม่",
    "letters": "ภาพแสดงสิ่งที่ใส่ในหลอด PCR สี่หลอด ภาพใดใส่ไรโบนิวคลีโอไทด์แทนดีออกซีไรโบนิวคลีโอไทด์",
}


@question_type("biology.posn2561_q88", display_name={"th": "องค์ประกอบของ PCR"},
               level=LEVEL, subject=SUBJECT, topic="สารพันธุกรรมและเทคโนโลยีทางดีเอ็นเอ")
class TubesForCopying(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TUBE_PANELS), rng.choice(tuple(TUBE_STEMS))
        return _panel(
            88, TUBE_STEMS[case], spec, q88.solve(case=case, parts=spec.parts),
            "ตรวจทีละช่องว่ามีครบหรือไม่ และดูตัวอักษร T หรือ U",
            "สารพันธุกรรมและเทคโนโลยีทางดีเอ็นเอ", "ภาพหลอด PCR สี่หลอด A ถึง D")


LIMB_STEMS = {
    "changed": "ภาพแสดงรยางค์ของสัตว์เป็นคู่ กระดูกสีเดียวกันคือกระดูกตำแหน่งเดียวกัน ภาพใดเป็นฮอมอโลกัสที่ทำหน้าที่ต่างกัน",
    "analogous": "ภาพแสดงรยางค์ของสัตว์เป็นคู่ กระดูกสีเดียวกันคือกระดูกตำแหน่งเดียวกัน ภาพใดเป็นแอนาโลกัส",
    "kept": "ภาพแสดงรยางค์ของสัตว์เป็นคู่ กระดูกสีเดียวกันคือกระดูกตำแหน่งเดียวกัน ภาพใดเป็นฮอมอโลกัสที่ทำหน้าที่เหมือนกัน",
    "neither": "ภาพแสดงรยางค์ของสัตว์เป็นคู่ กระดูกสีเดียวกันคือกระดูกตำแหน่งเดียวกัน ภาพใดต่างกันทั้งกำเนิดและหน้าที่",
}


@question_type("biology.posn2561_q89", display_name={"th": "โครงสร้างฮอมอโลกัส"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการ")
class LimbsInPairs(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LIMB_PANELS), rng.choice(tuple(LIMB_STEMS))
        return _panel(
            89, LIMB_STEMS[case], spec, q89.solve(case=case, parts=spec.parts),
            "เทียบสีของกระดูกเพื่อดูกำเนิด แล้วถามว่าใช้ทำอะไร",
            "วิวัฒนาการ", "ภาพรยางค์สัตว์เป็นคู่ A ถึง D")


DRIFT_STEMS = {
    "bottleneck": "ภาพแสดงประชากรด้วง ก่อนและหลังเหตุการณ์สี่แบบ ภาพใดคือปรากฏการณ์คอขวด",
    "flow": "ภาพแสดงประชากรด้วง ก่อนและหลังเหตุการณ์สี่แบบ ภาพใดคือการถ่ายเทเคลื่อนย้ายยีน",
    "selection": "ภาพแสดงประชากรด้วง ก่อนและหลังเหตุการณ์สี่แบบ ภาพใดคือการคัดเลือกโดยธรรมชาติ",
    "choice": "ภาพแสดงประชากรด้วง ก่อนและหลังเหตุการณ์สี่แบบ ภาพใดคือการเลือกคู่ผสมพันธุ์",
}


@question_type("biology.posn2561_q90", display_name={"th": "สาเหตุของการเปลี่ยนความถี่แอลลีล"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการ")
class BeetlesBeforeAndAfter(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DRIFT_PANELS), rng.choice(tuple(DRIFT_STEMS))
        return _panel(
            90, DRIFT_STEMS[case], spec, q90.solve(case=case, parts=spec.parts),
            "ถามว่าใครรอดหรือใครเข้ามา และสีของด้วงมีผลหรือไม่",
            "วิวัฒนาการ", "ภาพประชากรด้วงก่อนและหลัง A ถึง D")


IDEA_STEMS = {
    "unknown": "ภาพแสดงแนวคิดเรื่องวิวัฒนาการของยีราฟ ภาพใดเป็นสิ่งที่ดาร์วินยังอธิบายไม่ได้",
    "crowd": "ภาพแสดงแนวคิดเรื่องวิวัฒนาการของยีราฟ ภาพใดแสดงว่ามีลูกมาก แต่รอดเพียงบางส่วน",
    "reach": "ภาพแสดงแนวคิดเรื่องวิวัฒนาการของยีราฟ ภาพใดแสดงว่าลักษณะที่เหมาะสมได้เปรียบในการหาอาหาร",
    "kept": "ภาพแสดงแนวคิดเรื่องวิวัฒนาการของยีราฟ ภาพใดแสดงว่าลักษณะที่เหมาะสมพบมากขึ้น เมื่อเวลาผ่านไป",
}


@question_type("biology.posn2561_q91", display_name={"th": "ทฤษฎีการคัดเลือกโดยธรรมชาติ"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการ")
class DarwinsGiraffes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(IDEA_PANELS), rng.choice(tuple(IDEA_STEMS))
        return _panel(
            91, IDEA_STEMS[case], spec, q91.solve(case=case, parts=spec.parts),
            "คิดว่าความรู้ใดเกิดขึ้นหลังสมัยของดาร์วิน",
            "วิวัฒนาการ", "ภาพแนวคิดเรื่องยีราฟ A ถึง D")


POOL_STEMS = {
    "half": "ภาพแสดงประชากรที่อยู่ในสมดุลฮาร์ดี-ไวน์เบิร์ก กลุ่มละ 100 คน ภาพใดมีความถี่ของแอลลีล a เท่ากับ 0.5",
    "third": "ภาพแสดงประชากรที่อยู่ในสมดุลฮาร์ดี-ไวน์เบิร์ก กลุ่มละ 100 คน ภาพใดมีความถี่ของแอลลีล a เท่ากับ 0.3",
    "fifth": "ภาพแสดงประชากรที่อยู่ในสมดุลฮาร์ดี-ไวน์เบิร์ก กลุ่มละ 100 คน ภาพใดมีความถี่ของแอลลีล a เท่ากับ 0.2",
    "tenth": "ภาพแสดงประชากรที่อยู่ในสมดุลฮาร์ดี-ไวน์เบิร์ก กลุ่มละ 100 คน ภาพใดมีความถี่ของแอลลีล a เท่ากับ 0.1",
}


@question_type("biology.posn2561_q92", display_name={"th": "สมดุลฮาร์ดี-ไวน์เบิร์ก"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการ")
class HundredPeopleOneGene(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(POOL_PANELS), rng.choice(tuple(POOL_STEMS))
        return _panel(
            92, POOL_STEMS[case], spec, q92.solve(case=case, parts=spec.parts),
            "นับคนที่เป็น aa แล้วถอดรากที่สองของสัดส่วนนั้น",
            "วิวัฒนาการ", "ภาพคน 100 คน สี่กลุ่ม A ถึง D")


GAS_STEMS = {
    "skin_blood": "ภาพแสดงการรับออกซิเจนของสัตว์สี่ชนิด ภาพใดรับออกซิเจนผ่านผิวหนัง แล้วใช้เลือดลำเลียง",
    "skin_only": "ภาพแสดงการรับออกซิเจนของสัตว์สี่ชนิด ภาพใดรับออกซิเจนผ่านผิวลำตัว โดยไม่มีระบบหมุนเวียนเลือด",
    "gills": "ภาพแสดงการรับออกซิเจนของสัตว์สี่ชนิด ภาพใดรับออกซิเจนที่เหงือก",
    "tubes": "ภาพแสดงการรับออกซิเจนของสัตว์สี่ชนิด ภาพใดส่งออกซิเจนถึงเซลล์โดยตรงด้วยท่อลม",
}


@question_type("biology.posn2561_q93", display_name={"th": "การแลกเปลี่ยนแก๊สของสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหายใจ")
class AnimalsTakingInOxygen(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GAS_PANELS), rng.choice(tuple(GAS_STEMS))
        return _panel(
            93, GAS_STEMS[case], spec, q93.solve(case=case, parts=spec.parts),
            "ดูว่าลูกศรชี้เข้าที่ใด แล้วดูว่าในตัวมีเส้นเลือดหรือไม่",
            "ระบบหายใจ", "ภาพการรับออกซิเจนของสัตว์ A ถึง D")


SAC_STEMS = {
    "bird_sac": "ภาพแสดงระบบหายใจของนกและของคน หมายเลขใดคือถุงลมของนก ซึ่งไม่ใช่ที่แลกเปลี่ยนแก๊ส",
    "bird_lung": "ภาพแสดงระบบหายใจของนกและของคน หมายเลขใดคือที่แลกเปลี่ยนแก๊สของนก",
    "windpipe": "ภาพแสดงระบบหายใจของนกและของคน หมายเลขใดคือทางผ่านของอากาศในคน ซึ่งไม่แลกเปลี่ยนแก๊ส",
    "alveolus": "ภาพแสดงระบบหายใจของนกและของคน หมายเลขใดคือที่แลกเปลี่ยนแก๊สของคน",
}


@question_type("biology.posn2561_q94", display_name={"th": "ถุงลมของนกและของคน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหายใจ")
class BirdAndHumanBreathing(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SAC_PLATES), rng.choice(tuple(SAC_STEMS))
        return _numbered(
            94, SAC_STEMS[case], spec, q94.solve(case=case, parts=spec.parts),
            "ถุงลมของนกอยู่นอกปอด ส่วนถุงลมของคนอยู่ปลายแขนงหลอดลมในปอด",
            "ระบบหายใจ", "ภาพระบบหายใจของนกและคน มีหมายเลข 1 ถึง 4")


LOOP_STEMS = {
    "open": "ภาพแสดงแบบจำลองการลำเลียงในสัตว์สี่แบบ ภาพใดมีเลือดสัมผัสกับเซลล์โดยตรง เช่น ตั๊กแตนและกุ้ง",
    "single": "ภาพแสดงแบบจำลองการลำเลียงในสัตว์สี่แบบ ภาพใดเป็นวงจรปิดที่เลือดผ่านหัวใจครั้งเดียวต่อรอบ",
    "double": "ภาพแสดงแบบจำลองการลำเลียงในสัตว์สี่แบบ ภาพใดเป็นวงจรปิดที่เลือดผ่านหัวใจสองครั้งต่อรอบ",
    "none": "ภาพแสดงแบบจำลองการลำเลียงในสัตว์สี่แบบ ภาพใดไม่มีเลือด แต่ใช้การแพร่จากช่องกลางลำตัว",
}


@question_type("biology.posn2561_q95", display_name={"th": "ระบบหมุนเวียนเลือดแบบเปิดและปิด"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class WaysBloodMoves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LOOP_PANELS), rng.choice(tuple(LOOP_STEMS))
        return _panel(
            95, LOOP_STEMS[case], spec, q95.solve(case=case, parts=spec.parts),
            "ดูว่าปลายหลอดเลือดเปิดออก หรือต่อกันเป็นวง",
            "ระบบหมุนเวียนเลือด", "ภาพการลำเลียงในสัตว์ A ถึง D")


MAKER_STEMS = {
    "never": "ภาพแสดงทารกในครรภ์ช่วงกลางการตั้งครรภ์ หมายเลขใดไม่ได้สร้างเม็ดเลือดแดง",
    "chief": "ภาพแสดงทารกในครรภ์ช่วงกลางการตั้งครรภ์ หมายเลขใดเป็นแหล่งสร้างเม็ดเลือดแดงหลักในช่วงกลาง",
    "life": "ภาพแสดงทารกในครรภ์ช่วงกลางการตั้งครรภ์ หมายเลขใดสร้างเม็ดเลือดแดงต่อไปตลอดชีวิต",
    "helper": "ภาพแสดงทารกในครรภ์ช่วงกลางการตั้งครรภ์ หมายเลขใดคือม้าม ซึ่งช่วยสร้างเม็ดเลือดแดงเพียงระยะหนึ่ง",
}


@question_type("biology.posn2561_q96", display_name={"th": "แหล่งสร้างเม็ดเลือดแดงก่อนเกิด"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class UnbornBloodMakers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MAKER_PLATES), rng.choice(tuple(MAKER_STEMS))
        return _numbered(
            96, MAKER_STEMS[case], spec, q96.solve(case=case, parts=spec.parts),
            "ดูรูปร่างและตำแหน่งของอวัยวะ ไตมีรูปคล้ายเมล็ดถั่ว",
            "ระบบหมุนเวียนเลือด", "ภาพทารกในครรภ์ มีหมายเลข 1 ถึง 4")


FLUID_STEMS = {
    "lymph": "ภาพแสดงของเหลวในร่างกายสี่ชนิดเมื่อขยายดู ภาพใดคือน้ำเหลือง ซึ่งมีโปรตีนน้อยกว่าพลาสมา",
    "plasma": "ภาพแสดงของเหลวในร่างกายสี่ชนิดเมื่อขยายดู ภาพใดคือพลาสมา",
    "blood": "ภาพแสดงของเหลวในร่างกายสี่ชนิดเมื่อขยายดู ภาพใดคือเลือดที่ยังไม่แยกเซลล์ออก",
    "filtrate": "ภาพแสดงของเหลวในร่างกายสี่ชนิดเมื่อขยายดู ภาพใดคือของเหลวที่กรองผ่านโกลเมอรูลัส ซึ่งแทบไม่มีโปรตีน",
}


@question_type("biology.posn2561_q97", display_name={"th": "น้ำเหลืองและพลาสมา"},
               level=LEVEL, subject=SUBJECT, topic="ระบบน้ำเหลือง")
class FluidsOfTheBody(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FLUID_PANELS), rng.choice(tuple(FLUID_STEMS))
        return _panel(
            97, FLUID_STEMS[case], spec, q97.solve(case=case, parts=spec.parts),
            "ดูว่ามีเม็ดเลือดแดงหรือไม่ แล้วเทียบจำนวนโปรตีน",
            "ระบบน้ำเหลือง", "ภาพของเหลวสี่ชนิด A ถึง D")


RH_STEMS = {
    "harmed": "ภาพแสดงเลือดของแม่และของลูกในครรภ์สี่คู่ ภาพใดลูกมีโอกาสเกิดอีริโทรบลาสโทซิสฟีทาลิสสูง",
    "first": "ภาพแสดงเลือดของแม่และของลูกในครรภ์สี่คู่ ภาพใดแม่ Rh− มีลูก Rh+ เป็นคนแรก ลูกจึงมักปลอดภัย",
    "reverse": "ภาพแสดงเลือดของแม่และของลูกในครรภ์สี่คู่ ภาพใดแม่ไม่สร้างแอนติบอดีต่อ Rh เพราะเลือดแม่มีโปรตีน Rh อยู่แล้ว",
    "match": "ภาพแสดงเลือดของแม่และของลูกในครรภ์สี่คู่ ภาพใดทั้งแม่และลูกไม่มีโปรตีน Rh",
}


@question_type("biology.posn2561_q98", display_name={"th": "หมู่เลือด Rh ของแม่และลูก"},
               level=LEVEL, subject=SUBJECT, topic="ระบบภูมิคุ้มกัน")
class MotherAndUnbornChild(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(RH_PANELS), rng.choice(tuple(RH_STEMS))
        return _panel(
            98, RH_STEMS[case], spec, q98.solve(case=case, parts=spec.parts),
            "ดูโปรตีน Rh บนเม็ดเลือดแดงของทั้งสองฝ่าย แล้วดูลำดับลูก",
            "ระบบภูมิคุ้มกัน", "ภาพเลือดแม่และลูกสี่คู่ A ถึง D")


GUT_STEMS = {
    "tube": "ภาพแสดงทางเดินอาหารสีส้มของสัตว์สี่ชนิด ภาพใดมีปากและทวารหนัก แต่ทางเดินอาหารไม่แยกเป็นส่วน ๆ",
    "parts": "ภาพแสดงทางเดินอาหารสีส้มของสัตว์สี่ชนิด ภาพใดแยกเป็นส่วน ๆ เพื่อทำหน้าที่เฉพาะ",
    "branches": "ภาพแสดงทางเดินอาหารสีส้มของสัตว์สี่ชนิด ภาพใดมีช่องเปิดเดียวและแตกแขนง",
    "sac": "ภาพแสดงทางเดินอาหารสีส้มของสัตว์สี่ชนิด ภาพใดเป็นถุงที่มีช่องเปิดเดียว",
}


@question_type("biology.posn2561_q99", display_name={"th": "ทางเดินอาหารของสัตว์ไม่มีกระดูกสันหลัง"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class SimpleGuts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GUT_PANELS), rng.choice(tuple(GUT_STEMS))
        return _panel(
            99, GUT_STEMS[case], spec, q99.solve(case=case, parts=spec.parts),
            "นับช่องเปิด แล้วดูว่าท่อมีส่วนที่พองหรือต่างกันหรือไม่",
            "ระบบย่อยอาหาร", "ภาพทางเดินอาหารของสัตว์ A ถึง D")


MUCUS_STEMS = {
    "steroid": "ภาพแสดงเยื่อบุกระเพาะอาหารของคนสี่คน ภาพใดคือผลของยาสเตอรอยด์ ซึ่งลดการสร้างเมือก",
    "healthy": "ภาพแสดงเยื่อบุกระเพาะอาหารของคนสี่คน ภาพใดคือกระเพาะอาหารปกติ",
    "gastrin": "ภาพแสดงเยื่อบุกระเพาะอาหารของคนสี่คน ภาพใดคือผลของฮอร์โมนแกสตรินที่มากเกินไป",
    "blocker": "ภาพแสดงเยื่อบุกระเพาะอาหารของคนสี่คน ภาพใดคือผลของยาลดการหลั่งกรด",
}


@question_type("biology.posn2561_q100", display_name={"th": "เมือกและกรดในกระเพาะอาหาร"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class StomachLinings(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MUCUS_PANELS), rng.choice(tuple(MUCUS_STEMS))
        return _panel(
            100, MUCUS_STEMS[case], spec, q100.solve(case=case, parts=spec.parts),
            "เทียบความหนาของชั้นเมือกก่อน แล้วเทียบจำนวนกรด",
            "ระบบย่อยอาหาร", "ภาพเยื่อบุกระเพาะอาหาร A ถึง D")
