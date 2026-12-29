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
from otk.sets._support.pairing_diagrams import (
    COUPLE_PANELS, FEATHER_PANELS, TALLY_PANELS, TESTCROSS_PANELS,
)
from otk.sets._support.upkeep_diagrams import (
    CLOT_PANELS, DRIVE_PANELS, FOOD_PANELS, REACTION_PANELS, SENSOR_PLATES, SPLIT_PANELS,
)
from otk.sets._support.corolla_diagrams import (
    CORD_PANELS, FATE_PLATES, FLOWER_PLAN_PANELS, SAC_PLATES, TRUNK_PLATES,
)
from otk.sets._support.ripen_diagrams import (
    GUARD_PANELS, LEAF_PANELS, NIGHT_PANELS, PEAK_PANELS, TURN_PANELS,
)
from otk.sets._support.fringe_diagrams import (
    FUNGUS_PANELS, MOULD_PANELS, PROKARYOTE_PANELS,
)
from otk.sets._support.wiring_diagrams import (
    ANSWER_PANELS, BRAIN_PLATES, EAR_PLATES, EFFECT_PANELS, RETINA_PANELS, SPIKE_PANELS, TASTE_PLATES,
)
from otk.sets._support.menagerie_diagrams import (
    GROUP_PANELS, LAYER_PANELS, PLANT_PANELS, WASTE_PANELS,
)
from otk.sets._support.recipe_diagrams import (
    COPYING_PLATES, DUCT_PANELS, SKIN_PANELS, SODIUM_PLATES, STRAND_PLATES, TOOL_PANELS,
)
from otk.sets._support.amplify_diagrams import (
    BALANCE_PANELS, CATCH_PANELS, CELL_PANELS, COLOUR_PLATES, ELECTRON_PLATES, STAGE_PLATES,
)
from otk.sets._support.strata_diagrams import (
    PIPE_PANELS, ROOT_PLATES, SLICE_PLATES, STEM_PLATES,
)
from otk.sets._support.hatch_diagrams import (
    COUNT_PANELS, EGG_PANELS, EMBRYO_PANELS, FROG_PANELS, GERM_PLATES, HELP_PANELS, SPERM_PLATES,
)
from otk.sets._support.parch_diagrams import (
    APHID_PLATES, PORE_PANELS, WALL_PLATES,
)
from otk.sets._support.glade_diagrams import (
    CHAIN_PANELS, FEEDER_PANELS, LESSON_PANELS, LOOK_PANELS, MEETING_PANELS, ROCK_PANELS, ROLE_PANELS,
)
from otk.sets._support.ledger_diagrams import (
    HERD_PANELS, OVARY_PLATES, PEA_PANELS,
)
from otk.sets._support.burrow_diagrams import (
    DARWIN_PANELS, FAMILY_PANELS, LITTER_PANELS, POOL_PANELS, RULE_PANELS,
)
from otk.sets._support.offspring_diagrams import (
    GRID_PANELS, PRIME_PANELS, RATIO_PANELS, SHARE_PANELS, TILE_PANELS,
)
from otk.sets._support.envoy_diagrams import (
    FAULT_PANELS, FORMULA_PANELS, GROWTH_PANELS, SIGNAL_PANELS, TRIGGER_PANELS,
)
from otk.sets._support.wingbeat_diagrams import (
    EVENT_PANELS, ISOLATION_PANELS, LENGTH_PANELS, MOVER_PANELS, STROKE_PANELS,
)
from otk.sheets.posn2565_biology import (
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


TALLY_STEMS = {
    "influenced": "ภาพแสดงแมลงหวี่รุ่น F₂ ของสี่ลักษณะ แถวบนคือตัวผู้ แถวล่างคือตัวเมีย ลักษณะสีดำเกิดจากแอลลีลเดียว ภาพใดคือลักษณะที่สีดำเด่นในตัวผู้ แต่ด้อยในตัวเมีย",
    "plain": "ภาพแสดงแมลงหวี่รุ่น F₂ ของสี่ลักษณะ แถวบนคือตัวผู้ แถวล่างคือตัวเมีย ลักษณะสีดำเกิดจากแอลลีลเดียว ภาพใดคือลักษณะเด่นสมบูรณ์บนออโตโซม ที่เพศไม่มีผล",
    "x": "ภาพแสดงแมลงหวี่รุ่น F₂ ของสี่ลักษณะ แถวบนคือตัวผู้ แถวล่างคือตัวเมีย ลักษณะสีดำเกิดจากแอลลีลเดียว ภาพใดคือลักษณะเด่นบนโครโมโซม X เมื่อแม่รุ่น F₁ เป็นเฮเทอโรไซกัส และพ่อมีแอลลีลเด่น",
    "limited": "ภาพแสดงแมลงหวี่รุ่น F₂ ของสี่ลักษณะ แถวบนคือตัวผู้ แถวล่างคือตัวเมีย ลักษณะสีดำเกิดจากแอลลีลเดียว ภาพใดคือลักษณะที่สีดำแสดงออกได้เฉพาะตัวผู้",
}


@question_type("biology.posn2565_q11", display_name={"th": "ลักษณะที่เพศมีผลต่อการแสดงออก"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class FlyTallies(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TALLY_PANELS), rng.choice(tuple(TALLY_STEMS))
        return _panel(
            11, TALLY_STEMS[case], spec, q11.solve(case=case, parts=spec.parts),
            "เทียบอัตราส่วนสีดำต่อสีเหลืองของสองเพศ",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ภาพแมลงหวี่รุ่น F2 ของสี่ลักษณะ A ถึง D")


TESTCROSS_STEMS = {
    "linked": "กราฟแสดงจำนวนลูกแต่ละแบบจากการผสมทดสอบสี่กรณี (AaBb กับ aabb) ภาพใดแสดงยีนบนโครโมโซมเดียวกัน ที่ A อยู่คู่กับ B และมีครอสซิงโอเวอร์บ้าง",
    "apart": "กราฟแสดงจำนวนลูกแต่ละแบบจากการผสมทดสอบสี่กรณี (AaBb กับ aabb) ภาพใดแสดงยีนที่แยกกันอย่างอิสระ",
    "whole": "กราฟแสดงจำนวนลูกแต่ละแบบจากการผสมทดสอบสี่กรณี (AaBb กับ aabb) ภาพใดแสดงยีนที่อยู่ชิดกันจนไม่เกิดครอสซิงโอเวอร์",
    "other": "กราฟแสดงจำนวนลูกแต่ละแบบจากการผสมทดสอบสี่กรณี (AaBb กับ aabb) ภาพใดแสดงยีนบนโครโมโซมเดียวกัน ที่ A อยู่คู่กับ b",
}


@question_type("biology.posn2565_q12", display_name={"th": "การผสมทดสอบกับยีนที่อยู่บนโครโมโซมเดียวกัน"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class TestcrossBars(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TESTCROSS_PANELS), rng.choice(tuple(TESTCROSS_STEMS))
        return _panel(
            12, TESTCROSS_STEMS[case], spec, q12.solve(case=case, parts=spec.parts),
            "ลูกที่พบมากคือแบบที่ได้โครโมโซมเดิมของพ่อหรือแม่",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "กราฟแท่งจำนวนลูกสี่กรณี A ถึง D")


COUPLE_STEMS = {
    "three": "ภาพแสดงพ่อแม่แมลงหวี่สี่คู่และโครโมโซมเพศ แอลลีลขาสั้นเป็นแอลลีลเด่นบนโครโมโซม X คู่ใดให้ลูกขาสั้นต่อขายาวเป็น 3:1",
    "half": "ภาพแสดงพ่อแม่แมลงหวี่สี่คู่และโครโมโซมเพศ แอลลีลขาสั้นเป็นแอลลีลเด่นบนโครโมโซม X คู่ใดให้ลูกขาสั้นครึ่งหนึ่งทั้งในตัวผู้และตัวเมีย",
    "split": "ภาพแสดงพ่อแม่แมลงหวี่สี่คู่และโครโมโซมเพศ แอลลีลขาสั้นเป็นแอลลีลเด่นบนโครโมโซม X คู่ใดให้ลูกตัวเมียขาสั้นทั้งหมด และลูกตัวผู้ขายาวทั้งหมด",
    "all": "ภาพแสดงพ่อแม่แมลงหวี่สี่คู่และโครโมโซมเพศ แอลลีลขาสั้นเป็นแอลลีลเด่นบนโครโมโซม X คู่ใดให้ลูกขาสั้นทั้งหมด",
}


@question_type("biology.posn2565_q13", display_name={"th": "ยีนเด่นบนโครโมโซม X ของแมลงหวี่"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class ShortLegCouples(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(COUPLE_PANELS), rng.choice(tuple(COUPLE_STEMS))
        return _panel(
            13, COUPLE_STEMS[case], spec, q13.solve(case=case, parts=spec.parts),
            "ลูกตัวผู้ได้ X จากแม่เท่านั้น ลูกตัวเมียได้ X จากทั้งพ่อและแม่",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ภาพโครโมโซมเพศของพ่อแม่แมลงหวี่สี่คู่ A ถึง D")


FEATHER_STEMS = {
    "cocks": "ภาพแสดงความยาวขนของไก่ตัวผู้ (บน) และตัวเมีย (ล่าง) ตามจีโนไทป์ในสี่รูปแบบ ภาพใดขนยาวเป็นลักษณะที่แสดงออกเฉพาะเพศผู้",
    "swing": "ภาพแสดงความยาวขนของไก่ตัวผู้ (บน) และตัวเมีย (ล่าง) ตามจีโนไทป์ในสี่รูปแบบ ภาพใดขนยาวเป็นลักษณะที่เพศมีอิทธิพล",
    "hidden": "ภาพแสดงความยาวขนของไก่ตัวผู้ (บน) และตัวเมีย (ล่าง) ตามจีโนไทป์ในสี่รูปแบบ ภาพใดขนยาวเป็นลักษณะด้อยในทั้งสองเพศ",
    "strong": "ภาพแสดงความยาวขนของไก่ตัวผู้ (บน) และตัวเมีย (ล่าง) ตามจีโนไทป์ในสี่รูปแบบ ภาพใดขนยาวเป็นลักษณะเด่นในทั้งสองเพศ",
}


@question_type("biology.posn2565_q14", display_name={"th": "ลักษณะที่แสดงออกเฉพาะเพศ"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class ChickenFeathers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FEATHER_PANELS), rng.choice(tuple(FEATHER_STEMS))
        return _panel(
            14, FEATHER_STEMS[case], spec, q14.solve(case=case, parts=spec.parts),
            "เทียบไก่ตัวผู้กับตัวเมียที่มีจีโนไทป์เดียวกัน โดยเริ่มจาก Hh",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ภาพไก่ตัวผู้และตัวเมียสามจีโนไทป์ในสี่รูปแบบ A ถึง D")


FOOD_STEMS = {
    "rice": "ภาพแสดงผลการทดสอบอาหารสี่ชนิดด้วยไอโอดีน ไบยูเร็ต และการถูกับกระดาษ ภาพใดเป็นอาหารที่ถูกย่อยด้วยอะไมเลสจากตับอ่อน",
    "egg": "ภาพแสดงผลการทดสอบอาหารสี่ชนิดด้วยไอโอดีน ไบยูเร็ต และการถูกับกระดาษ ภาพใดเป็นอาหารที่เริ่มถูกย่อยด้วยเพปซินในกระเพาะอาหาร",
    "oil": "ภาพแสดงผลการทดสอบอาหารสี่ชนิดด้วยไอโอดีน ไบยูเร็ต และการถูกับกระดาษ ภาพใดเป็นอาหารที่ถูกย่อยด้วยลิเพส",
    "none": "ภาพแสดงผลการทดสอบอาหารสี่ชนิดด้วยไอโอดีน ไบยูเร็ต และการถูกับกระดาษ ภาพใดไม่พบแป้ง โปรตีน และไขมัน",
}


@question_type("biology.posn2565_q15", display_name={"th": "การทดสอบสารอาหาร"},
               level=LEVEL, subject=SUBJECT, topic="สารอินทรีย์ในสิ่งมีชีวิต")
class FoodTestTubes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FOOD_PANELS), rng.choice(tuple(FOOD_STEMS))
        return _panel(
            15, FOOD_STEMS[case], spec, q15.solve(case=case, parts=spec.parts),
            "ไอโอดีนทดสอบแป้ง ไบยูเร็ตทดสอบโปรตีน รอยโปร่งแสงทดสอบไขมัน",
            "สารอินทรีย์ในสิ่งมีชีวิต", "ภาพผลการทดสอบอาหารสี่ชนิด A ถึง D")


SPLIT_STEMS = {
    "cane": "ภาพแสดงอวัยวะสี่แห่ง และปฏิกิริยาที่เอนไซม์จากอวัยวะนั้นเร่ง ภาพใดย่อยซูโครส ซึ่งเป็นน้ำตาลส่วนใหญ่ในน้ำอ้อย",
    "chew": "ภาพแสดงอวัยวะสี่แห่ง และปฏิกิริยาที่เอนไซม์จากอวัยวะนั้นเร่ง ภาพใดย่อยแป้งเป็นแห่งแรก",
    "acid": "ภาพแสดงอวัยวะสี่แห่ง และปฏิกิริยาที่เอนไซม์จากอวัยวะนั้นเร่ง ภาพใดย่อยโปรตีน",
    "juice": "ภาพแสดงอวัยวะสี่แห่ง และปฏิกิริยาที่เอนไซม์จากอวัยวะนั้นเร่ง ภาพใดหลั่งเอนไซม์ผ่านท่อ เข้าสู่ลำไส้เล็กเพื่อย่อยแป้ง",
}


@question_type("biology.posn2565_q16", display_name={"th": "แหล่งของเอนไซม์ย่อยอาหาร"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class SugarSplitters(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SPLIT_PANELS), rng.choice(tuple(SPLIT_STEMS))
        return _panel(
            16, SPLIT_STEMS[case], spec, q16.solve(case=case, parts=spec.parts),
            "ซูโครสประกอบด้วยน้ำตาลสองหน่วยที่ต่างกัน",
            "ระบบย่อยอาหาร", "ภาพอวัยวะและการย่อยสี่ภาพ A ถึง D")


REACTION_STEMS = {
    "digest": "ภาพแสดงปฏิกิริยาเคมีสี่แบบ ภาพใดคือปฏิกิริยาที่เกิดในการย่อยอาหารทางเคมี",
    "build": "ภาพแสดงปฏิกิริยาเคมีสี่แบบ ภาพใดคือปฏิกิริยาที่เชื่อมหน่วยย่อยเป็นพอลิเมอร์",
    "burn": "ภาพแสดงปฏิกิริยาเคมีสี่แบบ ภาพใดคือการเผาไหม้",
    "redox": "ภาพแสดงปฏิกิริยาเคมีสี่แบบ ภาพใดคือปฏิกิริยารีดักชัน-ออกซิเดชัน ที่แสดงการให้และรับอิเล็กตรอน",
}


@question_type("biology.posn2565_q17", display_name={"th": "ปฏิกิริยาในการย่อยอาหาร"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class ReactionKinds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(REACTION_PANELS), rng.choice(tuple(REACTION_STEMS))
        return _panel(
            17, REACTION_STEMS[case], spec, q17.solve(case=case, parts=spec.parts),
            "ดูว่าน้ำเข้าไปหรือออกมา และพันธะถูกสลายหรือสร้าง",
            "ระบบย่อยอาหาร", "ภาพปฏิกิริยาเคมีสี่แบบ A ถึง D")


SENSOR_STEMS = {
    "acid": "ภาพแสดงส่วนของร่างกาย ที่เกี่ยวข้องกับการควบคุมการหายใจ หมายเลขใดคือเมดัลลาออบลองกาตา ซึ่งเพิ่มอัตราการหายใจ เมื่อน้ำเลี้ยงสมองและไขสันหลังเป็นกรดมากขึ้น",
    "artery": "ภาพแสดงส่วนของร่างกาย ที่เกี่ยวข้องกับการควบคุมการหายใจ หมายเลขใดคือตัวรับที่หลอดเลือดแดงบริเวณคอ ซึ่งไวต่อออกซิเจนที่ลดลง",
    "rhythm": "ภาพแสดงส่วนของร่างกาย ที่เกี่ยวข้องกับการควบคุมการหายใจ หมายเลขใดคือพอนส์ ซึ่งช่วยปรับจังหวะการหายใจ",
    "muscle": "ภาพแสดงส่วนของร่างกาย ที่เกี่ยวข้องกับการควบคุมการหายใจ หมายเลขใดคือกล้ามเนื้อที่หดตัวแล้วทำให้อากาศเข้าปอด",
}


@question_type("biology.posn2565_q18", display_name={"th": "การควบคุมการหายใจ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหายใจ")
class BreathSensors(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SENSOR_PLATES), rng.choice(tuple(SENSOR_STEMS))
        return _numbered(
            18, SENSOR_STEMS[case], spec, q18.solve(case=case, parts=spec.parts),
            "เมดัลลาออบลองกาตาอยู่ล่างสุดของก้านสมอง ต่อกับไขสันหลัง",
            "ระบบหายใจ", "ภาพศีรษะและทรวงอก มีหมายเลข 1 ถึง 4")


CLOT_STEMS = {
    "stick": "ภาพแสดงหลอดเลือดที่ฉีกขาดในสี่ขั้นตอน ภาพใดแสดงเกล็ดเลือดมาเกาะปิดแผล ก่อนมีเส้นใยไฟบริน",
    "squeeze": "ภาพแสดงหลอดเลือดที่ฉีกขาดในสี่ขั้นตอน ภาพใดเกิดขึ้นเป็นขั้นแรกสุดหลังหลอดเลือดฉีกขาด",
    "mesh": "ภาพแสดงหลอดเลือดที่ฉีกขาดในสี่ขั้นตอน ภาพใดเกิดหลังจากไฟบริโนเจนถูกเปลี่ยนเป็นไฟบริน",
    "heal": "ภาพแสดงหลอดเลือดที่ฉีกขาดในสี่ขั้นตอน ภาพใดเกิดขึ้นเป็นขั้นสุดท้าย",
}


@question_type("biology.posn2565_q19", display_name={"th": "ลำดับการห้ามเลือด"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class ClotSteps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CLOT_PANELS), rng.choice(tuple(CLOT_STEMS))
        return _panel(
            19, CLOT_STEMS[case], spec, q19.solve(case=case, parts=spec.parts),
            "หลอดเลือดหดตัว เกล็ดเลือดเกาะ เส้นใยสานทับ แล้วจึงซ่อมแซม",
            "ระบบหมุนเวียนเลือด", "ภาพหลอดเลือดที่ฉีกขาดสี่ขั้นตอน A ถึง D")


DRIVE_STEMS = {
    "loss": "ภาพแสดงหัวใจ หลอดเลือดแดงเล็กตัดขวาง และกราฟการเต้นของหัวใจในสี่สถานการณ์ ภาพใดคือการตอบสนองต่อการเสียเลือด เมื่อประสาทซิมพาเทติกกระตุ้นทั้งหัวใจและหลอดเลือด",
    "run": "ภาพแสดงหัวใจ หลอดเลือดแดงเล็กตัดขวาง และกราฟการเต้นของหัวใจในสี่สถานการณ์ ภาพใดคือหลอดเลือดที่ไปเลี้ยงกล้ามเนื้อขาขณะวิ่ง",
    "dive": "ภาพแสดงหัวใจ หลอดเลือดแดงเล็กตัดขวาง และกราฟการเต้นของหัวใจในสี่สถานการณ์ ภาพใดคือแมวน้ำขณะดำน้ำ ซึ่งหัวใจเต้นช้าและหลอดเลือดที่ผิวหนังหดตัว",
    "calm": "ภาพแสดงหัวใจ หลอดเลือดแดงเล็กตัดขวาง และกราฟการเต้นของหัวใจในสี่สถานการณ์ ภาพใดคือสภาวะพัก ซึ่งหลอดเลือดคลายตัว",
}


@question_type("biology.posn2565_q20", display_name={"th": "การตอบสนองเมื่อเสียเลือด"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class HeartAndVessel(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DRIVE_PANELS), rng.choice(tuple(DRIVE_STEMS))
        return _panel(
            20, DRIVE_STEMS[case], spec, q20.solve(case=case, parts=spec.parts),
            "อ่านความถี่ของกราฟ แล้วดูขนาดรูของหลอดเลือด",
            "ระบบหมุนเวียนเลือด", "ภาพหัวใจ หลอดเลือด และกราฟการเต้นสี่ภาพ A ถึง D")


GUARD_STEMS = {
    "variety": "ภาพแสดงการป้องกันร่างกายจากเชื้อโรคสี่แบบ ภาพใดแสดงความหลากหลายสูงของตัวรับแอนติเจน ในภูมิคุ้มกันแบบจำเพาะ",
    "again": "ภาพแสดงการป้องกันร่างกายจากเชื้อโรคสี่แบบ ภาพใดแสดงผลของเซลล์ความจำ",
    "eat": "ภาพแสดงการป้องกันร่างกายจากเชื้อโรคสี่แบบ ภาพใดแสดงแมโครฟาจกำจัดเชื้อโรคหลายชนิด โดยไม่จำเพาะ",
    "wall": "ภาพแสดงการป้องกันร่างกายจากเชื้อโรคสี่แบบ ภาพใดแสดงด่านแรกที่กันเชื้อโรคไม่ให้เข้าสู่ร่างกาย",
}


@question_type("biology.posn2565_q21", display_name={"th": "ภูมิคุ้มกันแบบจำเพาะและไม่จำเพาะ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบภูมิคุ้มกัน")
class GuardKinds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GUARD_PANELS), rng.choice(tuple(GUARD_STEMS))
        return _panel(
            21, GUARD_STEMS[case], spec, q21.solve(case=case, parts=spec.parts),
            "ภูมิคุ้มกันแบบจำเพาะมีตัวรับหลายแบบ และมีเซลล์ความจำ",
            "ระบบภูมิคุ้มกัน", "ภาพการป้องกันร่างกายสี่แบบ A ถึง D")


NIGHT_STEMS = {
    "flower": "ภาพแสดงช่วงสว่างและช่วงมืดใน 1 วันของสี่การทดลอง พืชวันสั้นชนิดนี้ต้องการช่วงมืดต่อเนื่องอย่างน้อย 12 ชั่วโมงจึงออกดอก ภาพใดทำให้พืชออกดอก",
    "flash": "ภาพแสดงช่วงสว่างและช่วงมืดใน 1 วันของสี่การทดลอง พืชวันสั้นชนิดนี้ต้องการช่วงมืดต่อเนื่องอย่างน้อย 12 ชั่วโมงจึงออกดอก ภาพใดมีช่วงมืดรวมกันเกิน 12 ชั่วโมง แต่พืชไม่ออกดอก",
    "single": "ภาพแสดงช่วงสว่างและช่วงมืดใน 1 วันของสี่การทดลอง พืชวันสั้นชนิดนี้ต้องการช่วงมืดต่อเนื่องอย่างน้อย 12 ชั่วโมงจึงออกดอก ภาพใดมีช่วงมืดเพียงช่วงเดียว และสั้นเกินไป",
    "cover": "ภาพแสดงช่วงสว่างและช่วงมืดใน 1 วันของสี่การทดลอง พืชวันสั้นชนิดนี้ต้องการช่วงมืดต่อเนื่องอย่างน้อย 12 ชั่วโมงจึงออกดอก ภาพใดมีการคลุมพืชให้มืดในช่วงกลางวัน แต่พืชยังไม่ออกดอก",
}


@question_type("biology.posn2565_q22", display_name={"th": "ช่วงมืดวิกฤตกับการออกดอก"},
               level=LEVEL, subject=SUBJECT, topic="การตอบสนองของพืช")
class NightBreaks(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(NIGHT_PANELS), rng.choice(tuple(NIGHT_STEMS))
        return _panel(
            22, NIGHT_STEMS[case], spec, q22.solve(case=case, parts=spec.parts),
            "ดูความยาวของช่วงมืดที่ต่อเนื่องกัน ไม่ใช่ผลรวม",
            "การตอบสนองของพืช", "ภาพช่วงสว่างและมืดของสี่การทดลอง A ถึง D")


TURN_STEMS = {
    "dry": "ภาพแสดงการตอบสนองของพืชสี่แบบ จุดแดงคือออกซิน จุดม่วงคืออะไมโลพลาสต์ ภาพใดแสดงรากที่มีอะไมโลพลาสต์ลดลง และเจริญเข้าหาความชื้น",
    "gravity": "ภาพแสดงการตอบสนองของพืชสี่แบบ จุดแดงคือออกซิน จุดม่วงคืออะไมโลพลาสต์ ภาพใดแสดงการเจริญเข้าหาแรงโน้มถ่วงของราก",
    "light": "ภาพแสดงการตอบสนองของพืชสี่แบบ จุดแดงคือออกซิน จุดม่วงคืออะไมโลพลาสต์ ภาพใดแสดงออกซินสะสมด้านที่ไม่ได้รับแสง ทำให้ด้านนั้นยืดยาวกว่า",
    "touch": "ภาพแสดงการตอบสนองของพืชสี่แบบ จุดแดงคือออกซิน จุดม่วงคืออะไมโลพลาสต์ ภาพใดแสดงขนรับสัมผัสที่อยู่ด้านในของใบกาบหอยแครง",
}


@question_type("biology.posn2565_q23", display_name={"th": "การตอบสนองของพืชต่อสิ่งเร้า"},
               level=LEVEL, subject=SUBJECT, topic="การตอบสนองของพืช")
class GrowingToward(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TURN_PANELS), rng.choice(tuple(TURN_STEMS))
        return _panel(
            23, TURN_STEMS[case], spec, q23.solve(case=case, parts=spec.parts),
            "ดูว่าพืชโค้งเข้าหาสิ่งใด และดูจุดสีในภาพ",
            "การตอบสนองของพืช", "ภาพการตอบสนองของพืชสี่แบบ A ถึง D")


FLOWER_PLAN_STEMS = {
    "threes": "ภาพแสดงแผนภาพดอกสี่ชนิดเมื่อมองจากด้านบน ภาพใดเป็นดอกของพืชใบเลี้ยงเดี่ยว กลุ่มเดียวกับลิลี",
    "incomplete": "ภาพแสดงแผนภาพดอกสี่ชนิดเมื่อมองจากด้านบน ภาพใดเป็นดอกไม่ครบส่วน แต่เป็นดอกสมบูรณ์เพศ",
    "whole": "ภาพแสดงแผนภาพดอกสี่ชนิดเมื่อมองจากด้านบน ภาพใดเป็นดอกครบส่วนของพืชใบเลี้ยงคู่",
    "barren": "ภาพแสดงแผนภาพดอกสี่ชนิดเมื่อมองจากด้านบน ภาพใดเป็นดอกที่ไม่สามารถเจริญเป็นผล",
}


@question_type("biology.posn2565_q24", display_name={"th": "สูตรดอกและแผนภาพดอก"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class FloralDiagrams(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FLOWER_PLAN_PANELS), rng.choice(tuple(FLOWER_PLAN_STEMS))
        return _panel(
            24, FLOWER_PLAN_STEMS[case], spec, q24.solve(case=case, parts=spec.parts),
            "นับแต่ละวงจากนอกเข้าใน แล้วดูว่าเป็นจำนวนเท่าของ 3 หรือ 5",
            "การสืบพันธุ์ของพืชดอก", "แผนภาพดอกสี่ชนิด A ถึง D")


LEAF_STEMS = {
    "switched": "ภาพแสดงใบพืชสี่กรณี ปริมาณไซโทไคนินหลังให้ความร้อน 4 ชั่วโมง และใบเดิมหลัง 12 สัปดาห์ ภาพใดคือใบที่ได้รับยีนสร้างไซโทไคนิน และถูกกระตุ้นด้วยความร้อน",
    "leaky": "ภาพแสดงใบพืชสี่กรณี ปริมาณไซโทไคนินหลังให้ความร้อน 4 ชั่วโมง และใบเดิมหลัง 12 สัปดาห์ ภาพใดคือใบที่ได้รับยีนสร้างไซโทไคนิน แต่ไม่ได้รับความร้อน",
    "heat_only": "ภาพแสดงใบพืชสี่กรณี ปริมาณไซโทไคนินหลังให้ความร้อน 4 ชั่วโมง และใบเดิมหลัง 12 สัปดาห์ ภาพใดคือใบที่ได้รับความร้อน แต่ไม่ได้รับยีน",
    "control": "ภาพแสดงใบพืชสี่กรณี ปริมาณไซโทไคนินหลังให้ความร้อน 4 ชั่วโมง และใบเดิมหลัง 12 สัปดาห์ ภาพใดคือชุดควบคุมที่ไม่ได้รับทั้งยีนและความร้อน",
}


@question_type("biology.posn2565_q25", display_name={"th": "ไซโทไคนินกับการแก่ของใบ"},
               level=LEVEL, subject=SUBJECT, topic="การตอบสนองของพืช")
class CytokininLeaves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LEAF_PANELS), rng.choice(tuple(LEAF_STEMS))
        return _panel(
            25, LEAF_STEMS[case], spec, q25.solve(case=case, parts=spec.parts),
            "ไซโทไคนินชะลอการแก่ของใบ ใบที่ได้รับยีนจึงยังเขียว",
            "การตอบสนองของพืช", "ภาพใบพืชและกราฟไซโทไคนินสี่กรณี A ถึง D")


TRUNK_STEMS = {
    "old": "ภาพแสดงภาคตัดขวางของลำต้นไม้ยืนต้น หมายเลขใดคือแก่นไม้ ซึ่งหยุดลำเลียงน้ำแล้ว",
    "young": "ภาพแสดงภาคตัดขวางของลำต้นไม้ยืนต้น หมายเลขใดคือกระพี้ ซึ่งยังลำเลียงน้ำและแร่ธาตุ",
    "divide": "ภาพแสดงภาคตัดขวางของลำต้นไม้ยืนต้น หมายเลขใดคือ vascular cambium",
    "cover": "ภาพแสดงภาคตัดขวางของลำต้นไม้ยืนต้น หมายเลขใดคือเปลือกไม้",
}


@question_type("biology.posn2565_q26", display_name={"th": "เนื้อเยื่อของลำต้นไม้ยืนต้น"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของพืช")
class TrunkSlice(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TRUNK_PLATES), rng.choice(tuple(TRUNK_STEMS))
        return _numbered(
            26, TRUNK_STEMS[case], spec, q26.solve(case=case, parts=spec.parts),
            "แก่นไม้อยู่กลางลำต้นและมีสีเข้ม กระพี้อยู่ถัดออกมา",
            "โครงสร้างของพืช", "ภาพตัดขวางลำต้น มีหมายเลข 1 ถึง 4")


PEAK_STEMS = {
    "banana": "กราฟแสดงอัตราการหายใจและเอทิลีน ของผลไม้หลังเก็บเกี่ยวสี่ชุด ภาพใดคือกล้วยที่ปล่อยให้สุกเอง โดยหายใจสูงสุดประมาณวันที่ 9",
    "grape": "กราฟแสดงอัตราการหายใจและเอทิลีน ของผลไม้หลังเก็บเกี่ยวสี่ชุด ภาพใดคือองุ่น ซึ่งไม่สุกต่อหลังเก็บเกี่ยว",
    "slow": "กราฟแสดงอัตราการหายใจและเอทิลีน ของผลไม้หลังเก็บเกี่ยวสี่ชุด ภาพใดคือกล้วยที่เก็บไว้กับสารยับยั้งเอทิลีน จึงสุกช้า",
    "fast": "กราฟแสดงอัตราการหายใจและเอทิลีน ของผลไม้หลังเก็บเกี่ยวสี่ชุด ภาพใดคือกล้วยที่บ่มด้วยแก๊สเอทิลีนตั้งแต่วันแรก",
}


@question_type("biology.posn2565_q27", display_name={"th": "การสุกของผลไม้"},
               level=LEVEL, subject=SUBJECT, topic="การตอบสนองของพืช")
class RipeningCurves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PEAK_PANELS), rng.choice(tuple(PEAK_STEMS))
        return _panel(
            27, PEAK_STEMS[case], spec, q27.solve(case=case, parts=spec.parts),
            "หาวันที่เส้นสีน้ำเงินสูงที่สุด ถ้าไม่มีจุดสูงสุด ผลจะไม่สุกต่อ",
            "การตอบสนองของพืช", "กราฟการหายใจและเอทิลีนของผลไม้สี่ชุด A ถึง D")


SAC_STEMS = {
    "egg": "ภาพแสดงถุงเอ็มบริโอในออวุลของพืชดอก รูไมโครไพล์อยู่ด้านล่าง หมายเลขใดคือเซลล์ไข่",
    "helper": "ภาพแสดงถุงเอ็มบริโอในออวุลของพืชดอก รูไมโครไพล์อยู่ด้านล่าง หมายเลขใดคือซินเนอร์จิด ซึ่งอยู่ข้างเซลล์ไข่",
    "middle": "ภาพแสดงถุงเอ็มบริโอในออวุลของพืชดอก รูไมโครไพล์อยู่ด้านล่าง หมายเลขใดคือเซลล์กลาง ซึ่งมีโพลาร์นิวคลีไอ 2 นิวเคลียส",
    "far": "ภาพแสดงถุงเอ็มบริโอในออวุลของพืชดอก รูไมโครไพล์อยู่ด้านล่าง หมายเลขใดคือแอนติโพดัล",
}


@question_type("biology.posn2565_q28", display_name={"th": "เซลล์ในถุงเอ็มบริโอ"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class EmbryoSacCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SAC_PLATES), rng.choice(tuple(SAC_STEMS))
        return _numbered(
            28, SAC_STEMS[case], spec, q28.solve(case=case, parts=spec.parts),
            "เซลล์ไข่และซินเนอร์จิดอยู่ใกล้ไมโครไพล์ แอนติโพดัลอยู่ด้านตรงข้าม",
            "การสืบพันธุ์ของพืชดอก", "ภาพถุงเอ็มบริโอ มีหมายเลข 1 ถึง 4")


FATE_STEMS = {
    "fruit": "ภาพแสดงรังไข่ที่ผ่าตามยาว (ซ้าย) และผลที่เจริญมาจากรังไข่นี้ (ขวา) หมายเลขใดเจริญเป็น pericarp",
    "coat": "ภาพแสดงรังไข่ที่ผ่าตามยาว (ซ้าย) และผลที่เจริญมาจากรังไข่นี้ (ขวา) หมายเลขใดเจริญเป็นเปลือกหุ้มเมล็ด",
    "baby": "ภาพแสดงรังไข่ที่ผ่าตามยาว (ซ้าย) และผลที่เจริญมาจากรังไข่นี้ (ขวา) หมายเลขใดเจริญเป็นเอ็มบริโอ หลังรวมกับสเปิร์ม",
    "food": "ภาพแสดงรังไข่ที่ผ่าตามยาว (ซ้าย) และผลที่เจริญมาจากรังไข่นี้ (ขวา) หมายเลขใดเจริญเป็นเอนโดสเปิร์ม หลังรวมกับสเปิร์ม",
}


@question_type("biology.posn2565_q29", display_name={"th": "การเปลี่ยนแปลงของรังไข่หลังปฏิสนธิ"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class OvaryFates(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FATE_PLATES), rng.choice(tuple(FATE_STEMS))
        return _numbered(
            29, FATE_STEMS[case], spec, q29.solve(case=case, parts=spec.parts),
            "ไล่จากด้านนอกของรังไข่เข้าไปหาเซลล์ไข่",
            "การสืบพันธุ์ของพืชดอก", "ภาพรังไข่และผล มีหมายเลข 1 ถึง 4")


CORD_STEMS = {
    "belly": "ภาพแสดงตำแหน่งระบบประสาท (สีเหลือง) ของสัตว์สี่ชนิด ภาพใดมีเส้นประสาทขนาดใหญ่อยู่ด้านท้อง",
    "back": "ภาพแสดงตำแหน่งระบบประสาท (สีเหลือง) ของสัตว์สี่ชนิด ภาพใดมีไขสันหลังอยู่ด้านหลังของลำตัว",
    "ring": "ภาพแสดงตำแหน่งระบบประสาท (สีเหลือง) ของสัตว์สี่ชนิด ภาพใดมีวงแหวนประสาท และเส้นประสาทแยกไปตามแขน",
    "one": "ภาพแสดงตำแหน่งระบบประสาท (สีเหลือง) ของสัตว์สี่ชนิด ภาพใดคือเพรียงหัวหอมระยะตัวเต็มวัย ซึ่งไม่มีเส้นประสาทยาวตามลำตัว",
}


@question_type("biology.posn2565_q30", display_name={"th": "ตำแหน่งเส้นประสาทขนาดใหญ่ของสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class CordPlaces(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CORD_PANELS), rng.choice(tuple(CORD_STEMS))
        return _panel(
            30, CORD_STEMS[case], spec, q30.solve(case=case, parts=spec.parts),
            "ดูว่าเส้นสีเหลืองอยู่เหนือหรือใต้ทางเดินอาหาร",
            "ระบบประสาท", "ภาพระบบประสาทของสัตว์สี่ชนิด A ถึง D")


SPIKE_STEMS = {
    "puffer": "กราฟแสดงความต่างศักย์ที่เยื่อหุ้มเซลล์ประสาทสี่กรณี (มิลลิโวลต์) ลูกศรคือจุดเริ่มกระตุ้น ภาพใดเกิดเมื่อช่องโซเดียมถูกปิดกั้นด้วยเทโทรโดท็อกซิน",
    "plain": "กราฟแสดงความต่างศักย์ที่เยื่อหุ้มเซลล์ประสาทสี่กรณี (มิลลิโวลต์) ลูกศรคือจุดเริ่มกระตุ้น ภาพใดคือศักยะงานปกติ 1 ครั้ง",
    "potassium": "กราฟแสดงความต่างศักย์ที่เยื่อหุ้มเซลล์ประสาทสี่กรณี (มิลลิโวลต์) ลูกศรคือจุดเริ่มกระตุ้น ภาพใดเกิดเมื่อช่องโพแทสเซียมถูกปิดกั้น จน repolarization ช้าลง",
    "strong": "กราฟแสดงความต่างศักย์ที่เยื่อหุ้มเซลล์ประสาทสี่กรณี (มิลลิโวลต์) ลูกศรคือจุดเริ่มกระตุ้น ภาพใดเกิดเมื่อกระตุ้นแรงและต่อเนื่อง จนเกิดศักยะงานหลายครั้ง",
}


@question_type("biology.posn2565_q31", display_name={"th": "ผลของสารพิษต่อศักยะงาน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class SpikeTraces(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SPIKE_PANELS), rng.choice(tuple(SPIKE_STEMS))
        return _panel(
            31, SPIKE_STEMS[case], spec, q31.solve(case=case, parts=spec.parts),
            "โซเดียมไหลเข้าทำให้กราฟขึ้น โพแทสเซียมไหลออกทำให้กราฟลง",
            "ระบบประสาท", "กราฟความต่างศักย์ของเซลล์ประสาทสี่กรณี A ถึง D")


BRAIN_STEMS = {
    "stagger": "ภาพแสดงสมองผ่าครึ่งตามแนวกลาง หันหน้าไปทางซ้าย ถ้าผู้ป่วยเดินเซและทรงตัวไม่ได้ สมองหมายเลขใดน่าจะบาดเจ็บ",
    "breath": "ภาพแสดงสมองผ่าครึ่งตามแนวกลาง หันหน้าไปทางซ้าย ถ้าการหายใจและการเต้นของหัวใจผิดปกติ สมองหมายเลขใดน่าจะบาดเจ็บ",
    "words": "ภาพแสดงสมองผ่าครึ่งตามแนวกลาง หันหน้าไปทางซ้าย ถ้าผู้ป่วยจำไม่ได้และคิดคำพูดไม่ออก สมองหมายเลขใดน่าจะบาดเจ็บ",
    "heat": "ภาพแสดงสมองผ่าครึ่งตามแนวกลาง หันหน้าไปทางซ้าย ถ้าร่างกายควบคุมอุณหภูมิไม่ได้ สมองหมายเลขใดน่าจะบาดเจ็บ",
}


@question_type("biology.posn2565_q32", display_name={"th": "สมองส่วนต่าง ๆ กับอาการ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class BrainInjuries(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BRAIN_PLATES), rng.choice(tuple(BRAIN_STEMS))
        return _numbered(
            32, BRAIN_STEMS[case], spec, q32.solve(case=case, parts=spec.parts),
            "สมองน้อย (cerebellum) อยู่ด้านหลัง ใต้สมองส่วนใหญ่",
            "ระบบประสาท", "ภาพสมองผ่าครึ่ง มีหมายเลข 1 ถึง 4")


ANSWER_STEMS = {
    "direct": "ภาพแสดงเส้นทางประสาทของการตอบสนองสี่แบบ จุดสีเหลืองคือตำแหน่งของเซลล์ประสาทที่ส่งต่อคำสั่ง ภาพใดคือรีเฟล็กซ์ที่ไขสันหลังควบคุม โดยไม่มีเซลล์ประสาทประสานงานคั่น",
    "relay": "ภาพแสดงเส้นทางประสาทของการตอบสนองสี่แบบ จุดสีเหลืองคือตำแหน่งของเซลล์ประสาทที่ส่งต่อคำสั่ง ภาพใดคือรีเฟล็กซ์ที่มีเซลล์ประสาทประสานงาน (สีเขียว) ในไขสันหลัง",
    "willed": "ภาพแสดงเส้นทางประสาทของการตอบสนองสี่แบบ จุดสีเหลืองคือตำแหน่งของเซลล์ประสาทที่ส่งต่อคำสั่ง ภาพใดไม่ใช่รีเฟล็กซ์ แต่สั่งการจากเซรีบรัม",
    "light": "ภาพแสดงเส้นทางประสาทของการตอบสนองสี่แบบ จุดสีเหลืองคือตำแหน่งของเซลล์ประสาทที่ส่งต่อคำสั่ง ภาพใดคือรีเฟล็กซ์ที่ก้านสมองควบคุม",
}


@question_type("biology.posn2565_q33", display_name={"th": "ศูนย์ควบคุมรีเฟล็กซ์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class QuickAnswers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ANSWER_PANELS), rng.choice(tuple(ANSWER_STEMS))
        return _panel(
            33, ANSWER_STEMS[case], spec, q33.solve(case=case, parts=spec.parts),
            "ดูว่าจุดสีเหลืองอยู่ที่ไขสันหลังหรือสมอง",
            "ระบบประสาท", "ภาพเส้นทางประสาทของการตอบสนองสี่แบบ A ถึง D")


EFFECT_STEMS = {
    "alarm": "ภาพแสดงผลของระบบประสาทอัตโนวัติต่ออวัยวะสี่แห่ง ภาพใดเป็นผลของระบบประสาทซิมพาเทติก",
    "eye": "ภาพแสดงผลของระบบประสาทอัตโนวัติต่ออวัยวะสี่แห่ง ภาพใดเป็นผลของพาราซิมพาเทติกเมื่ออยู่ในที่สว่าง",
    "slow": "ภาพแสดงผลของระบบประสาทอัตโนวัติต่ออวัยวะสี่แห่ง ภาพใดเป็นผลของพาราซิมพาเทติก ต่ออัตราการเต้นของหัวใจ",
    "meal": "ภาพแสดงผลของระบบประสาทอัตโนวัติต่ออวัยวะสี่แห่ง ภาพใดเป็นผลของพาราซิมพาเทติกหลังกินอาหารไขมันสูง",
}


@question_type("biology.posn2565_q34", display_name={"th": "ผลของระบบประสาทอัตโนวัติ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class NerveEffects(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EFFECT_PANELS), rng.choice(tuple(EFFECT_STEMS))
        return _panel(
            34, EFFECT_STEMS[case], spec, q34.solve(case=case, parts=spec.parts),
            "ซิมพาเทติกเตรียมร่างกายให้สู้หรือหนี พาราซิมพาเทติกทำงานเมื่อพักและย่อยอาหาร",
            "ระบบประสาท", "ภาพผลของระบบประสาทอัตโนวัติสี่ภาพ A ถึง D")


TASTE_STEMS = {
    "seven": "ภาพแสดงเส้นทางการรับรสจากลิ้นไปยังสมอง หมายเลขใดคือเส้นประสาทสมองคู่ที่ 7 ซึ่งรับรสจากส่วนหน้าของลิ้น",
    "nine": "ภาพแสดงเส้นทางการรับรสจากลิ้นไปยังสมอง หมายเลขใดคือเส้นประสาทสมองคู่ที่ 9 ซึ่งรับรสจากโคนลิ้น",
    "bud": "ภาพแสดงเส้นทางการรับรสจากลิ้นไปยังสมอง หมายเลขใดคือตุ่มรับรส ซึ่งมีเซลล์รับรสหลายชนิดอยู่รวมกัน",
    "centre": "ภาพแสดงเส้นทางการรับรสจากลิ้นไปยังสมอง หมายเลขใดคือศูนย์รับรสในเซรีบรัม",
}


@question_type("biology.posn2565_q35", display_name={"th": "เส้นทางการรับรส"},
               level=LEVEL, subject=SUBJECT, topic="อวัยวะรับความรู้สึก")
class TasteRoute(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TASTE_PLATES), rng.choice(tuple(TASTE_STEMS))
        return _numbered(
            35, TASTE_STEMS[case], spec, q35.solve(case=case, parts=spec.parts),
            "ดูว่าเส้นประสาทเริ่มจากส่วนหน้าหรือโคนของลิ้น",
            "อวัยวะรับความรู้สึก", "ภาพลิ้น ตุ่มรับรส และสมอง มีหมายเลข 1 ถึง 4")


EAR_STEMS = {
    "next": "ภาพแสดงโครงสร้างของหู เมื่อเยื่อแก้วหูฉีกขาด หมายเลขใดได้รับแรงสั่นสะเทือนลดลงเป็นอันดับแรก",
    "torn": "ภาพแสดงโครงสร้างของหู หมายเลขใดคือเยื่อแก้วหู",
    "hair": "ภาพแสดงโครงสร้างของหู หมายเลขใดมีเซลล์ขนที่เปลี่ยนการสั่นเป็นกระแสประสาท",
    "turn": "ภาพแสดงโครงสร้างของหู หมายเลขใดเกี่ยวข้องกับการทรงตัว ไม่ใช่การได้ยิน",
}


@question_type("biology.posn2565_q36", display_name={"th": "โครงสร้างของหูกับการได้ยิน"},
               level=LEVEL, subject=SUBJECT, topic="อวัยวะรับความรู้สึก")
class EarFaults(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EAR_PLATES), rng.choice(tuple(EAR_STEMS))
        return _numbered(
            36, EAR_STEMS[case], spec, q36.solve(case=case, parts=spec.parts),
            "เสียงผ่านรูหู เยื่อแก้วหู กระดูกหู แล้วจึงถึงคอเคลีย",
            "อวัยวะรับความรู้สึก", "ภาพโครงสร้างของหู มีหมายเลข 1 ถึง 4")


RETINA_STEMS = {
    "sharp": "ภาพแสดงบริเวณต่าง ๆ ของเรตินา ภาพใดคือโฟเวีย",
    "blind": "ภาพแสดงบริเวณต่าง ๆ ของเรตินา ภาพใดคือจุดบอด ซึ่งเป็นทางออกของเส้นประสาทสมองคู่ที่ 2",
    "dim": "ภาพแสดงบริเวณต่าง ๆ ของเรตินา ภาพใดรับแสงสลัวได้ดีที่สุด",
    "mixed": "ภาพแสดงบริเวณต่าง ๆ ของเรตินา ภาพใดมีเซลล์รูปกรวยและเซลล์รูปแท่งจำนวนใกล้เคียงกัน",
}


@question_type("biology.posn2565_q37", display_name={"th": "เซลล์รูปกรวยและเซลล์รูปแท่งในเรตินา"},
               level=LEVEL, subject=SUBJECT, topic="อวัยวะรับความรู้สึก")
class RetinaPatches(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(RETINA_PANELS), rng.choice(tuple(RETINA_STEMS))
        return _panel(
            37, RETINA_STEMS[case], spec, q37.solve(case=case, parts=spec.parts),
            "เซลล์รูปกรวยเห็นสีและรายละเอียด เซลล์รูปแท่งไวต่อแสงสลัว",
            "อวัยวะรับความรู้สึก", "ภาพบริเวณของเรตินาสี่ภาพ A ถึง D")


PROKARYOTE_STEMS = {
    "tetanus": "ภาพแสดงโพรแคริโอตสี่กลุ่ม ภาพใดคือสกุล Clostridium ซึ่งสร้างเอนโดสปอร์และทำให้เกิดโรคบาดทะยัก",
    "bare": "ภาพแสดงโพรแคริโอตสี่กลุ่ม ภาพใดคือไมโคพลาสมา ซึ่งเป็นแบคทีเรียที่ไม่มีผนังเซลล์",
    "coil": "ภาพแสดงโพรแคริโอตสี่กลุ่ม ภาพใดคือแบคทีเรียที่ทำให้เกิดโรคฉี่หนู",
    "hot": "ภาพแสดงโพรแคริโอตสี่กลุ่ม ภาพใดคืออาร์เคีย ซึ่งไม่มี peptidoglycan ในผนังเซลล์",
}


@question_type("biology.posn2565_q38", display_name={"th": "ความหลากหลายของโพรแคริโอต"},
               level=LEVEL, subject=SUBJECT, topic="อาณาจักรมอเนอรา")
class MicrobePortraits(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PROKARYOTE_PANELS), rng.choice(tuple(PROKARYOTE_STEMS))
        return _panel(
            38, PROKARYOTE_STEMS[case], spec, q38.solve(case=case, parts=spec.parts),
            "ดูรูปร่างของเซลล์ และแหล่งที่อยู่",
            "อาณาจักรมอเนอรา", "ภาพโพรแคริโอตสี่กลุ่ม A ถึง D")


MOULD_STEMS = {
    "eat": "ภาพแสดงโพรทิสต์ที่คล้ายราสี่ภาพ ภาพใดแสดงราเมือกกินแบคทีเรียโดยเอนโดไซโทซิส",
    "sheet": "ภาพแสดงโพรทิสต์ที่คล้ายราสี่ภาพ ภาพใดคือระยะพลาสโมเดียมของราเมือก",
    "spores": "ภาพแสดงโพรทิสต์ที่คล้ายราสี่ภาพ ภาพใดคือระยะที่ราเมือกสร้างสปอร์",
    "water": "ภาพแสดงโพรทิสต์ที่คล้ายราสี่ภาพ ภาพใดคือราน้ำ",
}


@question_type("biology.posn2565_q39", display_name={"th": "ราเมือกและราน้ำ"},
               level=LEVEL, subject=SUBJECT, topic="อาณาจักรโพรทิสตา")
class MouldLookalikes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MOULD_PANELS), rng.choice(tuple(MOULD_STEMS))
        return _panel(
            39, MOULD_STEMS[case], spec, q39.solve(case=case, parts=spec.parts),
            "ราเมือกกินเหยื่อทั้งตัว ราน้ำเป็นเส้นใยที่ปล่อยเอนไซม์แล้วดูดซึม",
            "อาณาจักรโพรทิสตา", "ภาพโพรทิสต์ที่คล้ายราสี่ภาพ A ถึง D")


FUNGUS_STEMS = {
    "root": "ภาพแสดงการดำรงชีวิตและการสืบพันธุ์ของฟังไจสี่กลุ่ม ภาพใดคือไมคอร์ไรซา",
    "frog": "ภาพแสดงการดำรงชีวิตและการสืบพันธุ์ของฟังไจสี่กลุ่ม ภาพใดคือเชื้อกลุ่มไคทริด ที่ทำให้สัตว์สะเทินน้ำสะเทินบกเป็นโรค",
    "club": "ภาพแสดงการดำรงชีวิตและการสืบพันธุ์ของฟังไจสี่กลุ่ม ภาพใดแสดงการสร้างเบสิดิโอสปอร์ เช่น เห็ดฟาง",
    "sac": "ภาพแสดงการดำรงชีวิตและการสืบพันธุ์ของฟังไจสี่กลุ่ม ภาพใดแสดงการสร้างแอสโคสปอร์",
}


@question_type("biology.posn2565_q40", display_name={"th": "การดำรงชีวิตของฟังไจ"},
               level=LEVEL, subject=SUBJECT, topic="อาณาจักรฟังไจ")
class FungusLives(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FUNGUS_PANELS), rng.choice(tuple(FUNGUS_STEMS))
        return _panel(
            40, FUNGUS_STEMS[case], spec, q40.solve(case=case, parts=spec.parts),
            "เบสิดิโอสปอร์อยู่บนปลายเซลล์รูปกระบอง แอสโคสปอร์อยู่ในถุง",
            "อาณาจักรฟังไจ", "ภาพฟังไจสี่กลุ่ม A ถึง D")


PLANT_STEMS = {
    "fern": "ภาพแสดงพืชมีท่อลำเลียงสี่กลุ่ม ภาพใดคือเฟิน ซึ่งมีอับสปอร์อยู่ใต้ใบ",
    "horsetail": "ภาพแสดงพืชมีท่อลำเลียงสี่กลุ่ม ภาพใดคือหญ้าถอดปล้อง ซึ่งเป็นมอนิโลไฟต์ที่สร้างสโตรบิลัส",
    "cycad": "ภาพแสดงพืชมีท่อลำเลียงสี่กลุ่ม ภาพใดคือปรง ซึ่งสร้างโคนเพศผู้และโคนเพศเมียแยกต้นกัน",
    "flower": "ภาพแสดงพืชมีท่อลำเลียงสี่กลุ่ม ภาพใดคือพืชดอก ซึ่งมีเมล็ดอยู่ภายในผล",
}


@question_type("biology.posn2565_q41", display_name={"th": "กลุ่มของพืชมีท่อลำเลียง"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class FourPlantLines(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PLANT_PANELS), rng.choice(tuple(PLANT_STEMS))
        return _panel(
            41, PLANT_STEMS[case], spec, q41.solve(case=case, parts=spec.parts),
            "ดูว่าสร้างสปอร์ โคน หรือผล",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพพืชมีท่อลำเลียงสี่กลุ่ม A ถึง D")


GROUP_STEMS = {
    "foot": "ภาพแสดงสัตว์สี่ไฟลัม ภาพใดมีเท้า แมนเทิล และตัวอ่อนแบบโทรโคฟอร์",
    "smooth": "ภาพแสดงสัตว์สี่ไฟลัม ภาพใดคือหนอนตัวกลม ซึ่งลำตัวไม่เป็นปล้อง",
    "sting": "ภาพแสดงสัตว์สี่ไฟลัม ภาพใดมีเซลล์ที่มีเข็มพิษ (nematocyst)",
    "tube": "ภาพแสดงสัตว์สี่ไฟลัม ภาพใดมีโครงร่างแข็งภายใน และเคลื่อนที่ด้วยทิวบ์ฟีต",
}


@question_type("biology.posn2565_q42", display_name={"th": "ลักษณะสำคัญของไฟลัมสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class PhylumMarks(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GROUP_PANELS), rng.choice(tuple(GROUP_STEMS))
        return _panel(
            42, GROUP_STEMS[case], spec, q42.solve(case=case, parts=spec.parts),
            "หาเท้า ปล้อง หนวด หรือทิวบ์ฟีตในภาพ",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพสัตว์สี่ไฟลัม A ถึง D")


LAYER_STEMS = {
    "hair": "ภาพแสดงสัตว์มีกระดูกสันหลังสี่กลุ่มกับไข่ของมัน ภาพใดแสดงว่าสัตว์ที่มีขนไม่ได้ออกลูกเป็นตัวทุกชนิด",
    "feather": "ภาพแสดงสัตว์มีกระดูกสันหลังสี่กลุ่มกับไข่ของมัน ภาพใดคือสัตว์เลือดอุ่นที่มีกระดูกบางเป็นโพรง",
    "sand": "ภาพแสดงสัตว์มีกระดูกสันหลังสี่กลุ่มกับไข่ของมัน ภาพใดคือสัตว์เลือดเย็นที่มีเกล็ดและวางไข่บนบก",
    "water": "ภาพแสดงสัตว์มีกระดูกสันหลังสี่กลุ่มกับไข่ของมัน ภาพใดคือสัตว์ที่หายใจทางผิวหนังได้ และตัวอ่อนอยู่ในน้ำ",
}


@question_type("biology.posn2565_q43", display_name={"th": "การวางไข่ของสัตว์มีกระดูกสันหลัง"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class WhoLaysWhere(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LAYER_PANELS), rng.choice(tuple(LAYER_STEMS))
        return _panel(
            43, LAYER_STEMS[case], spec, q43.solve(case=case, parts=spec.parts),
            "ดูสิ่งที่ปกคลุมร่างกายและที่วางไข่",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพสัตว์มีกระดูกสันหลังสี่กลุ่มกับไข่ A ถึง D")


WASTE_STEMS = {
    "cheap": "ภาพแสดงของเสียไนโตรเจนของสัตว์สี่ชนิด จำนวนหยดน้ำสีเข้มคือน้ำที่เสียไปเมื่อขับไนโตรเจนเท่ากัน ภาพใดขับของเสียในรูปที่ใช้พลังงานสร้างน้อยที่สุด",
    "dry": "ภาพแสดงของเสียไนโตรเจนของสัตว์สี่ชนิด จำนวนหยดน้ำสีเข้มคือน้ำที่เสียไปเมื่อขับไนโตรเจนเท่ากัน ภาพใดเสียน้ำน้อยที่สุด",
    "desert": "ภาพแสดงของเสียไนโตรเจนของสัตว์สี่ชนิด จำนวนหยดน้ำสีเข้มคือน้ำที่เสียไปเมื่อขับไนโตรเจนเท่ากัน ภาพใดขับยูเรีย โดยมีห่วงเฮนเลยาวมากช่วยสงวนน้ำ",
    "middle": "ภาพแสดงของเสียไนโตรเจนของสัตว์สี่ชนิด จำนวนหยดน้ำสีเข้มคือน้ำที่เสียไปเมื่อขับไนโตรเจนเท่ากัน ภาพใดขับยูเรีย และเสียน้ำมากกว่าหนูทะเลทราย",
}


@question_type("biology.posn2565_q44", display_name={"th": "ของเสียไนโตรเจนกับการเสียน้ำ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบขับถ่าย")
class WasteAndWater(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WASTE_PANELS), rng.choice(tuple(WASTE_STEMS))
        return _panel(
            44, WASTE_STEMS[case], spec, q44.solve(case=case, parts=spec.parts),
            "แอมโมเนียต้องใช้น้ำมาก กรดยูริกแทบไม่ใช้น้ำ",
            "ระบบขับถ่าย", "ภาพสัตว์สี่ชนิดกับของเสียไนโตรเจน A ถึง D")


SKIN_STEMS = {
    "hot": "ภาพแสดงผิวหนังสี่ภาวะ (หลอดเลือดสีแดง ต่อมเหงื่อสีฟ้า) ภาพใดคือการตอบสนองปกติเมื่ออุณหภูมิร่างกายเพิ่มขึ้น",
    "cold": "ภาพแสดงผิวหนังสี่ภาวะ (หลอดเลือดสีแดง ต่อมเหงื่อสีฟ้า) ภาพใดคือการตอบสนองปกติเมื่ออากาศหนาว",
    "blocked": "ภาพแสดงผิวหนังสี่ภาวะ (หลอดเลือดสีแดง ต่อมเหงื่อสีฟ้า) ภาพใดหลอดเลือดขยายตัว แต่ต่อมเหงื่อไม่ทำงาน",
    "fright": "ภาพแสดงผิวหนังสี่ภาวะ (หลอดเลือดสีแดง ต่อมเหงื่อสีฟ้า) ภาพใดคือคนตกใจมาก ผิวซีดแต่มีเหงื่อออก",
}


@question_type("biology.posn2565_q45", display_name={"th": "ผิวหนังกับการควบคุมอุณหภูมิ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class HeatAndSkin(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SKIN_PANELS), rng.choice(tuple(SKIN_STEMS))
        return _panel(
            45, SKIN_STEMS[case], spec, q45.solve(case=case, parts=spec.parts),
            "หลอดเลือดกว้างพาความร้อนมาที่ผิว เหงื่อระเหยพาความร้อนออกไป",
            "ระบบประสาท", "ภาพผิวหนังสี่ภาวะ A ถึง D")


DUCT_STEMS = {
    "strong": "ภาพแสดงท่อรวมของไตสี่กรณี จุดสีม่วงคือเกลือในเนื้อไต ภาพใดทำให้ปัสสาวะเข้มข้นที่สุด",
    "no_hormone": "ภาพแสดงท่อรวมของไตสี่กรณี จุดสีม่วงคือเกลือในเนื้อไต ภาพใดเนื้อไตชั้นในเค็ม แต่ร่างกายขาดฮอร์โมน ADH",
    "washed": "ภาพแสดงท่อรวมของไตสี่กรณี จุดสีม่วงคือเกลือในเนื้อไต ภาพใดมีฮอร์โมน ADH แต่เนื้อไตไม่มีความเข้มข้นต่างกันตามความลึก",
    "none": "ภาพแสดงท่อรวมของไตสี่กรณี จุดสีม่วงคือเกลือในเนื้อไต ภาพใดไม่มีทั้งฮอร์โมน ADH และความเข้มข้นต่างกันตามความลึก",
}


@question_type("biology.posn2565_q46", display_name={"th": "การทำปัสสาวะให้เข้มข้น"},
               level=LEVEL, subject=SUBJECT, topic="ระบบขับถ่าย")
class DuctGradients(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DUCT_PANELS), rng.choice(tuple(DUCT_STEMS))
        return _panel(
            46, DUCT_STEMS[case], spec, q46.solve(case=case, parts=spec.parts),
            "น้ำออกจากท่อรวมได้เมื่อช่องน้ำเปิด และเนื้อไตรอบ ๆ เค็มกว่า",
            "ระบบขับถ่าย", "ภาพท่อรวมของไตสี่กรณี A ถึง D")


SODIUM_STEMS = {
    "most": "ภาพแสดงหน่วยไต ความหนาของลูกศรคือปริมาณโซเดียมที่ดูดกลับ หมายเลขใดดูดกลับโซเดียมมากที่สุด",
    "least": "ภาพแสดงหน่วยไต ความหนาของลูกศรคือปริมาณโซเดียมที่ดูดกลับ หมายเลขใดดูดกลับโซเดียมน้อยที่สุด แต่ปรับได้ตามฮอร์โมน",
    "second": "ภาพแสดงหน่วยไต ความหนาของลูกศรคือปริมาณโซเดียมที่ดูดกลับ หมายเลขใดคือห่วงเฮนเล (หลอดไตรูปตัวยู)",
    "third": "ภาพแสดงหน่วยไต ความหนาของลูกศรคือปริมาณโซเดียมที่ดูดกลับ หมายเลขใดคือหลอดไตส่วนปลาย",
}


@question_type("biology.posn2565_q47", display_name={"th": "การดูดกลับโซเดียมในหน่วยไต"},
               level=LEVEL, subject=SUBJECT, topic="ระบบขับถ่าย")
class SodiumShares(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SODIUM_PLATES), rng.choice(tuple(SODIUM_STEMS))
        return _numbered(
            47, SODIUM_STEMS[case], spec, q47.solve(case=case, parts=spec.parts),
            "เทียบความหนาของลูกศรสีม่วงที่ออกจากแต่ละส่วน",
            "ระบบขับถ่าย", "ภาพหน่วยไต มีหมายเลข 1 ถึง 4")


COPYING_STEMS = {
    "enzyme": "ภาพแสดงการถอดรหัสในนิวเคลียสของเซลล์ยีสต์ หมายเลขใดคือ RNA polymerase ซึ่งเริ่มงานได้โดยไม่ต้องใช้ไพรเมอร์",
    "new": "ภาพแสดงการถอดรหัสในนิวเคลียสของเซลล์ยีสต์ หมายเลขใดคืออาร์เอ็นเอที่กำลังสร้าง",
    "read": "ภาพแสดงการถอดรหัสในนิวเคลียสของเซลล์ยีสต์ หมายเลขใดคือดีเอ็นเอสายแม่แบบ",
    "same": "ภาพแสดงการถอดรหัสในนิวเคลียสของเซลล์ยีสต์ หมายเลขใดคือดีเอ็นเอสายที่มีลำดับเบสเหมือนอาร์เอ็นเอ ยกเว้น T กับ U",
}


@question_type("biology.posn2565_q48", display_name={"th": "การถอดรหัสในเซลล์ยีสต์"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์โปรตีน")
class CopyingDna(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(COPYING_PLATES), rng.choice(tuple(COPYING_STEMS))
        return _numbered(
            48, COPYING_STEMS[case], spec, q48.solve(case=case, parts=spec.parts),
            "สายแม่แบบคือสายที่จับคู่เบสกับอาร์เอ็นเอ",
            "การสังเคราะห์โปรตีน", "ภาพการถอดรหัส มีหมายเลข 1 ถึง 4")


STRAND_STEMS = {
    "two": "ภาพแสดงดีเอ็นเอสายเซนส์สี่สาย เริ่มแปลรหัสจากเบสตัวแรก และหยุดที่ TAA TAG หรือ TGA สายหมายเลขใดแปลรหัสได้กรดอะมิโน 2 ตัว",
    "three": "ภาพแสดงดีเอ็นเอสายเซนส์สี่สาย เริ่มแปลรหัสจากเบสตัวแรก และหยุดที่ TAA TAG หรือ TGA สายหมายเลขใดแปลรหัสได้กรดอะมิโน 3 ตัว",
    "four": "ภาพแสดงดีเอ็นเอสายเซนส์สี่สาย เริ่มแปลรหัสจากเบสตัวแรก และหยุดที่ TAA TAG หรือ TGA สายหมายเลขใดแปลรหัสได้กรดอะมิโน 4 ตัว",
    "five": "ภาพแสดงดีเอ็นเอสายเซนส์สี่สาย เริ่มแปลรหัสจากเบสตัวแรก และหยุดที่ TAA TAG หรือ TGA สายหมายเลขใดไม่มีรหัสหยุด จึงได้กรดอะมิโน 5 ตัว",
}


@question_type("biology.posn2565_q49", display_name={"th": "จำนวนกรดอะมิโนจากลำดับเบส"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์โปรตีน")
class CodingStrands(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STRAND_PLATES), rng.choice(tuple(STRAND_STEMS))
        return _numbered(
            49, STRAND_STEMS[case], spec, q49.solve(case=case, parts=spec.parts),
            "แบ่งเบสทีละ 3 ตัวจากซ้าย แล้วหารหัสหยุดตัวแรก",
            "การสังเคราะห์โปรตีน", "ดีเอ็นเอสี่สาย หมายเลข 1 ถึง 4")


TOOL_STEMS = {
    "cut": "ภาพแสดงการทำงานของเอนไซม์สี่ชนิดกับดีเอ็นเอ ภาพใดคือเอนไซม์ตัดจำเพาะ (restriction enzyme)",
    "join": "ภาพแสดงการทำงานของเอนไซม์สี่ชนิดกับดีเอ็นเอ ภาพใดคือ DNA ligase ซึ่งเชื่อมชิ้นดีเอ็นเอเข้าด้วยกัน",
    "copy": "ภาพแสดงการทำงานของเอนไซม์สี่ชนิดกับดีเอ็นเอ ภาพใดคือ DNA polymerase ซึ่งต่อสายใหม่จากไพรเมอร์ (สีแดง)",
    "open": "ภาพแสดงการทำงานของเอนไซม์สี่ชนิดกับดีเอ็นเอ ภาพใดคือ helicase ซึ่งแยกดีเอ็นเอสายคู่",
}


@question_type("biology.posn2565_q50", display_name={"th": "เอนไซม์ในพันธุวิศวกรรม"},
               level=LEVEL, subject=SUBJECT, topic="เทคโนโลยีทางดีเอ็นเอ")
class DnaTools(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TOOL_PANELS), rng.choice(tuple(TOOL_STEMS))
        return _panel(
            50, TOOL_STEMS[case], spec, q50.solve(case=case, parts=spec.parts),
            "ตัด เชื่อม สร้าง และแยก เป็นหน้าที่ของเอนไซม์คนละชนิด",
            "เทคโนโลยีทางดีเอ็นเอ", "ภาพการทำงานของเอนไซม์สี่ชนิด A ถึง D")


STAGE_STEMS = {
    "apart": "กราฟแสดงอุณหภูมิของหลอดทดลอง ขณะตรวจเชื้อโควิด-19 ด้วยเทคนิค PCR หมายเลขใดคือขั้นที่ใช้ความร้อน แยกดีเอ็นเอสายคู่แทนเอนไซม์ helicase",
    "bind": "กราฟแสดงอุณหภูมิของหลอดทดลอง ขณะตรวจเชื้อโควิด-19 ด้วยเทคนิค PCR หมายเลขใดคือขั้นที่ไพรเมอร์จับกับสายแม่แบบ",
    "build": "กราฟแสดงอุณหภูมิของหลอดทดลอง ขณะตรวจเชื้อโควิด-19 ด้วยเทคนิค PCR หมายเลขใดคือขั้นที่ DNA polymerase ต่อสายดีเอ็นเอ",
    "virus": "กราฟแสดงอุณหภูมิของหลอดทดลอง ขณะตรวจเชื้อโควิด-19 ด้วยเทคนิค PCR หมายเลขใดคือขั้นที่เปลี่ยนอาร์เอ็นเอของไวรัสเป็นดีเอ็นเอ ซึ่งทำครั้งเดียว",
}


@question_type("biology.posn2565_q51", display_name={"th": "อุณหภูมิกับขั้นตอนของ PCR"},
               level=LEVEL, subject=SUBJECT, topic="เทคโนโลยีทางดีเอ็นเอ")
class PcrTemperatures(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STAGE_PLATES), rng.choice(tuple(STAGE_STEMS))
        return _numbered(
            51, STAGE_STEMS[case], spec, q51.solve(case=case, parts=spec.parts),
            "ร้อนที่สุดเพื่อแยกสาย เย็นลงให้ไพรเมอร์จับ แล้วอุ่นขึ้นให้เอนไซม์ทำงาน",
            "เทคโนโลยีทางดีเอ็นเอ", "กราฟอุณหภูมิของ PCR มีหมายเลข 1 ถึง 4")


CELL_STEMS = {
    "swap": "ภาพแสดงเซลล์สี่ภาพ ภาพใดเกิดครอสซิงโอเวอร์ (crossing over)",
    "body": "ภาพแสดงเซลล์สี่ภาพ ภาพใดคือเซลล์ที่กำลังแบ่งแบบไมโทซิส",
    "no_nucleus": "ภาพแสดงเซลล์สี่ภาพ ภาพใดคือเซลล์ท่อลำเลียงที่มีชีวิต แต่ไม่มีนิวเคลียสเมื่อเจริญเต็มที่",
    "dead": "ภาพแสดงเซลล์สี่ภาพ ภาพใดคือเซลล์ท่อลำเลียงที่ตายแล้วเมื่อเจริญเต็มที่",
}


@question_type("biology.posn2565_q52", display_name={"th": "เซลล์ที่เกิดครอสซิงโอเวอร์"},
               level=LEVEL, subject=SUBJECT, topic="การแบ่งเซลล์แบบไมโอซิส")
class CrossingWhere(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CELL_PANELS), rng.choice(tuple(CELL_STEMS))
        return _panel(
            52, CELL_STEMS[case], spec, q52.solve(case=case, parts=spec.parts),
            "ครอสซิงโอเวอร์เกิดระหว่างโครโมโซมคู่เหมือนในไมโอซิส",
            "การแบ่งเซลล์แบบไมโอซิส", "ภาพเซลล์สี่ภาพ A ถึง D")


ROOT_STEMS = {
    "outside": "ภาพแสดงภาคตัดขวางของรากพืชใบเลี้ยงคู่ หมายเลขใดคือเอนโดเดอร์มิส ซึ่งไม่นับเป็นส่วนของสตีล",
    "branch": "ภาพแสดงภาคตัดขวางของรากพืชใบเลี้ยงคู่ หมายเลขใดคือเพริไซเคิล ซึ่งเป็นชั้นนอกสุดของสตีล",
    "water": "ภาพแสดงภาคตัดขวางของรากพืชใบเลี้ยงคู่ หมายเลขใดคือไซเล็มปฐมภูมิ",
    "food": "ภาพแสดงภาคตัดขวางของรากพืชใบเลี้ยงคู่ หมายเลขใดคือโฟลเอ็มปฐมภูมิ ซึ่งอยู่ระหว่างแฉกของไซเล็ม",
}


@question_type("biology.posn2565_q53", display_name={"th": "สตีลของราก"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อพืช")
class RootCore(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ROOT_PLATES), rng.choice(tuple(ROOT_STEMS))
        return _numbered(
            53, ROOT_STEMS[case], spec, q53.solve(case=case, parts=spec.parts),
            "แถบสีแดงบนผนังเซลล์คือแถบแคสพาเรียนของเอนโดเดอร์มิส",
            "เนื้อเยื่อพืช", "ภาพภาคตัดขวางของราก มีหมายเลข 1 ถึง 4")


STEM_STEMS = {
    "companion": "ภาพแสดงเนื้อเยื่อของลำต้นไม้ยืนต้น เรียงจากใจกลางออกไปด้านนอก หมายเลขใดมีเซลล์คอมพาเนียน ซึ่งพบในเปลือกไม้แต่ไม่พบในเนื้อไม้",
    "middle": "ภาพแสดงเนื้อเยื่อของลำต้นไม้ยืนต้น เรียงจากใจกลางออกไปด้านนอก หมายเลขใดคือพิธ",
    "divide": "ภาพแสดงเนื้อเยื่อของลำต้นไม้ยืนต้น เรียงจากใจกลางออกไปด้านนอก หมายเลขใดแบ่งเซลล์ให้เนื้อไม้ด้านในและโฟลเอ็มด้านนอก",
    "cover": "ภาพแสดงเนื้อเยื่อของลำต้นไม้ยืนต้น เรียงจากใจกลางออกไปด้านนอก หมายเลขใดทำหน้าที่แทนเอพิเดอร์มิสที่หลุดไป",
}


@question_type("biology.posn2565_q54", display_name={"th": "เนื้อเยื่อของลำต้นไม้ยืนต้น"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อพืช")
class StemStrip(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STEM_PLATES), rng.choice(tuple(STEM_STEMS))
        return _numbered(
            54, STEM_STEMS[case], spec, q54.solve(case=case, parts=spec.parts),
            "แคมเบียมคือแนวแบ่งระหว่างเนื้อไม้กับเปลือกไม้",
            "เนื้อเยื่อพืช", "ภาพเนื้อเยื่อของลำต้น มีหมายเลข 1 ถึง 4")


SLICE_STEMS = {
    "pair": "ภาพแสดงภาคตัดขวางของใบ หมายเลขใดคือเซลล์คุม ซึ่งเป็นเซลล์ในชั้นเอพิเดอร์มิสที่มีคลอโรพลาสต์",
    "tall": "ภาพแสดงภาคตัดขวางของใบ หมายเลขใดคือพาลิเซดมีโซฟิลล์",
    "loose": "ภาพแสดงภาคตัดขวางของใบ หมายเลขใดคือสปองจีมีโซฟิลล์",
    "red": "ภาพแสดงภาคตัดขวางของใบ หมายเลขใดติดสีแดงเมื่อย้อมด้วย safranin O",
}


@question_type("biology.posn2565_q55", display_name={"th": "โครงสร้างภายในของใบ"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อพืช")
class LeafSlice(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SLICE_PLATES), rng.choice(tuple(SLICE_STEMS))
        return _numbered(
            55, SLICE_STEMS[case], spec, q55.solve(case=case, parts=spec.parts),
            "safranin O ย้อมผนังเซลล์ที่มีลิกนินเป็นสีแดง",
            "เนื้อเยื่อพืช", "ภาพภาคตัดขวางของใบ มีหมายเลข 1 ถึง 4")


ELECTRON_STEMS = {
    "last": "ภาพแสดงทางเดินของอิเล็กตรอนในปฏิกิริยาแสง หมายเลขใดคือ NADP⁺ ซึ่งเป็นตัวรับอิเล็กตรอนตัวสุดท้าย",
    "giver": "ภาพแสดงทางเดินของอิเล็กตรอนในปฏิกิริยาแสง หมายเลขใดเป็นตัวให้อิเล็กตรอน",
    "two": "ภาพแสดงทางเดินของอิเล็กตรอนในปฏิกิริยาแสง หมายเลขใดคือระบบแสง II",
    "one": "ภาพแสดงทางเดินของอิเล็กตรอนในปฏิกิริยาแสง หมายเลขใดคือระบบแสง I",
}


@question_type("biology.posn2565_q56", display_name={"th": "ตัวรับอิเล็กตรอนในการสังเคราะห์ด้วยแสง"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class ElectronPath(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ELECTRON_PLATES), rng.choice(tuple(ELECTRON_STEMS))
        return _numbered(
            56, ELECTRON_STEMS[case], spec, q56.solve(case=case, parts=spec.parts),
            "ไล่ตามลูกศรสีแดงจากต้นทางไปปลายทาง",
            "การสังเคราะห์ด้วยแสง", "ภาพทางเดินอิเล็กตรอนในปฏิกิริยาแสง มีหมายเลข 1 ถึง 4")


BALANCE_STEMS = {
    "same": "ภาพแสดงอัตราการสังเคราะห์ด้วยแสงกับอัตราการหายใจ และต้นพืชก่อนกับหลัง 1 สัปดาห์ ภาพใดคือพืชที่ไม่เติบโต เพราะสร้างอาหารเท่ากับที่ใช้",
    "more": "ภาพแสดงอัตราการสังเคราะห์ด้วยแสงกับอัตราการหายใจ และต้นพืชก่อนกับหลัง 1 สัปดาห์ ภาพใดคือพืชที่มีอาหารเหลือสำหรับการเติบโต",
    "less": "ภาพแสดงอัตราการสังเคราะห์ด้วยแสงกับอัตราการหายใจ และต้นพืชก่อนกับหลัง 1 สัปดาห์ ภาพใดคือพืชที่ได้รับแสงน้อย จนสร้างอาหารน้อยกว่าที่ใช้",
    "none": "ภาพแสดงอัตราการสังเคราะห์ด้วยแสงกับอัตราการหายใจ และต้นพืชก่อนกับหลัง 1 สัปดาห์ ภาพใดคือพืชที่อยู่ในที่มืดตลอดเวลา",
}


@question_type("biology.posn2565_q57", display_name={"th": "การเติบโตที่จุดชดเชยแสง"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class LightBalance(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BALANCE_PANELS), rng.choice(tuple(BALANCE_STEMS))
        return _panel(
            57, BALANCE_STEMS[case], spec, q57.solve(case=case, parts=spec.parts),
            "เทียบความสูงของแท่งสีเขียวกับสีส้ม",
            "การสังเคราะห์ด้วยแสง", "ภาพสมดุลอาหารของพืชสี่ต้น A ถึง D")


COLOUR_STEMS = {
    "both": "กราฟแสดงการดูดกลืนแสง ของคลอโรฟิลล์เอและไฟโทโครม หมายเลขใดคือแสงที่ทั้งไฟโทโครมแบบ Pr และคลอโรฟิลล์เอดูดกลืนได้ดี",
    "undo": "กราฟแสดงการดูดกลืนแสง ของคลอโรฟิลล์เอและไฟโทโครม หมายเลขใดคือแสงฟาร์เรด ซึ่งเปลี่ยนไฟโทโครมแบบ Pfr กลับเป็น Pr",
    "green": "กราฟแสดงการดูดกลืนแสง ของคลอโรฟิลล์เอและไฟโทโครม หมายเลขใดคือแสงสีเขียว ซึ่งรงควัตถุทั้งสองแทบไม่ดูดกลืน",
    "blue": "กราฟแสดงการดูดกลืนแสง ของคลอโรฟิลล์เอและไฟโทโครม หมายเลขใดคือแสงสีน้ำเงิน ซึ่งพลังงานต่อโฟตอนสูงที่สุดในสี่หมายเลข",
}


@question_type("biology.posn2565_q58", display_name={"th": "สีของแสงกับการตอบสนองของพืช"},
               level=LEVEL, subject=SUBJECT, topic="ฮอร์โมนพืชและการตอบสนอง")
class LightSpectrum(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(COLOUR_PLATES), rng.choice(tuple(COLOUR_STEMS))
        return _numbered(
            58, COLOUR_STEMS[case], spec, q58.solve(case=case, parts=spec.parts),
            "อ่านความยาวคลื่นจากแกนนอน แล้วดูเส้นกราฟที่ตรงกัน",
            "ฮอร์โมนพืชและการตอบสนอง", "กราฟการดูดกลืนแสง มีหมายเลข 1 ถึง 4")


CATCH_STEMS = {
    "pair": "ภาพแสดงการตรึงคาร์บอนไดออกไซด์สี่แบบ ลูกศรวงกลมสีเขียวคือวัฏจักรคัลวิน ภาพใดคือข้าวโพด ซึ่งเป็นพืช C4",
    "single": "ภาพแสดงการตรึงคาร์บอนไดออกไซด์สี่แบบ ลูกศรวงกลมสีเขียวคือวัฏจักรคัลวิน ภาพใดคือข้าวหรือถั่วเหลือง ซึ่งเป็นพืช C3",
    "night": "ภาพแสดงการตรึงคาร์บอนไดออกไซด์สี่แบบ ลูกศรวงกลมสีเขียวคือวัฏจักรคัลวิน ภาพใดคือสับปะรด ซึ่งเป็นพืช CAM",
    "loss": "ภาพแสดงการตรึงคาร์บอนไดออกไซด์สี่แบบ ลูกศรวงกลมสีเขียวคือวัฏจักรคัลวิน ภาพใดคือโฟโทเรสไพเรชัน ซึ่งใช้ออกซิเจนและเสียคาร์บอนไดออกไซด์",
}


@question_type("biology.posn2565_q59", display_name={"th": "การตรึงคาร์บอนของพืช C3 C4 และ CAM"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class CarbonCatchers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CATCH_PANELS), rng.choice(tuple(CATCH_STEMS))
        return _panel(
            59, CATCH_STEMS[case], spec, q59.solve(case=case, parts=spec.parts),
            "นับเซลล์ที่ช่วยกันทำงาน และดูว่ารับแก๊สตอนกลางคืนหรือไม่",
            "การสังเคราะห์ด้วยแสง", "ภาพการตรึงคาร์บอนสี่แบบ A ถึง D")


PIPE_STEMS = {
    "gas": "ภาพแสดงท่อลำเลียงของพืชสี่ภาวะ ภาพใดมีฟองอากาศขวางจนน้ำไหลต่อไม่ได้",
    "round": "ภาพแสดงท่อลำเลียงของพืชสี่ภาวะ ภาพใดน้ำอ้อมฟองอากาศผ่านรูที่ผนังด้านข้าง",
    "sugar": "ภาพแสดงท่อลำเลียงของพืชสี่ภาวะ ภาพใดคือท่อลำเลียงอาหารที่ทำงานปกติ",
    "seal": "ภาพแสดงท่อลำเลียงของพืชสี่ภาวะ ภาพใดคือท่อลำเลียงอาหารที่อุดตัวเองหลังเกิดแผล",
}


@question_type("biology.posn2565_q60", display_name={"th": "ฟองอากาศและการอุดตันของท่อลำเลียง"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class PipeTroubles(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PIPE_PANELS), rng.choice(tuple(PIPE_STEMS))
        return _panel(
            60, PIPE_STEMS[case], spec, q60.solve(case=case, parts=spec.parts),
            "ท่อน้ำอยู่ภายใต้แรงดึง จึงเกิดฟองได้ ท่ออาหารมีความดันเป็นบวก",
            "การลำเลียงของพืช", "ภาพท่อลำเลียงสี่ภาวะ A ถึง D")


PORE_STEMS = {
    "leaving": "ภาพแสดงเซลล์คุมสี่ภาวะ สามเหลี่ยมสีส้มคือกรดแอบไซซิก ภาพใดคือเซลล์คุมที่กำลังเสียโพแทสเซียมและน้ำ เมื่อพืชเริ่มขาดน้ำ",
    "open": "ภาพแสดงเซลล์คุมสี่ภาวะ สามเหลี่ยมสีส้มคือกรดแอบไซซิก ภาพใดคือเซลล์คุมที่กำลังรับโพแทสเซียม และน้ำจนปากใบเปิด",
    "closed": "ภาพแสดงเซลล์คุมสี่ภาวะ สามเหลี่ยมสีส้มคือกรดแอบไซซิก ภาพใดคือปากใบที่ปิดแล้วเพราะขาดน้ำ",
    "mutant": "ภาพแสดงเซลล์คุมสี่ภาวะ สามเหลี่ยมสีส้มคือกรดแอบไซซิก ภาพใดคือพืชกลายพันธุ์ที่ไม่ตอบสนองต่อกรดแอบไซซิก",
}


@question_type("biology.posn2565_q61", display_name={"th": "เซลล์คุมเมื่อพืชขาดน้ำ"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class GuardCellStates(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PORE_PANELS), rng.choice(tuple(PORE_STEMS))
        return _panel(
            61, PORE_STEMS[case], spec, q61.solve(case=case, parts=spec.parts),
            "โพแทสเซียมออกจากเซลล์คุม น้ำออกตาม ปากใบจึงปิด",
            "การลำเลียงของพืช", "ภาพเซลล์คุมสี่ภาวะ A ถึง D")


WALL_STEMS = {
    "band": "ภาพแสดงทางเดินของน้ำจากดินเข้าสู่ไซเล็มของราก หมายเลขใดประกอบด้วยลิกนินและซูเบอริน ซึ่งน้ำผ่านไม่ได้",
    "walls": "ภาพแสดงทางเดินของน้ำจากดินเข้าสู่ไซเล็มของราก หมายเลขใดคือน้ำที่เคลื่อนไปตามผนังเซลล์ (apoplast)",
    "branch": "ภาพแสดงทางเดินของน้ำจากดินเข้าสู่ไซเล็มของราก หมายเลขใดแบ่งเซลล์สร้างรากแขนงได้",
    "hair": "ภาพแสดงทางเดินของน้ำจากดินเข้าสู่ไซเล็มของราก หมายเลขใดคือขนราก",
}


@question_type("biology.posn2565_q62", display_name={"th": "แถบแคสพาเรียนกับทางเดินของน้ำ"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อพืช")
class RootWaterWalls(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WALL_PLATES), rng.choice(tuple(WALL_STEMS))
        return _numbered(
            62, WALL_STEMS[case], spec, q62.solve(case=case, parts=spec.parts),
            "แถบแคสพาเรียนอยู่บนผนังด้านข้างของเอนโดเดอร์มิส",
            "เนื้อเยื่อพืช", "ภาพทางเดินของน้ำในราก มีหมายเลข 1 ถึง 4")


APHID_STEMS = {
    "sap": "ภาพแสดงเพลี้ยใช้ปากเจาะลำต้นพืช หมายเลขใดมีซูโครส กรดอะมิโน และฟอสเฟต",
    "water": "ภาพแสดงเพลี้ยใช้ปากเจาะลำต้นพืช หมายเลขใดลำเลียงน้ำและแร่ธาตุ",
    "honey": "ภาพแสดงเพลี้ยใช้ปากเจาะลำต้นพืช หมายเลขใดคือมูลหวาน ซึ่งเป็นน้ำตาลส่วนเกินที่เพลี้ยขับออก",
    "cover": "ภาพแสดงเพลี้ยใช้ปากเจาะลำต้นพืช หมายเลขใดคือเอพิเดอร์มิส",
}


@question_type("biology.posn2565_q63", display_name={"th": "น้ำเลี้ยงที่เพลี้ยดูดกิน"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class AphidMeal(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(APHID_PLATES), rng.choice(tuple(APHID_STEMS))
        return _numbered(
            63, APHID_STEMS[case], spec, q63.solve(case=case, parts=spec.parts),
            "ดูว่าปลายปากของเพลี้ยหยุดที่ท่อใด",
            "การลำเลียงของพืช", "ภาพเพลี้ยดูดน้ำเลี้ยงจากลำต้น มีหมายเลข 1 ถึง 4")


EGG_STEMS = {
    "second": "ภาพแสดงเซลล์ไข่ของมนุษย์สี่ระยะ ภาพใดเกิดโพลาร์บอดีที่สองแล้ว",
    "ovulated": "ภาพแสดงเซลล์ไข่ของมนุษย์สี่ระยะ ภาพใดคือเซลล์ไข่ระยะที่สองที่ตกจากรังไข่ แต่ยังไม่ได้ปฏิสนธิ",
    "entering": "ภาพแสดงเซลล์ไข่ของมนุษย์สี่ระยะ ภาพใดคือช่วงที่สเปิร์มเพิ่งเข้าเซลล์ไข่ และกระตุ้นให้ไมโอซิส II ดำเนินต่อ",
    "waiting": "ภาพแสดงเซลล์ไข่ของมนุษย์สี่ระยะ ภาพใดคือเซลล์ไข่ระยะแรกที่หยุดอยู่ที่โพรเฟส I",
}


@question_type("biology.posn2565_q64", display_name={"th": "ระยะของเซลล์ไข่และโพลาร์บอดี"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และฮอร์โมน")
class EggStages(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EGG_PANELS), rng.choice(tuple(EGG_STEMS))
        return _panel(
            64, EGG_STEMS[case], spec, q64.solve(case=case, parts=spec.parts),
            "นับโพลาร์บอดีใต้เปลือกหุ้มเซลล์ไข่",
            "การสืบพันธุ์และฮอร์โมน", "ภาพเซลล์ไข่สี่ระยะ A ถึง D")


SPERM_STEMS = {
    "enzymes": "ภาพแสดงโครงสร้างของสเปิร์ม หมายเลขใดปล่อยเอนไซม์ย่อยโซนาเพลลูซิดา และพัฒนามาจากกอลจิบอดี",
    "genes": "ภาพแสดงโครงสร้างของสเปิร์ม หมายเลขใดคือนิวเคลียส",
    "power": "ภาพแสดงโครงสร้างของสเปิร์ม หมายเลขใดสร้างพลังงานให้สเปิร์มเคลื่อนที่",
    "swim": "ภาพแสดงโครงสร้างของสเปิร์ม หมายเลขใดโบกพัดให้สเปิร์มเคลื่อนที่",
}


@question_type("biology.posn2565_q65", display_name={"th": "โครงสร้างของสเปิร์ม"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และฮอร์โมน")
class SpermParts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SPERM_PLATES), rng.choice(tuple(SPERM_STEMS))
        return _numbered(
            65, SPERM_STEMS[case], spec, q65.solve(case=case, parts=spec.parts),
            "ถุงเอนไซม์ครอบอยู่ที่ส่วนหน้าของหัวสเปิร์ม",
            "การสืบพันธุ์และฮอร์โมน", "ภาพโครงสร้างของสเปิร์ม มีหมายเลข 1 ถึง 4")


FROG_STEMS = {
    "change": "ภาพแสดงกบสี่ตัวกับระดับไทรอกซินและยูเรียในของเสีย ภาพใดคือช่วงที่ไทรอกซินสูงสุด และเริ่มเปลี่ยนจากขับแอมโมเนียเป็นยูเรีย",
    "adult": "ภาพแสดงกบสี่ตัวกับระดับไทรอกซินและยูเรียในของเสีย ภาพใดคือกบโตเต็มวัยที่ขับยูเรียเป็นหลัก",
    "young": "ภาพแสดงกบสี่ตัวกับระดับไทรอกซินและยูเรียในของเสีย ภาพใดคือลูกอ๊อดปกติที่ยังขับแอมโมเนีย",
    "removed": "ภาพแสดงกบสี่ตัวกับระดับไทรอกซินและยูเรียในของเสีย ภาพใดคือลูกอ๊อดที่ถูกตัดต่อมไทรอยด์ จึงโตต่อโดยไม่กลายเป็นกบ",
}


@question_type("biology.posn2565_q66", display_name={"th": "ไทรอกซินกับการเปลี่ยนแปลงของกบ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class ThyroxineFrogs(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FROG_PANELS), rng.choice(tuple(FROG_STEMS))
        return _panel(
            66, FROG_STEMS[case], spec, q66.solve(case=case, parts=spec.parts),
            "ดูแท่งสีส้มก่อน แล้วดูว่ามีขาหรือหาง",
            "ระบบต่อมไร้ท่อ", "ภาพกบสี่ตัวกับระดับสาร A ถึง D")


HELP_STEMS = {
    "useless": "ภาพแสดงเทคโนโลยีช่วยการเจริญพันธุ์สี่ภาพ แถบสีแดงคือจุดที่ท่อนำไข่อุดตัน ภาพใดคือวิธีที่ใช้ไม่ได้ผลเมื่อท่อนำไข่อุดตันทั้งสองข้าง",
    "mix": "ภาพแสดงเทคโนโลยีช่วยการเจริญพันธุ์สี่ภาพ แถบสีแดงคือจุดที่ท่อนำไข่อุดตัน ภาพใดคือการปฏิสนธินอกร่างกาย โดยให้สเปิร์มเข้าเซลล์ไข่เอง",
    "inject": "ภาพแสดงเทคโนโลยีช่วยการเจริญพันธุ์สี่ภาพ แถบสีแดงคือจุดที่ท่อนำไข่อุดตัน ภาพใดคือการฉีดสเปิร์มหนึ่งตัวเข้าไปในเซลล์ไข่ (ICSI)",
    "return": "ภาพแสดงเทคโนโลยีช่วยการเจริญพันธุ์สี่ภาพ แถบสีแดงคือจุดที่ท่อนำไข่อุดตัน ภาพใดคือการย้ายเอ็มบริโอเข้าสู่มดลูก",
}


@question_type("biology.posn2565_q67", display_name={"th": "เทคโนโลยีช่วยการเจริญพันธุ์"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และฮอร์โมน")
class WaysToConceive(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(HELP_PANELS), rng.choice(tuple(HELP_STEMS))
        return _panel(
            67, HELP_STEMS[case], spec, q67.solve(case=case, parts=spec.parts),
            "ถ้าท่อนำไข่ตัน สเปิร์มในมดลูกจะไปพบเซลล์ไข่ไม่ได้",
            "การสืบพันธุ์และฮอร์โมน", "ภาพเทคโนโลยีช่วยการเจริญพันธุ์สี่ภาพ A ถึง D")


EMBRYO_STEMS = {
    "two": "ภาพแสดงเอ็มบริโอสัตว์ผ่าครึ่งสี่แบบ ภาพใดคือแกสทรูลาของสัตว์ที่มีเนื้อเยื่อ 2 ชั้น เช่น ไฮดรา",
    "three": "ภาพแสดงเอ็มบริโอสัตว์ผ่าครึ่งสี่แบบ ภาพใดคือแกสทรูลาของสัตว์ที่มีเนื้อเยื่อ 3 ชั้น",
    "hollow": "ภาพแสดงเอ็มบริโอสัตว์ผ่าครึ่งสี่แบบ ภาพใดคือบลาสทูลา ซึ่งเป็นทรงกลมกลวง",
    "solid": "ภาพแสดงเอ็มบริโอสัตว์ผ่าครึ่งสี่แบบ ภาพใดคือมอรูลา ซึ่งเป็นก้อนเซลล์ตัน",
}


@question_type("biology.posn2565_q68", display_name={"th": "ชั้นเนื้อเยื่อของเอ็มบริโอ"},
               level=LEVEL, subject=SUBJECT, topic="การเจริญของเอ็มบริโอ")
class EarlyEmbryos(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EMBRYO_PANELS), rng.choice(tuple(EMBRYO_STEMS))
        return _panel(
            68, EMBRYO_STEMS[case], spec, q68.solve(case=case, parts=spec.parts),
            "นับสีของชั้นเซลล์จากนอกเข้าใน",
            "การเจริญของเอ็มบริโอ", "ภาพเอ็มบริโอสี่แบบ A ถึง D")


GERM_STEMS = {
    "lens": "ภาพแสดงภาคตัดขวางของเอ็มบริโอ สัตว์มีกระดูกสันหลังระยะนิวรูลา หมายเลขใดเจริญเป็นผิวหนังและเลนส์ตา",
    "brain": "ภาพแสดงภาคตัดขวางของเอ็มบริโอ สัตว์มีกระดูกสันหลังระยะนิวรูลา หมายเลขใดเจริญเป็นสมองและไขสันหลัง",
    "muscle": "ภาพแสดงภาคตัดขวางของเอ็มบริโอ สัตว์มีกระดูกสันหลังระยะนิวรูลา หมายเลขใดเจริญเป็นกล้ามเนื้อลายและกระดูกสันหลัง",
    "lining": "ภาพแสดงภาคตัดขวางของเอ็มบริโอ สัตว์มีกระดูกสันหลังระยะนิวรูลา หมายเลขใดเจริญเป็นเยื่อบุทางเดินอาหาร และเยื่อบุกระเพาะปัสสาวะ",
}


@question_type("biology.posn2565_q69", display_name={"th": "อวัยวะที่เจริญจากชั้นเนื้อเยื่อ"},
               level=LEVEL, subject=SUBJECT, topic="การเจริญของเอ็มบริโอ")
class GermLayersSlice(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GERM_PLATES), rng.choice(tuple(GERM_STEMS))
        return _numbered(
            69, GERM_STEMS[case], spec, q69.solve(case=case, parts=spec.parts),
            "เอ็กโทเดิร์มอยู่นอกสุด เอนโดเดิร์มบุท่อทางเดินอาหาร",
            "การเจริญของเอ็มบริโอ", "ภาพภาคตัดขวางของเอ็มบริโอ มีหมายเลข 1 ถึง 4")


COUNT_STEMS = {
    "stopped": "กราฟแสดงจำนวนเซลล์จากอัณฑะของชายสี่คน แยกตามปริมาณดีเอ็นเอ (C) ภาพใดมีเซลล์ที่เข้าไมโอซิสแล้ว แต่ไม่ได้สเปอร์มาทิด",
    "empty": "กราฟแสดงจำนวนเซลล์จากอัณฑะของชายสี่คน แยกตามปริมาณดีเอ็นเอ (C) ภาพใดมีเฉพาะเซลล์ 2C จึงไม่มีเซลล์ที่กำลังสร้างสเปิร์ม",
    "healthy": "กราฟแสดงจำนวนเซลล์จากอัณฑะของชายสี่คน แยกตามปริมาณดีเอ็นเอ (C) ภาพใดมีเซลล์ C มากกว่าเซลล์ 2C หลายเท่า ซึ่งพบในชายปกติ",
    "partly": "กราฟแสดงจำนวนเซลล์จากอัณฑะของชายสี่คน แยกตามปริมาณดีเอ็นเอ (C) ภาพใดยังสร้างสเปิร์มได้ แต่เซลล์ C กับ 2C มีจำนวนใกล้เคียงกัน",
}


@question_type("biology.posn2565_q70", display_name={"th": "ปริมาณดีเอ็นเอของเซลล์ในอัณฑะ"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และฮอร์โมน")
class DnaHistograms(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(COUNT_PANELS), rng.choice(tuple(COUNT_STEMS))
        return _panel(
            70, COUNT_STEMS[case], spec, q70.solve(case=case, parts=spec.parts),
            "สเปอร์มาทิดและสเปิร์มมีดีเอ็นเอ C เซลล์ร่างกายมี 2C สเปอร์มาโทไซต์ระยะแรกมี 4C",
            "การสืบพันธุ์และฮอร์โมน", "กราฟปริมาณดีเอ็นเอสี่กราฟ A ถึง D")


OVARY_STEMS = {
    "body": "ภาพแสดงโครงสร้างภายในรังไข่ หมายเลขใดสร้างโพรเจสเทอโรน และคงอยู่ได้นานขึ้นเมื่อมีฮอร์โมน hCG",
    "scar": "ภาพแสดงโครงสร้างภายในรังไข่ หมายเลขใดคือคอร์ปัสแอลบิแคนส์ ซึ่งเหลืออยู่เมื่อไม่มีการตั้งครรภ์",
    "ripe": "ภาพแสดงโครงสร้างภายในรังไข่ หมายเลขใดคือฟอลลิเคิลที่พร้อมตกไข่",
    "small": "ภาพแสดงโครงสร้างภายในรังไข่ หมายเลขใดคือฟอลลิเคิลระยะแรก",
}


@question_type("biology.posn2565_q71", display_name={"th": "โครงสร้างในรังไข่กับฮอร์โมน"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และฮอร์โมน")
class OvaryTour(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(OVARY_PLATES), rng.choice(tuple(OVARY_STEMS))
        return _numbered(
            71, OVARY_STEMS[case], spec, q71.solve(case=case, parts=spec.parts),
            "ฟอลลิเคิลโตขึ้น ตกไข่ กลายเป็นคอร์ปัสลูเทียม แล้วเหลือเป็นแผลสีขาว",
            "การสืบพันธุ์และฮอร์โมน", "ภาพโครงสร้างภายในรังไข่ มีหมายเลข 1 ถึง 4")


MEETING_STEMS = {
    "free": "ภาพแสดงความสัมพันธ์ระหว่างสัตว์สี่ภาพ ภาพใดไม่ใช่การแก่งแย่ง แต่ฝ่ายหนึ่งได้ประโยชน์โดยอีกฝ่ายไม่เสียประโยชน์",
    "mates": "ภาพแสดงความสัมพันธ์ระหว่างสัตว์สี่ภาพ ภาพใดคือการแก่งแย่งคู่ผสมพันธุ์ภายในสปีชีส์เดียวกัน",
    "food": "ภาพแสดงความสัมพันธ์ระหว่างสัตว์สี่ภาพ ภาพใดคือการแก่งแย่งอาหารระหว่างสัตว์ต่างสปีชีส์",
    "nest": "ภาพแสดงความสัมพันธ์ระหว่างสัตว์สี่ภาพ ภาพใดคือการแก่งแย่งที่ทำรังภายในสปีชีส์เดียวกัน",
}


@question_type("biology.posn2565_q72", display_name={"th": "ความสัมพันธ์ระหว่างสิ่งมีชีวิต"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class WhoMeetsWhom(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MEETING_PANELS), rng.choice(tuple(MEETING_STEMS))
        return _panel(
            72, MEETING_STEMS[case], spec, q72.solve(case=case, parts=spec.parts),
            "ถามว่าทั้งสองฝ่ายต้องการสิ่งเดียวกันหรือไม่",
            "ระบบนิเวศ", "ภาพความสัมพันธ์ระหว่างสัตว์สี่ภาพ A ถึง D")


HERD_STEMS = {
    "one": "ภาพแสดงประชากรกวางบนเกาะสี่แห่งในเวลา 1 ปี ภาพใดมีอัตราการเติบโตของประชากรร้อยละ 1 ต่อปี",
    "three": "ภาพแสดงประชากรกวางบนเกาะสี่แห่งในเวลา 1 ปี ภาพใดมีอัตราการเติบโตของประชากรร้อยละ 3 ต่อปี",
    "zero": "ภาพแสดงประชากรกวางบนเกาะสี่แห่งในเวลา 1 ปี ภาพใดมีจำนวนประชากรคงที่",
    "minus": "ภาพแสดงประชากรกวางบนเกาะสี่แห่งในเวลา 1 ปี ภาพใดมีจำนวนประชากรลดลง",
}


@question_type("biology.posn2565_q73", display_name={"th": "อัตราการเติบโตของประชากร"},
               level=LEVEL, subject=SUBJECT, topic="ประชากร")
class IslandDeer(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(HERD_PANELS), rng.choice(tuple(HERD_STEMS))
        return _panel(
            73, HERD_STEMS[case], spec, q73.solve(case=case, parts=spec.parts),
            "(เกิด − ตาย) ÷ จำนวนเริ่มต้น × 100",
            "ประชากร", "ภาพประชากรกวางสี่เกาะ A ถึง D")


FEEDER_STEMS = {
    "oxygen": "ภาพแสดงการได้อาหารของสิ่งมีชีวิตสี่ชนิด ภาพใดคือผู้ผลิตที่ปล่อยแก๊สออกซิเจน",
    "no_oxygen": "ภาพแสดงการได้อาหารของสิ่งมีชีวิตสี่ชนิด ภาพใดคือผู้ผลิตที่ใช้แสง แต่ไม่ปล่อยแก๊สออกซิเจน",
    "chemo": "ภาพแสดงการได้อาหารของสิ่งมีชีวิตสี่ชนิด ภาพใดได้พลังงานจากการออกซิไดซ์สารอนินทรีย์ โดยไม่ใช้แสง",
    "eater": "ภาพแสดงการได้อาหารของสิ่งมีชีวิตสี่ชนิด ภาพใดไม่ใช่ผู้ผลิต เพราะต้องย่อยสารอินทรีย์จากสิ่งมีชีวิตอื่น",
}


@question_type("biology.posn2565_q74", display_name={"th": "ผู้ผลิตและออโตโทรฟ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class SelfFeeders(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FEEDER_PANELS), rng.choice(tuple(FEEDER_STEMS))
        return _panel(
            74, FEEDER_STEMS[case], spec, q74.solve(case=case, parts=spec.parts),
            "ถามว่าพลังงานมาจากแสง สารอนินทรีย์ หรือสารอินทรีย์",
            "ระบบนิเวศ", "ภาพการได้อาหารของสิ่งมีชีวิตสี่ชนิด A ถึง D")


CHAIN_STEMS = {
    "detritus": "ภาพแสดงโซ่อาหารสี่สาย ภาพใดคือโซ่อาหารแบบดีไทรทัส",
    "grazing": "ภาพแสดงโซ่อาหารสี่สาย ภาพใดเริ่มจากแมลงกินใบหญ้าสด",
    "water": "ภาพแสดงโซ่อาหารสี่สาย ภาพใดเริ่มจากแพลงก์ตอนพืชในน้ำ",
    "seed": "ภาพแสดงโซ่อาหารสี่สาย ภาพใดเริ่มจากสัตว์ที่กินเมล็ดพืช",
}


@question_type("biology.posn2565_q75", display_name={"th": "โซ่อาหารแบบดีไทรทัส"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class FoodLines(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHAIN_PANELS), rng.choice(tuple(CHAIN_STEMS))
        return _panel(
            75, CHAIN_STEMS[case], spec, q75.solve(case=case, parts=spec.parts),
            "ดูว่าจุดเริ่มต้นมีชีวิตอยู่หรือตายแล้ว",
            "ระบบนิเวศ", "ภาพโซ่อาหารสี่สาย A ถึง D")


ROLE_STEMS = {
    "all": "ภาพแสดงสิ่งมีชีวิตสี่ชนิด ภาพใดเป็นได้ทั้งโฮสต์ ปรสิต และพาหะ",
    "inside": "ภาพแสดงสิ่งมีชีวิตสี่ชนิด ภาพใดเป็นปรสิตภายในที่ไม่ได้เป็นพาหะนำเชื้อ",
    "carrier": "ภาพแสดงสิ่งมีชีวิตสี่ชนิด ภาพใดเป็นโฮสต์กึ่งกลางของพยาธิใบไม้ตับ แต่ไม่ได้เป็นปรสิต",
    "nest": "ภาพแสดงสิ่งมีชีวิตสี่ชนิด ภาพใดคือปรสิตที่ให้นกชนิดอื่นเลี้ยงลูกแทน",
}


@question_type("biology.posn2565_q76", display_name={"th": "โฮสต์ ปรสิต และพาหะ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class FourRoles(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ROLE_PANELS), rng.choice(tuple(ROLE_STEMS))
        return _panel(
            76, ROLE_STEMS[case], spec, q76.solve(case=case, parts=spec.parts),
            "ยุงดูดเลือดคน มีเชื้อมาลาเรียอยู่ในตัว และนำเชื้อไปสู่คนอื่น",
            "ระบบนิเวศ", "ภาพสิ่งมีชีวิตสี่ชนิด A ถึง D")


LOOK_STEMS = {
    "best": "ภาพแสดงผีเสื้อที่ลวดลายเหมือนกันในสี่พื้นที่ ภาพใดที่ผีเสื้อรสดีปลอดภัยจากนกมากที่สุด",
    "none": "ภาพแสดงผีเสื้อที่ลวดลายเหมือนกันในสี่พื้นที่ ภาพใดที่นกไม่มีโอกาสเรียนรู้ว่าลวดลายนี้มีรสแย่",
    "half": "ภาพแสดงผีเสื้อที่ลวดลายเหมือนกันในสี่พื้นที่ ภาพใดมีผีเสื้อรสดีและรสแย่จำนวนเท่ากัน",
    "weak": "ภาพแสดงผีเสื้อที่ลวดลายเหมือนกันในสี่พื้นที่ ภาพใดยังมีผีเสื้อรสแย่อยู่ แต่น้อยกว่าผีเสื้อรสดี",
}


@question_type("biology.posn2565_q77", display_name={"th": "การเลียนแบบแบบเบตส์"},
               level=LEVEL, subject=SUBJECT, topic="พฤติกรรมของสัตว์")
class LookAlikes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LOOK_PANELS), rng.choice(tuple(LOOK_STEMS))
        return _panel(
            77, LOOK_STEMS[case], spec, q77.solve(case=case, parts=spec.parts),
            "ยิ่งนกเจอตัวรสแย่บ่อย ยิ่งจำลวดลายได้ดี",
            "พฤติกรรมของสัตว์", "ภาพผีเสื้อในสี่พื้นที่ A ถึง D")


ROCK_STEMS = {
    "first": "ภาพแสดงการเปลี่ยนแปลงแทนที่บนลานหินสี่ระยะ ภาพใดคือสิ่งมีชีวิตกลุ่มแรก ซึ่งอยู่ได้โดยไม่มีดิน",
    "last": "ภาพแสดงการเปลี่ยนแปลงแทนที่บนลานหินสี่ระยะ ภาพใดคือสังคมขั้นสุดท้าย",
    "second": "ภาพแสดงการเปลี่ยนแปลงแทนที่บนลานหินสี่ระยะ ภาพใดคือระยะที่มีดินบาง ๆ และมอสขึ้นปกคลุม",
    "third": "ภาพแสดงการเปลี่ยนแปลงแทนที่บนลานหินสี่ระยะ ภาพใดคือระยะที่มีหญ้าและไม้พุ่มเป็นกลุ่มเด่น",
}


@question_type("biology.posn2565_q78", display_name={"th": "การเปลี่ยนแปลงแทนที่แบบปฐมภูมิ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class BareRockYears(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ROCK_PANELS), rng.choice(tuple(ROCK_STEMS))
        return _panel(
            78, ROCK_STEMS[case], spec, q78.solve(case=case, parts=spec.parts),
            "ดูความหนาของชั้นดินเหนือหิน",
            "ระบบนิเวศ", "ภาพการเปลี่ยนแปลงแทนที่สี่ระยะ A ถึง D")


LESSON_STEMS = {
    "ignore": "ภาพแสดงพฤติกรรมของนกสี่แบบ ภาพใดคือแฮบิทูเอชัน ทำให้นกมองข้ามแมลงที่พรางตัวเหมือนกิ่งไม้",
    "imprint": "ภาพแสดงพฤติกรรมของนกสี่แบบ ภาพใดคือการฝังใจ (imprinting)",
    "link": "ภาพแสดงพฤติกรรมของนกสี่แบบ ภาพใดคือการเรียนรู้แบบมีเงื่อนไขจากประสบการณ์ที่ไม่ดี",
    "inborn": "ภาพแสดงพฤติกรรมของนกสี่แบบ ภาพใดคือพฤติกรรมที่มีมาแต่กำเนิด",
}


@question_type("biology.posn2565_q79", display_name={"th": "พฤติกรรมแบบแฮบิทูเอชัน"},
               level=LEVEL, subject=SUBJECT, topic="พฤติกรรมของสัตว์")
class BirdLessons(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LESSON_PANELS), rng.choice(tuple(LESSON_STEMS))
        return _panel(
            79, LESSON_STEMS[case], spec, q79.solve(case=case, parts=spec.parts),
            "แฮบิทูเอชันคือการเลิกตอบสนองต่อสิ่งที่พบซ้ำ ๆ และไม่มีผลใด ๆ",
            "พฤติกรรมของสัตว์", "ภาพพฤติกรรมของนกสี่แบบ A ถึง D")


PEA_STEMS = {
    "new": "ภาพแสดงการผสมถั่วโดยพิจารณาสีและผิวของเมล็ด ต้นพ่อแม่อยู่แถวบน ภาพใดลูกมีลักษณะไม่เหมือนต้นพ่อหรือต้นแม่เลย",
    "one": "ภาพแสดงการผสมถั่วโดยพิจารณาสีและผิวของเมล็ด ต้นพ่อแม่อยู่แถวบน ภาพใดลูกทุกเมล็ดเหมือนพ่อแม่เพียงต้นเดียว",
    "split": "ภาพแสดงการผสมถั่วโดยพิจารณาสีและผิวของเมล็ด ต้นพ่อแม่อยู่แถวบน ภาพใดแสดงว่าพ่อแม่เป็นเฮเทอโรไซกัสทั้งสองลักษณะ",
    "pure": "ภาพแสดงการผสมถั่วโดยพิจารณาสีและผิวของเมล็ด ต้นพ่อแม่อยู่แถวบน ภาพใดพ่อแม่และลูกมีลักษณะด้อยทั้งหมด",
}


@question_type("biology.posn2565_q80", display_name={"th": "ลูกรุ่นแรกจากพ่อแม่พันธุ์แท้"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class TwoTraitPeas(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PEA_PANELS), rng.choice(tuple(PEA_STEMS))
        return _panel(
            80, PEA_STEMS[case], spec, q80.solve(case=case, parts=spec.parts),
            "ลักษณะเด่นคือสีเหลืองและผิวเรียบ",
            "พันธุศาสตร์ของเมนเดล", "ภาพการผสมถั่วสี่คู่ A ถึง D")


SHARE_STEMS = {
    "four": "ภาพแสดงลูก 256 ต้น จากพ่อแม่ที่เป็นเฮเทอโรไซกัสในทุกลักษณะที่พิจารณา ภาพใดคือการผสมที่พิจารณา 4 ลักษณะ",
    "three": "ภาพแสดงลูก 256 ต้น จากพ่อแม่ที่เป็นเฮเทอโรไซกัสในทุกลักษณะที่พิจารณา ภาพใดคือการผสมที่พิจารณา 3 ลักษณะ",
    "two": "ภาพแสดงลูก 256 ต้น จากพ่อแม่ที่เป็นเฮเทอโรไซกัสในทุกลักษณะที่พิจารณา ภาพใดคือการผสมที่พิจารณา 2 ลักษณะ",
    "one": "ภาพแสดงลูก 256 ต้น จากพ่อแม่ที่เป็นเฮเทอโรไซกัสในทุกลักษณะที่พิจารณา ภาพใดคือการผสมที่พิจารณาเพียงลักษณะเดียว",
}


@question_type("biology.posn2565_q81", display_name={"th": "โอกาสได้ลักษณะเด่นทุกลักษณะ"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class DominantInAll(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SHARE_PANELS), rng.choice(tuple(SHARE_STEMS))
        return _panel(
            81, SHARE_STEMS[case], spec, q81.solve(case=case, parts=spec.parts),
            "แต่ละลักษณะมีโอกาสได้ลักษณะเด่น 3/4 คูณกันตามจำนวนลักษณะ",
            "พันธุศาสตร์ของเมนเดล", "ภาพสัดส่วนของลูก 256 ต้น สี่ภาพ A ถึง D")


TILE_STEMS = {
    "eight": "ภาพแสดงจีโนไทป์ของพืชสี่ต้น แต่ละช่องคือยีนหนึ่งคู่ ภาพใดสร้างเซลล์สืบพันธุ์ได้ 8 แบบ",
    "four": "ภาพแสดงจีโนไทป์ของพืชสี่ต้น แต่ละช่องคือยีนหนึ่งคู่ ภาพใดสร้างเซลล์สืบพันธุ์ได้ 4 แบบ",
    "two": "ภาพแสดงจีโนไทป์ของพืชสี่ต้น แต่ละช่องคือยีนหนึ่งคู่ ภาพใดสร้างเซลล์สืบพันธุ์ได้ 2 แบบ",
    "one": "ภาพแสดงจีโนไทป์ของพืชสี่ต้น แต่ละช่องคือยีนหนึ่งคู่ ภาพใดสร้างเซลล์สืบพันธุ์ได้แบบเดียว",
}


@question_type("biology.posn2565_q82", display_name={"th": "จำนวนแบบของเซลล์สืบพันธุ์"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class AlleleTiles(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TILE_PANELS), rng.choice(tuple(TILE_STEMS))
        return _panel(
            82, TILE_STEMS[case], spec, q82.solve(case=case, parts=spec.parts),
            "นับคู่ยีนที่อัลลีลต่างกัน แล้วใช้ 2 ยกกำลังจำนวนนั้น",
            "พันธุศาสตร์ของเมนเดล", "ภาพจีโนไทป์ของพืชสี่ต้น A ถึง D")


RATIO_STEMS = {
    "three": "กราฟแสดงอัตราส่วนของลูกจากการผสมสี่แบบ ภาพใดได้จากพ่อแม่ที่เป็นเฮเทอโรไซกัส 3 ลักษณะ",
    "two": "กราฟแสดงอัตราส่วนของลูกจากการผสมสี่แบบ ภาพใดได้จากพ่อแม่ที่เป็นเฮเทอโรไซกัส 2 ลักษณะ",
    "test": "กราฟแสดงอัตราส่วนของลูกจากการผสมสี่แบบ ภาพใดได้จาก AaBb ผสมกับ aabb",
    "one": "กราฟแสดงอัตราส่วนของลูกจากการผสมสี่แบบ ภาพใดคืออัตราส่วนจีโนไทป์ของการผสม Aa กับ Aa",
}


@question_type("biology.posn2565_q83", display_name={"th": "อัตราส่วนของลูกกับชนิดของการผสม"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class RatioBars(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(RATIO_PANELS), rng.choice(tuple(RATIO_STEMS))
        return _panel(
            83, RATIO_STEMS[case], spec, q83.solve(case=case, parts=spec.parts),
            "รวมตัวเลขทุกแท่ง แล้วเทียบกับ 4 ยกกำลังจำนวนลักษณะ",
            "พันธุศาสตร์ของเมนเดล", "กราฟอัตราส่วนของลูกสี่กราฟ A ถึง D")


GRID_STEMS = {
    "nine": "ภาพแสดงลูกรุ่น F₂ 16 ต้นของดอกไม้สี่ชุด พิจารณาสีและความกว้างของกลีบ ภาพใดเป็นลักษณะเด่นไม่สมบูรณ์ทั้งสองลักษณะ",
    "four": "ภาพแสดงลูกรุ่น F₂ 16 ต้นของดอกไม้สี่ชุด พิจารณาสีและความกว้างของกลีบ ภาพใดเป็นลักษณะเด่นสมบูรณ์ทั้งสองลักษณะ",
    "six": "ภาพแสดงลูกรุ่น F₂ 16 ต้นของดอกไม้สี่ชุด พิจารณาสีและความกว้างของกลีบ ภาพใดเป็นลักษณะเด่นไม่สมบูรณ์เฉพาะสี",
    "same": "ภาพแสดงลูกรุ่น F₂ 16 ต้นของดอกไม้สี่ชุด พิจารณาสีและความกว้างของกลีบ ภาพใดแสดงว่าต้นรุ่นพ่อแม่เป็นพันธุ์แท้ลักษณะเดียวกัน",
}


@question_type("biology.posn2565_q84", display_name={"th": "จำนวนฟีโนไทป์เมื่อเด่นไม่สมบูรณ์"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class FlowerGrids(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GRID_PANELS), rng.choice(tuple(GRID_STEMS))
        return _panel(
            84, GRID_STEMS[case], spec, q84.solve(case=case, parts=spec.parts),
            "นับจำนวนสีและจำนวนความกว้างของกลีบ แล้วคูณกัน",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพดอกไม้รุ่น F₂ สี่ชุด A ถึง D")


PRIME_STEMS = {
    "six": "ภาพแสดงโครโมโซมของพ่อและแม่สี่คู่ พิจารณายีน A B และ C ภาพใดได้ลูกที่มีจีโนไทป์ต่างกัน 6 แบบ",
    "nine": "ภาพแสดงโครโมโซมของพ่อและแม่สี่คู่ พิจารณายีน A B และ C ภาพใดได้ลูกที่มีจีโนไทป์ต่างกัน 9 แบบ",
    "four": "ภาพแสดงโครโมโซมของพ่อและแม่สี่คู่ พิจารณายีน A B และ C ภาพใดได้ลูกที่มีจีโนไทป์ต่างกัน 4 แบบ",
    "two": "ภาพแสดงโครโมโซมของพ่อและแม่สี่คู่ พิจารณายีน A B และ C ภาพใดได้ลูกที่มีจีโนไทป์ต่างกัน 2 แบบ",
}


@question_type("biology.posn2565_q85", display_name={"th": "จำนวนจีโนไทป์ของลูก"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class PrimePairs(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PRIME_PANELS), rng.choice(tuple(PRIME_STEMS))
        return _panel(
            85, PRIME_STEMS[case], spec, q85.solve(case=case, parts=spec.parts),
            "คิดทีละยีน: ต่างกันทั้งพ่อและแม่ได้ 3 แบบ ต่างกันต้นเดียวได้ 2 แบบ แล้วคูณกัน",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพโครโมโซมของพ่อแม่สี่คู่ A ถึง D")


KIN_STEMS = {
    "hidden": "ภาพแสดงพงศาวลีหมู่เลือด ABO ของสี่ครอบครัว ภาพใดที่ปู่ ย่า ตา ยาย มีหมู่เลือด A ทุกคน แต่มีหลานหมู่เลือด O",
    "all": "ภาพแสดงพงศาวลีหมู่เลือด ABO ของสี่ครอบครัว ภาพใดแสดงว่าพ่อมีจีโนไทป์ Iᴬ i และแม่มีจีโนไทป์ Iᴮ i",
    "double": "ภาพแสดงพงศาวลีหมู่เลือด ABO ของสี่ครอบครัว ภาพใดที่ลูกไม่มีโอกาสมีหมู่เลือด O เพราะพ่อและแม่มีหมู่เลือด AB",
    "unlike": "ภาพแสดงพงศาวลีหมู่เลือด ABO ของสี่ครอบครัว ภาพใดที่ลูกทุกคนมีหมู่เลือดต่างจากทั้งพ่อและแม่",
}


@question_type("biology.posn2565_q86", display_name={"th": "หมู่เลือด ABO ในครอบครัว"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class BloodFamilyTrees(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FAMILY_PANELS), rng.choice(tuple(KIN_STEMS))
        return _panel(
            86, KIN_STEMS[case], spec, q86.solve(case=case, parts=spec.parts),
            "สี่เหลี่ยมคือชาย วงกลมคือหญิง อัลลีล i ซ่อนอยู่ในคนหมู่ A หรือ B ได้",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพพงศาวลีหมู่เลือดสี่ครอบครัว A ถึง D")


LITTER_STEMS = {
    "grey": "ภาพแสดงลูกของกระต่ายสีเต็มกับกระต่ายหิมาลายัน (ลำดับความเด่น: สีเต็ม > ชินชิลลา > หิมาลายัน > เผือก) ภาพใดแสดงว่าพ่อหรือแม่สีเต็มมีอัลลีลชินชิลลาแฝงอยู่",
    "white": "ภาพแสดงลูกของกระต่ายสีเต็มกับกระต่ายหิมาลายัน (ลำดับความเด่น: สีเต็ม > ชินชิลลา > หิมาลายัน > เผือก) ภาพใดแสดงว่าพ่อและแม่มีอัลลีลเผือกแฝงอยู่ทั้งคู่",
    "pure": "ภาพแสดงลูกของกระต่ายสีเต็มกับกระต่ายหิมาลายัน (ลำดับความเด่น: สีเต็ม > ชินชิลลา > หิมาลายัน > เผือก) ภาพใดได้จากกระต่ายสีเต็มพันธุ์แท้",
    "tips": "ภาพแสดงลูกของกระต่ายสีเต็มกับกระต่ายหิมาลายัน (ลำดับความเด่น: สีเต็ม > ชินชิลลา > หิมาลายัน > เผือก) ภาพใดมีลูกเฉพาะสีเต็มกับหิมาลายัน",
}


@question_type("biology.posn2565_q87", display_name={"th": "สีขนกระต่ายแบบมัลติเพิลแอลลีล"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class LitterColours(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LITTER_PANELS), rng.choice(tuple(LITTER_STEMS))
        return _panel(
            87, LITTER_STEMS[case], spec, q87.solve(case=case, parts=spec.parts),
            "หิมาลายันมีหู จมูก และเท้าสีเข้ม เผือกขาวทั้งตัว ชินชิลลาสีเทา",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพลูกกระต่ายสี่ครอก A ถึง D")


RULE_STEMS = {
    "blend": "ภาพแสดงการถ่ายทอดสีดอกสี่แบบ ภาพใดคือการเด่นไม่สมบูรณ์ (incomplete dominance)",
    "full": "ภาพแสดงการถ่ายทอดสีดอกสี่แบบ ภาพใดคือการเด่นสมบูรณ์ (complete dominance)",
    "side": "ภาพแสดงการถ่ายทอดสีดอกสี่แบบ ภาพใดคือการเด่นร่วม (codominance)",
    "many": "ภาพแสดงการถ่ายทอดสีดอกสี่แบบ ภาพใดคือมัลติเพิลแอลลีล (multiple alleles)",
}


@question_type("biology.posn2565_q88", display_name={"th": "รูปแบบการข่มของแอลลีล"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class ThreeRules(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(RULE_PANELS), rng.choice(tuple(RULE_STEMS))
        return _panel(
            88, RULE_STEMS[case], spec, q88.solve(case=case, parts=spec.parts),
            "ดูดอกของลูกผสมว่าเหมือนต้นใด อยู่ตรงกลาง หรือมีทั้งสองสี",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพการถ่ายทอดสีดอกสี่แบบ A ถึง D")


DARWIN_STEMS = {
    "tails": "ภาพแสดงข้อสังเกตเกี่ยวกับสิ่งมีชีวิตสี่ข้อ ภาพใดแสดงว่าความแตกต่างที่เกิดภายหลัง ไม่ถ่ายทอดไปยังลูก",
    "many": "ภาพแสดงข้อสังเกตเกี่ยวกับสิ่งมีชีวิตสี่ข้อ ภาพใดแสดงว่าสิ่งมีชีวิตมีลูกมากเกินกว่าที่จะรอดได้ทั้งหมด",
    "food": "ภาพแสดงข้อสังเกตเกี่ยวกับสิ่งมีชีวิตสี่ข้อ ภาพใดแสดงว่าปัจจัยในการดำรงชีวิตมีจำกัด",
    "vary": "ภาพแสดงข้อสังเกตเกี่ยวกับสิ่งมีชีวิตสี่ข้อ ภาพใดแสดงว่าสมาชิกในประชากรมีลักษณะแปรผัน",
}


@question_type("biology.posn2565_q89", display_name={"th": "ข้อสังเกตของการคัดเลือกโดยธรรมชาติ"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการของประชากร")
class DarwinPoints(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DARWIN_PANELS), rng.choice(tuple(DARWIN_STEMS))
        return _panel(
            89, DARWIN_STEMS[case], spec, q89.solve(case=case, parts=spec.parts),
            "ดูว่าภาพเน้นจำนวน อาหาร ความแตกต่าง หรือการถ่ายทอด",
            "วิวัฒนาการของประชากร", "ภาพข้อสังเกตสี่ข้อ A ถึง D")


POOL_STEMS = {
    "seventy": "ภาพแสดงยีนพูลของประชากรสี่กลุ่ม ภาพใดมีความถี่ของแอลลีล A เท่ากับ 0.7",
    "equal": "ภาพแสดงยีนพูลของประชากรสี่กลุ่ม ภาพใดมีความถี่ของแอลลีล A เท่ากับ 0.5",
    "ninety": "ภาพแสดงยีนพูลของประชากรสี่กลุ่ม ภาพใดมีความถี่ของแอลลีล a เท่ากับ 0.1",
    "fixed": "ภาพแสดงยีนพูลของประชากรสี่กลุ่ม ภาพใดที่แอลลีล a หายไปจากประชากรแล้ว",
}


@question_type("biology.posn2565_q90", display_name={"th": "ยีนพูลและความถี่ของแอลลีล"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการของประชากร")
class PoolOfAlleles(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(POOL_PANELS), rng.choice(tuple(POOL_STEMS))
        return _panel(
            90, POOL_STEMS[case], spec, q90.solve(case=case, parts=spec.parts),
            "นับแอลลีล A แล้วหารด้วยจำนวนแอลลีลทั้งหมด 20",
            "วิวัฒนาการของประชากร", "ภาพยีนพูลของประชากรสี่กลุ่ม A ถึง D")


APART_STEMS = {
    "after": "ภาพแสดงสิ่งที่แยกสิ่งมีชีวิตสองกลุ่ม ออกจากกันทางการสืบพันธุ์ ภาพใดคือการแยกหลังระยะไซโกต",
    "place": "ภาพแสดงสิ่งที่แยกสิ่งมีชีวิตสองกลุ่ม ออกจากกันทางการสืบพันธุ์ ภาพใดคือการแยกเนื่องจากแหล่งที่อยู่",
    "signal": "ภาพแสดงสิ่งที่แยกสิ่งมีชีวิตสองกลุ่ม ออกจากกันทางการสืบพันธุ์ ภาพใดคือการแยกเนื่องจากพฤติกรรมการผสมพันธุ์",
    "body": "ภาพแสดงสิ่งที่แยกสิ่งมีชีวิตสองกลุ่ม ออกจากกันทางการสืบพันธุ์ ภาพใดคือการแยกเนื่องจากโครงสร้างของร่างกาย",
}


@question_type("biology.posn2565_q91", display_name={"th": "การแยกเหตุการสืบพันธุ์"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการของประชากร")
class ApartByWhat(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ISOLATION_PANELS), rng.choice(tuple(APART_STEMS))
        return _panel(
            91, APART_STEMS[case], spec, q91.solve(case=case, parts=spec.parts),
            "ถ้ามีลูกผสมเกิดขึ้นแล้ว แสดงว่าแยกกันหลังระยะไซโกต",
            "วิวัฒนาการของประชากร", "ภาพการแยกเหตุการสืบพันธุ์สี่แบบ A ถึง D")


CHANCE_STEMS = {
    "start": "ภาพแสดงการเปลี่ยนแปลงของประชากรสี่แบบ ภาพใดคือปรากฏการณ์ผู้ก่อตั้ง",
    "neck": "ภาพแสดงการเปลี่ยนแปลงของประชากรสี่แบบ ภาพใดเปรียบได้กับปรากฏการณ์คอขวด",
    "chosen": "ภาพแสดงการเปลี่ยนแปลงของประชากรสี่แบบ ภาพใดคือการคัดเลือกโดยธรรมชาติ",
    "gene": "ภาพแสดงการเปลี่ยนแปลงของประชากรสี่แบบ ภาพใดคือการถ่ายเทยีนระหว่างประชากร",
}


@question_type("biology.posn2565_q92", display_name={"th": "ผู้ก่อตั้งและคอขวด"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการของประชากร")
class ChanceOrChoice(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EVENT_PANELS), rng.choice(tuple(CHANCE_STEMS))
        return _panel(
            92, CHANCE_STEMS[case], spec, q92.solve(case=case, parts=spec.parts),
            "ดูว่าผู้ที่เหลืออยู่ได้มาโดยบังเอิญ ถูกเลือก หรือย้ายไปมา",
            "วิวัฒนาการของประชากร", "ภาพการเปลี่ยนแปลงของประชากรสี่แบบ A ถึง D")


ENVOY_STEMS = {
    "hormone": "ภาพแสดงการทำงานของสารสี่ชนิดในร่างกาย ภาพใดแสดงการทำงานของฮอร์โมน",
    "near": "ภาพแสดงการทำงานของสารสี่ชนิดในร่างกาย ภาพใดคือสารที่ออกฤทธิ์กับเซลล์ข้างเคียง",
    "clot": "ภาพแสดงการทำงานของสารสี่ชนิดในร่างกาย ภาพใดคือสารที่เปลี่ยนเป็นเอนไซม์ในการแข็งตัวของเลือด",
    "nerve": "ภาพแสดงการทำงานของสารสี่ชนิดในร่างกาย ภาพใดคือสารสื่อประสาท",
}


@question_type("biology.posn2565_q93", display_name={"th": "ฮอร์โมนกับสารสื่อสารอื่น"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class SignalsFromOrgans(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SIGNAL_PANELS), rng.choice(tuple(ENVOY_STEMS))
        return _panel(
            93, ENVOY_STEMS[case], spec, q93.solve(case=case, parts=spec.parts),
            "ฮอร์โมนไปกับเลือดและออกฤทธิ์ที่อวัยวะเป้าหมายซึ่งอยู่ไกล",
            "ระบบต่อมไร้ท่อ", "ภาพการทำงานของสารสี่ชนิด A ถึง D")


FORMULA_STEMS = {
    "testis": "ภาพแสดงสูตรโครงสร้างของสารสี่ชนิดในร่างกาย ภาพใดคือฮอร์โมนสเตอรอยด์จากอัณฑะ",
    "thyroid": "ภาพแสดงสูตรโครงสร้างของสารสี่ชนิดในร่างกาย ภาพใดคือฮอร์โมนจากต่อมไทรอยด์",
    "amino": "ภาพแสดงสูตรโครงสร้างของสารสี่ชนิดในร่างกาย ภาพใดคือกรดแอมิโนที่เป็นสารสื่อประสาท",
    "peptide": "ภาพแสดงสูตรโครงสร้างของสารสี่ชนิดในร่างกาย ภาพใดคือฮอร์โมนที่เป็นเพปไทด์",
}


@question_type("biology.posn2565_q94", display_name={"th": "สูตรโครงสร้างของฮอร์โมน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class MessengerFormulas(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FORMULA_PANELS), rng.choice(tuple(FORMULA_STEMS))
        return _panel(
            94, FORMULA_STEMS[case], spec, q94.solve(case=case, parts=spec.parts),
            "สเตอรอยด์มีวงแหวนสี่วงติดกัน ไทรอกซินมีไอโอดีน เพปไทด์มีไนโตรเจนหลายตำแหน่ง",
            "ระบบต่อมไร้ท่อ", "ภาพสูตรโครงสร้างสี่แบบ A ถึง D")


GROWTH_STEMS = {
    "late": "กราฟแสดงระดับโกรทฮอร์โมน (GH) ตามอายุของคนสี่คน ภาพใดทำให้เกิดอะโครเมกาลี",
    "early": "กราฟแสดงระดับโกรทฮอร์โมน (GH) ตามอายุของคนสี่คน ภาพใดทำให้เกิดสภาพยักษ์",
    "low": "กราฟแสดงระดับโกรทฮอร์โมน (GH) ตามอายุของคนสี่คน ภาพใดทำให้เกิดสภาพแคระ",
    "well": "กราฟแสดงระดับโกรทฮอร์โมน (GH) ตามอายุของคนสี่คน ภาพใดคือคนที่มี GH ปกติตลอดชีวิต",
}


@question_type("biology.posn2565_q95", display_name={"th": "โรคจากโกรทฮอร์โมนผิดปกติ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class GrowthHormoneAges(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GROWTH_PANELS), rng.choice(tuple(GROWTH_STEMS))
        return _panel(
            95, GROWTH_STEMS[case], spec, q95.solve(case=case, parts=spec.parts),
            "อะโครเมกาลีเกิดเมื่อ GH มากเกินหลังจากกระดูกหยุดยาวแล้ว",
            "ระบบต่อมไร้ท่อ", "กราฟระดับโกรทฮอร์โมนของคนสี่คน A ถึง D")


SARCOMERE_STEMS = {
    "most": "ภาพแสดงซาร์โคเมียร์สี่ระยะ ภาพใดหดตัวมากจนแอกทินสองฝั่งซ้อนทับกัน",
    "tips": "ภาพแสดงซาร์โคเมียร์สี่ระยะ ภาพใดที่ปลายแอกทินสองฝั่งแตะกันพอดี",
    "none": "ภาพแสดงซาร์โคเมียร์สี่ระยะ ภาพใดออกแรงหดตัวไม่ได้เพราะไมโอซินไม่ซ้อนกับแอกทิน",
    "some": "ภาพแสดงซาร์โคเมียร์สี่ระยะ ภาพใดที่แอกทินซ้อนกับไมโอซินบางส่วนและยังมี H zone",
}


@question_type("biology.posn2565_q96", display_name={"th": "ความยาวของซาร์โคเมียร์"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสิ่งมีชีวิต")
class SarcomereLengths(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LENGTH_PANELS), rng.choice(tuple(SARCOMERE_STEMS))
        return _panel(
            96, SARCOMERE_STEMS[case], spec, q96.solve(case=case, parts=spec.parts),
            "ความยาวของแอกทินและไมโอซินคงที่ ระยะที่ซ้อนกันเท่านั้นที่เปลี่ยน",
            "การเคลื่อนที่ของสิ่งมีชีวิต", "ภาพซาร์โคเมียร์สี่ระยะ A ถึง D")


FAULT_STEMS = {
    "toxic": "ภาพแสดงต่อมใต้สมอง ต่อมไทรอยด์ และระดับฮอร์โมนของคนสี่คน ภาพใดคือโรคคอพอกเป็นพิษจากแอนติบอดี",
    "iodine": "ภาพแสดงต่อมใต้สมอง ต่อมไทรอยด์ และระดับฮอร์โมนของคนสี่คน ภาพใดเกิดจากการขาดไอโอดีน",
    "tumour": "ภาพแสดงต่อมใต้สมอง ต่อมไทรอยด์ และระดับฮอร์โมนของคนสี่คน ภาพใดเกิดจากเนื้องอกที่สร้าง TSH มากเกินไป",
    "failure": "ภาพแสดงต่อมใต้สมอง ต่อมไทรอยด์ และระดับฮอร์โมนของคนสี่คน ภาพใดเกิดจากต่อมใต้สมองทำงานน้อยเกินไป",
}


@question_type("biology.posn2565_q97", display_name={"th": "ไทรอกซินและ TSH ผิดปกติ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class ThyroidLoopFaults(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FAULT_PANELS), rng.choice(tuple(FAULT_STEMS))
        return _panel(
            97, FAULT_STEMS[case], spec, q97.solve(case=case, parts=spec.parts),
            "ไทรอกซินที่สูงยับยั้งการหลั่ง TSH แบบป้อนกลับ",
            "ระบบต่อมไร้ท่อ", "ภาพระดับฮอร์โมนของคนสี่คน A ถึง D")


TRIGGER_STEMS = {
    "sugar": "ภาพแสดงสิ่งเร้าที่ทำให้ต่อมหลั่งฮอร์โมนสี่แบบ ภาพใดคือการควบคุมการหลั่งอินซูลิน",
    "gland": "ภาพแสดงสิ่งเร้าที่ทำให้ต่อมหลั่งฮอร์โมนสี่แบบ ภาพใดถูกกระตุ้นด้วยฮอร์โมนจากต่อมอื่น",
    "nerve": "ภาพแสดงสิ่งเร้าที่ทำให้ต่อมหลั่งฮอร์โมนสี่แบบ ภาพใดถูกกระตุ้นด้วยกระแสประสาท",
    "calcium": "ภาพแสดงสิ่งเร้าที่ทำให้ต่อมหลั่งฮอร์โมนสี่แบบ ภาพใดคือการควบคุมการหลั่งพาราทอร์โมน",
}


@question_type("biology.posn2565_q98", display_name={"th": "สิ่งเร้าที่ควบคุมการหลั่งฮอร์โมน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class WhatTriggersRelease(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TRIGGER_PANELS), rng.choice(tuple(TRIGGER_STEMS))
        return _panel(
            98, TRIGGER_STEMS[case], spec, q98.solve(case=case, parts=spec.parts),
            "ดูสิ่งที่อยู่ก่อนลูกศร: สารในเลือด ฮอร์โมน หรือเซลล์ประสาท",
            "ระบบต่อมไร้ท่อ", "ภาพสิ่งเร้าสี่แบบ A ถึง D")


MOVER_STEMS = {
    "actin": "ภาพแสดงการเคลื่อนที่ของเซลล์และส่วนของเซลล์ ภาพใดอาศัยไมโครฟิลาเมนต์แบบเดียวกับในไมโครวิลลัส",
    "short": "ภาพแสดงการเคลื่อนที่ของเซลล์และส่วนของเซลล์ ภาพใดเคลื่อนที่ด้วยซิเลีย",
    "whip": "ภาพแสดงการเคลื่อนที่ของเซลล์และส่วนของเซลล์ ภาพใดเคลื่อนที่ด้วยแฟลเจลลัม",
    "pull": "ภาพแสดงการเคลื่อนที่ของเซลล์และส่วนของเซลล์ ภาพใดไมโครทูบูลดึงโครโมโซมไปยังขั้วเซลล์",
}


@question_type("biology.posn2565_q99", display_name={"th": "ไซโทสเกเลตันกับการเคลื่อนที่"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสิ่งมีชีวิต")
class MovingByWhat(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MOVER_PANELS), rng.choice(tuple(MOVER_STEMS))
        return _panel(
            99, MOVER_STEMS[case], spec, q99.solve(case=case, parts=spec.parts),
            "แกนของไมโครวิลลัสเป็นแอกทิน ส่วนซิเลียและแฟลเจลลัมมีไมโครทูบูล",
            "การเคลื่อนที่ของสิ่งมีชีวิต", "ภาพการเคลื่อนที่สี่แบบ A ถึง D")


STROKE_STEMS = {
    "bee_down": "ภาพแสดงอกของแมลงตัดขวาง สีเข้มคือกล้ามเนื้อที่หดตัว ภาพใดคือผึ้งขณะที่กล้ามเนื้อตามยาวหดตัว",
    "bee_up": "ภาพแสดงอกของแมลงตัดขวาง สีเข้มคือกล้ามเนื้อที่หดตัว ภาพใดคือผึ้งขณะที่กล้ามเนื้อยึดเปลือกหุ้มส่วนอกหดตัว",
    "fly_down": "ภาพแสดงอกของแมลงตัดขวาง สีเข้มคือกล้ามเนื้อที่หดตัว ภาพใดคือแมลงปอขณะกดปีกลง",
    "fly_up": "ภาพแสดงอกของแมลงตัดขวาง สีเข้มคือกล้ามเนื้อที่หดตัว ภาพใดคือแมลงปอขณะยกปีกขึ้น",
}


@question_type("biology.posn2565_q100", display_name={"th": "กล้ามเนื้อกับการบินของแมลง"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสิ่งมีชีวิต")
class BeeWingStrokes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STROKE_PANELS), rng.choice(tuple(STROKE_STEMS))
        return _panel(
            100, STROKE_STEMS[case], spec, q100.solve(case=case, parts=spec.parts),
            "กล้ามเนื้อของผึ้งดึงเปลือกหุ้มส่วนอก ส่วนของแมลงปอดึงโคนปีกโดยตรง",
            "การเคลื่อนที่ของสิ่งมีชีวิต", "ภาพอกของแมลงตัดขวางสี่ภาพ A ถึง D")
