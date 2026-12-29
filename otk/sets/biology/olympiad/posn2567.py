"""Generators for reviewed POSN camp-selection biology questions (2567)."""

from otk.core.content import image, text
from otk.core.distractors import fixed
from otk.core.mistakes import named
from otk.core.question import GeneratedQuestion
from otk.core.registry import QuestionType, question_type
from otk.sets._support.carbon_diagrams import (
    ACID_PANELS, CHANGE_PLATES, LEDGER_PANELS, POLYMER_PANELS, ROAD_PLATES,
)
from otk.sets._support.onset_diagrams import (
    BOND_PANELS, CHROMOSOME_PANELS, DIVIDING_PANELS, ORGANELLE_PANELS, ROUTE_PANELS,
)
from otk.sets._support.heirs_diagrams import (
    ANTIGEN_PANELS, FAMILY_PANELS, GOUT_PANELS, SIGHT_PANELS, WHEAT_PANELS,
)
from otk.sets._support.intake_diagrams import (
    GAS_PANELS, INSECT_GUT_PLATES, LUNG_PLATES, ORGAN_PLATES, WALL_PANELS,
)
from otk.sets._support.origin_diagrams import (
    BRAIN_PLATES, FLOWER_PANELS, FRUIT_PANELS, GENERATION_PANELS, GRAIN_PLATES,
)
from otk.sets._support.tropic_diagrams import (
    CUTTING_PANELS, DAY_PANELS, TEAM_PANELS, TRAP_PANELS, UPTAKE_PANELS,
)
from otk.sets._support.microbe_diagrams import (
    AGENT_PANELS, FUNGUS_PANELS, PAPILLA_PANELS, PROTIST_PANELS, TRIGGER_PANELS,
)
from otk.sets._support.relay_diagrams import (
    CONE_PLATES, MESSENGER_PANELS, PLAN_PANELS, SOURCE_PLATES, SYNAPSE_PANELS,
)
from otk.sets._support.branch_diagrams import (
    OPENING_PANELS, SECTION_PANELS, STEP_PANELS, VASCULAR_PANELS, WASTE_PANELS,
)
from otk.sets._support.tubule_diagrams import (
    FORK_PLATES, ION_PANELS, MESSAGE_PLATES, TAKEN_BACK_PANELS, THIRST_PLATES,
)
from otk.sets._support.harvest_diagrams import (
    HOUR_PANELS, IODINE_PANELS, POINT_PLATES, SAP_PANELS, TRAFFIC_PLATES,
)
from otk.sets._support.stele_diagrams import (
    CONDUCTOR_PANELS, LEAF_AND_BARK_PLATES, MUTANT_PANELS, ORIGIN_PANELS, STEM_PLATES,
)
from otk.sets._support.cradle_diagrams import (
    EARLY_PANELS, EGG_PLATES, SET_PANELS, WEEK_PANELS, WOMB_PLATES,
)
from otk.sets._support.vapour_diagrams import (
    CYCLE_PLATES, PORE_PANELS, PRESSURE_PANELS, PROFILE_PANELS, WEATHER_PANELS,
)
from otk.sets._support.meadow_diagrams import (
    BUDGET_PANELS, BURROW_PANELS, COHORT_PANELS, DESERT_PANELS, GROWTH_POINT_PLATES,
)
from otk.sets._support.seedbed_diagrams import (
    CLIMATE_PLATES, CROSS_PANELS, LAYER_PANELS, NITROGEN_PLATES, WHY_PANELS,
)
from otk.sets._support.kinship_diagrams import (
    BLOOD_PANELS, GENE_PANELS, ISLAND_PANELS, PARENT_PANELS, POOL_PANELS,
)
from otk.sets._support.progeny_diagrams import (
    FLOWER_CROSS_PANELS, GAMETE_PANELS, IDEA_PANELS, LOBE_PANELS, RABBIT_PANELS,
)
from otk.sets._support.mover_diagrams import (
    JOINT_PANELS, MUSCLE_PLATES, RECESSIVE_PANELS, ROW_PLATES, SOFT_PANELS,
)
from otk.sets._support.summons_diagrams import (
    LIVER_PANELS, ORGAN_PANELS, SETOFF_PANELS, TARGET_PANELS, TEST_PANELS,
)
from otk.sheets.posn2567_biology import (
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
SHEET_ID = "posn2567_biology"
SHEET = "สอวน. ค่าย 1 ชีววิทยา (2567)"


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
            [text(named(f"biology.posn2567_q{number:02d}_{mistake}", choice))]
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


DIVIDING_STEMS = {
    "walled": "ภาพแสดงเซลล์สี่เซลล์ขณะแบ่งตัว ภาพใดอยู่ในระยะแอนาเฟส และเป็นเซลล์ที่อาจพบพลาสทิด",
    "asters": "ภาพแสดงเซลล์สี่เซลล์ขณะแบ่งตัว ภาพใดอยู่ในระยะแอนาเฟส และมีเซนโทรโซมที่ขั้วเซลล์",
    "plate": "ภาพแสดงเซลล์สี่เซลล์ขณะแบ่งตัว ภาพใดแบ่งไซโทพลาซึมโดยสร้าง cell plate",
    "pinch": "ภาพแสดงเซลล์สี่เซลล์ขณะแบ่งตัว ภาพใดแบ่งไซโทพลาซึมโดยเยื่อหุ้มเซลล์คอดเข้าหากัน",
}


@question_type("biology.posn2567_q01", display_name={"th": "การแบ่งเซลล์พืชและเซลล์สัตว์"},
               level=LEVEL, subject=SUBJECT, topic="การแบ่งเซลล์")
class DivisionCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DIVIDING_PANELS), rng.choice(tuple(DIVIDING_STEMS))
        return _panel(
            1, DIVIDING_STEMS[case], spec, q01.solve(case=case, parts=spec.parts),
            "ดูว่ามีผนังเซลล์หรือไม่ แล้วดูว่าโครโมโซมยังแยกกันอยู่หรือเกิดนิวเคลียสแล้ว",
            "การแบ่งเซลล์", "ภาพเซลล์พืชและเซลล์สัตว์ขณะแบ่งตัวสี่ภาพ A ถึง D")


ORGANELLE_STEMS = {
    "dark": "ภาพแสดงออร์แกเนลล์สี่ชนิด ที่พบในต้นกล้าข้าวโพดระยะต่าง ๆ ภาพใดพบในใบของต้นกล้าที่เจริญในที่มืด และยังไม่มีไทลาคอยด์เรียงเป็นกรานา",
    "oil": "ภาพแสดงออร์แกเนลล์สี่ชนิด ที่พบในต้นกล้าข้าวโพดระยะต่าง ๆ ภาพใดมีเยื่อหุ้มชั้นเดียว และเกิดวัฏจักรไกลออกซิเลต",
    "split": "ภาพแสดงออร์แกเนลล์สี่ชนิด ที่พบในต้นกล้าข้าวโพดระยะต่าง ๆ ภาพใดเกิดปฏิกิริยา photolysis เมื่อได้รับแสง",
    "krebs": "ภาพแสดงออร์แกเนลล์สี่ชนิด ที่พบในต้นกล้าข้าวโพดระยะต่าง ๆ ภาพใดเกิด Krebs cycle",
}


@question_type("biology.posn2567_q02", display_name={"th": "ออร์แกเนลล์ในต้นกล้า"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของเซลล์")
class SeedlingOrganelles(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ORGANELLE_PANELS), rng.choice(tuple(ORGANELLE_STEMS))
        return _panel(
            2, ORGANELLE_STEMS[case], spec, q02.solve(case=case, parts=spec.parts),
            "นับชั้นเยื่อหุ้ม แล้วดูโครงสร้างภายในว่าเป็นตาข่าย กรานา หรือรอยพับ",
            "โครงสร้างของเซลล์", "ภาพออร์แกเนลล์สี่ชนิด A ถึง D")


ROAD_STEMS = {
    "later": "ภาพแสดงการเปลี่ยนกลูโคสเป็น acetyl CoA หมายเลขใดคือ decarboxylation ซึ่งไม่อยู่ในไกลโคลิซิส",
    "direct": "ภาพแสดงการเปลี่ยนกลูโคสเป็น acetyl CoA หมายเลขใดเกิด substrate-level phosphorylation",
    "redox": "ภาพแสดงการเปลี่ยนกลูโคสเป็น acetyl CoA หมายเลขใดเกิดปฏิกิริยาออกซิเดชัน-รีดักชันในไกลโคลิซิส",
    "invest": "ภาพแสดงการเปลี่ยนกลูโคสเป็น acetyl CoA หมายเลขใดเป็นขั้นที่ใช้ ATP",
}


@question_type("biology.posn2567_q03", display_name={"th": "ปฏิกิริยาในไกลโคลิซิส"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class GlucoseRoad(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ROAD_PLATES), rng.choice(tuple(ROAD_STEMS))
        return _numbered(
            3, ROAD_STEMS[case], spec, q03.solve(case=case, parts=spec.parts),
            "นับอะตอมคาร์บอนก่อนและหลังแต่ละขั้น แล้วดูสารที่เข้าหรือออก",
            "การหายใจระดับเซลล์", "แผนภาพจากกลูโคสถึง acetyl CoA มีหมายเลข 1 ถึง 4")


ACID_STEMS = {
    "five": "ภาพแสดงโครงสร้างของกรดสี่ชนิดใน Krebs cycle ภาพใดคือสารที่มีคาร์บอน 5 อะตอม",
    "six": "ภาพแสดงโครงสร้างของกรดสี่ชนิดใน Krebs cycle ภาพใดคือ citrate ซึ่งมีหมู่คาร์บอกซิล 3 หมู่",
    "joins": "ภาพแสดงโครงสร้างของกรดสี่ชนิดใน Krebs cycle ภาพใดคือสาร 4 คาร์บอนที่มีหมู่คีโต และรวมกับ acetyl CoA",
    "plain": "ภาพแสดงโครงสร้างของกรดสี่ชนิดใน Krebs cycle ภาพใดคือ succinate ซึ่งมี 4 คาร์บอนและไม่มีหมู่คีโต",
}


@question_type("biology.posn2567_q04", display_name={"th": "สารตัวกลางใน Krebs cycle"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class AcidSkeletons(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ACID_PANELS), rng.choice(tuple(ACID_STEMS))
        return _panel(
            4, ACID_STEMS[case], spec, q04.solve(case=case, parts=spec.parts),
            "นับทรงกลมสีเทาเข้มให้ครบ รวมคาร์บอนในหมู่คาร์บอกซิลด้วย",
            "การหายใจระดับเซลล์", "แบบจำลองโมเลกุลของกรดสี่ชนิด A ถึง D")


LEDGER_STEMS = {
    "wine": "ภาพแสดงจำนวน ATP ที่ใช้และสร้างจากกลูโคส 1 โมเลกุลในสี่กรณี ภาพใดคือการหมักแอลกอฮอล์ ซึ่งได้ ATP สุทธิ 2 โมเลกุล",
    "sprint": "ภาพแสดงจำนวน ATP ที่ใช้และสร้างจากกลูโคส 1 โมเลกุลในสี่กรณี ภาพใดคือการหมักในกล้ามเนื้อ ซึ่งได้ ATP สุทธิ 2 โมเลกุล และไม่ปล่อยคาร์บอนไดออกไซด์",
    "nothing": "ภาพแสดงจำนวน ATP ที่ใช้และสร้างจากกลูโคส 1 โมเลกุลในสี่กรณี ภาพใดได้ ATP สุทธิเป็นศูนย์ เช่น เมื่อเซลล์ได้รับสารหนูบางรูป",
    "air": "ภาพแสดงจำนวน ATP ที่ใช้และสร้างจากกลูโคส 1 โมเลกุลในสี่กรณี ภาพใดคือการหายใจแบบใช้ออกซิเจน ซึ่งได้ ATP สุทธิ 30 โมเลกุล",
}


@question_type("biology.posn2567_q05", display_name={"th": "ATP สุทธิจากกลูโคส"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class AtpLedgers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LEDGER_PANELS), rng.choice(tuple(LEDGER_STEMS))
        return _panel(
            5, LEDGER_STEMS[case], spec, q05.solve(case=case, parts=spec.parts),
            "ATP สุทธิเท่ากับจำนวนที่สร้างลบด้วยจำนวนที่ใช้ แล้วดูผลิตภัณฑ์",
            "การหายใจระดับเซลล์", "ภาพผลิตภัณฑ์และจำนวน ATP ที่ใช้และสร้างสี่กรณี A ถึง D")


AMINO_CHANGE_STEMS = {
    "first": "ภาพแสดงการเปลี่ยนแปลงของกรดแอมิโนสี่แบบ หมายเลขใดคือ deamination ซึ่งเกิดก่อนนำโครงคาร์บอนเข้าสู่การหายใจระดับเซลล์",
    "gas": "ภาพแสดงการเปลี่ยนแปลงของกรดแอมิโนสี่แบบ หมายเลขใดคือ decarboxylation",
    "join": "ภาพแสดงการเปลี่ยนแปลงของกรดแอมิโนสี่แบบ หมายเลขใดเกิดเมื่อสร้างพันธะเพปไทด์",
    "tag": "ภาพแสดงการเปลี่ยนแปลงของกรดแอมิโนสี่แบบ หมายเลขใดคือ phosphorylation",
}


@question_type("biology.posn2567_q06", display_name={"th": "การเปลี่ยนแปลงของกรดแอมิโน"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class AminoChanges(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHANGE_PLATES), rng.choice(tuple(AMINO_CHANGE_STEMS))
        return _numbered(
            6, AMINO_CHANGE_STEMS[case], spec, q06.solve(case=case, parts=spec.parts),
            "ดูโมเลกุลเล็กที่หลุดออกมา ว่ามี N มี C หรือเป็นน้ำ",
            "การหายใจระดับเซลล์", "แผนภาพกรดแอมิโนเปลี่ยนแปลงสี่แบบ มีหมายเลข 1 ถึง 4")


PAIRED_STEMS = {
    "four": "ภาพแสดงโครโมโซมในเซลล์สี่เซลล์ของสิ่งมีชีวิตที่มี 2n = 6 ภาพใดแต่ละโครงสร้างประกอบด้วย 4 โครมาทิด",
    "six": "ภาพแสดงโครโมโซมในเซลล์สี่เซลล์ของสิ่งมีชีวิตที่มี 2n = 6 ภาพใดอยู่ในระยะโพรเฟสของไมโทซิส",
    "half": "ภาพแสดงโครโมโซมในเซลล์สี่เซลล์ของสิ่งมีชีวิตที่มี 2n = 6 ภาพใดอยู่ในไมโอซิส II ก่อนโครมาทิดแยกจากกัน",
    "single": "ภาพแสดงโครโมโซมในเซลล์สี่เซลล์ของสิ่งมีชีวิตที่มี 2n = 6 ภาพใดคือเซลล์ที่ได้หลังสิ้นสุดไมโอซิส II",
}


@question_type("biology.posn2567_q07", display_name={"th": "โครโมโซมในการแบ่งเซลล์แต่ละระยะ"},
               level=LEVEL, subject=SUBJECT, topic="การแบ่งเซลล์แบบไมโอซิส")
class PairedChromosomes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHROMOSOME_PANELS), rng.choice(tuple(PAIRED_STEMS))
        return _panel(
            7, PAIRED_STEMS[case], spec, q07.solve(case=case, parts=spec.parts),
            "นับจำนวนโครงสร้างที่แยกกัน แล้วนับโครมาทิดในแต่ละโครงสร้าง",
            "การแบ่งเซลล์แบบไมโอซิส", "ภาพโครโมโซมในเซลล์สี่ภาพ A ถึง D สีน้ำเงินและสีแดงมาจากพ่อและแม่")


BOND_STEMS = {
    "least": "ภาพแสดงพันธะหรือแรงยึดเหนี่ยวสี่แบบในสารชีวโมเลกุล ภาพใดแทบไม่มีบทบาทในการม้วนพับของโปรตีน",
    "sulfur": "ภาพแสดงพันธะหรือแรงยึดเหนี่ยวสี่แบบในสารชีวโมเลกุล ภาพใดคือพันธะโคเวเลนต์ระหว่างกรดแอมิโน cysteine สองหน่วย",
    "dashes": "ภาพแสดงพันธะหรือแรงยึดเหนี่ยวสี่แบบในสารชีวโมเลกุล ภาพใดคือพันธะไฮโดรเจน",
    "oily": "ภาพแสดงพันธะหรือแรงยึดเหนี่ยวสี่แบบในสารชีวโมเลกุล ภาพใดคือการรวมกลุ่มของหมู่ข้างที่ไม่ชอบน้ำ",
}


@question_type("biology.posn2567_q08", display_name={"th": "พันธะที่รักษารูปร่างของโปรตีน"},
               level=LEVEL, subject=SUBJECT, topic="สารอินทรีย์ในสิ่งมีชีวิต")
class FoldBonds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BOND_PANELS), rng.choice(tuple(BOND_STEMS))
        return _panel(
            8, BOND_STEMS[case], spec, q08.solve(case=case, parts=spec.parts),
            "แถบสีฟ้าคือสายพอลิเพปไทด์ ดูว่าอะไรเชื่อมสองสายเข้าหากัน",
            "สารอินทรีย์ในสิ่งมีชีวิต", "ภาพพันธะสี่แบบ A ถึง D")


POLYMER_STEMS = {
    "wall": "ภาพแสดงพอลิแซ็กคาไรด์สี่ชนิด วงหกเหลี่ยมคือน้ำตาลหนึ่งหน่วย ภาพใดเป็นองค์ประกอบหลักของผนังเซลล์พืช",
    "shell": "ภาพแสดงพอลิแซ็กคาไรด์สี่ชนิด วงหกเหลี่ยมคือน้ำตาลหนึ่งหน่วย ภาพใดคือไคทิน ซึ่งมีหมู่ N-acetyl สีม่วง",
    "branch": "ภาพแสดงพอลิแซ็กคาไรด์สี่ชนิด วงหกเหลี่ยมคือน้ำตาลหนึ่งหน่วย ภาพใดคือแป้งชนิดที่มีกิ่ง",
    "coil": "ภาพแสดงพอลิแซ็กคาไรด์สี่ชนิด วงหกเหลี่ยมคือน้ำตาลหนึ่งหน่วย ภาพใดคือแป้งชนิดที่ไม่มีกิ่ง",
}


@question_type("biology.posn2567_q09", display_name={"th": "พอลิแซ็กคาไรด์ในพืชและสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="สารอินทรีย์ในสิ่งมีชีวิต")
class WallPolymers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(POLYMER_PANELS), rng.choice(tuple(POLYMER_STEMS))
        return _panel(
            9, POLYMER_STEMS[case], spec, q09.solve(case=case, parts=spec.parts),
            "ดูว่าหมู่ที่ยื่นออกมาอยู่ด้านเดียวกันหรือสลับด้าน และสายมีกิ่งหรือไม่",
            "สารอินทรีย์ในสิ่งมีชีวิต", "ภาพพอลิแซ็กคาไรด์สี่ชนิด A ถึง D")


ROUTE_STEMS = {
    "channel": "ภาพแสดงการลำเลียงสารเข้าสู่เซลล์สี่แบบ ด้านล่างของเยื่อหุ้มคือภายในเซลล์ ภาพใดคือการแพร่แบบฟาซิลิเทตของสารที่มีประจุ",
    "pump": "ภาพแสดงการลำเลียงสารเข้าสู่เซลล์สี่แบบ ด้านล่างของเยื่อหุ้มคือภายในเซลล์ ภาพใดใช้พลังงานจาก ATP โดยตรง",
    "melt": "ภาพแสดงการลำเลียงสารเข้าสู่เซลล์สี่แบบ ด้านล่างของเยื่อหุ้มคือภายในเซลล์ ภาพใดคือการแพร่แบบธรรมดาผ่านชั้นลิพิด",
    "ride": "ภาพแสดงการลำเลียงสารเข้าสู่เซลล์สี่แบบ ด้านล่างของเยื่อหุ้มคือภายในเซลล์ ภาพใดลำเลียงสารทวนความเข้มข้น โดยอาศัยการแพร่ของ H⁺",
}


@question_type("biology.posn2567_q10", display_name={"th": "รูปแบบการลำเลียงผ่านเยื่อหุ้มเซลล์"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงสารผ่านเซลล์")
class MembraneRoutes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ROUTE_PANELS), rng.choice(tuple(ROUTE_STEMS))
        return _panel(
            10, ROUTE_STEMS[case], spec, q10.solve(case=case, parts=spec.parts),
            "ดูว่าผ่านโปรตีนหรือไม่ แล้วเทียบจำนวนสารสองด้านของเยื่อหุ้ม",
            "การลำเลียงสารผ่านเซลล์", "ภาพการลำเลียงสารผ่านเยื่อหุ้มสี่แบบ A ถึง D")


WHEAT_STEMS = {
    "rare": "แผนภูมิแสดงสัดส่วนลูกของข้าวสาลีจากการผสมสี่คู่ เมล็ดยิ่งแดงยิ่งมีแอลลีลสีแดงมาก ภาพใดมีโอกาสได้เมล็ดสีขาว 1/64",
    "eighth": "แผนภูมิแสดงสัดส่วนลูกของข้าวสาลีจากการผสมสี่คู่ เมล็ดยิ่งแดงยิ่งมีแอลลีลสีแดงมาก ภาพใดมีโอกาสได้เมล็ดสีขาว 1/8",
    "sixteenth": "แผนภูมิแสดงสัดส่วนลูกของข้าวสาลีจากการผสมสี่คู่ เมล็ดยิ่งแดงยิ่งมีแอลลีลสีแดงมาก ภาพใดมีโอกาสได้เมล็ดสีขาว 1/16",
    "same": "แผนภูมิแสดงสัดส่วนลูกของข้าวสาลีจากการผสมสี่คู่ เมล็ดยิ่งแดงยิ่งมีแอลลีลสีแดงมาก ภาพใดลูกทุกต้นมีเมล็ดสีเดียวกัน",
}


@question_type("biology.posn2567_q11", display_name={"th": "สีเมล็ดข้าวสาลีที่ควบคุมด้วยยีนหลายคู่"},
               level=LEVEL, subject=SUBJECT, topic="พอลิยีน")
class WheatShades(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WHEAT_PANELS), rng.choice(tuple(WHEAT_STEMS))
        return _panel(
            11, WHEAT_STEMS[case], spec, q11.solve(case=case, parts=spec.parts),
            "เมล็ดสีขาวต้องไม่มีแอลลีลสีแดงเลย ให้ดูแท่งซ้ายสุด",
            "พอลิยีน", "แผนภูมิแท่งสัดส่วนสีเมล็ดของการผสมสี่คู่ A ถึง D")


SIGHT_STEMS = {
    "none": "ภาพแสดงโครโมโซมเพศของพ่อแม่สี่คู่ b คือแอลลีลด้อยของตาบอดสี คู่ใดมีลูกตาปกติทุกคน และลูกสาวทุกคนเป็นพาหะ",
    "sons": "ภาพแสดงโครโมโซมเพศของพ่อแม่สี่คู่ b คือแอลลีลด้อยของตาบอดสี คู่ใดมีโอกาสที่ลูกชายตาบอดสีครึ่งหนึ่ง แต่ไม่มีลูกสาวตาบอดสี",
    "both": "ภาพแสดงโครโมโซมเพศของพ่อแม่สี่คู่ b คือแอลลีลด้อยของตาบอดสี คู่ใดมีโอกาสได้ลูกสาวตาบอดสี",
    "all_sons": "ภาพแสดงโครโมโซมเพศของพ่อแม่สี่คู่ b คือแอลลีลด้อยของตาบอดสี คู่ใดลูกชายทุกคนตาบอดสี แต่ลูกสาวทุกคนตาปกติ",
}


@question_type("biology.posn2567_q12", display_name={"th": "การถ่ายทอดตาบอดสี"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class SightParents(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SIGHT_PANELS), rng.choice(tuple(SIGHT_STEMS))
        return _panel(
            12, SIGHT_STEMS[case], spec, q12.solve(case=case, parts=spec.parts),
            "ลูกชายได้โครโมโซม X จากแม่เท่านั้น ลูกสาวได้จากพ่อและแม่คนละหนึ่งแท่ง",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ภาพโครโมโซมเพศของพ่อแม่สี่คู่ A ถึง D")


GOUT_STEMS = {
    "three": "โรคเกาต์พบในชายที่มีจีโนไทป์ GG หรือ Gg แต่พบในหญิงที่มีจีโนไทป์ GG เท่านั้น ภาพแสดงลูกของพ่อแม่สี่คู่ คู่ใดมีโอกาสได้ลูกชายที่เป็นโรคเกาต์ 3/8",
    "half": "โรคเกาต์พบในชายที่มีจีโนไทป์ GG หรือ Gg แต่พบในหญิงที่มีจีโนไทป์ GG เท่านั้น ภาพแสดงลูกของพ่อแม่สี่คู่ คู่ใดลูกชายทุกคนเป็นโรคเกาต์ แต่ลูกสาวไม่เป็นเลย",
    "quarter": "โรคเกาต์พบในชายที่มีจีโนไทป์ GG หรือ Gg แต่พบในหญิงที่มีจีโนไทป์ GG เท่านั้น ภาพแสดงลูกของพ่อแม่สี่คู่ คู่ใดมีโอกาสได้ลูกชายที่เป็นโรคเกาต์ 1/4",
    "never": "โรคเกาต์พบในชายที่มีจีโนไทป์ GG หรือ Gg แต่พบในหญิงที่มีจีโนไทป์ GG เท่านั้น ภาพแสดงลูกของพ่อแม่สี่คู่ คู่ใดไม่มีโอกาสได้ลูกที่เป็นโรคเกาต์",
}


@question_type("biology.posn2567_q13", display_name={"th": "ลักษณะที่ขึ้นกับอิทธิพลของเพศ"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class GoutCrosses(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GOUT_PANELS), rng.choice(tuple(GOUT_STEMS))
        return _panel(
            13, GOUT_STEMS[case], spec, q13.solve(case=case, parts=spec.parts),
            "นับช่องสีฟ้าที่มี G อย่างน้อยหนึ่งตัว แล้วหารด้วยช่องทั้งหมดของลูกชายและลูกสาว",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ตารางพันเนตต์ของลูกชายและลูกสาวจากพ่อแม่สี่คู่ A ถึง D")


FAMILY_STEMS = {
    "limited": "ภาพแสดงพันธุประวัติของสี่ครอบครัว ลักษณะที่ศึกษาพบได้น้อยมาก ภาพใดพบเฉพาะในเพศชาย และพ่อถ่ายทอดให้ลูกชายได้",
    "crossed": "ภาพแสดงพันธุประวัติของสี่ครอบครัว ลักษณะที่ศึกษาพบได้น้อยมาก ภาพใดพบเฉพาะในเพศชาย แต่ลูกชายของชายที่มีลักษณะนี้ไม่มีลักษณะเลย",
    "maternal": "ภาพแสดงพันธุประวัติของสี่ครอบครัว ลักษณะที่ศึกษาพบได้น้อยมาก ภาพใดลูกทุกคนมีลักษณะตามแม่ เช่น ลักษณะจากไมโทคอนเดรีย",
    "skipped": "ภาพแสดงพันธุประวัติของสี่ครอบครัว ลักษณะที่ศึกษาพบได้น้อยมาก ภาพใดเป็นลักษณะด้อยบนออโตโซม เพราะพ่อแม่ไม่มีลักษณะแต่มีลูกสาวที่มีลักษณะ",
}


@question_type("biology.posn2567_q14", display_name={"th": "แบบแผนการถ่ายทอดจากพันธุประวัติ"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะบนโครโมโซมเพศ")
class FamilyTrees(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FAMILY_PANELS), rng.choice(tuple(FAMILY_STEMS))
        return _panel(
            14, FAMILY_STEMS[case], spec, q14.solve(case=case, parts=spec.parts),
            "ดูลูกชายของพ่อที่มีลักษณะ แล้วดูว่าผู้หญิงมีลักษณะนี้หรือไม่",
            "การถ่ายทอดลักษณะบนโครโมโซมเพศ", "พันธุประวัติสี่ครอบครัว A ถึง D สัญลักษณ์ทึบคือผู้ที่มีลักษณะ")


WALL_STEMS = {
    "pill": "ภาพแสดงผนังกระเพาะอาหารสี่สภาพ ภาพใดเกิดจากยาแก้อักเสบที่ไม่ใช่สเตอรอยด์ ซึ่งลดการสร้างเมือก",
    "germ": "ภาพแสดงผนังกระเพาะอาหารสี่สภาพ ภาพใดเป็นแผลที่เกิดจากการติดเชื้อ Helicobacter pylori",
    "stopped": "ภาพแสดงผนังกระเพาะอาหารสี่สภาพ ภาพใดเกิดเมื่อได้รับยาที่ยับยั้งการหลั่งกรด",
    "well": "ภาพแสดงผนังกระเพาะอาหารสี่สภาพ ภาพใดคือกระเพาะอาหารปกติที่หลั่งกรดและมีเมือกหนา",
}


@question_type("biology.posn2567_q15", display_name={"th": "ยาแก้อักเสบกับผนังกระเพาะอาหาร"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class StomachWalls(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WALL_PANELS), rng.choice(tuple(WALL_STEMS))
        return _panel(
            15, WALL_STEMS[case], spec, q15.solve(case=case, parts=spec.parts),
            "ดูความหนาของเมือกสีฟ้า แล้วดูปริมาณกรดและสิ่งแปลกปลอม",
            "ระบบย่อยอาหาร", "ภาพผนังกระเพาะอาหารสี่สภาพ A ถึง D")


INSECT_GUT_STEMS = {
    "teeth": "ภาพแสดงทางเดินอาหารของแมลง หมายเลขใดคือ proventriculus ซึ่งบดอาหาร",
    "store": "ภาพแสดงทางเดินอาหารของแมลง หมายเลขใดคือกระเพาะพักอาหาร",
    "absorb": "ภาพแสดงทางเดินอาหารของแมลง หมายเลขใดเป็นบริเวณหลักที่ย่อยและดูดซึมอาหาร",
    "waste": "ภาพแสดงทางเดินอาหารของแมลง หมายเลขใดทำหน้าที่ขับถ่าย ไม่ได้ย่อยอาหาร",
}


@question_type("biology.posn2567_q16", display_name={"th": "ทางเดินอาหารของแมลง"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class InsectGut(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(INSECT_GUT_PLATES), rng.choice(tuple(INSECT_GUT_STEMS))
        return _numbered(
            16, INSECT_GUT_STEMS[case], spec, q16.solve(case=case, parts=spec.parts),
            "ไล่จากปากไปทวารหนัก ส่วนที่บดอาหารมีฟันอยู่ด้านใน",
            "ระบบย่อยอาหาร", "ภาพตัดตามยาวของแมลงแสดงทางเดินอาหาร มีหมายเลข 1 ถึง 4")


ORGAN_STEMS = {
    "none": "ภาพแสดงอวัยวะที่เกี่ยวข้องกับการย่อยอาหารของคน หมายเลขใดช่วยย่อยไขมันด้วยน้ำดี แต่ไม่ได้สร้างเอนไซม์ย่อยอาหาร",
    "all": "ภาพแสดงอวัยวะที่เกี่ยวข้องกับการย่อยอาหารของคน หมายเลขใดสร้างเอนไซม์ย่อยทั้งแป้ง โปรตีน และไขมัน",
    "meat": "ภาพแสดงอวัยวะที่เกี่ยวข้องกับการย่อยอาหารของคน หมายเลขใดเป็นที่เริ่มย่อยโปรตีนในหมูปิ้ง",
    "rice": "ภาพแสดงอวัยวะที่เกี่ยวข้องกับการย่อยอาหารของคน หมายเลขใดสร้างเอนไซม์ที่เริ่มย่อยแป้งในข้าวเหนียว",
}


@question_type("biology.posn2567_q17", display_name={"th": "อวัยวะที่สร้างเอนไซม์ย่อยอาหาร"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class EnzymeOrgans(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ORGAN_PLATES), rng.choice(tuple(ORGAN_STEMS))
        return _numbered(
            17, ORGAN_STEMS[case], spec, q17.solve(case=case, parts=spec.parts),
            "แยกอวัยวะที่สร้างเอนไซม์ออกจากอวัยวะที่สร้างน้ำดี",
            "ระบบย่อยอาหาร", "ภาพอวัยวะย่อยอาหารของคน มีหมายเลข 1 ถึง 4")


GAS_STEMS = {
    "run": "ภาพแสดงความดันย่อยของแก๊สในเลือดแดง ของคนในสี่สภาพ แถบสีเขียวคือช่วงปกติ ภาพใดกระตุ้นให้หายใจเร็วและแรงขึ้น เพราะคาร์บอนไดออกไซด์สูง",
    "thin": "ภาพแสดงความดันย่อยของแก๊สในเลือดแดง ของคนในสี่สภาพ แถบสีเขียวคือช่วงปกติ ภาพใดกระตุ้นการหายใจเพราะออกซิเจนต่ำ เช่น บนภูเขาสูง",
    "over": "ภาพแสดงความดันย่อยของแก๊สในเลือดแดง ของคนในสี่สภาพ แถบสีเขียวคือช่วงปกติ ภาพใดเกิดจากการหายใจเร็วเกินความจำเป็น",
    "calm": "ภาพแสดงความดันย่อยของแก๊สในเลือดแดง ของคนในสี่สภาพ แถบสีเขียวคือช่วงปกติ ภาพใดคือขณะพัก",
}


@question_type("biology.posn2567_q18", display_name={"th": "แก๊สในเลือดกับการหายใจ"},
               level=LEVEL, subject=SUBJECT, topic="การแลกเปลี่ยนแก๊ส")
class BloodGasDials(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GAS_PANELS), rng.choice(tuple(GAS_STEMS))
        return _panel(
            18, GAS_STEMS[case], spec, q18.solve(case=case, parts=spec.parts),
            "อ่านเข็มคาร์บอนไดออกไซด์ก่อน เพราะเป็นตัวกระตุ้นหลักของศูนย์ควบคุมการหายใจ",
            "การแลกเปลี่ยนแก๊ส", "มาตรวัดความดันย่อยของคาร์บอนไดออกไซด์และออกซิเจนสี่ภาพ A ถึง D")


ANTIGEN_STEMS = {
    "both": "ภาพแสดงน้ำตาลบนผิวเม็ดเลือดแดงของคนสี่คน ภาพใดเป็นของคนที่สร้างทั้ง GTA และ GTB",
    "gta": "ภาพแสดงน้ำตาลบนผิวเม็ดเลือดแดงของคนสี่คน ภาพใดเป็นของคนที่สร้าง GTA เท่านั้น",
    "gtb": "ภาพแสดงน้ำตาลบนผิวเม็ดเลือดแดงของคนสี่คน ภาพใดเป็นของคนที่สร้าง GTB เท่านั้น",
    "neither": "ภาพแสดงน้ำตาลบนผิวเม็ดเลือดแดงของคนสี่คน ภาพใดเป็นของคนหมู่เลือด O",
}


@question_type("biology.posn2567_q19", display_name={"th": "เอนไซม์กับแอนติเจนหมู่เลือด"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class AntigenSugars(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ANTIGEN_PANELS), rng.choice(tuple(ANTIGEN_STEMS))
        return _panel(
            19, ANTIGEN_STEMS[case], spec, q19.solve(case=case, parts=spec.parts),
            "ดูน้ำตาลปลายสายว่าเป็นสี่เหลี่ยม วงกลม ทั้งสองแบบ หรือไม่มี",
            "ระบบหมุนเวียนเลือด", "ภาพเม็ดเลือดแดงสี่เซลล์ A ถึง D พร้อมสายน้ำตาลบนผิว")


LUNG_STEMS = {
    "low": "ภาพแสดงการแลกเปลี่ยนแก๊สที่ถุงลม หมายเลขใดมีความดันย่อยของออกซิเจนราว 40 mmHg",
    "bright": "ภาพแสดงการแลกเปลี่ยนแก๊สที่ถุงลม หมายเลขใดคือเลือดที่มีความดันย่อยของออกซิเจนราว 104 mmHg",
    "sac": "ภาพแสดงการแลกเปลี่ยนแก๊สที่ถุงลม หมายเลขใดคืออากาศที่มีความดันย่อยของออกซิเจนราว 104 mmHg",
    "sky": "ภาพแสดงการแลกเปลี่ยนแก๊สที่ถุงลม หมายเลขใดมีความดันย่อยของออกซิเจนสูงที่สุด ราว 160 mmHg",
}


@question_type("biology.posn2567_q20", display_name={"th": "ความดันย่อยของออกซิเจนที่ถุงลม"},
               level=LEVEL, subject=SUBJECT, topic="การแลกเปลี่ยนแก๊ส")
class LungOxygen(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LUNG_PLATES), rng.choice(tuple(LUNG_STEMS))
        return _numbered(
            20, LUNG_STEMS[case], spec, q20.solve(case=case, parts=spec.parts),
            "ออกซิเจนแพร่จากที่ความดันย่อยสูงไปต่ำ จนเลือดกับถุงลมใกล้เคียงกัน",
            "การแลกเปลี่ยนแก๊ส", "ภาพถุงลมและหลอดเลือดฝอย มีหมายเลข 1 ถึง 4")


UPTAKE_STEMS = {
    "packed": "ภาพแสดงการดูดซึมสารจากโพรงลำไส้เล็ก ผ่านเซลล์บุผิวสี่แบบ ภาพใดคือการดูดซึมวิตามิน A E และ K",
    "carried": "ภาพแสดงการดูดซึมสารจากโพรงลำไส้เล็ก ผ่านเซลล์บุผิวสี่แบบ ภาพใดคือวิตามินที่ละลายน้ำ ซึ่งผ่านโปรตีนตัวพาโดยไม่อาศัย chylomicron",
    "escorted": "ภาพแสดงการดูดซึมสารจากโพรงลำไส้เล็ก ผ่านเซลล์บุผิวสี่แบบ ภาพใดคือวิตามิน B12 ซึ่งต้องจับกับ intrinsic factor ก่อน",
    "short": "ภาพแสดงการดูดซึมสารจากโพรงลำไส้เล็ก ผ่านเซลล์บุผิวสี่แบบ ภาพใดคือกรดไขมันสายสั้น ซึ่งผ่านเยื่อหุ้มแล้วเข้าหลอดเลือดฝอยได้เลย",
}


@question_type("biology.posn2567_q21", display_name={"th": "การดูดซึมวิตามินที่ลำไส้เล็ก"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class VitaminRoutes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(UPTAKE_PANELS), rng.choice(tuple(UPTAKE_STEMS))
        return _panel(
            21, UPTAKE_STEMS[case], spec, q21.solve(case=case, parts=spec.parts),
            "ดูว่าสารถูกห่อเป็นก้อนหรือไม่ แล้วดูว่าออกไปทางหลอดเลือดหรือหลอดน้ำเหลือง",
            "ระบบย่อยอาหาร", "ภาพเซลล์บุผิวลำไส้เล็กดูดซึมสารสี่แบบ A ถึง D")


TRAP_STEMS = {
    "waits": "ภาพแสดงใบของกาบหอยแครงสี่ภาพ ตัวเลขคือจำนวนครั้งที่ขนสัมผัสถูกแตะ ภาพใดแสดงว่าการแตะขนเพียงครั้งเดียว ยังไม่ทำให้ฝาหุบ",
    "cage": "ภาพแสดงใบของกาบหอยแครงสี่ภาพ ตัวเลขคือจำนวนครั้งที่ขนสัมผัสถูกแตะ ภาพใดฝาเพิ่งหุบ แมลงตัวเล็กยังลอดออกได้",
    "digests": "ภาพแสดงใบของกาบหอยแครงสี่ภาพ ตัวเลขคือจำนวนครั้งที่ขนสัมผัสถูกแตะ ภาพใดฝาปิดสนิทและหลั่งเอนไซม์ย่อยแมลง",
    "ready": "ภาพแสดงใบของกาบหอยแครงสี่ภาพ ตัวเลขคือจำนวนครั้งที่ขนสัมผัสถูกแตะ ภาพใดยังไม่มีการกระตุ้น",
}


@question_type("biology.posn2567_q22", display_name={"th": "การหุบของกาบหอยแครง"},
               level=LEVEL, subject=SUBJECT, topic="ฮอร์โมนพืชและการตอบสนอง")
class FlytrapStates(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TRAP_PANELS), rng.choice(tuple(TRAP_STEMS))
        return _panel(
            22, TRAP_STEMS[case], spec, q22.solve(case=case, parts=spec.parts),
            "ดูจำนวนครั้งที่แตะขน แล้วดูว่าขอบใบกางอยู่ ประสานกันหลวม ๆ หรือปิดสนิท",
            "ฮอร์โมนพืชและการตอบสนอง", "ภาพด้านข้างของใบกาบหอยแครงสี่สภาพ A ถึง D")


CUTTING_STEMS = {
    "rooted": "ภาพแสดงกิ่งปักชำในน้ำ ที่มีสารควบคุมการเจริญเติบโตต่างกัน ภาพใดได้รับสารที่เหมาะเป็นน้ำยาเร่งราก",
    "blocked": "ภาพแสดงกิ่งปักชำในน้ำ ที่มีสารควบคุมการเจริญเติบโตต่างกัน ภาพใดแสดงว่า auxin ที่เข้มข้นเกินไปยับยั้งการเจริญเติบโต",
    "shoots": "ภาพแสดงกิ่งปักชำในน้ำ ที่มีสารควบคุมการเจริญเติบโตต่างกัน ภาพใดได้รับ cytokinin ซึ่งชักนำให้เกิดยอด เหมือนผลของน้ำมะพร้าว",
    "control": "ภาพแสดงกิ่งปักชำในน้ำ ที่มีสารควบคุมการเจริญเติบโตต่างกัน ภาพใดเป็นชุดควบคุม",
}


@question_type("biology.posn2567_q23", display_name={"th": "สารเร่งรากของกิ่งปักชำ"},
               level=LEVEL, subject=SUBJECT, topic="ฮอร์โมนพืชและการตอบสนอง")
class CuttingRoots(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CUTTING_PANELS), rng.choice(tuple(CUTTING_STEMS))
        return _panel(
            23, CUTTING_STEMS[case], spec, q23.solve(case=case, parts=spec.parts),
            "ดูสีและจำนวนจุดในน้ำ แล้วนับรากและยอดใหม่",
            "ฮอร์โมนพืชและการตอบสนอง", "ภาพกิ่งปักชำในน้ำสี่ภาชนะ A ถึง D")


DAY_STEMS = {
    "short_day": "ภาพแสดงพืชสองชนิดที่ได้รับแสงต่างกันใน 24 ชั่วโมง เส้นประคือช่วงวันวิกฤต ภาพใดคือพืชวันสั้นที่กำลังออกดอก",
    "long_day": "ภาพแสดงพืชสองชนิดที่ได้รับแสงต่างกันใน 24 ชั่วโมง เส้นประคือช่วงวันวิกฤต ภาพใดคือพืชวันยาวที่กำลังออกดอก",
    "summer": "ภาพแสดงพืชสองชนิดที่ได้รับแสงต่างกันใน 24 ชั่วโมง เส้นประคือช่วงวันวิกฤต ภาพใดคือพืชวันสั้นที่ไม่ออกดอก เพราะกลางวันยาวเกินช่วงวันวิกฤต",
    "winter": "ภาพแสดงพืชสองชนิดที่ได้รับแสงต่างกันใน 24 ชั่วโมง เส้นประคือช่วงวันวิกฤต ภาพใดคือพืชวันยาวที่ไม่ออกดอก เพราะกลางวันสั้นกว่าช่วงวันวิกฤต",
}


@question_type("biology.posn2567_q24", display_name={"th": "ช่วงวันกับการออกดอก"},
               level=LEVEL, subject=SUBJECT, topic="ฮอร์โมนพืชและการตอบสนอง")
class DayLengthPlants(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DAY_PANELS), rng.choice(tuple(DAY_STEMS))
        return _panel(
            24, DAY_STEMS[case], spec, q24.solve(case=case, parts=spec.parts),
            "เทียบปลายแถบสีเหลืองกับเส้นประ แล้วดูว่ามีดอกหรือไม่",
            "ฮอร์โมนพืชและการตอบสนอง", "ภาพพืชสองชนิดภายใต้ช่วงแสงสองแบบ รวมสี่ภาพ A ถึง D")


TEAM_STEMS = {
    "tall": "ภาพแสดงผลของฮอร์โมนพืชสองชนิด ต่อกระบวนการสี่แบบ ภาพใดอธิบายการทำงานของ auxin กับ gibberellin ต่อความสูงของลำต้น",
    "bushy": "ภาพแสดงผลของฮอร์โมนพืชสองชนิด ต่อกระบวนการสี่แบบ ภาพใดอธิบายการทำงานของ auxin ที่ต้านกับ cytokinin",
    "grain": "ภาพแสดงผลของฮอร์โมนพืชสองชนิด ต่อกระบวนการสี่แบบ ภาพใดอธิบายการทำงานของ gibberellin ที่ต้านกับ abscisic acid",
    "autumn": "ภาพแสดงผลของฮอร์โมนพืชสองชนิด ต่อกระบวนการสี่แบบ ภาพใดอธิบายผลของ ethylene กับ abscisic acid ต่ออวัยวะที่แก่",
}


@question_type("biology.posn2567_q25", display_name={"th": "ฮอร์โมนพืชที่เสริมหรือต้านกัน"},
               level=LEVEL, subject=SUBJECT, topic="ฮอร์โมนพืชและการตอบสนอง")
class HormoneTeams(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TEAM_PANELS), rng.choice(tuple(TEAM_STEMS))
        return _panel(
            25, TEAM_STEMS[case], spec, q25.solve(case=case, parts=spec.parts),
            "ดูก่อนว่าเป็นกระบวนการใด แล้วดูว่าสัญลักษณ์เป็นลูกศรหรือเส้นขวาง",
            "ฮอร์โมนพืชและการตอบสนอง", "ภาพกระบวนการของพืชสี่แบบ A ถึง D มีฮอร์โมน 1 และ 2 กำกับ")


FLOWER_STEMS = {
    "one_sex": "ภาพแสดงดอกผ่าครึ่งสี่แบบ ภาพใดเป็นดอกไม่สมบูรณ์ เพราะขาดเกสรเพศเมีย",
    "beneath": "ภาพแสดงดอกผ่าครึ่งสี่แบบ ภาพใดมีรังไข่อยู่ใต้วงกลีบ เช่น ดอกพลับพลึง",
    "axis": "ภาพแสดงดอกผ่าครึ่งสี่แบบ ภาพใดมีเกสรเพศเมียหลายอันเรียงบนแกนยาว เช่น ดอกจำปี",
    "sunk": "ภาพแสดงดอกผ่าครึ่งสี่แบบ ภาพใดมีเกสรเพศเมียหลายอันฝังอยู่ในฐานรองดอก เช่น ดอกบัวหลวง",
}


@question_type("biology.posn2567_q26", display_name={"th": "ชนิดของดอกไม้"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class FlowerHalves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FLOWER_PANELS), rng.choice(tuple(FLOWER_STEMS))
        return _panel(
            26, FLOWER_STEMS[case], spec, q26.solve(case=case, parts=spec.parts),
            "หารังไข่สีเขียวก่อน ดูว่ามีหรือไม่ มีกี่อัน และอยู่เหนือหรือใต้กลีบ",
            "การสืบพันธุ์ของพืชดอก", "ภาพดอกไม้ผ่าครึ่งสี่แบบ A ถึง D")


GRAIN_STEMS = {
    "food": "ภาพแสดงเมล็ดธัญพืชผ่าครึ่งขณะงอก หมายเลขใดเป็นแหล่งอาหาร ที่เอ็มบริโอใช้ในการเจริญเติบโต",
    "signal": "ภาพแสดงเมล็ดธัญพืชผ่าครึ่งขณะงอก หมายเลขใดหลั่ง gibberellin หลังเมล็ดดูดน้ำ",
    "enzyme": "ภาพแสดงเมล็ดธัญพืชผ่าครึ่งขณะงอก หมายเลขใดตอบสนองต่อ gibberellin โดยหลั่ง α-amylase",
    "uptake": "ภาพแสดงเมล็ดธัญพืชผ่าครึ่งขณะงอก หมายเลขใดคือใบเลี้ยงที่ดูดซึมน้ำตาลส่งให้เอ็มบริโอ",
}


@question_type("biology.posn2567_q27", display_name={"th": "การงอกของเมล็ดธัญพืช"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class GrainSignals(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GRAIN_PLATES), rng.choice(tuple(GRAIN_STEMS))
        return _numbered(
            27, GRAIN_STEMS[case], spec, q27.solve(case=case, parts=spec.parts),
            "ไล่ตามลูกศร GA ไปยังชั้นที่หลั่งเอนไซม์ แล้วดูทิศทางของน้ำตาล",
            "การสืบพันธุ์ของพืชดอก", "ภาพเมล็ดธัญพืชผ่าครึ่ง มีลูกศรและหมายเลข 1 ถึง 4")


FRUIT_STEMS = {
    "wall": "ภาพแสดงผลไม้ผ่าครึ่งสี่ชนิด ลูกศรชี้ส่วนที่รับประทาน ภาพใดส่วนนั้นเจริญมาจากผนังรังไข่",
    "aril": "ภาพแสดงผลไม้ผ่าครึ่งสี่ชนิด ลูกศรชี้ส่วนที่รับประทาน ภาพใดส่วนนั้นคือเยื่อหุ้มเมล็ด (aril) ซึ่งเจริญจากก้านออวุล",
    "base": "ภาพแสดงผลไม้ผ่าครึ่งสี่ชนิด ลูกศรชี้ส่วนที่รับประทาน ภาพใดส่วนนั้นเจริญมาจากฐานรองดอก",
    "store": "ภาพแสดงผลไม้ผ่าครึ่งสี่ชนิด ลูกศรชี้ส่วนที่รับประทาน ภาพใดส่วนนั้นคือเอนโดสเปิร์ม",
}


@question_type("biology.posn2567_q28", display_name={"th": "ส่วนที่รับประทานของผลไม้"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class EdibleOrigins(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FRUIT_PANELS), rng.choice(tuple(FRUIT_STEMS))
        return _panel(
            28, FRUIT_STEMS[case], spec, q28.solve(case=case, parts=spec.parts),
            "หาตำแหน่งเมล็ดก่อน แล้วดูว่าลูกศรชี้ส่วนที่อยู่นอกหรือในเมล็ด",
            "การสืบพันธุ์ของพืชดอก", "ภาพผลไม้ผ่าครึ่งสี่ชนิด A ถึง D พร้อมลูกศร")


GENERATION_STEMS = {
    "haploid": "ภาพแสดงระยะ 2n และระยะ n ของพืชสี่กลุ่ม ภาพใดมีระยะที่มีโครโมโซมชุดเดียวเด่นและอยู่นานที่สุด",
    "both_free": "ภาพแสดงระยะ 2n และระยะ n ของพืชสี่กลุ่ม ภาพใดมีระยะ 2n เด่น แต่ระยะ n ยังอยู่เป็นอิสระได้",
    "double": "ภาพแสดงระยะ 2n และระยะ n ของพืชสี่กลุ่ม ภาพใดมีการปฏิสนธิซ้อน",
    "bare": "ภาพแสดงระยะ 2n และระยะ n ของพืชสี่กลุ่ม ภาพใดสร้างเมล็ดได้ แต่ไม่มีการปฏิสนธิซ้อน",
}


@question_type("biology.posn2567_q29", display_name={"th": "วัฏจักรชีวิตแบบสลับของพืช"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class GenerationPairs(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GENERATION_PANELS), rng.choice(tuple(GENERATION_STEMS))
        return _panel(
            29, GENERATION_STEMS[case], spec, q29.solve(case=case, parts=spec.parts),
            "ดูว่าระยะ n เป็นต้นที่อยู่ได้เอง หรือซ่อนอยู่ในออวุล",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพระยะ 2n และ n ของพืชสี่กลุ่ม A ถึง D")


BRAIN_STEMS = {
    "relay": "ภาพแสดงสมองของคนผ่าตามแนวกลาง หมายเลขใดเป็นศูนย์รวมกระแสประสาท แล้วแยกส่งไปยังสมองส่วนที่เกี่ยวข้อง",
    "steady": "ภาพแสดงสมองของคนผ่าตามแนวกลาง หมายเลขใดควบคุมการทรงตัวและประสานการเคลื่อนไหว",
    "eyes": "ภาพแสดงสมองของคนผ่าตามแนวกลาง หมายเลขใดเกี่ยวข้องกับการเคลื่อนไหวของลูกตา และการปรับรูม่านตา",
    "thermostat": "ภาพแสดงสมองของคนผ่าตามแนวกลาง หมายเลขใดควบคุมอุณหภูมิร่างกาย ความหิว และการหลั่งฮอร์โมนจากต่อมใต้สมอง",
}


@question_type("biology.posn2567_q30", display_name={"th": "ศูนย์รวมกระแสประสาทในสมอง"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาทและอวัยวะรับความรู้สึก")
class BrainHubs(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BRAIN_PLATES), rng.choice(tuple(BRAIN_STEMS))
        return _numbered(
            30, BRAIN_STEMS[case], spec, q30.solve(case=case, parts=spec.parts),
            "ศูนย์รวมกระแสประสาทเป็นก้อนกลางสมอง อยู่เหนือส่วนที่ติดกับต่อมใต้สมอง",
            "ระบบประสาทและอวัยวะรับความรู้สึก", "ภาพสมองผ่าตามแนวกลาง มีหมายเลข 1 ถึง 4")


SYNAPSE_STEMS = {
    "limp": "ภาพแสดงปลายประสาทที่เชื่อมกับเซลล์กล้ามเนื้อสี่แบบ ภาพใดเกิดจาก botulinum toxin ซึ่งยับยั้งการหลั่ง acetylcholine",
    "plugged": "ภาพแสดงปลายประสาทที่เชื่อมกับเซลล์กล้ามเนื้อสี่แบบ ภาพใดเกิดจากสารที่แย่งจับตัวรับของ acetylcholine",
    "piling": "ภาพแสดงปลายประสาทที่เชื่อมกับเซลล์กล้ามเนื้อสี่แบบ ภาพใดกล้ามเนื้อหดเกร็ง เพราะ acetylcholine ไม่ถูกสลาย",
    "usual": "ภาพแสดงปลายประสาทที่เชื่อมกับเซลล์กล้ามเนื้อสี่แบบ ภาพใดทำงานเป็นปกติ",
}


@question_type("biology.posn2567_q31", display_name={"th": "สารพิษที่รอยต่อประสาทกับกล้ามเนื้อ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาทและอวัยวะรับความรู้สึก")
class SynapseBlocks(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SYNAPSE_PANELS), rng.choice(tuple(SYNAPSE_STEMS))
        return _panel(
            31, SYNAPSE_STEMS[case], spec, q31.solve(case=case, parts=spec.parts),
            "ดูว่ามีสารในช่องไซแนปส์หรือไม่ แล้วดูว่าตัวรับหรือเอนไซม์ถูกขัดขวางหรือไม่",
            "ระบบประสาทและอวัยวะรับความรู้สึก", "ภาพรอยต่อประสาทกับกล้ามเนื้อสี่แบบ A ถึง D")


SOURCE_STEMS = {
    "tremor": "ภาพแสดงแหล่งสร้างสารสื่อสารในสมองของคน หมายเลขใดเมื่อเซลล์ประสาทเสื่อมลง ทำให้ dopamine ลดลงและเกิดโรคพาร์คินสัน",
    "mood": "ภาพแสดงแหล่งสร้างสารสื่อสารในสมองของคน หมายเลขใดคือกลุ่มเซลล์ในก้านสมอง ที่สร้าง serotonin เป็นหลัก",
    "night": "ภาพแสดงแหล่งสร้างสารสื่อสารในสมองของคน หมายเลขใดหลั่ง melatonin มากในเวลากลางคืน",
    "relief": "ภาพแสดงแหล่งสร้างสารสื่อสารในสมองของคน หมายเลขใดคือต่อมที่หลั่ง endorphin เข้าสู่เลือด",
}


@question_type("biology.posn2567_q32", display_name={"th": "แหล่งสร้างสารสื่อสารในสมอง"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาทและอวัยวะรับความรู้สึก")
class TransmitterSources(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SOURCE_PLATES), rng.choice(tuple(SOURCE_STEMS))
        return _numbered(
            32, SOURCE_STEMS[case], spec, q32.solve(case=case, parts=spec.parts),
            "เซลล์ที่สร้าง dopamine เป็นแถบสีดำในสมองส่วนกลาง",
            "ระบบประสาทและอวัยวะรับความรู้สึก", "ภาพสมองผ่าตามแนวกลาง มีหมายเลข 1 ถึง 4")


PLAN_STEMS = {
    "ladder": "ภาพแสดงระบบประสาทของสัตว์สี่ชนิด ภาพใดมีปมประสาทที่หัว และมีเส้นประสาทเรียงคล้ายขั้นบันได",
    "chain": "ภาพแสดงระบบประสาทของสัตว์สี่ชนิด ภาพใดมีปมประสาทที่หัว และมีปมประสาทเรียงตามแนวท้องของลำตัว",
    "net": "ภาพแสดงระบบประสาทของสัตว์สี่ชนิด ภาพใดมีเพียงร่างแหประสาท ไม่มีปมประสาท",
    "ring": "ภาพแสดงระบบประสาทของสัตว์สี่ชนิด ภาพใดมีวงแหวนประสาท และเส้นประสาทแยกไปตามแขน",
}


@question_type("biology.posn2567_q33", display_name={"th": "ระบบประสาทของสัตว์ไม่มีกระดูกสันหลัง"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาทและอวัยวะรับความรู้สึก")
class NervePlans(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PLAN_PANELS), rng.choice(tuple(PLAN_STEMS))
        return _panel(
            33, PLAN_STEMS[case], spec, q33.solve(case=case, parts=spec.parts),
            "ปมประสาทคือจุดสีเหลือง ดูว่าอยู่ที่หัวหรือไม่ แล้วดูแนวเส้นประสาทสีส้ม",
            "ระบบประสาทและอวัยวะรับความรู้สึก", "ภาพสัตว์สี่ชนิด A ถึง D แสดงแนวเส้นประสาท")


MESSENGER_STEMS = {
    "synapse": "ภาพแสดงการส่งสารจากเซลล์หนึ่งไปยังอีกเซลล์หนึ่งสี่แบบ ภาพใดคือสารสื่อประสาท เช่น acetylcholine และ serotonin",
    "cortex": "ภาพแสดงการส่งสารจากเซลล์หนึ่งไปยังอีกเซลล์หนึ่งสี่แบบ ภาพใดคือฮอร์โมนสเตอรอยด์ เช่น cortisone",
    "both": "ภาพแสดงการส่งสารจากเซลล์หนึ่งไปยังอีกเซลล์หนึ่งสี่แบบ ภาพใดคือฮอร์โมนที่เซลล์ประสาทหลั่งเข้าสู่เลือด เช่น oxytocin",
    "near": "ภาพแสดงการส่งสารจากเซลล์หนึ่งไปยังอีกเซลล์หนึ่งสี่แบบ ภาพใดคือสารที่ออกฤทธิ์กับเซลล์ใกล้เคียง โดยไม่ผ่านเลือดและไม่ได้มาจากเซลล์ประสาท",
}


@question_type("biology.posn2567_q34", display_name={"th": "สารสื่อประสาทกับฮอร์โมน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาทและอวัยวะรับความรู้สึก")
class MessengerRoutes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MESSENGER_PANELS), rng.choice(tuple(MESSENGER_STEMS))
        return _panel(
            34, MESSENGER_STEMS[case], spec, q34.solve(case=case, parts=spec.parts),
            "ดูว่าเซลล์ที่หลั่งเป็นเซลล์ประสาทหรือไม่ แล้วดูว่าสารผ่านเลือดหรือไม่",
            "ระบบประสาทและอวัยวะรับความรู้สึก", "ภาพการส่งสารระหว่างเซลล์สี่แบบ A ถึง D")


CONE_STEMS = {
    "dim": "กราฟแสดงการดูดกลืนแสงของเซลล์รับแสง สี่ชนิดในจอตาคน เส้นประคือเซลล์รูปแท่ง หมายเลขใดมีโรดอพซิน และใช้มองเห็นในที่สลัว",
    "short": "กราฟแสดงการดูดกลืนแสงของเซลล์รับแสง สี่ชนิดในจอตาคน เส้นประคือเซลล์รูปแท่ง หมายเลขใดคือเซลล์รูปกรวยที่ไวต่อแสงสีน้ำเงิน",
    "middle": "กราฟแสดงการดูดกลืนแสงของเซลล์รับแสง สี่ชนิดในจอตาคน เส้นประคือเซลล์รูปแท่ง หมายเลขใดคือเซลล์รูปกรวยที่ไวต่อแสงสีเขียว",
    "long": "กราฟแสดงการดูดกลืนแสงของเซลล์รับแสง สี่ชนิดในจอตาคน เส้นประคือเซลล์รูปแท่ง หมายเลขใดคือเซลล์รูปกรวยสีแดง ซึ่งดูดกลืนแสงความยาวคลื่นยาวที่สุด",
}


@question_type("biology.posn2567_q35", display_name={"th": "เซลล์รูปแท่งและเซลล์รูปกรวย"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาทและอวัยวะรับความรู้สึก")
class ConeSpectra(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CONE_PLATES), rng.choice(tuple(CONE_STEMS))
        return _numbered(
            35, CONE_STEMS[case], spec, q35.solve(case=case, parts=spec.parts),
            "อ่านความยาวคลื่นตรงยอดของแต่ละเส้น แล้วเทียบกับแถบสี",
            "ระบบประสาทและอวัยวะรับความรู้สึก", "กราฟการดูดกลืนแสงของเซลล์รับแสงสี่ชนิด มีหมายเลข 1 ถึง 4")


PAPILLA_STEMS = {
    "rough": "ภาพแสดงภาคตัดของปุ่มลิ้นสี่ชนิด ภาพใดไม่มีตุ่มรับรส จึงทำหน้าที่เพิ่มความสากของลิ้น",
    "mushroom": "ภาพแสดงภาคตัดของปุ่มลิ้นสี่ชนิด ภาพใดมีรูปคล้ายดอกเห็ด และมีตุ่มรับรสอยู่ด้านบน",
    "moat": "ภาพแสดงภาคตัดของปุ่มลิ้นสี่ชนิด ภาพใดเป็นปุ่มใหญ่ที่มีร่องล้อมรอบ พบที่โคนลิ้น",
    "folds": "ภาพแสดงภาคตัดของปุ่มลิ้นสี่ชนิด ภาพใดเป็นรอยพับขนานกันที่ขอบลิ้น",
}


@question_type("biology.posn2567_q36", display_name={"th": "ปุ่มลิ้นและตุ่มรับรส"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาทและอวัยวะรับความรู้สึก")
class TastePapillae(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PAPILLA_PANELS), rng.choice(tuple(PAPILLA_STEMS))
        return _panel(
            36, PAPILLA_STEMS[case], spec, q36.solve(case=case, parts=spec.parts),
            "หาตุ่มรับรสสีเหลืองก่อน แล้วดูรูปร่างของปุ่มลิ้น",
            "ระบบประสาทและอวัยวะรับความรู้สึก", "ภาพภาคตัดปุ่มลิ้นสี่ชนิด A ถึง D")


TRIGGER_STEMS = {
    "hearing": "ภาพแสดงหน่วยรับความรู้สึกสี่ชนิดขณะถูกกระตุ้น ภาพใดคือหน่วยรับแรงกล ซึ่งทำหน้าที่เกี่ยวกับการได้ยินในหูชั้นใน",
    "pain": "ภาพแสดงหน่วยรับความรู้สึกสี่ชนิดขณะถูกกระตุ้น ภาพใดคือหน่วยรับความเจ็บปวด",
    "chemical": "ภาพแสดงหน่วยรับความรู้สึกสี่ชนิดขณะถูกกระตุ้น ภาพใดคือหน่วยรับสารเคมี",
    "light": "ภาพแสดงหน่วยรับความรู้สึกสี่ชนิดขณะถูกกระตุ้น ภาพใดคือหน่วยรับแสง",
}


@question_type("biology.posn2567_q37", display_name={"th": "ชนิดของหน่วยรับความรู้สึก"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาทและอวัยวะรับความรู้สึก")
class ReceptorTriggers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TRIGGER_PANELS), rng.choice(tuple(TRIGGER_STEMS))
        return _panel(
            37, TRIGGER_STEMS[case], spec, q37.solve(case=case, parts=spec.parts),
            "ดูว่าสิ่งที่มากระทบคือแรง การบาดเจ็บ โมเลกุล หรือแสง",
            "ระบบประสาทและอวัยวะรับความรู้สึก", "ภาพหน่วยรับความรู้สึกสี่ชนิด A ถึง D")


AGENT_STEMS = {
    "cell": "ภาพแสดงสิ่งที่ก่อโรคได้สี่แบบ โดยไม่ได้วาดตามขนาดจริง ภาพใดเป็นเซลล์",
    "coat": "ภาพแสดงสิ่งที่ก่อโรคได้สี่แบบ โดยไม่ได้วาดตามขนาดจริง ภาพใดไม่ใช่เซลล์ แต่มีทั้งกรดนิวคลีอิกและโปรตีน",
    "bare": "ภาพแสดงสิ่งที่ก่อโรคได้สี่แบบ โดยไม่ได้วาดตามขนาดจริง ภาพใดเป็น RNA เปล่า และก่อโรคในพืช",
    "folded": "ภาพแสดงสิ่งที่ก่อโรคได้สี่แบบ โดยไม่ได้วาดตามขนาดจริง ภาพใดเป็นโปรตีนที่ม้วนพับผิดรูป และไม่มีกรดนิวคลีอิก",
}


@question_type("biology.posn2567_q38", display_name={"th": "ไวรัส แบคทีเรีย ไวรอยด์ และพริออน"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class TinyAgents(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(AGENT_PANELS), rng.choice(tuple(AGENT_STEMS))
        return _panel(
            38, AGENT_STEMS[case], spec, q38.solve(case=case, parts=spec.parts),
            "สีแดงคือกรดนิวคลีอิก สีฟ้าคือโปรตีน แล้วดูว่ามีเยื่อหุ้มเซลล์หรือไม่",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพสิ่งที่ก่อโรคสี่แบบ A ถึง D")


PROTIST_STEMS = {
    "no_mito": "ภาพแสดงโพรทิสต์เซลล์เดียวสี่ชนิด ภาพใดแสดงว่าโพรทิสต์บางชนิด ไม่มีไมโทคอนเดรียที่ใช้หายใจ และมีสองนิวเคลียสขนาดเท่ากัน",
    "green": "ภาพแสดงโพรทิสต์เซลล์เดียวสี่ชนิด ภาพใดมีแฟลเจลลัม และมีคลอโรพลาสต์ที่มีเยื่อหุ้มสามชั้น",
    "cilia": "ภาพแสดงโพรทิสต์เซลล์เดียวสี่ชนิด ภาพใดเคลื่อนที่ด้วยซิเลีย และมีนิวเคลียสใหญ่กับนิวเคลียสเล็ก",
    "glass": "ภาพแสดงโพรทิสต์เซลล์เดียวสี่ชนิด ภาพใดมีผนังเซลล์ที่มีซิลิกา",
}


@question_type("biology.posn2567_q39", display_name={"th": "ลักษณะของโพรทิสต์"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class ProtistCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PROTIST_PANELS), rng.choice(tuple(PROTIST_STEMS))
        return _panel(
            39, PROTIST_STEMS[case], spec, q39.solve(case=case, parts=spec.parts),
            "ดูโครงสร้างที่ใช้เคลื่อนที่ จำนวนนิวเคลียส และเปลือกหุ้ม",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพโพรทิสต์สี่ชนิด A ถึง D")


FUNGUS_STEMS = {
    "swims": "ภาพแสดงฟังไจสี่แบบ ภาพใดมีเซลล์สืบพันธุ์ที่มีแฟลเจลลัม",
    "single": "ภาพแสดงฟังไจสี่แบบ ภาพใดเป็นเซลล์เดี่ยว และแตกหน่อได้",
    "spores": "ภาพแสดงฟังไจสี่แบบ ภาพใดเป็นเส้นใย และสร้างสปอร์ที่ปลายก้าน",
    "partner": "ภาพแสดงฟังไจสี่แบบ ภาพใดคือไมคอร์ไรซา ซึ่งอยู่ร่วมกับรากพืช",
}


@question_type("biology.posn2567_q40", display_name={"th": "รูปแบบของฟังไจ"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class FungusForms(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FUNGUS_PANELS), rng.choice(tuple(FUNGUS_STEMS))
        return _panel(
            40, FUNGUS_STEMS[case], spec, q40.solve(case=case, parts=spec.parts),
            "ดูว่าเป็นเซลล์เดี่ยวหรือเส้นใย แล้วดูลักษณะของสปอร์และรากพืช",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพฟังไจสี่แบบ A ถึง D")


VASCULAR_STEMS = {
    "spores": "ภาพแสดงพืชมีท่อลำเลียงสี่กลุ่ม พร้อมใบขยาย ภาพใดอยู่ในกลุ่ม monilophytes ซึ่งมี megaphyll แต่ไม่สร้างเมล็ด",
    "one_vein": "ภาพแสดงพืชมีท่อลำเลียงสี่กลุ่ม พร้อมใบขยาย ภาพใดมีใบแบบ microphyll",
    "naked": "ภาพแสดงพืชมีท่อลำเลียงสี่กลุ่ม พร้อมใบขยาย ภาพใดสร้างเมล็ดที่ไม่มีรังไข่หุ้ม",
    "covered": "ภาพแสดงพืชมีท่อลำเลียงสี่กลุ่ม พร้อมใบขยาย ภาพใดมีเมล็ดเจริญอยู่ภายในผล",
}


@question_type("biology.posn2567_q41", display_name={"th": "กลุ่มของพืชมีท่อลำเลียง"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class VascularGroups(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(VASCULAR_PANELS), rng.choice(tuple(VASCULAR_STEMS))
        return _panel(
            41, VASCULAR_STEMS[case], spec, q41.solve(case=case, parts=spec.parts),
            "นับเส้นใบในภาพขยายก่อน แล้วหาอับสปอร์ เมล็ด หรือผล",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพพืชมีท่อลำเลียงสี่กลุ่ม A ถึง D พร้อมใบขยาย")


OPENING_STEMS = {
    "proto": "ภาพแสดงเอ็มบริโอของสัตว์ บางภาพเป็นระยะ 8 เซลล์มองจากด้านบน บางภาพเป็นระยะที่ทางเดินอาหารกำลังเกิด ภาพใดคือสัตว์ที่ช่องแรกเจริญเป็นปาก เช่น แมลง",
    "deutero": "ภาพแสดงเอ็มบริโอของสัตว์ บางภาพเป็นระยะ 8 เซลล์มองจากด้านบน บางภาพเป็นระยะที่ทางเดินอาหารกำลังเกิด ภาพใดคือสัตว์ที่ช่องแรกเจริญเป็นทวารหนัก เช่น ดาวทะเลและเต่า",
    "twisted": "ภาพแสดงเอ็มบริโอของสัตว์ บางภาพเป็นระยะ 8 เซลล์มองจากด้านบน บางภาพเป็นระยะที่ทางเดินอาหารกำลังเกิด ภาพใดแบ่งเซลล์แบบเกลียว ซึ่งพบในหอยและแม่เพรียง",
    "stacked": "ภาพแสดงเอ็มบริโอของสัตว์ บางภาพเป็นระยะ 8 เซลล์มองจากด้านบน บางภาพเป็นระยะที่ทางเดินอาหารกำลังเกิด ภาพใดแบ่งเซลล์แบบรัศมี ซึ่งพบในเม่นทะเล",
}


@question_type("biology.posn2567_q42", display_name={"th": "การเกิดช่องปากและทวารหนัก"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class FirstOpenings(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(OPENING_PANELS), rng.choice(tuple(OPENING_STEMS))
        return _panel(
            42, OPENING_STEMS[case], spec, q42.solve(case=case, parts=spec.parts),
            "ระยะ 8 เซลล์ให้ดูว่าเซลล์ชั้นบนวางตรงหรือเยื้อง ส่วนระยะเกิดทางเดินอาหารให้ดูว่าช่องที่เปิดอยู่แล้วเป็นอะไร",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพเอ็มบริโอสี่ภาพ A ถึง D")


SECTION_STEMS = {
    "rod": "ภาพแสดงลำตัวตัดขวางของสัตว์สี่ชนิด ภาพใดมี notochord",
    "two": "ภาพแสดงลำตัวตัดขวางของสัตว์สี่ชนิด ภาพใดมีเนื้อเยื่อเพียงสองชั้น",
    "solid": "ภาพแสดงลำตัวตัดขวางของสัตว์สี่ชนิด ภาพใดมีเนื้อเยื่อสามชั้น แต่ไม่มีช่องลำตัว",
    "coelom": "ภาพแสดงลำตัวตัดขวางของสัตว์สี่ชนิด ภาพใดมีช่องลำตัว แต่ไม่มี notochord",
}


@question_type("biology.posn2567_q43", display_name={"th": "ชั้นเนื้อเยื่อ ช่องลำตัว และโนโทคอร์ด"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class BodySections(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SECTION_PANELS), rng.choice(tuple(SECTION_STEMS))
        return _panel(
            43, SECTION_STEMS[case], spec, q43.solve(case=case, parts=spec.parts),
            "นับชั้นสีก่อน แล้วหาช่องว่างรอบทางเดินอาหารและแท่งค้ำจุนสีเขียว",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพตัดขวางลำตัวสัตว์สี่ชนิด A ถึง D")


WASTE_STEMS = {
    "fish": "ภาพแสดงอวัยวะที่กำจัดของเสียที่มีไนโตรเจน ของสัตว์สี่ชนิด ภาพใดคืออวัยวะที่ปลากัดใช้กำจัดแอมโมเนียเป็นหลัก",
    "flat": "ภาพแสดงอวัยวะที่กำจัดของเสียที่มีไนโตรเจน ของสัตว์สี่ชนิด ภาพใดคือ protonephridium ของพลานาเรีย",
    "bee": "ภาพแสดงอวัยวะที่กำจัดของเสียที่มีไนโตรเจน ของสัตว์สี่ชนิด ภาพใดคือ Malpighian tubule ของผึ้ง",
    "worm": "ภาพแสดงอวัยวะที่กำจัดของเสียที่มีไนโตรเจน ของสัตว์สี่ชนิด ภาพใดคือ metanephridium ของไส้เดือนดิน",
}


@question_type("biology.posn2567_q44", display_name={"th": "อวัยวะขับถ่ายของสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบขับถ่าย")
class WasteOrgans(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WASTE_PANELS), rng.choice(tuple(WASTE_STEMS))
        return _panel(
            44, WASTE_STEMS[case], spec, q44.solve(case=case, parts=spec.parts),
            "ดูปลายท่อว่าเป็นเซลล์มีแฟลเจลลา ปากกรวย หรือปลายตันที่ติดกับทางเดินอาหาร",
            "ระบบขับถ่าย", "ภาพอวัยวะขับถ่ายสี่แบบ A ถึง D")


TAKEN_BACK_STEMS = {
    "longest": "ภาพแสดงหน่วยไตที่ดูดกลับสารสี่ชนิด แถบสีส้มคือบริเวณที่ดูดกลับ ภาพใดคือไฮโดรเจนคาร์บอเนตไอออน ซึ่งดูดกลับได้เกือบตลอดท่อ รวมทั้งท่อขดส่วนปลาย",
    "sugar": "ภาพแสดงหน่วยไตที่ดูดกลับสารสี่ชนิด แถบสีส้มคือบริเวณที่ดูดกลับ ภาพใดคือกลูโคสและกรดแอมิโน ซึ่งดูดกลับที่ท่อขดส่วนต้นเท่านั้น",
    "down": "ภาพแสดงหน่วยไตที่ดูดกลับสารสี่ชนิด แถบสีส้มคือบริเวณที่ดูดกลับ ภาพใดคือน้ำ ซึ่งดูดกลับที่ห่วงเฮนเลขาลงด้วย",
    "recycle": "ภาพแสดงหน่วยไตที่ดูดกลับสารสี่ชนิด แถบสีส้มคือบริเวณที่ดูดกลับ ภาพใดคือยูเรีย ซึ่งดูดกลับที่ท่อขดส่วนต้นและท่อรวม",
}


@question_type("biology.posn2567_q45", display_name={"th": "บริเวณที่ดูดกลับสารในหน่วยไต"},
               level=LEVEL, subject=SUBJECT, topic="ระบบขับถ่าย")
class ReabsorptionMaps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TAKEN_BACK_PANELS), rng.choice(tuple(TAKEN_BACK_STEMS))
        return _panel(
            45, TAKEN_BACK_STEMS[case], spec, q45.solve(case=case, parts=spec.parts),
            "ไล่จากโกลเมอรูลัสไปท่อรวม แล้วจดว่าส่วนใดเป็นสีส้ม",
            "ระบบขับถ่าย", "ภาพหน่วยไตสี่ภาพ A ถึง D แสดงบริเวณที่ดูดกลับสาร")


THIRST_STEMS = {
    "sense": "ภาพแสดงการตอบสนองของร่างกาย เมื่อเลือดมีความเข้มข้นสูงขึ้น หมายเลขใดเป็นที่อยู่ของ osmoreceptor",
    "hormone": "ภาพแสดงการตอบสนองของร่างกาย เมื่อเลือดมีความเข้มข้นสูงขึ้น หมายเลขใดหลั่ง ADH เข้าสู่เลือดมากขึ้น",
    "duct": "ภาพแสดงการตอบสนองของร่างกาย เมื่อเลือดมีความเข้มข้นสูงขึ้น หมายเลขใดดูดน้ำกลับมากขึ้น จนปัสสาวะเข้มข้น",
    "thirst": "ภาพแสดงการตอบสนองของร่างกาย เมื่อเลือดมีความเข้มข้นสูงขึ้น หมายเลขใดเป็นผลของการกระหายน้ำ ซึ่งเพิ่มน้ำให้ร่างกายโดยตรง",
}


@question_type("biology.posn2567_q46", display_name={"th": "การรักษาดุลยภาพของน้ำ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบขับถ่าย")
class ThirstLoop(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(THIRST_PLATES), rng.choice(tuple(THIRST_STEMS))
        return _numbered(
            46, THIRST_STEMS[case], spec, q46.solve(case=case, parts=spec.parts),
            "เริ่มจากส่วนที่รับรู้ในสมอง ตามฮอร์โมนในเลือดไปยังไต",
            "ระบบขับถ่าย", "ภาพศีรษะ หลอดเลือด และท่อรวมของไต มีหมายเลข 1 ถึง 4")


ION_STEMS = {
    "acid": "ภาพแสดงการแลกเปลี่ยนไอออน ของเซลล์ท่อหน่วยไตสี่กรณี ภาพใดลดความเป็นกรดของเลือด โดยขับ H⁺ ออกโดยตรง",
    "ammonia": "ภาพแสดงการแลกเปลี่ยนไอออน ของเซลล์ท่อหน่วยไตสี่กรณี ภาพใดลดความเป็นกรดของเลือด โดยขับแอมโมเนียมไอออน",
    "base": "ภาพแสดงการแลกเปลี่ยนไอออน ของเซลล์ท่อหน่วยไตสี่กรณี ภาพใดเกิดเมื่อเลือดเป็นเบสมากเกินไป",
    "failure": "ภาพแสดงการแลกเปลี่ยนไอออน ของเซลล์ท่อหน่วยไตสี่กรณี ภาพใดคือภาวะไตวาย ซึ่งทำให้เลือดเป็นกรดมากขึ้น",
}


@question_type("biology.posn2567_q47", display_name={"th": "ไตกับสมดุลกรดเบส"},
               level=LEVEL, subject=SUBJECT, topic="ระบบขับถ่าย")
class TubuleIons(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ION_PANELS), rng.choice(tuple(ION_STEMS))
        return _panel(
            47, ION_STEMS[case], spec, q47.solve(case=case, parts=spec.parts),
            "ดูว่าไอออนใดออกไปกับปัสสาวะ และไอออนใดกลับเข้าเลือด",
            "ระบบขับถ่าย", "ภาพเซลล์ท่อหน่วยไตสี่กรณี A ถึง D")


FORK_STEMS = {
    "start": "ภาพแสดงการจำลองดีเอ็นเอ หมายเลขใดคือ RNA สายสั้น ซึ่งนิวคลีโอไทด์ตัวแรกของดีเอ็นเอสายใหม่มาต่อ",
    "unzip": "ภาพแสดงการจำลองดีเอ็นเอ หมายเลขใดสลายพันธะไฮโดรเจนระหว่างสายแม่แบบ",
    "seal": "ภาพแสดงการจำลองดีเอ็นเอ หมายเลขใดสร้างพันธะฟอสโฟไดเอสเทอร์ เชื่อมชิ้นดีเอ็นเอเข้าด้วยกัน",
    "build": "ภาพแสดงการจำลองดีเอ็นเอ หมายเลขใดต่อนิวคลีโอไทด์ที่ปลาย 3′ ของสายใหม่อย่างต่อเนื่อง",
}


@question_type("biology.posn2567_q48", display_name={"th": "เอนไซม์ในการจำลองดีเอ็นเอ"},
               level=LEVEL, subject=SUBJECT, topic="สารพันธุกรรม")
class ForkWorkers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FORK_PLATES), rng.choice(tuple(FORK_STEMS))
        return _numbered(
            48, FORK_STEMS[case], spec, q48.solve(case=case, parts=spec.parts),
            "หาจุดที่สายคู่แยกออก แล้วดูปลายของสายใหม่และรอยต่อระหว่างชิ้น",
            "สารพันธุกรรม", "ภาพส้อมการจำลองดีเอ็นเอ มีหมายเลข 1 ถึง 4")


MESSAGE_STEMS = {
    "bond": "ภาพแสดงการถ่ายทอดข้อมูลจากดีเอ็นเอไปเป็นโปรตีน หมายเลขใดทำหน้าที่สร้างพันธะเพปไทด์",
    "dna": "ภาพแสดงการถ่ายทอดข้อมูลจากดีเอ็นเอไปเป็นโปรตีน หมายเลขใดคือดีเอ็นเอสายแม่แบบ",
    "read": "ภาพแสดงการถ่ายทอดข้อมูลจากดีเอ็นเอไปเป็นโปรตีน หมายเลขใดมีโคดอนที่กำหนดชนิดของกรดแอมิโน",
    "match": "ภาพแสดงการถ่ายทอดข้อมูลจากดีเอ็นเอไปเป็นโปรตีน หมายเลขใดคือแอนติโคดอนบน tRNA",
}


@question_type("biology.posn2567_q49", display_name={"th": "การถอดรหัสและการแปลรหัส"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์โปรตีน")
class MessageToProtein(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MESSAGE_PLATES), rng.choice(tuple(MESSAGE_STEMS))
        return _numbered(
            49, MESSAGE_STEMS[case], spec, q49.solve(case=case, parts=spec.parts),
            "ดูว่าสายใดมีเบส T และสายใดมีเบส U แล้วหาโมเลกุลที่นำกรดแอมิโนมา",
            "การสังเคราะห์โปรตีน", "ภาพดีเอ็นเอแม่แบบ mRNA tRNA และไรโบโซม มีหมายเลข 1 ถึง 4")


STEP_STEMS = {
    "first": "ภาพแสดงขั้นตอนการโคลนยีนด้วยพลาสมิด โดยไม่ได้เรียงลำดับ ภาพใดเป็นขั้นตอนแรก",
    "second": "ภาพแสดงขั้นตอนการโคลนยีนด้วยพลาสมิด โดยไม่ได้เรียงลำดับ ภาพใดใช้ DNA ligase และเป็นขั้นตอนที่สอง",
    "third": "ภาพแสดงขั้นตอนการโคลนยีนด้วยพลาสมิด โดยไม่ได้เรียงลำดับ ภาพใดคือการถ่ายดีเอ็นเอสายผสมเข้าสู่เซลล์เจ้าบ้าน",
    "last": "ภาพแสดงขั้นตอนการโคลนยีนด้วยพลาสมิด โดยไม่ได้เรียงลำดับ ภาพใดเป็นขั้นตอนสุดท้าย",
}


@question_type("biology.posn2567_q50", display_name={"th": "ขั้นตอนการสร้างดีเอ็นเอสายผสม"},
               level=LEVEL, subject=SUBJECT, topic="เทคโนโลยีทางดีเอ็นเอ")
class PlasmidSteps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STEP_PANELS), rng.choice(tuple(STEP_STEMS))
        return _panel(
            50, STEP_STEMS[case], spec, q50.solve(case=case, parts=spec.parts),
            "ดูว่าวงพลาสมิดยังเปิดอยู่ ปิดแล้ว หรือเข้าไปอยู่ในเซลล์แล้ว",
            "เทคโนโลยีทางดีเอ็นเอ", "ภาพขั้นตอนการโคลนยีนสี่ภาพ A ถึง D ไม่เรียงลำดับ")


MUTANT_STEMS = {
    "unchanged": "ภาพแสดง mRNA และสายพอลิเพปไทด์ จากยีนที่กลายสี่แบบ เทียบกับแบบเดิมด้านบน ภาพใดเบสเปลี่ยน แต่กรดแอมิโนไม่เปลี่ยน",
    "one": "ภาพแสดง mRNA และสายพอลิเพปไทด์ จากยีนที่กลายสี่แบบ เทียบกับแบบเดิมด้านบน ภาพใดกรดแอมิโนเปลี่ยนเพียงหนึ่งหน่วย",
    "stop": "ภาพแสดง mRNA และสายพอลิเพปไทด์ จากยีนที่กลายสี่แบบ เทียบกับแบบเดิมด้านบน ภาพใดเกิดรหัสหยุดก่อนเวลา",
    "frame": "ภาพแสดง mRNA และสายพอลิเพปไทด์ จากยีนที่กลายสี่แบบ เทียบกับแบบเดิมด้านบน ภาพใดเบสหายไปหนึ่งตัว ทำให้กรอบการอ่านรหัสเลื่อน",
}


@question_type("biology.posn2567_q51", display_name={"th": "ผลของการกลายต่อสายพอลิเพปไทด์"},
               level=LEVEL, subject=SUBJECT, topic="มิวเทชัน")
class MutantProducts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MUTANT_PANELS), rng.choice(tuple(MUTANT_STEMS))
        return _panel(
            51, MUTANT_STEMS[case], spec, q51.solve(case=case, parts=spec.parts),
            "เทียบวงกลมทีละตำแหน่งกับแบบเดิม แล้วนับจำนวนเบสของ mRNA",
            "มิวเทชัน", "ภาพ mRNA และสายกรดแอมิโนของยีนที่กลายสี่แบบ A ถึง D")


STEM_STEMS = {
    "corners": "ภาพแสดงลำต้นพืชอายุน้อยตัดขวาง หมายเลขใดมีผนังเซลล์หนาไม่สม่ำเสมอ และให้ความแข็งแรง",
    "water": "ภาพแสดงลำต้นพืชอายุน้อยตัดขวาง หมายเลขใดลำเลียงน้ำ",
    "food": "ภาพแสดงลำต้นพืชอายุน้อยตัดขวาง หมายเลขใดมี sieve tube member และ companion cell",
    "skin": "ภาพแสดงลำต้นพืชอายุน้อยตัดขวาง หมายเลขใดเปลี่ยนแปลงมาจาก protoderm",
}


@question_type("biology.posn2567_q52", display_name={"th": "เนื้อเยื่อในลำต้น"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อและโครงสร้างของพืช")
class StemTissues(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STEM_PLATES), rng.choice(tuple(STEM_STEMS))
        return _numbered(
            52, STEM_STEMS[case], spec, q52.solve(case=case, parts=spec.parts),
            "ไล่จากผิวเข้าไปด้านใน เซลล์ขนาดใหญ่ผนังหนาสีแดงอยู่ด้านในของมัดท่อลำเลียง",
            "เนื้อเยื่อและโครงสร้างของพืช", "ภาพตัดขวางลำต้น มีหมายเลข 1 ถึง 4")


LEAF_AND_BARK_STEMS = {
    "absent": "ภาพแสดงใบพืชและเปลือกของลำต้นอายุมากตัดขวาง หมายเลขใดคือ phelloderm ซึ่งไม่พบในใบทั่วไป",
    "green": "ภาพแสดงใบพืชและเปลือกของลำต้นอายุมากตัดขวาง หมายเลขใดคือเซลล์พาเรงคิมา ที่สังเคราะห์ด้วยแสงเป็นหลัก",
    "vein": "ภาพแสดงใบพืชและเปลือกของลำต้นอายุมากตัดขวาง หมายเลขใดช่วยค้ำจุนเส้นกลางใบ และมีผนังหนาที่มุมเซลล์",
    "cover": "ภาพแสดงใบพืชและเปลือกของลำต้นอายุมากตัดขวาง หมายเลขใดเป็นชั้นนอกสุดของใบ",
}


@question_type("biology.posn2567_q53", display_name={"th": "เซลล์ที่ไม่พบในใบ"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อและโครงสร้างของพืช")
class LeafAndBark(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LEAF_AND_BARK_PLATES), rng.choice(tuple(LEAF_AND_BARK_STEMS))
        return _numbered(
            53, LEAF_AND_BARK_STEMS[case], spec, q53.solve(case=case, parts=spec.parts),
            "phelloderm อยู่ด้านในของชั้นแบ่งเซลล์บาง ๆ สีเหลืองในเปลือกไม้",
            "เนื้อเยื่อและโครงสร้างของพืช", "ภาพตัดขวางใบและเปลือกไม้ มีหมายเลข 1 ถึง 4")


ORIGIN_STEMS = {
    "hair": "ภาพแสดงโครงสร้างของพืชสี่แบบ ภาพใดเจริญมาจาก protoderm และทำหน้าที่ดูดน้ำ",
    "second": "ภาพแสดงโครงสร้างของพืชสี่แบบ ภาพใดเจริญมาจากเนื้อเยื่อเจริญทุติยภูมิ",
    "gas": "ภาพแสดงโครงสร้างของพืชสี่แบบ ภาพใดเจริญมาจาก protoderm และควบคุมการแลกเปลี่ยนแก๊ส",
    "branch": "ภาพแสดงโครงสร้างของพืชสี่แบบ ภาพใดแสดงชั้น pericycle สีส้ม ซึ่งเป็นจุดกำเนิดของรากแขนง",
}


@question_type("biology.posn2567_q54", display_name={"th": "เนื้อเยื่อเจริญกับเนื้อเยื่อที่เกิดขึ้น"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อและโครงสร้างของพืช")
class MeristemProducts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ORIGIN_PANELS), rng.choice(tuple(ORIGIN_STEMS))
        return _panel(
            54, ORIGIN_STEMS[case], spec, q54.solve(case=case, parts=spec.parts),
            "เปลือกไม้เกิดจากการเติบโตทุติยภูมิ ส่วนที่เหลือเกิดจากการเติบโตปฐมภูมิ",
            "เนื้อเยื่อและโครงสร้างของพืช", "ภาพโครงสร้างของพืชสี่แบบ A ถึง D")


CONDUCTOR_STEMS = {
    "alive": "ภาพแสดงเซลล์ในเนื้อเยื่อลำเลียงสี่ชนิดที่เจริญเต็มที่ ภาพใดไม่มีนิวเคลียส แต่ยังมีชีวิต",
    "wide": "ภาพแสดงเซลล์ในเนื้อเยื่อลำเลียงสี่ชนิดที่เจริญเต็มที่ ภาพใดคือ vessel member ซึ่งตายแล้วและมีปลายเปิด",
    "nucleus": "ภาพแสดงเซลล์ในเนื้อเยื่อลำเลียงสี่ชนิดที่เจริญเต็มที่ ภาพใดมีนิวเคลียส และช่วยเซลล์ข้างเคียงลำเลียงอาหาร",
    "tapered": "ภาพแสดงเซลล์ในเนื้อเยื่อลำเลียงสี่ชนิดที่เจริญเต็มที่ ภาพใดลำเลียงน้ำผ่านรูเล็ก ๆ ด้านข้าง เพราะปลายเซลล์ปิด",
}


@question_type("biology.posn2567_q55", display_name={"th": "เซลล์ในไซเล็มและโฟลเอ็ม"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อและโครงสร้างของพืช")
class PipelineCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CONDUCTOR_PANELS), rng.choice(tuple(CONDUCTOR_STEMS))
        return _panel(
            55, CONDUCTOR_STEMS[case], spec, q55.solve(case=case, parts=spec.parts),
            "ดูว่ามีไซโทพลาซึมหรือไม่ แล้วดูผนังเซลล์และปลายเซลล์",
            "เนื้อเยื่อและโครงสร้างของพืช", "ภาพเซลล์ลำเลียงสี่ชนิด A ถึง D")


TRAFFIC_STEMS = {
    "donor": "ภาพแสดงการทำงานของเยื่อไทลาคอยด์และสโตรมา หมายเลขใดให้อิเล็กตรอนแก่ PS II และปล่อยออกซิเจน",
    "proton": "ภาพแสดงการทำงานของเยื่อไทลาคอยด์และสโตรมา หมายเลขใดสร้าง ATP จากการแพร่ของโปรตอนออกจากลูเมน",
    "carrier": "ภาพแสดงการทำงานของเยื่อไทลาคอยด์และสโตรมา หมายเลขใดเป็นขั้นที่ NADP⁺ รับอิเล็กตรอน",
    "carbon": "ภาพแสดงการทำงานของเยื่อไทลาคอยด์และสโตรมา หมายเลขใดได้สาร 3 คาร์บอน (PGA) เป็นผลิตภัณฑ์แรก",
}


@question_type("biology.posn2567_q56", display_name={"th": "ปฏิกิริยาแสงและการตรึงคาร์บอน"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class ThylakoidTraffic(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TRAFFIC_PLATES), rng.choice(tuple(TRAFFIC_STEMS))
        return _numbered(
            56, TRAFFIC_STEMS[case], spec, q56.solve(case=case, parts=spec.parts),
            "ตามลูกศรอิเล็กตรอนสีน้ำเงินจากน้ำ แล้วตามโปรตอนสีแดง",
            "การสังเคราะห์ด้วยแสง", "แผนภาพเยื่อไทลาคอยด์และการตรึงคาร์บอน มีหมายเลข 1 ถึง 4")


HOUR_STEMS = {
    "dip": "กราฟแสดงการนำคาร์บอนไดออกไซด์สุทธิ เข้าสู่ส่วนของพืชใน 24 ชั่วโมง ภาพใดคือใบถั่วซึ่งเป็นพืช C₃ ที่อัตราลดลงเล็กน้อยช่วงเที่ยง",
    "night": "กราฟแสดงการนำคาร์บอนไดออกไซด์สุทธิ เข้าสู่ส่วนของพืชใน 24 ชั่วโมง ภาพใดคือกระบองเพชร ซึ่งเปิดปากใบในเวลากลางคืน",
    "only": "กราฟแสดงการนำคาร์บอนไดออกไซด์สุทธิ เข้าสู่ส่วนของพืชใน 24 ชั่วโมง ภาพใดคือราก ซึ่งมีแต่การหายใจตลอดเวลา",
    "high": "กราฟแสดงการนำคาร์บอนไดออกไซด์สุทธิ เข้าสู่ส่วนของพืชใน 24 ชั่วโมง ภาพใดคือใบข้าวโพดซึ่งเป็นพืช C₄ ที่มีอัตราสูงสุดช่วงเที่ยง",
}


@question_type("biology.posn2567_q57", display_name={"th": "การสังเคราะห์ด้วยแสงและการหายใจในหนึ่งวัน"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class GasByHour(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(HOUR_PANELS), rng.choice(tuple(HOUR_STEMS))
        return _panel(
            57, HOUR_STEMS[case], spec, q57.solve(case=case, parts=spec.parts),
            "เส้นที่ต่ำกว่าศูนย์หมายถึงปล่อยคาร์บอนไดออกไซด์จากการหายใจ",
            "การสังเคราะห์ด้วยแสง", "กราฟการแลกเปลี่ยนคาร์บอนไดออกไซด์ใน 24 ชั่วโมงสี่ภาพ A ถึง D")


IODINE_STEMS = {
    "morning": "ภาพแสดงส่วนของต้นมันฝรั่งที่หยดสารละลายไอโอดีนแล้ว ภาพใดคือยอดอ่อนที่เก็บในช่วงเช้า ซึ่งยังไม่มีแป้งสะสม",
    "evening": "ภาพแสดงส่วนของต้นมันฝรั่งที่หยดสารละลายไอโอดีนแล้ว ภาพใดคือใบแก่ที่ได้รับแสงทั้งใบ และเก็บในช่วงเย็น",
    "store": "ภาพแสดงส่วนของต้นมันฝรั่งที่หยดสารละลายไอโอดีนแล้ว ภาพใดคือหัวซึ่งเป็นแหล่งสะสมแป้ง",
    "foil": "ภาพแสดงส่วนของต้นมันฝรั่งที่หยดสารละลายไอโอดีนแล้ว ภาพใดคือใบที่ถูกปิดไม่ให้ได้รับแสงครึ่งใบ",
}


@question_type("biology.posn2567_q58", display_name={"th": "การทดสอบแป้งในมันฝรั่ง"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class IodineTests(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(IODINE_PANELS), rng.choice(tuple(IODINE_STEMS))
        return _panel(
            58, IODINE_STEMS[case], spec, q58.solve(case=case, parts=spec.parts),
            "สีน้ำเงินเข้มแสดงว่ามีแป้ง ใบสะสมแป้งในเวลากลางวัน",
            "การสังเคราะห์ด้วยแสง", "ภาพส่วนของมันฝรั่งที่หยดไอโอดีนสี่จาน A ถึง D")


POINT_STEMS = {
    "flat": "กราฟแสดงอัตราการสังเคราะห์ด้วยแสงของพืช C₃ และ C₄ หมายเลขใดเป็นจุดที่คาร์บอนไดออกไซด์ ไม่ใช่ปัจจัยจำกัดแล้ว",
    "lowest": "กราฟแสดงอัตราการสังเคราะห์ด้วยแสงของพืช C₃ และ C₄ หมายเลขใดจะมีอัตราเพิ่มขึ้นมากที่สุด เมื่อเพิ่มคาร์บอนไดออกไซด์อีกเล็กน้อย",
    "gain": "กราฟแสดงอัตราการสังเคราะห์ด้วยแสงของพืช C₃ และ C₄ หมายเลขใดคือพืช C₃ เมื่อคาร์บอนไดออกไซด์สูงเป็นราวสองเท่าของปัจจุบัน",
    "early": "กราฟแสดงอัตราการสังเคราะห์ด้วยแสงของพืช C₃ และ C₄ หมายเลขใดมีอัตราสูงกว่าพืชอีกกลุ่ม ที่คาร์บอนไดออกไซด์ 320 ppm",
}


@question_type("biology.posn2567_q59", display_name={"th": "คาร์บอนไดออกไซด์กับพืช C3 และ C4"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class Co2Curves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(POINT_PLATES), rng.choice(tuple(POINT_STEMS))
        return _numbered(
            59, POINT_STEMS[case], spec, q59.solve(case=case, parts=spec.parts),
            "ดูความชันของเส้นที่จุดนั้น ถ้าเส้นราบแสดงว่าเพิ่มคาร์บอนไดออกไซด์แล้วไม่ช่วย",
            "การสังเคราะห์ด้วยแสง", "กราฟการสังเคราะห์ด้วยแสงของพืช C3 และ C4 มีจุดหมายเลข 1 ถึง 4")


SAP_STEMS = {
    "food": "ภาพแสดงสารละลายหรือสารสะสมในส่วนของพืชสี่แห่ง โดยไม่ได้วาดน้ำ ภาพใดคือท่อลำเลียงอาหาร ซึ่งมีซูโครสมากที่สุด",
    "minerals": "ภาพแสดงสารละลายหรือสารสะสมในส่วนของพืชสี่แห่ง โดยไม่ได้วาดน้ำ ภาพใดคือท่อลำเลียงน้ำและธาตุอาหาร",
    "stored": "ภาพแสดงสารละลายหรือสารสะสมในส่วนของพืชสี่แห่ง โดยไม่ได้วาดน้ำ ภาพใดเก็บน้ำตาลในรูปแป้ง",
    "sweet": "ภาพแสดงสารละลายหรือสารสะสมในส่วนของพืชสี่แห่ง โดยไม่ได้วาดน้ำ ภาพใดมีกลูโคสและฟรักโทสที่ไม่ได้จับคู่กัน",
}


@question_type("biology.posn2567_q60", display_name={"th": "สารที่ลำเลียงในโฟลเอ็ม"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class SapContents(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SAP_PANELS), rng.choice(tuple(SAP_STEMS))
        return _panel(
            60, SAP_STEMS[case], spec, q60.solve(case=case, parts=spec.parts),
            "ซูโครสคือกลูโคสหนึ่งหน่วยจับกับฟรักโทสหนึ่งหน่วย",
            "การลำเลียงของพืช", "ภาพสารในส่วนของพืชสี่แห่ง A ถึง D")


PRESSURE_STEMS = {
    "pull": "ภาพแสดงแรงดันที่วัดได้ในท่อลำเลียงของพืช ภาพใดแสดงแรงดึงจากการคายน้ำ",
    "source": "ภาพแสดงแรงดันที่วัดได้ในท่อลำเลียงของพืช ภาพใดอยู่ใกล้แหล่งสร้างน้ำตาล จึงมีแรงดันสูงที่สุด",
    "sink": "ภาพแสดงแรงดันที่วัดได้ในท่อลำเลียงของพืช ภาพใดคือท่อลำเลียงอาหาร ใกล้แหล่งใช้น้ำตาล",
    "push": "ภาพแสดงแรงดันที่วัดได้ในท่อลำเลียงของพืช ภาพใดแสดงแรงดันราก ซึ่งดันน้ำขึ้นเล็กน้อยเวลากลางคืน",
}


@question_type("biology.posn2567_q61", display_name={"th": "แรงดันในไซเล็มและโฟลเอ็ม"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class TubePressures(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PRESSURE_PANELS), rng.choice(tuple(PRESSURE_STEMS))
        return _panel(
            61, PRESSURE_STEMS[case], spec, q61.solve(case=case, parts=spec.parts),
            "อ่านเครื่องหมายบนมาตรวัด แล้วดูว่าเป็นไซเล็มหรือโฟลเอ็ม",
            "การลำเลียงของพืช", "ภาพมาตรวัดแรงดันในท่อลำเลียงสี่ภาพ A ถึง D")


PORE_STEMS = {
    "turgid": "ภาพแสดงเซลล์คุมในสี่สภาวะ ภาพใดเซลล์คุมเต่งที่สุด และไอน้ำกำลังออกจากใบ",
    "pump": "ภาพแสดงเซลล์คุมในสี่สภาวะ ภาพใด K⁺ กำลังเข้าสู่เซลล์คุม ทำให้น้ำออสโมซิสตามเข้าไป",
    "drought": "ภาพแสดงเซลล์คุมในสี่สภาวะ ภาพใดปากใบปิดเพราะพืชขาดน้ำ",
    "dark": "ภาพแสดงเซลล์คุมในสี่สภาวะ ภาพใดปากใบปิดโดยไม่มีสัญญาณการขาดน้ำ",
}


@question_type("biology.posn2567_q62", display_name={"th": "การเปิดปิดปากใบ"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class PoreStates(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PORE_PANELS), rng.choice(tuple(PORE_STEMS))
        return _panel(
            62, PORE_STEMS[case], spec, q62.solve(case=case, parts=spec.parts),
            "ดูความกว้างของรู ทิศของลูกศร และสามเหลี่ยม ABA",
            "การลำเลียงของพืช", "ภาพเซลล์คุมสี่สภาวะ A ถึง D")


WEATHER_STEMS = {
    "fastest": "ภาพแสดงพืชในสภาพอากาศสี่แบบ พร้อมรูปากใบ ภาพใดมีอัตราการคายน้ำสูงสุด",
    "shut": "ภาพแสดงพืชในสภาพอากาศสี่แบบ พร้อมรูปากใบ ภาพใดคือพืช CAM ที่ปิดปากใบในเวลากลางวัน",
    "damp": "ภาพแสดงพืชในสภาพอากาศสี่แบบ พร้อมรูปากใบ ภาพใดคายน้ำได้น้อย เพราะอากาศเกือบอิ่มตัวด้วยไอน้ำ",
    "evening": "ภาพแสดงพืชในสภาพอากาศสี่แบบ พร้อมรูปากใบ ภาพใดปากใบกำลังแคบลง เพราะแสงลดลงในยามเย็น",
}


@question_type("biology.posn2567_q63", display_name={"th": "สภาพอากาศกับการคายน้ำ"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class WeatherLeaves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WEATHER_PANELS), rng.choice(tuple(WEATHER_STEMS))
        return _panel(
            63, WEATHER_STEMS[case], spec, q63.solve(case=case, parts=spec.parts),
            "อากาศร้อนและแห้งดึงน้ำได้มาก แต่น้ำออกได้ต่อเมื่อปากใบเปิด",
            "การลำเลียงของพืช", "ภาพพืชในสภาพอากาศสี่แบบ A ถึง D")


SET_STEMS = {
    "small": "ภาพแสดงโครโมโซมในเซลล์ของสัตว์ที่มี 2n = 4 ภาพใดคือ polar body ที่มีโครโมโซมชุดเดียว แต่ละแท่งมีสองโครมาทิด",
    "pairs": "ภาพแสดงโครโมโซมในเซลล์ของสัตว์ที่มี 2n = 4 ภาพใดคือ primary spermatocyte ซึ่งฮอมอโลกัสโครโมโซมเข้าคู่กัน",
    "body": "ภาพแสดงโครโมโซมในเซลล์ของสัตว์ที่มี 2n = 4 ภาพใดคือ Leydig cell ซึ่งเป็นเซลล์ร่างกาย",
    "tail": "ภาพแสดงโครโมโซมในเซลล์ของสัตว์ที่มี 2n = 4 ภาพใดมีโครโมโซมชุดเดียว แต่ละแท่งมีโครมาทิดเดียว",
}


@question_type("biology.posn2567_q64", display_name={"th": "จำนวนชุดโครโมโซมของเซลล์"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และฮอร์โมน")
class CellSets(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SET_PANELS), rng.choice(tuple(SET_STEMS))
        return _panel(
            64, SET_STEMS[case], spec, q64.solve(case=case, parts=spec.parts),
            "นับแท่งขนาดเดียวกัน ถ้ามีสองแท่งแสดงว่ามีสองชุด",
            "การสืบพันธุ์และฮอร์โมน", "ภาพโครโมโซมในเซลล์สี่ชนิด A ถึง D")


CYCLE_STEMS = {
    "blocks": "กราฟแสดงระดับฮอร์โมนสี่ชนิดในรอบประจำเดือน หมายเลขใดคือโพรเจสเทอโรน ซึ่งยับยั้งการหลั่ง LH ระลอกใหม่หลังการตกไข่",
    "surge": "กราฟแสดงระดับฮอร์โมนสี่ชนิดในรอบประจำเดือน หมายเลขใดกระตุ้นการตกไข่ และกระตุ้นให้ไมโอซิส I เสร็จสิ้น",
    "early": "กราฟแสดงระดับฮอร์โมนสี่ชนิดในรอบประจำเดือน หมายเลขใดกระตุ้นให้ฟอลลิเคิลเจริญในช่วงต้นรอบ",
    "follicle": "กราฟแสดงระดับฮอร์โมนสี่ชนิดในรอบประจำเดือน หมายเลขใดสร้างจากฟอลลิเคิล และเพิ่มขึ้นมากก่อน LH ขึ้นสูง",
}


@question_type("biology.posn2567_q65", display_name={"th": "ฮอร์โมนในรอบประจำเดือน"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และฮอร์โมน")
class CycleCurves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CYCLE_PLATES), rng.choice(tuple(CYCLE_STEMS))
        return _numbered(
            65, CYCLE_STEMS[case], spec, q65.solve(case=case, parts=spec.parts),
            "ดูว่าเส้นใดขึ้นสูงก่อนวันที่ 14 และเส้นใดขึ้นสูงหลังจากนั้น",
            "การสืบพันธุ์และฮอร์โมน", "กราฟฮอร์โมนในรอบประจำเดือน มีหมายเลข 1 ถึง 4")


PROFILE_STEMS = {
    "placenta": "ภาพแสดงระดับฮอร์โมนของผู้หญิงสี่คน ภาพใดเป็นของผู้ที่มีรก",
    "surge": "ภาพแสดงระดับฮอร์โมนของผู้หญิงสี่คน ภาพใดเป็นช่วงก่อนไข่ตก",
    "luteal": "ภาพแสดงระดับฮอร์โมนของผู้หญิงสี่คน ภาพใดมีคอร์ปัสลูเทียม แต่ไม่ได้ตั้งครรภ์",
    "stopped": "ภาพแสดงระดับฮอร์โมนของผู้หญิงสี่คน ภาพใดเป็นวัยหมดประจำเดือน ซึ่งรังไข่ไม่สร้างฮอร์โมนแล้ว",
}


@question_type("biology.posn2567_q66", display_name={"th": "ฮอร์โมนระหว่างตั้งครรภ์"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และฮอร์โมน")
class HormoneProfiles(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PROFILE_PANELS), rng.choice(tuple(PROFILE_STEMS))
        return _panel(
            66, PROFILE_STEMS[case], spec, q66.solve(case=case, parts=spec.parts),
            "hCG สร้างจากรก ส่วนเอสโทรเจนและโพรเจสเทอโรนยับยั้ง LH และ FSH",
            "การสืบพันธุ์และฮอร์โมน", "แผนภาพระดับฮอร์โมนสี่ภาพ A ถึง D")


WEEK_STEMS = {
    "rescue": "ภาพแสดงเหตุการณ์ช่วงการปฏิสนธิ ของสัตว์เลี้ยงลูกด้วยน้ำนม ภาพใดมีเซลล์ที่สร้างฮอร์โมน ยับยั้งการสลายของคอร์ปัสลูเทียม",
    "block": "ภาพแสดงเหตุการณ์ช่วงการปฏิสนธิ ของสัตว์เลี้ยงลูกด้วยน้ำนม ภาพใดเซลล์ไข่ปล่อยสารออกมา เพื่อป้องกันสเปิร์มตัวอื่น",
    "sweep": "ภาพแสดงเหตุการณ์ช่วงการปฏิสนธิ ของสัตว์เลี้ยงลูกด้วยน้ำนม ภาพใดซิเลียของท่อนำไข่ช่วยพัดพาเซลล์ไข่",
    "enter": "ภาพแสดงเหตุการณ์ช่วงการปฏิสนธิ ของสัตว์เลี้ยงลูกด้วยน้ำนม ภาพใดสเปิร์มกำลังผ่านชั้นเซลล์ฟอลลิเคิล",
}


@question_type("biology.posn2567_q67", display_name={"th": "การปฏิสนธิและการฝังตัว"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และฮอร์โมน")
class FirstWeek(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WEEK_PANELS), rng.choice(tuple(WEEK_STEMS))
        return _panel(
            67, WEEK_STEMS[case], spec, q67.solve(case=case, parts=spec.parts),
            "hCG สร้างจากเซลล์ชั้นนอกของบลาสโทซิสต์",
            "การสืบพันธุ์และฮอร์โมน", "ภาพเหตุการณ์ช่วงการปฏิสนธิสี่ภาพ A ถึง D")


EGG_STEMS = {
    "water": "ภาพแสดงเอ็มบริโอในไข่ของสัตว์ปีก หมายเลขใดบรรจุของเหลว ที่ป้องกันเอ็มบริโอจากการแห้ง",
    "waste": "ภาพแสดงเอ็มบริโอในไข่ของสัตว์ปีก หมายเลขใดเก็บของเสียประเภทไนโตรเจน",
    "food": "ภาพแสดงเอ็มบริโอในไข่ของสัตว์ปีก หมายเลขใดมีขนาดเล็กลงเมื่อเอ็มบริโอโตขึ้น เพราะอาหารถูกใช้ไป",
    "outer": "ภาพแสดงเอ็มบริโอในไข่ของสัตว์ปีก หมายเลขใดเป็นเยื่อชั้นนอกสุด อยู่ใต้เปลือกไข่",
}


@question_type("biology.posn2567_q68", display_name={"th": "เยื่อหุ้มเอ็มบริโอในไข่"},
               level=LEVEL, subject=SUBJECT, topic="การเจริญของเอ็มบริโอ")
class EggMembranes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EGG_PLATES), rng.choice(tuple(EGG_STEMS))
        return _numbered(
            68, EGG_STEMS[case], spec, q68.solve(case=case, parts=spec.parts),
            "ถุงที่หุ้มตัวเอ็มบริโอโดยตรงคือถุงน้ำคร่ำ",
            "การเจริญของเอ็มบริโอ", "ภาพเอ็มบริโอในไข่ มีหมายเลข 1 ถึง 4")


WOMB_STEMS = {
    "trade": "ภาพแสดงเอ็มบริโอของคนในระยะแรก หมายเลขใดมีวิลลัสที่แลกเปลี่ยนแก๊สกับเลือดของแม่",
    "blood": "ภาพแสดงเอ็มบริโอของคนในระยะแรก หมายเลขใดมีอาหารสะสมน้อยมาก แต่เป็นแหล่งสร้างเซลล์เม็ดเลือดระยะแรก",
    "cushion": "ภาพแสดงเอ็มบริโอของคนในระยะแรก หมายเลขใดบรรจุของเหลวที่ช่วยกันกระแทก",
    "link": "ภาพแสดงเอ็มบริโอของคนในระยะแรก หมายเลขใดมีหลอดเลือดที่เชื่อมเอ็มบริโอกับรก",
}


@question_type("biology.posn2567_q69", display_name={"th": "เยื่อหุ้มเอ็มบริโอของคน"},
               level=LEVEL, subject=SUBJECT, topic="การเจริญของเอ็มบริโอ")
class WombMembranes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WOMB_PLATES), rng.choice(tuple(WOMB_STEMS))
        return _numbered(
            69, WOMB_STEMS[case], spec, q69.solve(case=case, parts=spec.parts),
            "ไล่จากชั้นนอกสุดเข้าหาตัวเอ็มบริโอ",
            "การเจริญของเอ็มบริโอ", "ภาพเอ็มบริโอของคนในระยะแรก มีหมายเลข 1 ถึง 4")


EARLY_STEMS = {
    "move": "ภาพแสดงการเจริญของเอ็มบริโอสี่ระยะ โดยไม่ได้เรียงลำดับ ภาพใดเซลล์เคลื่อนที่เข้าด้านใน เพื่อสร้างเนื้อเยื่อสามชั้น",
    "tube": "ภาพแสดงการเจริญของเอ็มบริโอสี่ระยะ โดยไม่ได้เรียงลำดับ ภาพใดกำลังสร้างหลอดประสาท",
    "first": "ภาพแสดงการเจริญของเอ็มบริโอสี่ระยะ โดยไม่ได้เรียงลำดับ ภาพใดเกิดขึ้นเป็นลำดับแรก",
    "hollow": "ภาพแสดงการเจริญของเอ็มบริโอสี่ระยะ โดยไม่ได้เรียงลำดับ ภาพใดเป็นเซลล์ชั้นเดียวล้อมรอบช่องว่าง",
}


@question_type("biology.posn2567_q70", display_name={"th": "ระยะการเจริญของเอ็มบริโอ"},
               level=LEVEL, subject=SUBJECT, topic="การเจริญของเอ็มบริโอ")
class EarlySteps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EARLY_PANELS), rng.choice(tuple(EARLY_STEMS))
        return _panel(
            70, EARLY_STEMS[case], spec, q70.solve(case=case, parts=spec.parts),
            "ดูลูกศรและจำนวนชั้นของเนื้อเยื่อ",
            "การเจริญของเอ็มบริโอ", "ภาพเอ็มบริโอสี่ระยะ A ถึง D")


LAYER_STEMS = {
    "histamine": "ภาพแสดงเนื้อเยื่อหรือเซลล์สี่แบบ ภาพใดมาจาก mesoderm เช่นเดียวกับโกลเมอรูลัส",
    "gut": "ภาพแสดงเนื้อเยื่อหรือเซลล์สี่แบบ ภาพใดคือเยื่อบุที่มาจาก endoderm เช่นเดียวกับเยื่อบุทางเดินอาหาร",
    "nerve": "ภาพแสดงเนื้อเยื่อหรือเซลล์สี่แบบ ภาพใดมาจาก ectoderm ส่วนที่สร้างหลอดประสาท",
    "skin": "ภาพแสดงเนื้อเยื่อหรือเซลล์สี่แบบ ภาพใดมีเลนส์สีเหลือง ซึ่งมาจาก ectoderm ชั้นผิว",
}


@question_type("biology.posn2567_q71", display_name={"th": "เนื้อเยื่อกับชั้นเนื้อเยื่อเอ็มบริโอ"},
               level=LEVEL, subject=SUBJECT, topic="การเจริญของเอ็มบริโอ")
class GermOrigins(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LAYER_PANELS), rng.choice(tuple(LAYER_STEMS))
        return _panel(
            71, LAYER_STEMS[case], spec, q71.solve(case=case, parts=spec.parts),
            "ระบุชนิดของเนื้อเยื่อก่อน แล้วนึกว่ามาจากชั้นใดของแกสทรูลา",
            "การเจริญของเอ็มบริโอ", "ภาพเนื้อเยื่อหรือเซลล์สี่แบบ A ถึง D")


GROWTH_POINT_STEMS = {
    "steep": "กราฟแสดงการเติบโตของประชากร แบบเอ็กโพเนนเชียลและแบบลอจิสติก หมายเลขใดมีสมาชิกเพิ่มขึ้นต่อหน่วยเวลามากที่สุด",
    "same": "กราฟแสดงการเติบโตของประชากร แบบเอ็กโพเนนเชียลและแบบลอจิสติก หมายเลขใดประชากรยังมีขนาดเล็ก ทั้งสองเส้นจึงเกือบซ้อนกัน",
    "half": "กราฟแสดงการเติบโตของประชากร แบบเอ็กโพเนนเชียลและแบบลอจิสติก หมายเลขใดอยู่ที่ครึ่งหนึ่งของความจุ ซึ่งแบบลอจิสติกเพิ่มเร็วที่สุด",
    "limit": "กราฟแสดงการเติบโตของประชากร แบบเอ็กโพเนนเชียลและแบบลอจิสติก หมายเลขใดตัวต้านทานในสิ่งแวดล้อมมีผลมากที่สุด",
}


@question_type("biology.posn2567_q72", display_name={"th": "การเติบโตของประชากรสองแบบ"},
               level=LEVEL, subject=SUBJECT, topic="ประชากร")
class GrowthPoints(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GROWTH_POINT_PLATES), rng.choice(tuple(GROWTH_POINT_STEMS))
        return _numbered(
            72, GROWTH_POINT_STEMS[case], spec, q72.solve(case=case, parts=spec.parts),
            "ดูความชันของเส้น และระยะห่างจากเส้นประ",
            "ประชากร", "กราฟการเติบโตของประชากรสองแบบ มีจุดหมายเลข 1 ถึง 4")


BUDGET_STEMS = {
    "frog": "ภาพแสดงการใช้พลังงานจากอาหาร 200 J ของสัตว์สี่ชนิด ภาพใดมีประสิทธิภาพการถ่ายทอดพลังงาน 17.5%",
    "best": "ภาพแสดงการใช้พลังงานจากอาหาร 200 J ของสัตว์สี่ชนิด ภาพใดมีประสิทธิภาพการถ่ายทอดพลังงานสูงที่สุด",
    "warm": "ภาพแสดงการใช้พลังงานจากอาหาร 200 J ของสัตว์สี่ชนิด ภาพใดคือสัตว์เลือดอุ่น ซึ่งใช้พลังงานส่วนใหญ่ในการหายใจ",
    "waste": "ภาพแสดงการใช้พลังงานจากอาหาร 200 J ของสัตว์สี่ชนิด ภาพใดย่อยอาหารได้น้อยที่สุด",
}


@question_type("biology.posn2567_q73", display_name={"th": "ประสิทธิภาพการถ่ายทอดพลังงาน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class EnergyBudgets(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BUDGET_PANELS), rng.choice(tuple(BUDGET_STEMS))
        return _panel(
            73, BUDGET_STEMS[case], spec, q73.solve(case=case, parts=spec.parts),
            "ประสิทธิภาพเท่ากับพลังงานในการเติบโต หารด้วยพลังงานในอาหารทั้งหมด",
            "ระบบนิเวศ", "แผนภาพการใช้พลังงานของสัตว์สี่ชนิด A ถึง D")


COHORT_STEMS = {
    "care": "กราฟแสดงจำนวนผู้รอดชีวิตจาก 1000 ตัว ของสัตว์สี่ชนิด ภาพใดมีลูกครั้งละไม่กี่ตัวและเลี้ยงดูลูกนาน",
    "steady": "กราฟแสดงจำนวนผู้รอดชีวิตจาก 1000 ตัว ของสัตว์สี่ชนิด ภาพใดมีโอกาสตายเกือบเท่ากันทุกช่วงอายุ",
    "many": "กราฟแสดงจำนวนผู้รอดชีวิตจาก 1000 ตัว ของสัตว์สี่ชนิด ภาพใดออกไข่จำนวนมาก แต่ลูกส่วนใหญ่ตายตั้งแต่เล็ก",
    "steps": "กราฟแสดงจำนวนผู้รอดชีวิตจาก 1000 ตัว ของสัตว์สี่ชนิด ภาพใดตายมากเป็นช่วง ๆ เช่น ตอนลอกคราบ",
}


@question_type("biology.posn2567_q74", display_name={"th": "กราฟการรอดชีวิต"},
               level=LEVEL, subject=SUBJECT, topic="ประชากร")
class CohortBars(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(COHORT_PANELS), rng.choice(tuple(COHORT_STEMS))
        return _panel(
            74, COHORT_STEMS[case], spec, q74.solve(case=case, parts=spec.parts),
            "แกนตั้งเพิ่มทีละสิบเท่า ดูว่าแท่งลดลงมากที่ช่วงใด",
            "ประชากร", "กราฟแท่งการรอดชีวิตสี่ภาพ A ถึง D")


DESERT_STEMS = {
    "cam": "ภาพแสดงพืชสี่ชนิดในถิ่นที่อยู่ของมัน ภาพใดมี crassulacean acid metabolism",
    "root": "ภาพแสดงพืชสี่ชนิดในถิ่นที่อยู่ของมัน ภาพใดอยู่รอดด้วยรากที่ยาวถึงน้ำใต้ดิน",
    "wait": "ภาพแสดงพืชสี่ชนิดในถิ่นที่อยู่ของมัน ภาพใดหลบความแห้งแล้งโดยพักตัวเป็นเมล็ด แล้วเติบโตเร็วเมื่อฝนตก",
    "wide": "ภาพแสดงพืชสี่ชนิดในถิ่นที่อยู่ของมัน ภาพใดไม่ได้ปรับตัวให้เข้ากับที่แห้งแล้ง",
}


@question_type("biology.posn2567_q75", display_name={"th": "การปรับตัวของพืชทะเลทราย"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class DesertAnswers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DESERT_PANELS), rng.choice(tuple(DESERT_STEMS))
        return _panel(
            75, DESERT_STEMS[case], spec, q75.solve(case=case, parts=spec.parts),
            "พืช CAM รับคาร์บอนไดออกไซด์ในเวลากลางคืน",
            "ระบบนิเวศ", "ภาพพืชสี่ชนิดในถิ่นที่อยู่ A ถึง D")


NITROGEN_STEMS = {
    "nodule": "แผนภาพแสดงการหมุนเวียนไนโตรเจน หมายเลขใดเกิดโดย Rhizobium ในปมราก",
    "nitrate": "แผนภาพแสดงการหมุนเวียนไนโตรเจน หมายเลขใดคือไนทริฟิเคชัน",
    "gas": "แผนภาพแสดงการหมุนเวียนไนโตรเจน หมายเลขใดคือดีไนทริฟิเคชัน ซึ่งเกิดมากในดินที่ขาดออกซิเจน",
    "decay": "แผนภาพแสดงการหมุนเวียนไนโตรเจน หมายเลขใดคือการย่อยสลายสารอินทรีย์",
}


@question_type("biology.posn2567_q76", display_name={"th": "แบคทีเรียในวัฏจักรไนโตรเจน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class NoduleAndSoil(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(NITROGEN_PLATES), rng.choice(tuple(NITROGEN_STEMS))
        return _numbered(
            76, NITROGEN_STEMS[case], spec, q76.solve(case=case, parts=spec.parts),
            "ดูสารที่ต้นและปลายลูกศร",
            "ระบบนิเวศ", "แผนภาพวัฏจักรไนโตรเจนกับต้นถั่ว มีหมายเลข 1 ถึง 4")


CLIMATE_STEMS = {
    "cold": "กราฟแสดงอุณหภูมิและปริมาณฝนของไบโอมต่าง ๆ หมายเลขใดคือทุนดรา",
    "dry": "กราฟแสดงอุณหภูมิและปริมาณฝนของไบโอมต่าง ๆ หมายเลขใดคือทะเลทราย",
    "mild": "กราฟแสดงอุณหภูมิและปริมาณฝนของไบโอมต่าง ๆ หมายเลขใดคือป่าผลัดใบเขตอบอุ่น",
    "wet": "กราฟแสดงอุณหภูมิและปริมาณฝนของไบโอมต่าง ๆ หมายเลขใดคือป่าฝนเขตร้อน",
}


@question_type("biology.posn2567_q77", display_name={"th": "ภูมิอากาศของไบโอม"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class ClimateRegions(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CLIMATE_PLATES), rng.choice(tuple(CLIMATE_STEMS))
        return _numbered(
            77, CLIMATE_STEMS[case], spec, q77.solve(case=case, parts=spec.parts),
            "อ่านแกนนอนเป็นปริมาณฝน และแกนตั้งเป็นอุณหภูมิ",
            "ระบบนิเวศ", "กราฟอุณหภูมิกับปริมาณฝนของไบโอม มีหมายเลข 1 ถึง 4")


BURROW_STEMS = {
    "quarter": "ภาพแสดงรูกระต่ายในกรอบขนาด 2 × 2 เมตร ทุ่งละสี่กรอบ กระต่าย 1 คู่ขุด 4 รู ภาพใดมีกระต่ายเฉลี่ย 0.25 ตัวต่อตารางเมตร",
    "half": "ภาพแสดงรูกระต่ายในกรอบขนาด 2 × 2 เมตร ทุ่งละสี่กรอบ กระต่าย 1 คู่ขุด 4 รู ภาพใดมีกระต่ายเฉลี่ย 0.5 ตัวต่อตารางเมตร",
    "three": "ภาพแสดงรูกระต่ายในกรอบขนาด 2 × 2 เมตร ทุ่งละสี่กรอบ กระต่าย 1 คู่ขุด 4 รู ภาพใดมีกระต่ายเฉลี่ย 0.75 ตัวต่อตารางเมตร",
    "one": "ภาพแสดงรูกระต่ายในกรอบขนาด 2 × 2 เมตร ทุ่งละสี่กรอบ กระต่าย 1 คู่ขุด 4 รู ภาพใดมีกระต่ายเฉลี่ย 1 ตัวต่อตารางเมตร",
}


@question_type("biology.posn2567_q78", display_name={"th": "ความหนาแน่นจากกรอบนับประชากร"},
               level=LEVEL, subject=SUBJECT, topic="ประชากร")
class BurrowQuadrats(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BURROW_PANELS), rng.choice(tuple(BURROW_STEMS))
        return _panel(
            78, BURROW_STEMS[case], spec, q78.solve(case=case, parts=spec.parts),
            "สี่กรอบมีพื้นที่รวม 16 ตารางเมตร และกระต่าย 1 ตัวเท่ากับ 2 รู",
            "ประชากร", "ภาพรูกระต่ายในกรอบนับประชากรสี่ทุ่ง A ถึง D")


WHY_STEMS = {
    "ultimate": "ภาพแสดงคำอธิบายสี่แบบ ว่าทำไมพ่อแม่นกจึงช่วยกันเลี้ยงลูก ภาพใดอธิบายด้วยจำนวนลูกที่รอดชีวิต ซึ่งเป็นอัลทิเมตคอส",
    "body": "ภาพแสดงคำอธิบายสี่แบบ ว่าทำไมพ่อแม่นกจึงช่วยกันเลี้ยงลูก ภาพใดอธิบายด้วยกลไกในร่างกาย ซึ่งเป็นพรอกซิเมตคอส",
    "practice": "ภาพแสดงคำอธิบายสี่แบบ ว่าทำไมพ่อแม่นกจึงช่วยกันเลี้ยงลูก ภาพใดอธิบายด้วยประสบการณ์ของนกแต่ละตัว",
    "family": "ภาพแสดงคำอธิบายสี่แบบ ว่าทำไมพ่อแม่นกจึงช่วยกันเลี้ยงลูก ภาพใดอธิบายว่าพฤติกรรมนี้สืบทอดมาจากบรรพบุรุษร่วมกัน",
}


@question_type("biology.posn2567_q79", display_name={"th": "คำอธิบายพฤติกรรมสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="พฤติกรรมสัตว์")
class WhyBirdsCare(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WHY_PANELS), rng.choice(tuple(WHY_STEMS))
        return _panel(
            79, WHY_STEMS[case], spec, q79.solve(case=case, parts=spec.parts),
            "ดูว่าภาพเทียบจำนวนลูก เทียบอายุ ดูในเลือด หรือดูสายวิวัฒนาการ",
            "พฤติกรรมสัตว์", "ภาพคำอธิบายพฤติกรรมการเลี้ยงลูกของนกสี่แบบ A ถึง D")


CROSS_STEMS = {
    "anthers": "ภาพแสดงขั้นตอนการทดลองผสมถั่วของเมนเดล ภาพใดคือการตัดอับเรณูของต้นรุ่น P เพื่อป้องกันการผสมในดอกเดียวกัน",
    "cross": "ภาพแสดงขั้นตอนการทดลองผสมถั่วของเมนเดล ภาพใดคือการผสมข้ามระหว่างต้นรุ่น P",
    "own": "ภาพแสดงขั้นตอนการทดลองผสมถั่วของเมนเดล ภาพใดคือการปล่อยให้ต้นที่เป็น heterozygous ผสมตัวเอง",
    "ratio": "ภาพแสดงขั้นตอนการทดลองผสมถั่วของเมนเดล ภาพใดคือรุ่นที่ลักษณะด้อยกลับมาปรากฏอีก",
}


@question_type("biology.posn2567_q80", display_name={"th": "ขั้นตอนการทดลองของเมนเดล"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class PeaCrossSteps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CROSS_PANELS), rng.choice(tuple(CROSS_STEMS))
        return _panel(
            80, CROSS_STEMS[case], spec, q80.solve(case=case, parts=spec.parts),
            "รุ่น P ผสมข้าม รุ่น F₁ ผสมตัวเอง และรุ่น F₂ ได้อัตราส่วนราว 3 : 1",
            "พันธุศาสตร์ของเมนเดล", "ภาพขั้นตอนการผสมถั่วสี่ภาพ A ถึง D")


IDEA_STEMS = {
    "forms": "ภาพแสดงแนวคิดของเมนเดลสี่ข้อ แถบสีบนแท่งคือแอลลีลของยีนสีดอก ภาพใดแสดงว่ายีนหนึ่งยีนมีได้มากกว่าหนึ่งแบบ",
    "split": "ภาพแสดงแนวคิดของเมนเดลสี่ข้อ แถบสีบนแท่งคือแอลลีลของยีนสีดอก ภาพใดแสดงว่าเซลล์สืบพันธุ์แต่ละเซลล์ มีแอลลีลเดียวของยีนนี้",
    "both": "ภาพแสดงแนวคิดของเมนเดลสี่ข้อ แถบสีบนแท่งคือแอลลีลของยีนสีดอก ภาพใดแสดงว่าเซลล์ร่างกาย ได้แอลลีลจากพ่อและแม่ข้างละหนึ่ง",
    "hide": "ภาพแสดงแนวคิดของเมนเดลสี่ข้อ แถบสีบนแท่งคือแอลลีลของยีนสีดอก ภาพใดแสดงว่าแอลลีลเด่นข่มแอลลีลด้อย",
}


@question_type("biology.posn2567_q81", display_name={"th": "แนวคิดเรื่องแอลลีลของเมนเดล"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class PeaAlleleIdeas(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(IDEA_PANELS), rng.choice(tuple(IDEA_STEMS))
        return _panel(
            81, IDEA_STEMS[case], spec, q81.solve(case=case, parts=spec.parts),
            "นับจำนวนแท่งในแต่ละเซลล์ แล้วดูว่าได้ดอกสีอะไร",
            "พันธุศาสตร์ของเมนเดล", "ภาพแนวคิดของเมนเดลสี่ภาพ A ถึง D")


GAMETE_STEMS = {
    "small": "ภาพแสดงเซลล์ของต้น F₁ สี่ต้น ที่แต่ละคู่ยีนอยู่คนละคู่โครโมโซม ภาพใดสร้างเซลล์สืบพันธุ์ได้ 4 แบบ",
    "eight": "ภาพแสดงเซลล์ของต้น F₁ สี่ต้น ที่แต่ละคู่ยีนอยู่คนละคู่โครโมโซม ภาพใดสร้างเซลล์สืบพันธุ์ได้ 8 แบบ",
    "sixteen": "ภาพแสดงเซลล์ของต้น F₁ สี่ต้น ที่แต่ละคู่ยีนอยู่คนละคู่โครโมโซม ภาพใดสร้างเซลล์สืบพันธุ์ได้ 16 แบบ",
    "most": "ภาพแสดงเซลล์ของต้น F₁ สี่ต้น ที่แต่ละคู่ยีนอยู่คนละคู่โครโมโซม ภาพใดสร้างเซลล์สืบพันธุ์ได้ 32 แบบ",
}


@question_type("biology.posn2567_q82", display_name={"th": "จำนวนแบบของเซลล์สืบพันธุ์"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class GameteCounts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GAMETE_PANELS), rng.choice(tuple(GAMETE_STEMS))
        return _panel(
            82, GAMETE_STEMS[case], spec, q82.solve(case=case, parts=spec.parts),
            "แต่ละคู่ยีนให้ได้ 2 แบบ จึงคูณ 2 ตามจำนวนคู่",
            "พันธุศาสตร์ของเมนเดล", "ภาพเซลล์ของต้น F1 ที่มีคู่ยีนต่างกันสี่ภาพ A ถึง D")


LOBE_STEMS = {
    "every": "ผมหยิก (C) กับผมเหยียดตรง (S) ข่มกันไม่สมบูรณ์ และการมีติ่งหู (E) เป็นลักษณะเด่น ลูกของคู่ใดมีผมหยักศกและมีติ่งหูทุกคน",
    "straight": "ผมหยิก (C) กับผมเหยียดตรง (S) ข่มกันไม่สมบูรณ์ และการมีติ่งหู (E) เป็นลักษณะเด่น ลูกของคู่ใดมีผมเหยียดตรงทุกคน",
    "curls": "ผมหยิก (C) กับผมเหยียดตรง (S) ข่มกันไม่สมบูรณ์ และการมีติ่งหู (E) เป็นลักษณะเด่น ลูกของคู่ใดอาจมีผมหยิกและไม่มีติ่งหู",
    "mixed": "ผมหยิก (C) กับผมเหยียดตรง (S) ข่มกันไม่สมบูรณ์ และการมีติ่งหู (E) เป็นลักษณะเด่น ลูกของคู่ใดอาจมีผมหยักศกหรือผมเหยียดตรงก็ได้",
}


@question_type("biology.posn2567_q83", display_name={"th": "ลักษณะเส้นผมและติ่งหู"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class HairAndLobes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LOBE_PANELS), rng.choice(tuple(LOBE_STEMS))
        return _panel(
            83, LOBE_STEMS[case], spec, q83.solve(case=case, parts=spec.parts),
            "ผสมทีละยีน ลูกที่ได้ C และ S อย่างละหนึ่งมีผมหยักศก",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพเส้นผมและหูของพ่อแม่สี่คู่ A ถึง D")


GENE_STEMS = {
    "sex": "ภาพแสดงตำแหน่งของยีนสองยีน (แถบสีแดงและสีน้ำเงิน) บนโครโมโซมของแมลงหวี่ ภาพใดมียีนที่ถ่ายทอดให้ลูกเพศผู้และเพศเมียต่างกัน",
    "free": "ภาพแสดงตำแหน่งของยีนสองยีน (แถบสีแดงและสีน้ำเงิน) บนโครโมโซมของแมลงหวี่ ภาพใดให้ลูกรุ่น F₂ ในอัตราส่วน 9 : 3 : 3 : 1 เพราะอยู่บนออโตโซมคนละคู่",
    "tight": "ภาพแสดงตำแหน่งของยีนสองยีน (แถบสีแดงและสีน้ำเงิน) บนโครโมโซมของแมลงหวี่ ภาพใดสองยีนมักถ่ายทอดไปด้วยกัน เพราะอยู่ใกล้กันมาก",
    "ends": "ภาพแสดงตำแหน่งของยีนสองยีน (แถบสีแดงและสีน้ำเงิน) บนโครโมโซมของแมลงหวี่ ภาพใดสองยีนอยู่บนโครโมโซมเดียวกัน แต่เกิดครอสซิงโอเวอร์ระหว่างกันบ่อย",
}


@question_type("biology.posn2567_q84", display_name={"th": "ตำแหน่งยีนกับอัตราส่วนรุ่น F2"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class FlyGenePairs(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GENE_PANELS), rng.choice(tuple(GENE_STEMS))
        return _panel(
            84, GENE_STEMS[case], spec, q84.solve(case=case, parts=spec.parts),
            "ดูว่าสองแถบอยู่บนโครโมโซมเดียวกันหรือไม่ และมีแถบใดอยู่บน X หรือไม่",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพตำแหน่งยีนบนโครโมโซมแมลงหวี่สี่ภาพ A ถึง D")


PARENT_STEMS = {
    "six": "ภาพแสดงคู่ผสมรุ่น P ของแมลงหวี่ ยีนสีตัวและยีนสีตาอยู่บนออโตโซมคนละคู่ ลูก F₂ ของคู่ใดมีลักษณะเหมือนรุ่น P รวมกัน 6/16",
    "ten": "ภาพแสดงคู่ผสมรุ่น P ของแมลงหวี่ ยีนสีตัวและยีนสีตาอยู่บนออโตโซมคนละคู่ ลูก F₂ ของคู่ใดมีลักษณะเหมือนรุ่น P รวมกัน 10/16",
    "bodies": "ภาพแสดงคู่ผสมรุ่น P ของแมลงหวี่ ยีนสีตัวและยีนสีตาอยู่บนออโตโซมคนละคู่ ลูก F₂ ของคู่ใดต่างกันเฉพาะสีตัว",
    "eyes": "ภาพแสดงคู่ผสมรุ่น P ของแมลงหวี่ ยีนสีตัวและยีนสีตาอยู่บนออโตโซมคนละคู่ ลูก F₂ ของคู่ใดต่างกันเฉพาะสีตา",
}


@question_type("biology.posn2567_q85", display_name={"th": "ลูกรุ่น F2 ที่เหมือนรุ่น P"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class FlyParentPairs(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PARENT_PANELS), rng.choice(tuple(PARENT_STEMS))
        return _panel(
            85, PARENT_STEMS[case], spec, q85.solve(case=case, parts=spec.parts),
            "F₂ แบ่งเป็น 9 : 3 : 3 : 1 แล้วดูว่าช่องใดเหมือนรุ่น P",
            "พันธุศาสตร์ของเมนเดล", "ภาพคู่ผสมแมลงหวี่สี่คู่ A ถึง D")


FLOWER_CROSS_STEMS = {
    "kinds4": "สีดอกบานเย็นข่มกันไม่สมบูรณ์ และต้นสูง (T) เป็นลักษณะเด่น ลูกของคู่ผสมใดมีลักษณะต่างกันได้ 4 แบบ",
    "kinds6": "สีดอกบานเย็นข่มกันไม่สมบูรณ์ และต้นสูง (T) เป็นลักษณะเด่น ลูกของคู่ผสมใดมีลักษณะต่างกันได้ 6 แบบ",
    "kinds2": "สีดอกบานเย็นข่มกันไม่สมบูรณ์ และต้นสูง (T) เป็นลักษณะเด่น ลูกของคู่ผสมใดมีลักษณะต่างกันได้ 2 แบบ",
    "kinds1": "สีดอกบานเย็นข่มกันไม่สมบูรณ์ และต้นสูง (T) เป็นลักษณะเด่น ลูกของคู่ผสมใดมีลักษณะเหมือนกันทุกต้น",
}


@question_type("biology.posn2567_q86", display_name={"th": "สีดอกและความสูงของบานเย็น"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class FourOclockCrosses(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FLOWER_CROSS_PANELS), rng.choice(tuple(FLOWER_CROSS_STEMS))
        return _panel(
            86, FLOWER_CROSS_STEMS[case], spec, q86.solve(case=case, parts=spec.parts),
            "นับแบบของสีดอก แล้วคูณด้วยแบบของความสูง",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพคู่ผสมบานเย็นสี่คู่ A ถึง D")


RABBIT_STEMS = {
    "brown": "ภาพแสดงคู่ผสมกระต่ายสี่คู่ ลูกของคู่ใดมีขนสีน้ำตาลทุกตัว",
    "himalayan": "ภาพแสดงคู่ผสมกระต่ายสี่คู่ ลูกของคู่ใดมีขนสี Himalayan 1/4",
    "white": "ภาพแสดงคู่ผสมกระต่ายสี่คู่ ลูกของคู่ใดมีขนสีขาว 1/4",
    "half": "ภาพแสดงคู่ผสมกระต่ายสี่คู่ ลูกของคู่ใดมีขนสี Himalayan 1/2",
}


@question_type("biology.posn2567_q87", display_name={"th": "สีขนกระต่ายแบบมัลติเพิลแอลลีล"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class RabbitCoatCrosses(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(RABBIT_PANELS), rng.choice(tuple(RABBIT_STEMS))
        return _panel(
            87, RABBIT_STEMS[case], spec, q87.solve(case=case, parts=spec.parts),
            "เขียนลูก 4 แบบ แล้วเลือกสีของแอลลีลที่เด่นกว่าในแต่ละตัว",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพคู่ผสมกระต่ายสี่คู่ A ถึง D")


BLOOD_STEMS = {
    "kinds8": "ภาพแสดงเม็ดเลือดแดงของพ่อแม่สี่คู่ ลูกของคู่ใดมีหมู่เลือดได้มากที่สุด 8 แบบ",
    "kinds3": "ภาพแสดงเม็ดเลือดแดงของพ่อแม่สี่คู่ ลูกของคู่ใดมีหมู่เลือดได้มากที่สุด 3 แบบ",
    "kinds4": "ภาพแสดงเม็ดเลือดแดงของพ่อแม่สี่คู่ ลูกของคู่ใดมีหมู่เลือดได้มากที่สุด 4 แบบ",
    "kinds1": "ภาพแสดงเม็ดเลือดแดงของพ่อแม่สี่คู่ ลูกของคู่ใดมีหมู่เลือดได้มากที่สุด เพียงแบบเดียว",
}


@question_type("biology.posn2567_q88", display_name={"th": "หมู่เลือด ABO และ Rh ของลูก"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class BloodGroupParents(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BLOOD_PANELS), rng.choice(tuple(BLOOD_STEMS))
        return _panel(
            88, BLOOD_STEMS[case], spec, q88.solve(case=case, parts=spec.parts),
            "นับแบบของหมู่ ABO แล้วคูณด้วยแบบของหมู่ Rh",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพเม็ดเลือดแดงของพ่อแม่สี่คู่ A ถึง D")


ISLAND_STEMS = {
    "eggs": "ภาพแสดงผลของการนำนกจากสองเกาะมาอยู่ด้วยกัน ภาพใดเป็นคนละสปีชีส์ เพราะตัวอ่อนไม่รอดตั้งแต่อยู่ในไข่",
    "hybrid": "ภาพแสดงผลของการนำนกจากสองเกาะมาอยู่ด้วยกัน ภาพใดเป็นคนละสปีชีส์ แม้จะมีลูกผสมที่โตได้",
    "grand": "ภาพแสดงผลของการนำนกจากสองเกาะมาอยู่ด้วยกัน ภาพใดเป็นสปีชีส์เดียวกัน เพราะลูกผสมมีลูกต่อได้",
    "shade": "ภาพแสดงผลของการนำนกจากสองเกาะมาอยู่ด้วยกัน ภาพใดนกมีสีต่างกันเพียงเล็กน้อย และยังทำรังวางไข่ด้วยกัน",
}


@question_type("biology.posn2567_q89", display_name={"th": "หลักฐานว่าเป็นคนละสปีชีส์"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการของประชากร")
class IslandBirds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ISLAND_PANELS), rng.choice(tuple(ISLAND_STEMS))
        return _panel(
            89, ISLAND_STEMS[case], spec, q89.solve(case=case, parts=spec.parts),
            "ดูว่ามีลูกหรือไม่ และลูกสืบพันธุ์ต่อได้หรือไม่",
            "วิวัฒนาการของประชากร", "ภาพการผสมของนกจากสองเกาะสี่ภาพ A ถึง D")


POOL_STEMS = {
    "none": "ภาพแสดงเหตุการณ์ในประชากรด้วงสี่แบบ สีเขียวและสีแดงมาจากแอลลีลต่างกัน ภาพใดไม่ทำให้ความถี่ของแอลลีลเปลี่ยนแปลง",
    "flow": "ภาพแสดงเหตุการณ์ในประชากรด้วงสี่แบบ สีเขียวและสีแดงมาจากแอลลีลต่างกัน ภาพใดความถี่ของแอลลีลเปลี่ยนเพราะการย้ายถิ่น",
    "drift": "ภาพแสดงเหตุการณ์ในประชากรด้วงสี่แบบ สีเขียวและสีแดงมาจากแอลลีลต่างกัน ภาพใดความถี่ของแอลลีลเปลี่ยนโดยบังเอิญ",
    "mates": "ภาพแสดงเหตุการณ์ในประชากรด้วงสี่แบบ สีเขียวและสีแดงมาจากแอลลีลต่างกัน ภาพใดความถี่ของแอลลีลเปลี่ยนเพราะการเลือกคู่",
}


@question_type("biology.posn2567_q90", display_name={"th": "การเปลี่ยนความถี่แอลลีล"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการของประชากร")
class GenePoolChanges(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(POOL_PANELS), rng.choice(tuple(POOL_STEMS))
        return _panel(
            90, POOL_STEMS[case], spec, q90.solve(case=case, parts=spec.parts),
            "ดูว่าการเปลี่ยนแปลงส่งต่อไปถึงลูกได้หรือไม่",
            "วิวัฒนาการของประชากร", "ภาพเหตุการณ์ในประชากรด้วงสี่ภาพ A ถึง D")


ROW_STEMS = {
    "close": "ภาพแสดงลำดับเบสช่วงเดียวกันของห้าสปีชีส์ แถวบนสุด (★) เป็นแถวอ้างอิง หมายเลขใดใกล้ชิดกับแถวอ้างอิงมากที่สุด",
    "distant": "ภาพแสดงลำดับเบสช่วงเดียวกันของห้าสปีชีส์ แถวบนสุด (★) เป็นแถวอ้างอิง หมายเลขใดห่างจากแถวอ้างอิงมากที่สุด",
    "three": "ภาพแสดงลำดับเบสช่วงเดียวกันของห้าสปีชีส์ แถวบนสุด (★) เป็นแถวอ้างอิง หมายเลขใดต่างจากแถวอ้างอิง 3 ตำแหน่ง",
    "six": "ภาพแสดงลำดับเบสช่วงเดียวกันของห้าสปีชีส์ แถวบนสุด (★) เป็นแถวอ้างอิง หมายเลขใดต่างจากแถวอ้างอิง 6 ตำแหน่ง",
}


@question_type("biology.posn2567_q91", display_name={"th": "ลำดับเบสกับความใกล้ชิดทางวิวัฒนาการ"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการของประชากร")
class DnaLetterRows(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ROW_PLATES), rng.choice(tuple(ROW_STEMS))
        return _numbered(
            91, ROW_STEMS[case], spec, q91.solve(case=case, parts=spec.parts),
            "เทียบทีละกลุ่ม 5 เบส แล้วนับตำแหน่งที่ต่างกัน",
            "วิวัฒนาการของประชากร", "ภาพลำดับเบสห้าแถว มีหมายเลข 1 ถึง 4")


RECESSIVE_STEMS = {
    "q1": "ภาพแสดงเต่าทะเลสี่ประชากร ประชากรละ 100 ตัว ซึ่งอยู่ในสมดุลฮาร์ดี-ไวน์เบิร์ก ภาพใดมีความถี่ของแอลลีล a เท่ากับ 0.1",
    "q2": "ภาพแสดงเต่าทะเลสี่ประชากร ประชากรละ 100 ตัว ซึ่งอยู่ในสมดุลฮาร์ดี-ไวน์เบิร์ก ภาพใดมีความถี่ของแอลลีล a เท่ากับ 0.2",
    "p7": "ภาพแสดงเต่าทะเลสี่ประชากร ประชากรละ 100 ตัว ซึ่งอยู่ในสมดุลฮาร์ดี-ไวน์เบิร์ก ภาพใดมีความถี่ของแอลลีล A เท่ากับ 0.7",
    "p6": "ภาพแสดงเต่าทะเลสี่ประชากร ประชากรละ 100 ตัว ซึ่งอยู่ในสมดุลฮาร์ดี-ไวน์เบิร์ก ภาพใดมีความถี่ของแอลลีล A เท่ากับ 0.6",
}


@question_type("biology.posn2567_q92", display_name={"th": "ความถี่แอลลีลในสมดุลฮาร์ดี-ไวน์เบิร์ก"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการของประชากร")
class RecessiveCounts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(RECESSIVE_PANELS), rng.choice(tuple(RECESSIVE_STEMS))
        return _panel(
            92, RECESSIVE_STEMS[case], spec, q92.solve(case=case, parts=spec.parts),
            "สัดส่วนของ aa เท่ากับ q² จึงถอดรากที่สองเพื่อหา q",
            "วิวัฒนาการของประชากร", "ภาพเต่าทะเล 100 ตัวสี่ประชากร A ถึง D")


TARGET_STEMS = {
    "makers": "ภาพแสดงการทำงานของฮอร์โมนสี่แบบ ภาพใดแสดงฮอร์โมนชนิดเดียว ที่สร้างได้จากอวัยวะมากกว่าหนึ่งแห่ง",
    "steroid": "ภาพแสดงการทำงานของฮอร์โมนสี่แบบ ภาพใดฮอร์โมนผ่านเยื่อหุ้มเซลล์ไปจับกับตัวรับภายในเซลล์",
    "peptide": "ภาพแสดงการทำงานของฮอร์โมนสี่แบบ ภาพใดฮอร์โมนจับกับตัวรับที่ผิวเซลล์",
    "silent": "ภาพแสดงการทำงานของฮอร์โมนสี่แบบ ภาพใดเซลล์ไม่ตอบสนองต่อฮอร์โมนนี้",
}


@question_type("biology.posn2567_q93", display_name={"th": "ฮอร์โมนกับตัวรับ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class HormoneTargets(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TARGET_PANELS), rng.choice(tuple(TARGET_STEMS))
        return _panel(
            93, TARGET_STEMS[case], spec, q93.solve(case=case, parts=spec.parts),
            "ดูว่ารูปร่างของฮอร์โมนพอดีกับตัวรับหรือไม่ และตัวรับอยู่ที่ใด",
            "ระบบต่อมไร้ท่อ", "ภาพการทำงานของฮอร์โมนสี่ภาพ A ถึง D")


SETOFF_STEMS = {
    "chain": "ภาพแสดงสิ่งที่กระตุ้นให้ต่อมไร้ท่อหลั่งฮอร์โมนสี่แบบ ภาพใดต่อมถูกกระตุ้นด้วยฮอร์โมนจากต่อมอื่น",
    "sugar": "ภาพแสดงสิ่งที่กระตุ้นให้ต่อมไร้ท่อหลั่งฮอร์โมนสี่แบบ ภาพใดต่อมถูกกระตุ้นด้วยระดับสารในเลือดโดยตรง",
    "fright": "ภาพแสดงสิ่งที่กระตุ้นให้ต่อมไร้ท่อหลั่งฮอร์โมนสี่แบบ ภาพใดต่อมหลั่งฮอร์โมนทันทีที่ได้รับสัญญาณประสาท เมื่อร่างกายตกใจ",
    "night": "ภาพแสดงสิ่งที่กระตุ้นให้ต่อมไร้ท่อหลั่งฮอร์โมนสี่แบบ ภาพใดแสดงการหลั่งเมลาโทนินของต่อมไพเนียล",
}


@question_type("biology.posn2567_q94", display_name={"th": "สิ่งเร้าที่กระตุ้นการหลั่งฮอร์โมน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class GlandTriggers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SETOFF_PANELS), rng.choice(tuple(SETOFF_STEMS))
        return _panel(
            94, SETOFF_STEMS[case], spec, q94.solve(case=case, parts=spec.parts),
            "ดูว่าสิ่งที่ไปถึงต่อมเป็นฮอร์โมน น้ำตาลในเลือด หรือเส้นประสาท",
            "ระบบต่อมไร้ท่อ", "ภาพการกระตุ้นต่อมไร้ท่อสี่ภาพ A ถึง D")


TEST_STEMS = {
    "weak": "กราฟแสดงระดับฮอร์โมนในเลือดของผู้ป่วยสี่คน เทียบกับระดับปกติ ภาพใดต่อมไทรอยด์ทำงานต่ำ แต่ต่อมใต้สมองยังปกติ",
    "calling": "กราฟแสดงระดับฮอร์โมนในเลือดของผู้ป่วยสี่คน เทียบกับระดับปกติ ภาพใดไทรอกซินต่ำเพราะต่อมใต้สมองหลั่ง TSH น้อย",
    "over": "กราฟแสดงระดับฮอร์โมนในเลือดของผู้ป่วยสี่คน เทียบกับระดับปกติ ภาพใดต่อมไทรอยด์สร้างฮอร์โมนมากเอง จน TSH ถูกยับยั้ง",
    "driven": "กราฟแสดงระดับฮอร์โมนในเลือดของผู้ป่วยสี่คน เทียบกับระดับปกติ ภาพใดไทรอกซินสูงเพราะต่อมใต้สมองหลั่ง TSH มากเกินไป",
}


@question_type("biology.posn2567_q95", display_name={"th": "ผลเลือดไทรอกซินและ TSH"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class ThyroidBloodTests(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TEST_PANELS), rng.choice(tuple(TEST_STEMS))
        return _panel(
            95, TEST_STEMS[case], spec, q95.solve(case=case, parts=spec.parts),
            "ไทรอกซินยับยั้ง TSH ถ้าสองค่าสวนทางกัน ต้นเหตุอยู่ที่ต่อมไทรอยด์",
            "ระบบต่อมไร้ท่อ", "กราฟระดับไทรอกซินและ TSH ของผู้ป่วยสี่คน A ถึง D")


LIVER_STEMS = {
    "hungry": "ภาพแสดงผลของฮอร์โมนสี่ชนิดต่อเซลล์ตับ ภาพใดคือกลูคากอนจากตับอ่อน",
    "scared": "ภาพแสดงผลของฮอร์โมนสี่ชนิดต่อเซลล์ตับ ภาพใดคือเอพิเนฟรินจากต่อมหมวกไตส่วนใน",
    "fed": "ภาพแสดงผลของฮอร์โมนสี่ชนิดต่อเซลล์ตับ ภาพใดคืออินซูลิน ซึ่งช่วยลดน้ำตาลในเลือด",
    "lasting": "ภาพแสดงผลของฮอร์โมนสี่ชนิดต่อเซลล์ตับ ภาพใดคือคอร์ติซอล ซึ่งช่วยสร้างกลูโคสจากกรดแอมิโน",
}


@question_type("biology.posn2567_q96", display_name={"th": "ฮอร์โมนกับการควบคุมกลูโคสที่ตับ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class LiverSignals(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LIVER_PANELS), rng.choice(tuple(LIVER_STEMS))
        return _panel(
            96, LIVER_STEMS[case], spec, q96.solve(case=case, parts=spec.parts),
            "ดูต่อมที่หลั่ง แล้วดูทิศลูกศรในเซลล์ตับ",
            "ระบบต่อมไร้ท่อ", "ภาพผลของฮอร์โมนต่อเซลล์ตับสี่ภาพ A ถึง D")


ALTITUDE_STEMS = {
    "signal": "ภาพแสดงอวัยวะสี่ชนิด ที่เกี่ยวข้องกับเม็ดเลือดแดงและออกซิเจน ภาพใดหลั่งฮอร์โมนมากขึ้นเมื่ออยู่บนภูเขาสูง เพื่อกระตุ้นการสร้างเม็ดเลือดแดง",
    "factory": "ภาพแสดงอวัยวะสี่ชนิด ที่เกี่ยวข้องกับเม็ดเลือดแดงและออกซิเจน ภาพใดเป็นแหล่งสร้างเม็ดเลือดแดงของผู้ใหญ่",
    "scrap": "ภาพแสดงอวัยวะสี่ชนิด ที่เกี่ยวข้องกับเม็ดเลือดแดงและออกซิเจน ภาพใดทำลายเม็ดเลือดแดงที่หมดอายุ",
    "air": "ภาพแสดงอวัยวะสี่ชนิด ที่เกี่ยวข้องกับเม็ดเลือดแดงและออกซิเจน ภาพใดรับออกซิเจนเข้าสู่เลือดโดยตรง",
}


@question_type("biology.posn2567_q97", display_name={"th": "อวัยวะที่ตอบสนองต่อออกซิเจนต่ำ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class AltitudeOrgans(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ORGAN_PANELS), rng.choice(tuple(ALTITUDE_STEMS))
        return _panel(
            97, ALTITUDE_STEMS[case], spec, q97.solve(case=case, parts=spec.parts),
            "ดูว่าสิ่งที่ออกจากอวัยวะเป็นฮอร์โมน เม็ดเลือดแดง หรือเศษเซลล์",
            "ระบบต่อมไร้ท่อ", "ภาพอวัยวะสี่ชนิด A ถึง D")


MUSCLE_STEMS = {
    "leak": "ภาพแสดงส่วนของเซลล์กล้ามเนื้อโครงร่าง จุดสีแดงคือ Ca²⁺ หมายเลขใดคือ sarcoplasmic reticulum ซึ่ง ryanodine ทำให้ Ca²⁺ รั่วออกมา",
    "bind": "ภาพแสดงส่วนของเซลล์กล้ามเนื้อโครงร่าง จุดสีแดงคือ Ca²⁺ หมายเลขใดคือเส้นใยบางที่ Ca²⁺ มาจับ แล้วเปิดตำแหน่งให้ไมโอซินเกาะ",
    "pull": "ภาพแสดงส่วนของเซลล์กล้ามเนื้อโครงร่าง จุดสีแดงคือ Ca²⁺ หมายเลขใดสลาย ATP แล้วดึงเส้นใยบาง",
    "wire": "ภาพแสดงส่วนของเซลล์กล้ามเนื้อโครงร่าง จุดสีแดงคือ Ca²⁺ หมายเลขใดนำสัญญาณไฟฟ้าจากผิวเซลล์เข้าด้านใน",
}


@question_type("biology.posn2567_q98", display_name={"th": "แคลเซียมกับการหดตัวของกล้ามเนื้อ"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสัตว์")
class CalciumStore(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MUSCLE_PLATES), rng.choice(tuple(MUSCLE_STEMS))
        return _numbered(
            98, MUSCLE_STEMS[case], spec, q98.solve(case=case, parts=spec.parts),
            "ตาม Ca²⁺ จากถุงเก็บลงไปยังเส้นใยบาง",
            "การเคลื่อนที่ของสัตว์", "ภาพส่วนของเซลล์กล้ามเนื้อ มีหมายเลข 1 ถึง 4")


SOFT_STEMS = {
    "hard": "ภาพแสดงสัตว์ไม่มีกระดูกสันหลังสี่ชนิด ภาพใดไม่ได้ใช้ hydrostatic skeleton ในการเคลื่อนที่",
    "rings": "ภาพแสดงสัตว์ไม่มีกระดูกสันหลังสี่ชนิด ภาพใดเคลื่อนที่โดยหดกล้ามเนื้อวง และกล้ามเนื้อตามยาวสลับกันเป็นปล้อง",
    "bell": "ภาพแสดงสัตว์ไม่มีกระดูกสันหลังสี่ชนิด ภาพใดเคลื่อนที่โดยบีบน้ำออกจากใต้ลำตัวรูปร่ม",
    "feet": "ภาพแสดงสัตว์ไม่มีกระดูกสันหลังสี่ชนิด ภาพใดเป็นเอไคโนเดิร์มที่มีผนังลำตัวนุ่มและมีทิวบ์ฟีต",
}


@question_type("biology.posn2567_q99", display_name={"th": "โครงร่างที่ใช้ในการเคลื่อนที่"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสัตว์")
class SoftBodyMoves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SOFT_PANELS), rng.choice(tuple(SOFT_STEMS))
        return _panel(
            99, SOFT_STEMS[case], spec, q99.solve(case=case, parts=spec.parts),
            "สัตว์ที่มีเปลือกแข็งและขาเป็นข้อใช้โครงร่างภายนอก",
            "การเคลื่อนที่ของสัตว์", "ภาพสัตว์ไม่มีกระดูกสันหลังสี่ชนิด A ถึง D")


JOINT_STEMS = {
    "free": "ภาพแสดงข้อต่อสี่แบบ ลูกศรคือทิศการเคลื่อนไหว ภาพใดเคลื่อนไหวได้อิสระในหลายทิศทาง เช่น ข้อต่อสะโพก",
    "elbow": "ภาพแสดงข้อต่อสี่แบบ ลูกศรคือทิศการเคลื่อนไหว ภาพใดงอและเหยียดได้ในแนวเดียว เช่น ข้อศอก",
    "neck": "ภาพแสดงข้อต่อสี่แบบ ลูกศรคือทิศการเคลื่อนไหว ภาพใดหมุนรอบแกน เช่น ข้อต่อที่ใช้หันศีรษะ",
    "wrist": "ภาพแสดงข้อต่อสี่แบบ ลูกศรคือทิศการเคลื่อนไหว ภาพใดเลื่อนผ่านกันได้เล็กน้อย เช่น ข้อต่อระหว่างกระดูกข้อมือ",
}


@question_type("biology.posn2567_q100", display_name={"th": "รูปแบบของข้อต่อ"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสัตว์")
class JointShapes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(JOINT_PANELS), rng.choice(tuple(JOINT_STEMS))
        return _panel(
            100, JOINT_STEMS[case], spec, q100.solve(case=case, parts=spec.parts),
            "ดูรูปร่างของผิวที่มาพบกัน และจำนวนทิศของลูกศร",
            "การเคลื่อนที่ของสัตว์", "ภาพข้อต่อสี่แบบ A ถึง D")
