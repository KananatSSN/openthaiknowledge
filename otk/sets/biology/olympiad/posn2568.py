"""Generators for reviewed POSN camp-selection biology questions (2568)."""

from otk.core.content import image, text
from otk.core.distractors import fixed
from otk.core.mistakes import named
from otk.core.question import GeneratedQuestion
from otk.core.registry import QuestionType, question_type
from otk.sets._support.compound_diagrams import (
    ENERGY_GRAPHS, LIPID_PANELS, SIDE_CHAIN_PANELS, SUGAR_PANELS, WATER_PLATES,
)
from otk.sets._support.inquiry_diagrams import (
    DESIGN_PANELS, ELEMENT_PANELS, REPORT_PANELS, UPTAKE_GRAPHS, WELL_PANELS,
)
from otk.sets._support.organelle_diagrams import (
    LINEUP_PANELS, MIX_PANELS, PLANT_CELL_PANELS, PLAN_PANELS, PLOIDY_PANELS,
)
from otk.sets._support.vesicle_diagrams import (
    ATP_PLATES, BASE_PANELS, MITO_PANELS, OBJECTIVE_PANELS, VESICLE_PANELS,
)
from otk.sets._support.heredity_diagrams import (
    CARRIER_TREES, CHILD_PANELS, PEA_PANELS, RABBIT_PANELS, TRISOMY_PANELS,
)
from otk.sets._support.toolkit_diagrams import (
    ANTICODON_PANELS, CUT_PANELS, GENE_CARRIER_PANELS, PROFILE_PANELS, SQUASH_PANELS,
)
from otk.sets._support.evolve_diagrams import (
    BEETLE_PANELS, CHANGED_PANELS, HYBRID_PANELS, POLLEN_BARRIER_PANELS, PRODUCT_PANELS,
)
from otk.sets._support.bloom_diagrams import (
    DIVISION_PLATES, FLOWER_PLATES, RT_PANELS, SEED_STORE_PANELS, SUNFLOWER_PLATES,
)
from otk.sets._support.sprout_diagrams import (
    POTOMETER_PANELS, SEEDLING_PANELS, STORE_PANELS, TIP_PLATES, WALL_PANELS,
)
from otk.sets._support.sap_diagrams import (
    DAY_PANELS, DISH_PANELS, FLOW_PLATES, MOVEMENT_PANELS, ROUTE_PLATES,
)
from otk.sets._support.fuel_diagrams import (
    CHLOROPLAST_PLATES, GLAND_PLATES, GUT_PANELS, LEAF_PANELS, SURFACE_PANELS,
)
from otk.sets._support.airway_diagrams import (
    AIR_SAC_PANELS, BIRD_PLATES, BREATHER_PANELS, FISH_PLATES, SWALLOW_PLATES,
)
from otk.sets._support.guard_diagrams import (
    ALLERGY_PLATES, DIVE_PANELS, GRAFT_PANELS, ROUTE_PANELS, WHITE_CELL_PANELS,
)
from otk.sets._support.filter_diagrams import (
    EXCRETORY_PANELS, EYE_PLATES, NEPHRON_PLATES, RECEPTOR_PANELS, WATER_PANELS,
)
from otk.sets._support.impulse_diagrams import (
    LAYOUT_PANELS, LEG_PANELS, MOVER_PANELS, SINGLE_CELL_PANELS, SYNAPSE_PANELS,
)
from otk.sets._support.gland_diagrams import (
    CLOSE_UP_PANELS, INSULIN_PANELS, MONTH_PLATES, PITUITARY_PLATES, TESTIS_PLATES,
)
from otk.sets._support.instinct_diagrams import (
    CHANGE_PANELS, CLEAVAGE_PANELS, INNATE_PANELS, SIGNAL_PANELS, WHY_PANELS,
)
from otk.sets._support.kindred_diagrams import (
    BEARER_PANELS, BLOOD_PANELS, OPENING_PANELS, OVULE_PANELS, SPOROPHYLL_PANELS,
)
from otk.sets._support.tally_diagrams import (
    FUNGUS_PANELS, HABITAT_PANELS, LIMIT_PANELS, PROKARYOTE_PANELS, RECAPTURE_PANELS,
)
from otk.sets._support.reef_diagrams import (
    AGE_TABLE_PANELS, CHAIN_PLATES, NEIGHBOUR_PANELS, WATER_STEP_PANELS, WOLF_PLATES,
)
from otk.sheets.posn2568_biology import (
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
SHEET_ID = "posn2568_biology"
SHEET = "สอวน. ค่าย 1 ชีววิทยา (2568)"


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
            [text(named(f"biology.posn2568_q{number:02d}_{mistake}", choice))]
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


REPORT_STEMS = {
    "as_found": "สมุดบันทึกแสดงผลที่วัดได้จริง และกราฟ A ถึง D คือรายงานสี่ฉบับ รายงานฉบับใดถูกต้องตามจริยธรรมการวิจัย",
    "left_out": "สมุดบันทึกแสดงผลที่วัดได้จริง และกราฟ A ถึง D คือรายงานสี่ฉบับ รายงานฉบับใดตัดผลที่ไม่เป็นไปตามแนวโน้มทิ้ง โดยไม่บอกผู้อ่าน",
    "changed": "สมุดบันทึกแสดงผลที่วัดได้จริง และกราฟ A ถึง D คือรายงานสี่ฉบับ รายงานฉบับใดแก้ค่าที่วัดได้ให้เป็นไปตามสมมติฐาน",
    "made_up": "สมุดบันทึกแสดงผลที่วัดได้จริง และกราฟ A ถึง D คือรายงานสี่ฉบับ รายงานฉบับใดสร้างข้อมูลที่ไม่ได้ทดลองจริงขึ้นมา",
}


@question_type("biology.posn2568_q01", display_name={"th": "การรายงานผลการทดลองตามจริง"},
               level=LEVEL, subject=SUBJECT, topic="กระบวนการทางวิทยาศาสตร์")
class ReportGraphs(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(REPORT_PANELS), rng.choice(tuple(REPORT_STEMS))
        return _panel(
            1, REPORT_STEMS[case], spec, q01.solve(case=case, parts=spec.parts),
            "เทียบจุดในกราฟกับตัวเลขในสมุดบันทึกทีละค่า",
            "กระบวนการทางวิทยาศาสตร์", "สมุดบันทึกผลการทดลอง และกราฟรายงานสี่ฉบับ A ถึง D")


WELL_STEMS = {
    "fair": "ภาพแสดงการทดลองสี่แบบ แต่ละแบบเลี้ยงเซลล์เม็ดเลือดขาว จำนวนเท่ากันในสองหลุม แบบใดใช้ทดสอบได้ว่า IL-2 มีผลต่อจำนวนเซลล์หรือไม่",
    "no_control": "ภาพแสดงการทดลองสี่แบบ แต่ละแบบเลี้ยงเซลล์เม็ดเลือดขาว จำนวนเท่ากันในสองหลุม แบบใดไม่มีชุดควบคุมที่ไม่ได้รับ IL-2",
    "time": "ภาพแสดงการทดลองสี่แบบ แต่ละแบบเลี้ยงเซลล์เม็ดเลือดขาว จำนวนเท่ากันในสองหลุม แบบใดสรุปผลของ IL-2 ไม่ได้ เพราะระยะเวลาการเลี้ยงต่างกันด้วย",
    "heat": "ภาพแสดงการทดลองสี่แบบ แต่ละแบบเลี้ยงเซลล์เม็ดเลือดขาว จำนวนเท่ากันในสองหลุม แบบใดสรุปผลของ IL-2 ไม่ได้ เพราะอุณหภูมิต่างกันด้วย",
}


@question_type("biology.posn2568_q02", display_name={"th": "ตัวแปรและชุดควบคุมในการทดลอง"},
               level=LEVEL, subject=SUBJECT, topic="กระบวนการทางวิทยาศาสตร์")
class WellTrials(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WELL_PANELS), rng.choice(tuple(WELL_STEMS))
        return _panel(
            2, WELL_STEMS[case], spec, q02.solve(case=case, parts=spec.parts),
            "สองหลุมควรต่างกันเพียงตัวแปรต้นอย่างเดียว",
            "กระบวนการทางวิทยาศาสตร์", "ภาพหลุมเลี้ยงเซลล์สี่คู่ A ถึง D ระบุความเข้มข้น IL-2 อุณหภูมิ และเวลา")


DESIGN_STEMS = {
    "weigh": "ภาพแสดงขั้นตอนการออกแบบเชิงวิศวกรรม เพื่อหาอาหารที่ดีที่สุดสำหรับเลี้ยงหนอนแมลงวันลาย การชั่งน้ำหนักแห้งของหนอนและอาหารที่เหลือ เพื่อเปรียบเทียบอาหารแต่ละชนิด ตรงกับภาพใด",
    "read": "ภาพแสดงขั้นตอนการออกแบบเชิงวิศวกรรม เพื่อหาอาหารที่ดีที่สุดสำหรับเลี้ยงหนอนแมลงวันลาย การค้นคว้าว่าหนอนต้องการสารอาหารใดบ้าง ตรงกับภาพใด",
    "design": "ภาพแสดงขั้นตอนการออกแบบเชิงวิศวกรรม เพื่อหาอาหารที่ดีที่สุดสำหรับเลี้ยงหนอนแมลงวันลาย การกำหนดชนิดและปริมาณอาหาร รวมทั้งจำนวนวันที่จะเลี้ยง ตรงกับภาพใด",
    "tell": "ภาพแสดงขั้นตอนการออกแบบเชิงวิศวกรรม เพื่อหาอาหารที่ดีที่สุดสำหรับเลี้ยงหนอนแมลงวันลาย การสรุปให้เกษตรกรฟังว่าอาหารชนิดใดดีที่สุด ตรงกับภาพใด",
}


@question_type("biology.posn2568_q03", display_name={"th": "ขั้นตอนการออกแบบเชิงวิศวกรรม"},
               level=LEVEL, subject=SUBJECT, topic="กระบวนการทางวิทยาศาสตร์")
class DesignSteps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DESIGN_PANELS), rng.choice(tuple(DESIGN_STEMS))
        return _panel(
            3, DESIGN_STEMS[case], spec, q03.solve(case=case, parts=spec.parts),
            "ดูว่าขณะนั้นมีผลการทดลองแล้วหรือยัง และกำลังทำอะไรกับผลนั้น",
            "กระบวนการทางวิทยาศาสตร์", "ภาพสี่ขั้นตอน A ถึง D ของการหาอาหารเลี้ยงหนอนแมลงวันลาย")


LIPID_STEMS = {
    "oxidised": "ภาพแสดงโมเลกุลของลิพิดสี่ชนิด เส้นสีแดงคู่คือพันธะคู่ ภาพใดทำปฏิกิริยากับออกซิเจนจนเหม็นหืนได้ง่ายที่สุด",
    "solid": "ภาพแสดงโมเลกุลของลิพิดสี่ชนิด เส้นสีแดงคู่คือพันธะคู่ ภาพใดเป็นไขมันที่แข็งตัวที่อุณหภูมิห้อง",
    "bilayer": "ภาพแสดงโมเลกุลของลิพิดสี่ชนิด เส้นสีแดงคู่คือพันธะคู่ ภาพใดเรียงตัวเป็นสองชั้นในน้ำได้เอง และเป็นลิพิดหลักของเยื่อหุ้มเซลล์",
    "rings": "ภาพแสดงโมเลกุลของลิพิดสี่ชนิด เส้นสีแดงคู่คือพันธะคู่ ภาพใดมีโครงสร้างหลักแบบเดียวกับ cholesterol และฮอร์โมนเพศ",
}


@question_type("biology.posn2568_q04", display_name={"th": "โครงสร้างของลิพิดชนิดต่าง ๆ"},
               level=LEVEL, subject=SUBJECT, topic="สารอินทรีย์ในสิ่งมีชีวิต")
class LipidKinds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LIPID_PANELS), rng.choice(tuple(LIPID_STEMS))
        return _panel(
            4, LIPID_STEMS[case], spec, q04.solve(case=case, parts=spec.parts),
            "นับพันธะคู่ แล้วมองหาหมู่ฟอสเฟตและวงแหวน",
            "สารอินทรีย์ในสิ่งมีชีวิต", "ภาพโมเลกุลลิพิดสี่ชนิด A ถึง D")


SUGAR_STEMS = {
    "double_red": "ภาพแสดงโมเลกุลของน้ำตาลและแป้ง ภาพใดเป็นน้ำตาลโมเลกุลคู่ที่ให้ตะกอนสีแดงอิฐ เมื่อต้มกับสารละลายเบเนดิกต์",
    "double_blue": "ภาพแสดงโมเลกุลของน้ำตาลและแป้ง ภาพใดเป็นน้ำตาลที่สารละลายเบเนดิกต์ยังเป็นสีฟ้าหลังต้ม",
    "single": "ภาพแสดงโมเลกุลของน้ำตาลและแป้ง ภาพใดเป็นน้ำตาลโมเลกุลเดี่ยวที่ให้ตะกอนสีแดงอิฐ",
    "chain": "ภาพแสดงโมเลกุลของน้ำตาลและแป้ง ภาพใดแทบไม่ให้ตะกอนสีแดงอิฐ เพราะมีปลายรีดิวซ์เพียงปลายเดียวต่อน้ำตาลหลายหน่วย",
}


@question_type("biology.posn2568_q05", display_name={"th": "น้ำตาลรีดิวซ์กับสารละลายเบเนดิกต์"},
               level=LEVEL, subject=SUBJECT, topic="สารอินทรีย์ในสิ่งมีชีวิต")
class SugarEnds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SUGAR_PANELS), rng.choice(tuple(SUGAR_STEMS))
        return _panel(
            5, SUGAR_STEMS[case], spec, q05.solve(case=case, parts=spec.parts),
            "สารละลายเบเนดิกต์ทำปฏิกิริยากับปลายที่เปิดเป็นแอลดีไฮด์หรือคีโตนได้",
            "สารอินทรีย์ในสิ่งมีชีวิต", "ภาพโมเลกุลน้ำตาลสี่แบบ A ถึง D จุดแดงคือปลายที่เปิดเป็นแอลดีไฮด์ได้")


SIDE_CHAIN_STEMS = {
    "light": "ภาพแสดงกรดแอมิโนที่ pH 7 พื้นสีเขียวคือหมู่ข้าง ภาพใดทำให้โปรตีนดูดกลืนแสงที่ความยาวคลื่น 280 nm",
    "disulfide": "ภาพแสดงกรดแอมิโนที่ pH 7 พื้นสีเขียวคือหมู่ข้าง ภาพใดจับคู่กันเป็นพันธะไดซัลไฟด์ได้",
    "negative": "ภาพแสดงกรดแอมิโนที่ pH 7 พื้นสีเขียวคือหมู่ข้าง ถ้ามีกรดแอมิโนในภาพใดมาก โปรตีนจะมีประจุลบมากขึ้น",
    "positive": "ภาพแสดงกรดแอมิโนที่ pH 7 พื้นสีเขียวคือหมู่ข้าง โปรตีนที่จับกับ DNA ซึ่งมีประจุลบ มักมีกรดแอมิโนในภาพใดมาก",
}


@question_type("biology.posn2568_q06", display_name={"th": "หมู่ข้างของกรดแอมิโนกับสมบัติของโปรตีน"},
               level=LEVEL, subject=SUBJECT, topic="สารอินทรีย์ในสิ่งมีชีวิต")
class SideChains(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SIDE_CHAIN_PANELS), rng.choice(tuple(SIDE_CHAIN_STEMS))
        return _panel(
            6, SIDE_CHAIN_STEMS[case], spec, q06.solve(case=case, parts=spec.parts),
            "ดูเฉพาะหมู่ข้าง มีวงแหวน กำมะถัน หรือประจุหรือไม่",
            "สารอินทรีย์ในสิ่งมีชีวิต", "ภาพโครงสร้างกรดแอมิโนสี่ชนิด A ถึง D")


ELEMENT_STEMS = {
    "starch": "กราฟแสดงร้อยละโดยมวลของธาตุ ในสารอินทรีย์สี่ชนิด ภาพใดเป็นคาร์โบไฮเดรต",
    "fat": "กราฟแสดงร้อยละโดยมวลของธาตุ ในสารอินทรีย์สี่ชนิด ภาพใดเป็นไตรกลีเซอไรด์",
    "protein": "กราฟแสดงร้อยละโดยมวลของธาตุ ในสารอินทรีย์สี่ชนิด ภาพใดเป็นโปรตีน",
    "dna": "กราฟแสดงร้อยละโดยมวลของธาตุ ในสารอินทรีย์สี่ชนิด ภาพใดเป็นกรดนิวคลีอิก",
}


@question_type("biology.posn2568_q07", display_name={"th": "ธาตุองค์ประกอบของสารอินทรีย์"},
               level=LEVEL, subject=SUBJECT, topic="สารอินทรีย์ในสิ่งมีชีวิต")
class ElementShares(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ELEMENT_PANELS), rng.choice(tuple(ELEMENT_STEMS))
        return _panel(
            7, ELEMENT_STEMS[case], spec, q07.solve(case=case, parts=spec.parts),
            "เริ่มจากดูว่ามี N, P หรือ S หรือไม่ แล้วเทียบ C กับ O",
            "สารอินทรีย์ในสิ่งมีชีวิต", "กราฟแท่งร้อยละโดยมวลของธาตุ C H O N P S ในสารสี่ชนิด A ถึง D")


WATER_STEMS = {
    "heat": "ภาพแสดงโมเลกุลของน้ำที่อยู่ใกล้กัน หมายเลขใดต้องใช้ความร้อนมากในการสลาย ทำให้น้ำมีความจุความร้อนจำเพาะสูง",
    "within": "ภาพแสดงโมเลกุลของน้ำที่อยู่ใกล้กัน หมายเลขใดไม่ถูกทำลาย เมื่อน้ำเดือดกลายเป็นไอ",
    "minus": "ภาพแสดงโมเลกุลของน้ำที่อยู่ใกล้กัน หมายเลขใดมีความหนาแน่นของอิเล็กตรอนสูงและมีขั้วเป็น δ−",
    "plus": "ภาพแสดงโมเลกุลของน้ำที่อยู่ใกล้กัน หมายเลขใดหันเข้าหาไอออนลบ เช่น Cl⁻ เมื่อเกลือละลายน้ำ",
}


@question_type("biology.posn2568_q08", display_name={"th": "พันธะและขั้วของโมเลกุลน้ำ"},
               level=LEVEL, subject=SUBJECT, topic="น้ำและสารอนินทรีย์")
class WaterBonds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WATER_PLATES), rng.choice(tuple(WATER_STEMS))
        return _numbered(
            8, WATER_STEMS[case], spec, q08.solve(case=case, parts=spec.parts),
            "แยกพันธะภายในโมเลกุลออกจากแรงระหว่างโมเลกุล แล้วดูว่าอะตอมใดดึงอิเล็กตรอนแรงกว่า",
            "น้ำและสารอนินทรีย์", "ภาพโมเลกุลน้ำห้าโมเลกุลเชื่อมกันด้วยเส้นประ มีหมายเลข 1 ถึง 4")


ENERGY_STEMS = {
    "with": "กราฟแสดงพลังงานของปฏิกิริยาเดียวกัน เมื่อมีและไม่มีเอนไซม์ หมายเลขใดคือพลังงานกระตุ้นเมื่อมีเอนไซม์",
    "without": "กราฟแสดงพลังงานของปฏิกิริยาเดียวกัน เมื่อมีและไม่มีเอนไซม์ หมายเลขใดคือพลังงานกระตุ้นเมื่อไม่มีเอนไซม์",
    "lowered": "กราฟแสดงพลังงานของปฏิกิริยาเดียวกัน เมื่อมีและไม่มีเอนไซม์ หมายเลขใดคือพลังงานกระตุ้นที่เอนไซม์ช่วยลดลง",
    "same": "กราฟแสดงพลังงานของปฏิกิริยาเดียวกัน เมื่อมีและไม่มีเอนไซม์ หมายเลขใดคือพลังงานที่ปฏิกิริยาคายออก ซึ่งเอนไซม์ไม่ทำให้เปลี่ยนแปลง",
}


@question_type("biology.posn2568_q09", display_name={"th": "เอนไซม์กับพลังงานกระตุ้น"},
               level=LEVEL, subject=SUBJECT, topic="เอนไซม์")
class EnergyHill(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ENERGY_GRAPHS), rng.choice(tuple(ENERGY_STEMS))
        return _numbered(
            9, ENERGY_STEMS[case], spec, q09.solve(case=case, parts=spec.parts),
            "พลังงานกระตุ้นวัดจากระดับของสารตั้งต้นถึงยอดของกราฟ",
            "เอนไซม์", "กราฟพลังงานของปฏิกิริยาเมื่อมีและไม่มีเอนไซม์ มีลูกศรหมายเลข 1 ถึง 4")


UPTAKE_STEMS = {
    "no_atp": "กราฟแสดงอัตราการนำกลูโคสเข้าเซลล์ เทียบกับอัตราสูงสุดของเซลล์ปกติ เส้นใดคือเซลล์ที่มีโปรตีนตัวพาตามปกติ แต่ถูกยับยั้งการสร้าง ATP",
    "double": "กราฟแสดงอัตราการนำกลูโคสเข้าเซลล์ เทียบกับอัตราสูงสุดของเซลล์ปกติ เส้นใดคือเซลล์ที่มีโปรตีนตัวพาเป็นสองเท่าของปกติ",
    "rival": "กราฟแสดงอัตราการนำกลูโคสเข้าเซลล์ เทียบกับอัตราสูงสุดของเซลล์ปกติ เส้นใดคือเซลล์ปกติที่มีสารอื่น แย่งจับโปรตีนตัวพาตัวเดียวกัน",
    "none": "กราฟแสดงอัตราการนำกลูโคสเข้าเซลล์ เทียบกับอัตราสูงสุดของเซลล์ปกติ เส้นใดคือเซลล์ที่ไม่มีโปรตีนตัวพา กลูโคสจึงแพร่ผ่านชั้นลิพิดได้เพียงเล็กน้อย",
}


@question_type("biology.posn2568_q10", display_name={"th": "การแพร่แบบฟาซิลิเทตของกลูโคส"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงสารผ่านเซลล์")
class GlucoseUptake(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(UPTAKE_GRAPHS), rng.choice(tuple(UPTAKE_STEMS))
        return _numbered(
            10, UPTAKE_STEMS[case], spec, q10.solve(case=case, parts=spec.parts),
            "การแพร่แบบฟาซิลิเทตไม่ใช้ ATP และอัตราสูงสุดขึ้นกับจำนวนโปรตีนตัวพา",
            "การลำเลียงสารผ่านเซลล์", "กราฟอัตราการนำกลูโคสเข้าเซลล์สี่เส้น หมายเลข 1 ถึง 4")


VESICLE_STEMS = {
    "chosen": "ภาพแสดงเยื่อหุ้มเซลล์ขณะนำสารเข้าหรือออก ภาพใดนำสารเข้าเซลล์อย่างจำเพาะที่สุด",
    "fluid": "ภาพแสดงเยื่อหุ้มเซลล์ขณะนำสารเข้าหรือออก ภาพใดนำของเหลวเข้าเซลล์ พร้อมตัวละลายทุกชนิดที่ปนอยู่",
    "big": "ภาพแสดงเยื่อหุ้มเซลล์ขณะนำสารเข้าหรือออก ภาพใดเป็นวิธีที่เม็ดเลือดขาวใช้กินแบคทีเรีย",
    "out": "ภาพแสดงเยื่อหุ้มเซลล์ขณะนำสารเข้าหรือออก ภาพใดเป็นวิธีที่เซลล์ตับอ่อนใช้หลั่งเอนไซม์",
}


@question_type("biology.posn2568_q11", display_name={"th": "เอนโดไซโทซิสและเอกโซไซโทซิส"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงสารผ่านเซลล์")
class VesicleKinds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(VESICLE_PANELS), rng.choice(tuple(VESICLE_STEMS))
        return _panel(
            11, VESICLE_STEMS[case], spec, q11.solve(case=case, parts=spec.parts),
            "ดูทิศของลูกศร แล้วดูว่าสารถูกจับด้วยตัวรับก่อนหรือไม่",
            "การลำเลียงสารผ่านเซลล์", "ภาพเยื่อหุ้มเซลล์สี่แบบ A ถึง D มีถุงนำสารเข้าหรือออก")


MITO_STEMS = {
    "oligomycin": "กราฟแสดงผลของสารสี่แบบต่อไมโทคอนเดรีย เทียบกับไมโทคอนเดรียปกติ ภาพใดเกิดจาก oligomycin ซึ่งปิดทางผ่านของโปรตอนที่ ATP synthase",
    "dnp": "กราฟแสดงผลของสารสี่แบบต่อไมโทคอนเดรีย เทียบกับไมโทคอนเดรียปกติ ภาพใดเกิดจาก DNP ซึ่งพาโปรตอนรั่วผ่านเยื่อหุ้มชั้นใน",
    "cyanide": "กราฟแสดงผลของสารสี่แบบต่อไมโทคอนเดรีย เทียบกับไมโทคอนเดรียปกติ ภาพใดเกิดจากไซยาไนด์ ซึ่งหยุดการถ่ายทอดอิเล็กตรอนไปยังออกซิเจน",
    "none": "กราฟแสดงผลของสารสี่แบบต่อไมโทคอนเดรีย เทียบกับไมโทคอนเดรียปกติ ภาพใดเกิดจากน้ำเกลือที่ไม่มีผลต่อไมโทคอนเดรีย",
}


@question_type("biology.posn2568_q12", display_name={"th": "สารยับยั้งการทำงานของไมโทคอนเดรีย"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class MitoPoisons(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MITO_PANELS), rng.choice(tuple(MITO_STEMS))
        return _panel(
            12, MITO_STEMS[case], spec, q12.solve(case=case, parts=spec.parts),
            "ถามทีละข้อ อิเล็กตรอนยังไหลไปถึงออกซิเจนหรือไม่ และโปรตอนไหลกลับทางใดได้บ้าง",
            "การหายใจระดับเซลล์", "กราฟแท่งการใช้ออกซิเจน ความต่างของโปรตอน และการสร้าง ATP สี่แบบ A ถึง D")


ATP_STEMS = {
    "no_oxygen": "ภาพแสดงการสลายกลูโคสในเซลล์ หมายเลขใดเป็นขั้นตอนเดียวที่ยังสร้าง ATP เมื่อเซลล์ใช้การหมัก",
    "most": "ภาพแสดงการสลายกลูโคสในเซลล์ หมายเลขใดสร้าง ATP ได้มากที่สุดต่อกลูโคสหนึ่งโมเลกุล",
    "none": "ภาพแสดงการสลายกลูโคสในเซลล์ หมายเลขใดปล่อย CO₂ และสร้าง NADH แต่ไม่สร้าง ATP โดยตรง",
    "matrix": "ภาพแสดงการสลายกลูโคสในเซลล์ หมายเลขใดสร้าง ATP หรือ GTP โดยตรงในเมทริกซ์",
}


@question_type("biology.posn2568_q13", display_name={"th": "ขั้นตอนที่สร้าง ATP จากกลูโคส"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class AtpStages(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ATP_PLATES), rng.choice(tuple(ATP_STEMS))
        return _numbered(
            13, ATP_STEMS[case], spec, q13.solve(case=case, parts=spec.parts),
            "ดูว่าขั้นนั้นเกิดที่ใด และต้องมีออกซิเจนหรือไม่",
            "การหายใจระดับเซลล์", "แผนภาพการสลายกลูโคสในไซโทซอลและไมโทคอนเดรีย มีหมายเลข 1 ถึง 4")


OBJECTIVE_STEMS = {
    "times2_5": "ภาพแสดงเลนส์ใกล้วัตถุสี่อัน ใช้กับเลนส์ใกล้ตา 10× ถ้าเปลี่ยนจากเลนส์ในภาพใดไปเป็นเลนส์ 100× กำลังขยายจะเพิ่มขึ้น 2.5 เท่า",
    "times4": "ภาพแสดงเลนส์ใกล้วัตถุสี่อัน ใช้กับเลนส์ใกล้ตา 10× ถ้าเปลี่ยนจากเลนส์ในภาพใดไปเป็นเลนส์ 40× กำลังขยายจะเพิ่มขึ้น 4 เท่า",
    "wide": "ภาพแสดงเลนส์ใกล้วัตถุสี่อัน ใช้กับเลนส์ใกล้ตา 10× เลนส์ในภาพใดให้กำลังขยายรวม 40 เท่า และเห็นพื้นที่กว้างที่สุด",
    "oil": "ภาพแสดงเลนส์ใกล้วัตถุสี่อัน ใช้กับเลนส์ใกล้ตา 10× เลนส์ในภาพใดแยกจุดสองจุดที่อยู่ชิดกันได้ดีที่สุด",
}


@question_type("biology.posn2568_q14", display_name={"th": "กำลังขยายของเลนส์ใกล้วัตถุ"},
               level=LEVEL, subject=SUBJECT, topic="กล้องจุลทรรศน์")
class ObjectiveLenses(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(OBJECTIVE_PANELS), rng.choice(tuple(OBJECTIVE_STEMS))
        return _panel(
            14, OBJECTIVE_STEMS[case], spec, q14.solve(case=case, parts=spec.parts),
            "กำลังขยายรวมคือผลคูณของเลนส์ใกล้วัตถุกับเลนส์ใกล้ตา ส่วน NA ยิ่งมากยิ่งแยกรายละเอียดได้ดี",
            "กล้องจุลทรรศน์", "ภาพเลนส์ใกล้วัตถุสี่อัน A ถึง D พร้อมกำลังขยายและค่า NA")


PLAN_STEMS = {
    "free_dna": "ภาพแสดงแบบจำลองของเซลล์สี่ชนิด ภาพใดเป็นเซลล์โพรแคริโอต",
    "no_wall": "ภาพแสดงแบบจำลองของเซลล์สี่ชนิด ภาพใดเป็นเซลล์ยูแคริโอตที่ไม่มีผนังเซลล์",
    "green": "ภาพแสดงแบบจำลองของเซลล์สี่ชนิด ภาพใดเป็นเซลล์ที่สร้างอาหารเองด้วยคลอโรพลาสต์",
    "bud": "ภาพแสดงแบบจำลองของเซลล์สี่ชนิด ภาพใดเป็นเซลล์ยูแคริโอตที่มีผนังเซลล์ แต่ไม่มีคลอโรพลาสต์",
}


@question_type("biology.posn2568_q15", display_name={"th": "เซลล์โพรแคริโอตและยูแคริโอต"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของเซลล์")
class CellPlans(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PLAN_PANELS), rng.choice(tuple(PLAN_STEMS))
        return _panel(
            15, PLAN_STEMS[case], spec, q15.solve(case=case, parts=spec.parts),
            "มองหานิวเคลียสก่อน แล้วจึงดูผนังเซลล์และคลอโรพลาสต์",
            "โครงสร้างของเซลล์", "ภาพแบบจำลองเซลล์สี่ชนิด A ถึง D")


MIX_STEMS = {
    "enzyme": "ภาพแสดงเซลล์สี่ชนิดที่มีออร์แกเนลล์ต่างกัน ภาพใดคือเซลล์ในต่อมของกระเพาะอาหาร ที่หลั่งเอนไซม์ปริมาณมาก",
    "steroid": "ภาพแสดงเซลล์สี่ชนิดที่มีออร์แกเนลล์ต่างกัน ภาพใดคือเซลล์ที่สร้างฮอร์โมนสเตอรอยด์",
    "heart": "ภาพแสดงเซลล์สี่ชนิดที่มีออร์แกเนลล์ต่างกัน ภาพใดคือเซลล์ที่ใช้ ATP มากตลอดเวลา เช่น เซลล์กล้ามเนื้อหัวใจ",
    "macrophage": "ภาพแสดงเซลล์สี่ชนิดที่มีออร์แกเนลล์ต่างกัน ภาพใดคือเซลล์ที่กินและย่อยแบคทีเรีย เช่น แมโครฟาจ",
}


@question_type("biology.posn2568_q16", display_name={"th": "ออร์แกเนลล์กับหน้าที่ของเซลล์"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของเซลล์")
class OrganelleMix(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MIX_PANELS), rng.choice(tuple(MIX_STEMS))
        return _panel(
            16, MIX_STEMS[case], spec, q16.solve(case=case, parts=spec.parts),
            "ดูว่าออร์แกเนลล์ชนิดใดมีมากเป็นพิเศษ แล้วนึกถึงหน้าที่ของออร์แกเนลล์นั้น",
            "โครงสร้างของเซลล์", "ภาพเซลล์สี่ชนิด A ถึง D พร้อมคำอธิบายสัญลักษณ์ออร์แกเนลล์")


LINEUP_STEMS = {
    "pairs": "ภาพแสดงเซลล์ของสิ่งมีชีวิตที่มี 2n=4 ขณะแบ่งเซลล์ ภาพใดคือระยะเมทาเฟส I",
    "crossing": "ภาพแสดงเซลล์ของสิ่งมีชีวิตที่มี 2n=4 ขณะแบ่งเซลล์ ภาพใดคือระยะโพรเฟส I",
    "second": "ภาพแสดงเซลล์ของสิ่งมีชีวิตที่มี 2n=4 ขณะแบ่งเซลล์ ภาพใดคือระยะเมทาเฟส II",
    "body": "ภาพแสดงเซลล์ของสิ่งมีชีวิตที่มี 2n=4 ขณะแบ่งเซลล์ ภาพใดคือระยะเมทาเฟสของไมโทซิส",
}


@question_type("biology.posn2568_q17", display_name={"th": "การเรียงตัวของโครโมโซมในไมโอซิส"},
               level=LEVEL, subject=SUBJECT, topic="การแบ่งเซลล์")
class Lineups(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LINEUP_PANELS), rng.choice(tuple(LINEUP_STEMS))
        return _panel(
            17, LINEUP_STEMS[case], spec, q17.solve(case=case, parts=spec.parts),
            "ดูว่าโครโมโซมเรียงเป็นคู่หรือเรียงเดี่ยว และแต่ละเซลล์มีกี่แท่ง",
            "การแบ่งเซลล์", "ภาพเซลล์กำลังแบ่งสี่ระยะ A ถึง D")


PLANT_CELL_STEMS = {
    "loads": "ภาพแสดงเซลล์พืช โดยเซลล์ที่ถามถึงคือเซลล์ที่ระบายสี ภาพใดมีไมโทคอนเดรียมาก เพื่อใช้พลังงานลำเลียงซูโครสให้เซลล์ข้างเคียง",
    "strong": "ภาพแสดงเซลล์พืช โดยเซลล์ที่ถามถึงคือเซลล์ที่ระบายสี ภาพใดมีผนังทุติยภูมิหนา และมักตายเมื่อโตเต็มที่",
    "no_nucleus": "ภาพแสดงเซลล์พืช โดยเซลล์ที่ถามถึงคือเซลล์ที่ระบายสี ภาพใดยังมีชีวิตเมื่อทำหน้าที่ แต่ไม่มีนิวเคลียส",
    "pore": "ภาพแสดงเซลล์พืช โดยเซลล์ที่ถามถึงคือเซลล์ที่ระบายสี ภาพใดอยู่ที่ผิวใบ และมีคลอโรพลาสต์ต่างจากเซลล์เอพิเดอร์มิสทั่วไป",
}


@question_type("biology.posn2568_q18", display_name={"th": "โครงสร้างของเซลล์พืชกับหน้าที่"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อพืช")
class PlantCellJobs(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PLANT_CELL_PANELS), rng.choice(tuple(PLANT_CELL_STEMS))
        return _panel(
            18, PLANT_CELL_STEMS[case], spec, q18.solve(case=case, parts=spec.parts),
            "ดูความหนาของผนัง นิวเคลียส และออร์แกเนลล์ภายใน",
            "เนื้อเยื่อพืช", "ภาพเซลล์พืชสี่ชนิด A ถึง D")


PLOIDY_STEMS = {
    "pairs": "ภาพแสดงโครโมโซมในเซลล์ของพืชดอกชนิดหนึ่ง ที่มี 2n=10 ภาพใดคือเซลล์แม่เมกะสปอร์ในระยะโพรเฟส I",
    "triple": "ภาพแสดงโครโมโซมในเซลล์ของพืชดอกชนิดหนึ่ง ที่มี 2n=10 ภาพใดคือเซลล์เอนโดสเปิร์ม",
    "body": "ภาพแสดงโครโมโซมในเซลล์ของพืชดอกชนิดหนึ่ง ที่มี 2n=10 ภาพใดคือเซลล์ปลายรากที่กำลังแบ่งแบบไมโทซิส",
    "half": "ภาพแสดงโครโมโซมในเซลล์ของพืชดอกชนิดหนึ่ง ที่มี 2n=10 ภาพใดคือไมโครสปอร์ที่กำลังแบ่งแบบไมโทซิส",
}


@question_type("biology.posn2568_q19", display_name={"th": "จำนวนชุดโครโมโซมในพืชดอก"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class PloidyCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PLOIDY_PANELS), rng.choice(tuple(PLOIDY_STEMS))
        return _panel(
            19, PLOIDY_STEMS[case], spec, q19.solve(case=case, parts=spec.parts),
            "นับจำนวนแท่ง แล้วดูว่าแท่งที่เหมือนกันเข้าคู่กันหรือไม่",
            "การสืบพันธุ์ของพืชดอก", "ภาพโครโมโซมในเซลล์สี่ชนิดของพืชดอก A ถึง D")


BASE_STEMS = {
    "one_dna": "กราฟแสดงร้อยละของเบสในกรดนิวคลีอิกสี่ชนิด ภาพใดเป็น DNA สายเดี่ยว",
    "one_rna": "กราฟแสดงร้อยละของเบสในกรดนิวคลีอิกสี่ชนิด ภาพใดเป็น RNA สายเดี่ยว",
    "two_dna": "กราฟแสดงร้อยละของเบสในกรดนิวคลีอิกสี่ชนิด ภาพใดเป็น DNA สายคู่",
    "two_rna": "กราฟแสดงร้อยละของเบสในกรดนิวคลีอิกสี่ชนิด ภาพใดเป็น RNA สายคู่",
}


@question_type("biology.posn2568_q20", display_name={"th": "สัดส่วนเบสของกรดนิวคลีอิก"},
               level=LEVEL, subject=SUBJECT, topic="สารพันธุกรรม")
class BaseShares(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BASE_PANELS), rng.choice(tuple(BASE_STEMS))
        return _panel(
            20, BASE_STEMS[case], spec, q20.solve(case=case, parts=spec.parts),
            "T หรือ U บอกชนิด ส่วนการมี A เท่ากับคู่ของมันและ G เท่ากับ C บอกว่าเป็นสายคู่",
            "สารพันธุกรรม", "กราฟแท่งร้อยละของเบสในกรดนิวคลีอิกสี่ชนิด A ถึง D")


SQUASH_STEMS = {
    "both": "ภาพแสดงเซลล์หอมแดงจำลองที่มี 2n=4 ขณะแบ่งเซลล์ ภาพใดคือระยะเมทาเฟสของไมโทซิส ซึ่งแต่ละโครโมโซมมีสองโครมาทิด",
    "one": "ภาพแสดงเซลล์หอมแดงจำลองที่มี 2n=4 ขณะแบ่งเซลล์ ภาพใดมีโครโมโซมที่ประกอบด้วยหนึ่งโครมาทิด",
    "apart": "ภาพแสดงเซลล์หอมแดงจำลองที่มี 2n=4 ขณะแบ่งเซลล์ ภาพใดคือระยะที่ฮอมอโลกัสโครโมโซมกำลังแยกจากกัน",
    "half": "ภาพแสดงเซลล์หอมแดงจำลองที่มี 2n=4 ขณะแบ่งเซลล์ ภาพใดมีจำนวนโมเลกุลดีเอ็นเอต่อหนึ่งเซลล์น้อยที่สุด",
}


@question_type("biology.posn2568_q21", display_name={"th": "โครมาทิดในระยะแบ่งเซลล์ของพืช"},
               level=LEVEL, subject=SUBJECT, topic="การแบ่งเซลล์")
class SquashCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SQUASH_PANELS), rng.choice(tuple(SQUASH_STEMS))
        return _panel(
            21, SQUASH_STEMS[case], spec, q21.solve(case=case, parts=spec.parts),
            "นับโครมาทิดของแต่ละโครโมโซม แล้วดูว่าภาพนั้นมีกี่เซลล์",
            "การแบ่งเซลล์", "ภาพเซลล์พืชกำลังแบ่งสี่ระยะ A ถึง D")


ANTICODON_STEMS = {
    "start": "ภาพแสดง tRNA สี่ชนิด ตัวย่อด้านบนคือกรดแอมิโน tRNA ในภาพใดจับกับ codon 5′-AUG-3′ บน mRNA",
    "reverse": "ภาพแสดง tRNA สี่ชนิด ตัวย่อด้านบนคือกรดแอมิโน tRNA ในภาพใดจับกับ codon 5′-GUA-3′ บน mRNA",
    "template": "ภาพแสดง tRNA สี่ชนิด ตัวย่อด้านบนคือกรดแอมิโน mRNA ถอดรหัสจาก DNA แม่แบบ 3′-ACC-5′ จะจับกับ tRNA ในภาพใด",
    "coding": "ภาพแสดง tRNA สี่ชนิด ตัวย่อด้านบนคือกรดแอมิโน DNA สายที่ไม่ใช่แม่แบบมีลำดับ 5′-TTT-3′ codon ที่ได้จะจับกับ tRNA ในภาพใด",
}


@question_type("biology.posn2568_q22", display_name={"th": "โคดอนกับแอนติโคดอน"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์โปรตีน")
class CodonPartners(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ANTICODON_PANELS), rng.choice(tuple(ANTICODON_STEMS))
        return _panel(
            22, ANTICODON_STEMS[case], spec, q22.solve(case=case, parts=spec.parts),
            "codon กับ anticodon จับกันแบบสวนทิศ ให้เขียนปลาย 5′ และ 3′ กำกับทุกครั้ง",
            "การสังเคราะห์โปรตีน", "ภาพ tRNA สี่ชนิด A ถึง D พร้อมลำดับเบสของแอนติโคดอน")


CHILD_STEMS = {
    "paper": "ภาพแสดงลักษณะเส้นผมและเม็ดเลือดแดงของเด็กสี่คน ผมหยิก (HH) ผมหยักศก (Hh) และผมตรง (hh) เป็นการเด่นไม่สมบูรณ์ แม่ผมหยักศก หมู่เลือด B (IᴮIᴮ) พ่อผมตรง หมู่เลือด A (Iᴬi) เด็กในภาพใดเป็นลูกของคู่นี้ได้",
    "a_only": "ภาพแสดงลักษณะเส้นผมและเม็ดเลือดแดงของเด็กสี่คน ผมหยิก (HH) ผมหยักศก (Hh) และผมตรง (hh) เป็นการเด่นไม่สมบูรณ์ แม่ผมหยักศก หมู่เลือด A (IᴬIᴬ) พ่อผมตรง หมู่เลือด O เด็กในภาพใดเป็นลูกของคู่นี้ได้",
    "ab_only": "ภาพแสดงลักษณะเส้นผมและเม็ดเลือดแดงของเด็กสี่คน ผมหยิก (HH) ผมหยักศก (Hh) และผมตรง (hh) เป็นการเด่นไม่สมบูรณ์ พ่อแม่ผมหยักศกทั้งคู่ แม่หมู่เลือด A (IᴬIᴬ) พ่อหมู่เลือด B (IᴮIᴮ) เด็กในภาพใดเป็นลูกของคู่นี้ได้",
    "a_or_o": "ภาพแสดงลักษณะเส้นผมและเม็ดเลือดแดงของเด็กสี่คน ผมหยิก (HH) ผมหยักศก (Hh) และผมตรง (hh) เป็นการเด่นไม่สมบูรณ์ แม่ผมหยิก พ่อผมหยักศก และทั้งคู่มีหมู่เลือด A (Iᴬi) เด็กในภาพใดเป็นลูกของคู่นี้ได้",
}


@question_type("biology.posn2568_q23", display_name={"th": "เส้นผมและหมู่เลือดของลูก"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class ChildTraits(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHILD_PANELS), rng.choice(tuple(CHILD_STEMS))
        return _panel(
            23, CHILD_STEMS[case], spec, q23.solve(case=case, parts=spec.parts),
            "หาฟีโนไทป์ที่เป็นไปได้ทีละลักษณะ แล้วตัดเด็กที่ไม่ตรงออก",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ภาพเส้นผมและเม็ดเลือดแดงของเด็กสี่คน A ถึง D แสดงแอนติเจน A และ B")


TRISOMY_STEMS = {
    "sisters": "ภาพแสดงโครโมโซมคู่ที่ 21 ของเด็กสี่คน ไม่คิดการแลกเปลี่ยนชิ้นส่วน ภาพใดเกิดจากซิสเตอร์โครมาทิดไม่แยกจากกัน ในไมโอซิส II ของแม่",
    "homologues": "ภาพแสดงโครโมโซมคู่ที่ 21 ของเด็กสี่คน ไม่คิดการแลกเปลี่ยนชิ้นส่วน ภาพใดเกิดจากฮอมอโลกัสโครโมโซมไม่แยกจากกัน ในไมโอซิส I ของแม่",
    "father": "ภาพแสดงโครโมโซมคู่ที่ 21 ของเด็กสี่คน ไม่คิดการแลกเปลี่ยนชิ้นส่วน ภาพใดได้รับโครโมโซมคู่ที่ 21 เกินมาจากพ่อ",
    "two": "ภาพแสดงโครโมโซมคู่ที่ 21 ของเด็กสี่คน ไม่คิดการแลกเปลี่ยนชิ้นส่วน ภาพใดไม่เป็นกลุ่มอาการดาวน์",
}


@question_type("biology.posn2568_q24", display_name={"th": "ที่มาของโครโมโซมคู่ที่ 21 เกิน"},
               level=LEVEL, subject=SUBJECT, topic="ความผิดปกติของโครโมโซม")
class TrisomySets(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TRISOMY_PANELS), rng.choice(tuple(TRISOMY_STEMS))
        return _panel(
            24, TRISOMY_STEMS[case], spec, q24.solve(case=case, parts=spec.parts),
            "นับว่ามาจากแม่กี่แท่ง แล้วดูว่าแท่งจากแม่เหมือนกันหรือต่างกัน",
            "ความผิดปกติของโครโมโซม", "ภาพโครโมโซมคู่ที่ 21 ของเด็กสี่คน A ถึง D พร้อมคำอธิบายโครโมโซมของพ่อและแม่")


RABBIT_STEMS = {
    "paper": "สีขนกระต่ายมีแอลลีลเรียงจากเด่นมากไปน้อย คือ C (agouti), c1 (chinchilla), c2 (himalayan) และ c3 (albino) ภาพ A ถึง D คือกระต่ายสี่สี พ่อ Cc1 ผสมกับแม่ c2c2 ลูกที่ไม่ใช่สี agouti มีสีขนดังภาพใด",
    "white": "สีขนกระต่ายมีแอลลีลเรียงจากเด่นมากไปน้อย คือ C (agouti), c1 (chinchilla), c2 (himalayan) และ c3 (albino) ภาพ A ถึง D คือกระต่ายสี่สี พ่อ c2c3 ผสมกับแม่ c2c3 ลูกที่ไม่ใช่สี himalayan มีสีขนดังภาพใด",
    "top": "สีขนกระต่ายมีแอลลีลเรียงจากเด่นมากไปน้อย คือ C (agouti), c1 (chinchilla), c2 (himalayan) และ c3 (albino) ภาพ A ถึง D คือกระต่ายสี่สี พ่อ Cc3 ผสมกับแม่ c3c3 ลูกที่ไม่ใช่สี albino มีสีขนดังภาพใด",
    "points": "สีขนกระต่ายมีแอลลีลเรียงจากเด่นมากไปน้อย คือ C (agouti), c1 (chinchilla), c2 (himalayan) และ c3 (albino) ภาพ A ถึง D คือกระต่ายสี่สี พ่อ c1c2 ผสมกับแม่ c2c3 ลูกที่ไม่ใช่สี chinchilla มีสีขนดังภาพใด",
}


@question_type("biology.posn2568_q25", display_name={"th": "มัลติเพิลแอลลีลของสีขนกระต่าย"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class RabbitCoats(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(RABBIT_PANELS), rng.choice(tuple(RABBIT_STEMS))
        return _panel(
            25, RABBIT_STEMS[case], spec, q25.solve(case=case, parts=spec.parts),
            "เขียนจีโนไทป์ของลูกทุกแบบ แล้วดูว่าแอลลีลใดเด่นกว่า",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ภาพกระต่ายสี่ตัว A ถึง D มีสีขนต่างกัน")


CARRIER_STEMS = {
    "must": "แผนภาพแสดงครอบครัวที่มีโรคฮีโมฟีเลีย ซึ่งเป็นลักษณะด้อยบนโครโมโซม X หมายเลขใดไม่เป็นโรค แต่เป็นพาหะแน่นอน",
    "half": "แผนภาพแสดงครอบครัวที่มีโรคฮีโมฟีเลีย ซึ่งเป็นลักษณะด้อยบนโครโมโซม X หมายเลขใดมีโอกาสเป็นพาหะ 1/2",
    "none": "แผนภาพแสดงครอบครัวที่มีโรคฮีโมฟีเลีย ซึ่งเป็นลักษณะด้อยบนโครโมโซม X หมายเลขใดไม่มีแอลลีลของโรคแน่นอน",
    "gives": "แผนภาพแสดงครอบครัวที่มีโรคฮีโมฟีเลีย ซึ่งเป็นลักษณะด้อยบนโครโมโซม X หมายเลขใดถ่ายทอดแอลลีลของโรคให้ลูกสาวทุกคน แต่ไม่ถ่ายทอดให้ลูกชาย",
}


@question_type("biology.posn2568_q26", display_name={"th": "พงศาวลีของโรคฮีโมฟีเลีย"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class CarrierTree(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CARRIER_TREES), rng.choice(tuple(CARRIER_STEMS))
        return _numbered(
            26, CARRIER_STEMS[case], spec, q26.solve(case=case, parts=spec.parts),
            "ผู้ชายมีโครโมโซม X แท่งเดียวซึ่งได้จากแม่ และให้แท่งนั้นกับลูกสาวเท่านั้น",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "พงศาวลีสามรุ่นของครอบครัวที่มีโรคฮีโมฟีเลีย มีหมายเลข 1 ถึง 4")


PEA_STEMS = {
    "new": "ภาพแสดงการผสมถั่วลันเตาสี่แบบ และเมล็ดที่ได้ในแต่ละรุ่น ภาพใดได้ลักษณะแบบใหม่ในรุ่น F₂ ที่ไม่พบในรุ่น P และ F₁",
    "back": "ภาพแสดงการผสมถั่วลันเตาสี่แบบ และเมล็ดที่ได้ในแต่ละรุ่น ภาพใดมีลักษณะด้อยหายไปในรุ่น F₁ แล้วกลับมาในรุ่น F₂ โดยไม่มีลักษณะแบบใหม่",
    "tester": "ภาพแสดงการผสมถั่วลันเตาสี่แบบ และเมล็ดที่ได้ในแต่ละรุ่น ภาพใดนำ F₁ ไปผสมกับต้นที่มีลักษณะด้อย เพื่อหาจีโนไทป์ของ F₁",
    "pure": "ภาพแสดงการผสมถั่วลันเตาสี่แบบ และเมล็ดที่ได้ในแต่ละรุ่น ภาพใดเป็นการผสมภายในพันธุ์แท้เดียวกัน",
}


@question_type("biology.posn2568_q27", display_name={"th": "การผสมสองลักษณะกับลักษณะแบบใหม่"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class PeaCrosses(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PEA_PANELS), rng.choice(tuple(PEA_STEMS))
        return _panel(
            27, PEA_STEMS[case], spec, q27.solve(case=case, parts=spec.parts),
            "เทียบชนิดของเมล็ดในรุ่นสุดท้ายกับรุ่น P และ F₁",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ภาพการผสมถั่วลันเตาสี่แบบ A ถึง D แสดงรูปร่างและสีของเมล็ด")


CUT_STEMS = {
    "sticky5": "ภาพแสดง DNA หลังถูกตัดด้วยเอนไซม์สี่ชนิด ภาพใดได้ปลายเหนียว ที่ปลาย 5′ ยื่นออกมา",
    "flat": "ภาพแสดง DNA หลังถูกตัดด้วยเอนไซม์สี่ชนิด ภาพใดได้ปลายทู่",
    "sticky3": "ภาพแสดง DNA หลังถูกตัดด้วยเอนไซม์สี่ชนิด ภาพใดได้ปลายเหนียว ที่ปลาย 3′ ยื่นออกมา",
    "one": "ภาพแสดง DNA หลังถูกตัดด้วยเอนไซม์สี่ชนิด ภาพใดตัดดีเอ็นเอเพียงสายเดียว จึงใช้แยกชิ้นดีเอ็นเอออกจากกันไม่ได้",
}


@question_type("biology.posn2568_q28", display_name={"th": "ปลายดีเอ็นเอจากเอนไซม์ตัดจำเพาะ"},
               level=LEVEL, subject=SUBJECT, topic="เทคโนโลยีทางดีเอ็นเอ")
class CutEnds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CUT_PANELS), rng.choice(tuple(CUT_STEMS))
        return _panel(
            28, CUT_STEMS[case], spec, q28.solve(case=case, parts=spec.parts),
            "ดูรอยตัดของสองสายว่าตรงกันหรือเหลื่อมกัน แล้วอ่านปลายของส่วนที่ยื่น",
            "เทคโนโลยีทางดีเอ็นเอ", "ภาพดีเอ็นเอสายคู่ที่ถูกตัดสี่แบบ A ถึง D พร้อมลำดับเบส")


PROFILE_STEMS = {
    "foreign": "ภาพแสดงลายพิมพ์ดีเอ็นเอจาก PCR ที่ตรวจยีนสามตำแหน่ง ภาพใดแสดงว่าตัวอย่างที่ 2 มีดีเอ็นเอจากแหล่งอื่นปนอยู่กับตัวอย่างที่ 1",
    "clone": "ภาพแสดงลายพิมพ์ดีเอ็นเอจาก PCR ที่ตรวจยีนสามตำแหน่ง ภาพใดมาจากพืชสองต้น ที่ได้จากการเพาะเลี้ยงเนื้อเยื่อของต้นแม่เดียวกัน",
    "child": "ภาพแสดงลายพิมพ์ดีเอ็นเอจาก PCR ที่ตรวจยีนสามตำแหน่ง ภาพใดมาจากแม่กับลูก ซึ่งมีแอลลีลร่วมกันหนึ่งแอลลีลในทุกตำแหน่ง",
    "none": "ภาพแสดงลายพิมพ์ดีเอ็นเอจาก PCR ที่ตรวจยีนสามตำแหน่ง ภาพใดมาจากสองคน ที่ไม่มีแอลลีลร่วมกันเลยในตำแหน่งที่ตรวจ",
}


@question_type("biology.posn2568_q29", display_name={"th": "ลายพิมพ์ดีเอ็นเอจาก PCR"},
               level=LEVEL, subject=SUBJECT, topic="เทคโนโลยีทางดีเอ็นเอ")
class ProfileGels(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PROFILE_PANELS), rng.choice(tuple(PROFILE_STEMS))
        return _panel(
            29, PROFILE_STEMS[case], spec, q29.solve(case=case, parts=spec.parts),
            "นับแถบของตัวอย่างที่ 2 แล้วดูว่าตรงกับตัวอย่างที่ 1 กี่แถบ",
            "เทคโนโลยีทางดีเอ็นเอ", "ภาพเจลสี่แผ่น A ถึง D แต่ละแผ่นมีสองตัวอย่าง")


GENE_CARRIER_STEMS = {
    "therapy": "ภาพแสดงพาหะของยีนสี่แบบ ภาพใดคือไวรัสที่ถูกทำให้ไม่ก่อโรค ซึ่งใช้มากในยีนบำบัดของมนุษย์",
    "clone": "ภาพแสดงพาหะของยีนสี่แบบ ภาพใดใช้เพิ่มจำนวนยีนใน E. coli โดยตรง",
    "plant": "ภาพแสดงพาหะของยีนสี่แบบ ภาพใดคือแบคทีเรียที่ใช้ถ่ายยีนเข้าสู่เซลล์พืช",
    "fat": "ภาพแสดงพาหะของยีนสี่แบบ ภาพใดนำยีนเข้าเซลล์มนุษย์ โดยหลอมรวมกับเยื่อหุ้มเซลล์และไม่ใช้ไวรัส",
}


@question_type("biology.posn2568_q30", display_name={"th": "พาหะนำยีนเข้าสู่เซลล์"},
               level=LEVEL, subject=SUBJECT, topic="เทคโนโลยีทางดีเอ็นเอ")
class GeneCarriers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GENE_CARRIER_PANELS), rng.choice(tuple(GENE_CARRIER_STEMS))
        return _panel(
            30, GENE_CARRIER_STEMS[case], spec, q30.solve(case=case, parts=spec.parts),
            "ดูว่าส่วนที่ห่อหุ้มยีนเป็นโปรตีน เซลล์แบคทีเรีย หรือลิพิด",
            "เทคโนโลยีทางดีเอ็นเอ", "ภาพพาหะของยีนสี่แบบ A ถึง D สีแดงคือยีนที่ต้องการนำเข้า")


PRODUCT_STEMS = {
    "misfold": "ภาพแสดงโปรตีนมนุษย์ที่ผลิตในแบคทีเรีย เม็ดสีเดียวกันคือกรดอะมิโนชนิดเดียวกัน ภาพใดมีโครงสร้างปฐมภูมิถูกต้อง แต่ทำงานไม่ได้",
    "works": "ภาพแสดงโปรตีนมนุษย์ที่ผลิตในแบคทีเรีย เม็ดสีเดียวกันคือกรดอะมิโนชนิดเดียวกัน ภาพใดจับกับสารตั้งต้นได้ตามปกติ",
    "gene": "ภาพแสดงโปรตีนมนุษย์ที่ผลิตในแบคทีเรีย เม็ดสีเดียวกันคือกรดอะมิโนชนิดเดียวกัน ภาพใดเกิดจากการนำยีนที่ยังมีอินทรอนใส่ในแบคทีเรีย ซึ่งตัดอินทรอนไม่ได้",
    "early": "ภาพแสดงโปรตีนมนุษย์ที่ผลิตในแบคทีเรีย เม็ดสีเดียวกันคือกรดอะมิโนชนิดเดียวกัน ภาพใดเกิดจากการแปลรหัสที่หยุดก่อนกำหนด",
}


@question_type("biology.posn2568_q31", display_name={"th": "โปรตีนมนุษย์จากแบคทีเรีย"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์โปรตีน")
class BacterialProducts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PRODUCT_PANELS), rng.choice(tuple(PRODUCT_STEMS))
        return _panel(
            31, PRODUCT_STEMS[case], spec, q31.solve(case=case, parts=spec.parts),
            "ดูลำดับและจำนวนกรดอะมิโนก่อน แล้วจึงดูรูปร่างของโปรตีน",
            "การสังเคราะห์โปรตีน", "ภาพสายกรดอะมิโนสี่แบบ A ถึง D มีรูปร่างและความยาวต่างกัน")


RT_STEMS = {
    "first": "ภาพแสดงขั้นตอนการวัดระดับ mRNA ของยีนหนึ่ง ภาพใดเป็นขั้นตอนแรก",
    "second": "ภาพแสดงขั้นตอนการวัดระดับ mRNA ของยีนหนึ่ง ภาพใดคือ reverse transcription ซึ่งต้องทำก่อน PCR",
    "third": "ภาพแสดงขั้นตอนการวัดระดับ mRNA ของยีนหนึ่ง ภาพใดคือขั้นตอนที่ใช้ DNA polymerase เพิ่มจำนวน DNA",
    "last": "ภาพแสดงขั้นตอนการวัดระดับ mRNA ของยีนหนึ่ง ภาพใดเป็นขั้นตอนสุดท้าย ซึ่งใช้เทียบปริมาณ DNA ที่ได้",
}


@question_type("biology.posn2568_q32", display_name={"th": "ขั้นตอนการวัดการแสดงออกของยีน"},
               level=LEVEL, subject=SUBJECT, topic="เทคโนโลยีทางดีเอ็นเอ")
class RtPcrSteps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(RT_PANELS), rng.choice(tuple(RT_STEMS))
        return _panel(
            32, RT_STEMS[case], spec, q32.solve(case=case, parts=spec.parts),
            "PCR เพิ่มจำนวน DNA จึงต้องเปลี่ยน mRNA เป็น DNA ก่อน",
            "เทคโนโลยีทางดีเอ็นเอ", "ภาพสี่ขั้นตอนในห้องปฏิบัติการ A ถึง D สีแดงคือ RNA สีน้ำเงินคือ DNA")


CHANGED_STEMS = {
    "same": "ภาพแสดงลำดับเบสของสาย DNA ที่ไม่ใช่แม่แบบ ก่อนและหลังเกิดมิวเทชัน พร้อมกรดอะมิโนที่ได้ ภาพใดลำดับเบสเปลี่ยน แต่ลำดับกรดอะมิโนไม่เปลี่ยน",
    "swap": "ภาพแสดงลำดับเบสของสาย DNA ที่ไม่ใช่แม่แบบ ก่อนและหลังเกิดมิวเทชัน พร้อมกรดอะมิโนที่ได้ ภาพใดทำให้กรดอะมิโนเปลี่ยนไปเพียงหนึ่งหน่วย",
    "stop": "ภาพแสดงลำดับเบสของสาย DNA ที่ไม่ใช่แม่แบบ ก่อนและหลังเกิดมิวเทชัน พร้อมกรดอะมิโนที่ได้ ภาพใดทำให้การแปลรหัสหยุดก่อนกำหนด",
    "shift": "ภาพแสดงลำดับเบสของสาย DNA ที่ไม่ใช่แม่แบบ ก่อนและหลังเกิดมิวเทชัน พร้อมกรดอะมิโนที่ได้ ภาพใดมีเบสเพิ่มเข้ามา ทำให้กรอบการอ่านรหัสเลื่อน",
}


@question_type("biology.posn2568_q33", display_name={"th": "ชนิดของมิวเทชันเฉพาะที่"},
               level=LEVEL, subject=SUBJECT, topic="มิวเทชัน")
class PointChanges(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHANGED_PANELS), rng.choice(tuple(CHANGED_STEMS))
        return _panel(
            33, CHANGED_STEMS[case], spec, q33.solve(case=case, parts=spec.parts),
            "เทียบกรดอะมิโนทีละตัวระหว่างแถวก่อนและแถวหลัง",
            "มิวเทชัน", "ภาพลำดับเบสก่อนและหลังมิวเทชันสี่แบบ A ถึง D กรอบสีแดงคือเบสที่เปลี่ยน")


BEETLE_STEMS = {
    "fit": "ภาพแสดงประชากรด้วงก่อนและหลังเหตุการณ์สี่แบบ ภาพใดเป็นการคัดเลือกโดยธรรมชาติ ไม่ใช่ genetic drift",
    "storm": "ภาพแสดงประชากรด้วงก่อนและหลังเหตุการณ์สี่แบบ ภาพใดคือปรากฏการณ์คอขวด (bottleneck effect)",
    "island": "ภาพแสดงประชากรด้วงก่อนและหลังเหตุการณ์สี่แบบ ภาพใดคือปรากฏการณ์ผู้ก่อตั้ง (founder effect)",
    "join": "ภาพแสดงประชากรด้วงก่อนและหลังเหตุการณ์สี่แบบ ภาพใดแสดงการถ่ายเทยีน (gene flow) ระหว่างประชากร",
}


@question_type("biology.posn2568_q34", display_name={"th": "สาเหตุที่ความถี่แอลลีลเปลี่ยน"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการ")
class BeetleChanges(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BEETLE_PANELS), rng.choice(tuple(BEETLE_STEMS))
        return _panel(
            34, BEETLE_STEMS[case], spec, q34.solve(case=case, parts=spec.parts),
            "ดูว่าด้วงที่เหลืออยู่รอดโดยบังเอิญ หรือเพราะสีของมัน",
            "วิวัฒนาการ", "ภาพประชากรด้วงสีเขียวและสีน้ำตาลก่อนและหลังเหตุการณ์สี่แบบ A ถึง D")


POLLEN_BARRIER_STEMS = {
    "tube": "ภาพแสดงกลไกที่ทำให้พืชดอกสองสปีชีส์ผสมกันไม่ได้ สีม่วงและสีชมพูคือคนละสปีชีส์ ภาพใดคือ gametic isolation",
    "time": "ภาพแสดงกลไกที่ทำให้พืชดอกสองสปีชีส์ผสมกันไม่ได้ สีม่วงและสีชมพูคือคนละสปีชีส์ ภาพใดคือ temporal isolation",
    "shape": "ภาพแสดงกลไกที่ทำให้พืชดอกสองสปีชีส์ผสมกันไม่ได้ สีม่วงและสีชมพูคือคนละสปีชีส์ ภาพใดคือ mechanical isolation",
    "choice": "ภาพแสดงกลไกที่ทำให้พืชดอกสองสปีชีส์ผสมกันไม่ได้ สีม่วงและสีชมพูคือคนละสปีชีส์ ภาพใดคือ behavioral isolation ซึ่งเกิดจากพฤติกรรมของสัตว์ที่ผสมเกสร",
}


@question_type("biology.posn2568_q35", display_name={"th": "กลไกแยกการสืบพันธุ์ของพืชดอก"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการ")
class PollenBarriers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(POLLEN_BARRIER_PANELS), rng.choice(tuple(POLLEN_BARRIER_STEMS))
        return _panel(
            35, POLLEN_BARRIER_STEMS[case], spec, q35.solve(case=case, parts=spec.parts),
            "ดูว่าเรณูไปถึงยอดเกสรตัวเมียหรือไม่ ถ้าไม่ถึง อะไรเป็นตัวกั้น",
            "วิวัฒนาการ", "ภาพกลไกแยกการสืบพันธุ์สี่แบบ A ถึง D ในดอกไม้สองสปีชีส์")


HYBRID_STEMS = {
    "breakdown": "ภาพแสดงการผสมพืชสองสปีชีส์ และลูกในรุ่น F₁ และ F₂ ภาพใดคือ hybrid breakdown",
    "sterile": "ภาพแสดงการผสมพืชสองสปีชีส์ และลูกในรุ่น F₁ และ F₂ ภาพใดคือ hybrid sterility",
    "dies": "ภาพแสดงการผสมพืชสองสปีชีส์ และลูกในรุ่น F₁ และ F₂ ภาพใดคือ hybrid inviability ซึ่งลูกผสมตายก่อนโตเต็มวัย",
    "none": "ภาพแสดงการผสมพืชสองสปีชีส์ และลูกในรุ่น F₁ และ F₂ ภาพใดไม่พบกลไกแยก หลังเกิดไซโกตในทั้งสองรุ่น",
}


@question_type("biology.posn2568_q36", display_name={"th": "ชะตากรรมของลูกผสมข้ามสปีชีส์"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการ")
class HybridLines(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(HYBRID_PANELS), rng.choice(tuple(HYBRID_STEMS))
        return _panel(
            36, HYBRID_STEMS[case], spec, q36.solve(case=case, parts=spec.parts),
            "ดูทีละรุ่นว่าลูกผสมอยู่รอด แข็งแรง และมีลูกต่อหรือไม่",
            "วิวัฒนาการ", "ภาพการผสมพืชสองสปีชีส์สี่แบบ A ถึง D แสดงลูกสองรุ่น")


DIVISION_STEMS = {
    "halve": "ภาพแสดงการสร้างเซลล์สืบพันธุ์ของพืชดอก หมายเลขกำกับลูกศรคือการแบ่งเซลล์หรือแบ่งนิวเคลียส หมายเลขใดเป็นการแบ่งแบบไมโอซิส",
    "grain": "ภาพแสดงการสร้างเซลล์สืบพันธุ์ของพืชดอก หมายเลขกำกับลูกศรคือการแบ่งเซลล์หรือแบ่งนิวเคลียส หมายเลขใดคือไมโทซิสของไมโครสปอร์ ซึ่งทำให้ได้เรณู",
    "sperm": "ภาพแสดงการสร้างเซลล์สืบพันธุ์ของพืชดอก หมายเลขกำกับลูกศรคือการแบ่งเซลล์หรือแบ่งนิวเคลียส หมายเลขใดคือการแบ่งของ generative cell ซึ่งได้สเปิร์มสองเซลล์",
    "sac": "ภาพแสดงการสร้างเซลล์สืบพันธุ์ของพืชดอก หมายเลขกำกับลูกศรคือการแบ่งเซลล์หรือแบ่งนิวเคลียส หมายเลขใดคือไมโทซิสสามครั้งของเมกะสปอร์ ซึ่งทำให้ได้ถุงเอ็มบริโอ",
}


@question_type("biology.posn2568_q37", display_name={"th": "การแบ่งเซลล์ในดอก"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class FlowerDivisions(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DIVISION_PLATES), rng.choice(tuple(DIVISION_STEMS))
        return _numbered(
            37, DIVISION_STEMS[case], spec, q37.solve(case=case, parts=spec.parts),
            "เทียบจำนวนชุดโครโมโซมก่อนและหลังลูกศร แล้วนับนิวเคลียส",
            "การสืบพันธุ์ของพืชดอก", "แผนภาพการสร้างเรณูในอับเรณูและถุงเอ็มบริโอในออวุล มีหมายเลข 1 ถึง 4")


FLOWER_GENERATION_STEMS = {
    "male_game": "ภาพแสดงดอกไม้ผ่าตามยาวหลังการถ่ายเรณู หมายเลขใดเป็นแกมีโทไฟต์เพศผู้",
    "female_game": "ภาพแสดงดอกไม้ผ่าตามยาวหลังการถ่ายเรณู หมายเลขใดเป็นแกมีโทไฟต์เพศเมีย",
    "male_spore": "ภาพแสดงดอกไม้ผ่าตามยาวหลังการถ่ายเรณู หมายเลขใดเป็นส่วนของสปอโรไฟต์ที่สร้างไมโครสปอร์",
    "fruit": "ภาพแสดงดอกไม้ผ่าตามยาวหลังการถ่ายเรณู หมายเลขใดเป็นส่วนของสปอโรไฟต์ที่เจริญเป็นผนังผล",
}


@question_type("biology.posn2568_q38", display_name={"th": "สปอโรไฟต์และแกมีโทไฟต์ในดอก"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class FlowerGenerations(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FLOWER_PLATES), rng.choice(tuple(FLOWER_GENERATION_STEMS))
        return _numbered(
            38, FLOWER_GENERATION_STEMS[case], spec, q38.solve(case=case, parts=spec.parts),
            "ส่วนของดอกเป็น 2n ส่วนที่เจริญจากสปอร์เป็น n",
            "การสืบพันธุ์ของพืชดอก", "ภาพดอกไม้ผ่าตามยาว มีหมายเลข 1 ถึง 4 ชี้ส่วนต่าง ๆ")


SUNFLOWER_STEMS = {
    "green": "ภาพแสดงช่อดอกทานตะวันผ่าตามยาว หมายเลขใดคือใบประดับ ซึ่งมักเข้าใจผิดว่าเป็นกลีบเลี้ยง",
    "seed": "ภาพแสดงช่อดอกทานตะวันผ่าตามยาว หมายเลขใดคือดอกย่อยสมบูรณ์เพศ ที่เจริญเป็นผลและเมล็ดได้",
    "show": "ภาพแสดงช่อดอกทานตะวันผ่าตามยาว หมายเลขใดคือดอกย่อยที่ไม่สมบูรณ์เพศ",
    "base": "ภาพแสดงช่อดอกทานตะวันผ่าตามยาว หมายเลขใดคือฐานดอกร่วม",
}


@question_type("biology.posn2568_q39", display_name={"th": "ส่วนประกอบของช่อดอกทานตะวัน"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class SunflowerHead(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SUNFLOWER_PLATES), rng.choice(tuple(SUNFLOWER_STEMS))
        return _numbered(
            39, SUNFLOWER_STEMS[case], spec, q39.solve(case=case, parts=spec.parts),
            "ทั้งช่อประกอบด้วยดอกย่อยจำนวนมาก ให้ดูว่าส่วนใดเป็นดอกและส่วนใดรองรับดอก",
            "การสืบพันธุ์ของพืชดอก", "ภาพช่อดอกทานตะวันผ่าตามยาว มีหมายเลข 1 ถึง 4")


SEED_STORE_STEMS = {
    "pod": "ภาพแสดงถั่ว ละหุ่ง ข้าวโพด และทานตะวัน ผ่าตามยาว โดยไม่เรียงตามลำดับ ภาพใดไม่มีเอนโดสเปิร์ม และเป็นเมล็ดที่อยู่ในผลแบบฝัก",
    "hull": "ภาพแสดงถั่ว ละหุ่ง ข้าวโพด และทานตะวัน ผ่าตามยาว โดยไม่เรียงตามลำดับ ภาพใดไม่มีเอนโดสเปิร์ม และมีผนังผลแห้งแข็งหุ้มอยู่",
    "oil": "ภาพแสดงถั่ว ละหุ่ง ข้าวโพด และทานตะวัน ผ่าตามยาว โดยไม่เรียงตามลำดับ ภาพใดเป็นพืชใบเลี้ยงคู่ ที่ยังมีเอนโดสเปิร์มสะสมอาหาร",
    "grain": "ภาพแสดงถั่ว ละหุ่ง ข้าวโพด และทานตะวัน ผ่าตามยาว โดยไม่เรียงตามลำดับ ภาพใดเป็นพืชใบเลี้ยงเดี่ยว ที่มีเอนโดสเปิร์มสะสมอาหาร",
}


@question_type("biology.posn2568_q40", display_name={"th": "แหล่งสะสมอาหารในเมล็ด"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class SeedStores(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SEED_STORE_PANELS), rng.choice(tuple(SEED_STORE_STEMS))
        return _panel(
            40, SEED_STORE_STEMS[case], spec, q40.solve(case=case, parts=spec.parts),
            "ดูสีของส่วนที่กินพื้นที่มากที่สุด แล้วนับใบเลี้ยง",
            "การสืบพันธุ์ของพืชดอก", "ภาพเมล็ดและผลผ่าตามยาวสี่ชนิด A ถึง D สีเขียวคือเอ็มบริโอ สีเหลืองคือเอนโดสเปิร์ม")


STORE_STEMS = {
    "not_stem": "ภาพแสดงส่วนใต้ดินที่สะสมอาหารของพืชสี่ชนิด ภาพใดไม่ใช่ลำต้น",
    "eyes": "ภาพแสดงส่วนใต้ดินที่สะสมอาหารของพืชสี่ชนิด ภาพใดคือลำต้นแบบ tuber ซึ่งมีตาบุ๋มอยู่ทั่วหัว",
    "flat": "ภาพแสดงส่วนใต้ดินที่สะสมอาหารของพืชสี่ชนิด ภาพใดคือลำต้นแบบ rhizome ซึ่งทอดขนานกับผิวดิน",
    "upright": "ภาพแสดงส่วนใต้ดินที่สะสมอาหารของพืชสี่ชนิด ภาพใดคือลำต้นแบบ corm ซึ่งตั้งตรงและมีข้อปล้องสั้น",
}


@question_type("biology.posn2568_q41", display_name={"th": "ลำต้นใต้ดินและรากสะสมอาหาร"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อและโครงสร้างของพืช")
class UndergroundStores(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STORE_PANELS), rng.choice(tuple(STORE_STEMS))
        return _panel(
            41, STORE_STEMS[case], spec, q41.solve(case=case, parts=spec.parts),
            "ลำต้นมีข้อ ปล้อง หรือตา ส่วนรากไม่มี",
            "เนื้อเยื่อและโครงสร้างของพืช", "ภาพส่วนใต้ดินของพืชสี่ชนิด A ถึง D")


TIP_STEMS = {
    "skin": "ภาพแสดงปลายยอดของพืชใบเลี้ยงคู่ตัดตามยาว หมายเลขใดเจริญเป็นเนื้อเยื่อชั้นผิว",
    "wood": "ภาพแสดงปลายยอดของพืชใบเลี้ยงคู่ตัดตามยาว หมายเลขใดเจริญเป็นไซเล็มปฐมภูมิและโฟลเอ็มปฐมภูมิ",
    "corner": "ภาพแสดงปลายยอดของพืชใบเลี้ยงคู่ตัดตามยาว หมายเลขใดเจริญเป็นคอลเลงคิมาและพิธ",
    "source": "ภาพแสดงปลายยอดของพืชใบเลี้ยงคู่ตัดตามยาว หมายเลขใดคือกลุ่มเซลล์ที่แบ่งตัว แล้วให้เนื้อเยื่อเจริญอีกสามชนิด",
}


@question_type("biology.posn2568_q42", display_name={"th": "เนื้อเยื่อเจริญที่ปลายยอด"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อและโครงสร้างของพืช")
class ShootTipParts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TIP_PLATES), rng.choice(tuple(TIP_STEMS))
        return _numbered(
            42, TIP_STEMS[case], spec, q42.solve(case=case, parts=spec.parts),
            "ดูตำแหน่ง ชั้นนอกสุดเป็นผิว แถบยาวเป็นท่อลำเลียง ส่วนที่เหลือเป็นเนื้อเยื่อพื้น",
            "เนื้อเยื่อและโครงสร้างของพืช", "ภาพปลายยอดพืชตัดตามยาว มีหมายเลข 1 ถึง 4")


WALL_KIND_STEMS = {
    "sugar": "ภาพแสดงเซลล์พืชสี่ชนิด สีเขียวคือผนังปฐมภูมิ สีน้ำตาลแดงคือผนังทุติยภูมิ ภาพใดลำเลียงอาหาร และมีเฉพาะผนังปฐมภูมิ",
    "water": "ภาพแสดงเซลล์พืชสี่ชนิด สีเขียวคือผนังปฐมภูมิ สีน้ำตาลแดงคือผนังทุติยภูมิ ภาพใดลำเลียงน้ำ และมีผนังทุติยภูมิ",
    "young": "ภาพแสดงเซลล์พืชสี่ชนิด สีเขียวคือผนังปฐมภูมิ สีน้ำตาลแดงคือผนังทุติยภูมิ ภาพใดให้ความแข็งแรงแก่ส่วนที่ยังอ่อน โดยมีเฉพาะผนังปฐมภูมิ",
    "stone": "ภาพแสดงเซลล์พืชสี่ชนิด สีเขียวคือผนังปฐมภูมิ สีน้ำตาลแดงคือผนังทุติยภูมิ ภาพใดให้ความแข็งแก่เปลือกเมล็ด โดยไม่ลำเลียงสาร",
}


@question_type("biology.posn2568_q43", display_name={"th": "ผนังปฐมภูมิและทุติยภูมิ"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อและโครงสร้างของพืช")
class CellWallKinds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WALL_PANELS), rng.choice(tuple(WALL_KIND_STEMS))
        return _panel(
            43, WALL_KIND_STEMS[case], spec, q43.solve(case=case, parts=spec.parts),
            "ดูก่อนว่ามีผนังสีน้ำตาลแดงหรือไม่ แล้วดูว่าเป็นท่อหรือไม่",
            "เนื้อเยื่อและโครงสร้างของพืช", "ภาพเซลล์พืชสี่ชนิด A ถึง D แสดงผนังเซลล์สองแบบ")


POTOMETER_STEMS = {
    "fast": "ภาพแสดงกิ่งไม้ขนาดเท่ากันในโพโทมิเตอร์สี่ชุด อุณหภูมิและแสงเท่ากัน ภาพใดฟองอากาศเคลื่อนที่เร็วที่สุด",
    "slow": "ภาพแสดงกิ่งไม้ขนาดเท่ากันในโพโทมิเตอร์สี่ชุด อุณหภูมิและแสงเท่ากัน ภาพใดคายน้ำได้เฉพาะทางลำต้น",
    "damp": "ภาพแสดงกิ่งไม้ขนาดเท่ากันในโพโทมิเตอร์สี่ชุด อุณหภูมิและแสงเท่ากัน ภาพใดคายน้ำช้าลง เพราะอากาศรอบใบมีความชื้นสูง",
    "control": "ภาพแสดงกิ่งไม้ขนาดเท่ากันในโพโทมิเตอร์สี่ชุด อุณหภูมิและแสงเท่ากัน ภาพใดคือชุดควบคุมที่ลมสงบและไม่ได้คลุมใบ",
}


@question_type("biology.posn2568_q44", display_name={"th": "ปัจจัยที่มีผลต่อการคายน้ำ"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class Potometers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(POTOMETER_PANELS), rng.choice(tuple(POTOMETER_STEMS))
        return _panel(
            44, POTOMETER_STEMS[case], spec, q44.solve(case=case, parts=spec.parts),
            "น้ำระเหยเร็วเมื่ออากาศรอบใบแห้งและมีลมพัดไอน้ำออกไป",
            "การลำเลียงของพืช", "ภาพโพโทมิเตอร์สี่ชุด A ถึง D แต่ละชุดมีกิ่งไม้หนึ่งกิ่ง")


ROUTE_STEMS = {
    "energy": "ภาพแสดงการลำเลียง K⁺ จากดินเข้าสู่ไซเล็มของราก หมายเลขใดใช้พลังงานจาก ATP โดยตรง",
    "cell_to_cell": "ภาพแสดงการลำเลียง K⁺ จากดินเข้าสู่ไซเล็มของราก หมายเลขใดอยู่ในเส้นทาง symplast",
    "walls": "ภาพแสดงการลำเลียง K⁺ จากดินเข้าสู่ไซเล็มของราก หมายเลขใดคือเส้นทาง apoplast",
    "strip": "ภาพแสดงการลำเลียง K⁺ จากดินเข้าสู่ไซเล็มของราก หมายเลขใดกั้นไม่ให้ไอออนผ่านผนังเซลล์เข้าสู่ไซเล็ม",
}


@question_type("biology.posn2568_q45", display_name={"th": "การลำเลียงไอออนผ่านราก"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class RootRoute(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ROUTE_PLATES), rng.choice(tuple(ROUTE_STEMS))
        return _numbered(
            45, ROUTE_STEMS[case], spec, q45.solve(case=case, parts=spec.parts),
            "symplast ผ่านไซโทพลาซึม ส่วน apoplast ผ่านผนังเซลล์",
            "การลำเลียงของพืช", "ภาพตัดขวางรากตั้งแต่ขนรากถึงไซเล็ม มีหมายเลข 1 ถึง 4")


FLOW_STEMS = {
    "high": "ภาพแสดงการลำเลียงน้ำและน้ำตาลในพืช หมายเลขใดมีความดันในหลอดตะแกรงสูงที่สุด",
    "low": "ภาพแสดงการลำเลียงน้ำและน้ำตาลในพืช หมายเลขใดคือหลอดตะแกรงที่มีความดันต่ำ เพราะน้ำตาลถูกนำออก",
    "atp": "ภาพแสดงการลำเลียงน้ำและน้ำตาลในพืช หมายเลขใดคือการนำน้ำตาลเข้าโฟลเอ็มที่ต้องใช้พลังงาน",
    "supply": "ภาพแสดงการลำเลียงน้ำและน้ำตาลในพืช หมายเลขใดคือท่อที่ให้น้ำแก่หลอดตะแกรงใกล้แหล่งสร้าง",
}


@question_type("biology.posn2568_q46", display_name={"th": "การลำเลียงอาหารในโฟลเอ็ม"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class PhloemFlow(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FLOW_PLATES), rng.choice(tuple(FLOW_STEMS))
        return _numbered(
            46, FLOW_STEMS[case], spec, q46.solve(case=case, parts=spec.parts),
            "น้ำออสโมซิสเข้าไปยังบริเวณที่มีน้ำตาลมาก ความดันจึงสูงขึ้น",
            "การลำเลียงของพืช", "แผนภาพไซเล็ม โฟลเอ็ม เซลล์ใบ และเซลล์ราก มีหมายเลข 1 ถึง 4")


SEEDLING_STEMS = {
    "bend": "ภาพแสดงต้นอ่อนสี่ต้นหลังได้รับแสงในทิศตามลูกศร จุดสีแดงคือ auxin ภาพใด auxin สะสมในด้านที่ได้รับแสงน้อย เซลล์ด้านนั้นจึงยืดมากกว่า",
    "no_source": "ภาพแสดงต้นอ่อนสี่ต้นหลังได้รับแสงในทิศตามลูกศร จุดสีแดงคือ auxin ภาพใดไม่โค้ง เพราะขาดแหล่งสร้าง auxin",
    "no_signal": "ภาพแสดงต้นอ่อนสี่ต้นหลังได้รับแสงในทิศตามลูกศร จุดสีแดงคือ auxin ภาพใดไม่โค้ง เพราะปลายยอดไม่ได้รับแสง",
    "even": "ภาพแสดงต้นอ่อนสี่ต้นหลังได้รับแสงในทิศตามลูกศร จุดสีแดงคือ auxin ภาพใดไม่โค้ง เพราะแสงส่องถึงทุกด้านเท่ากัน",
}


@question_type("biology.posn2568_q47", display_name={"th": "ออกซินกับการโค้งเข้าหาแสง"},
               level=LEVEL, subject=SUBJECT, topic="ฮอร์โมนพืชและการตอบสนอง")
class SeedlingLight(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SEEDLING_PANELS), rng.choice(tuple(SEEDLING_STEMS))
        return _panel(
            47, SEEDLING_STEMS[case], spec, q47.solve(case=case, parts=spec.parts),
            "ปลายยอดเป็นทั้งแหล่งสร้าง auxin และส่วนที่รับแสง",
            "ฮอร์โมนพืชและการตอบสนอง", "ภาพต้นอ่อนสี่ต้น A ถึง D ได้รับแสงต่างกัน ลูกศรสีเหลืองคือทิศของแสง")


DISH_STEMS = {
    "stop": "แบ่งเมล็ดถั่วเขียวเป็นสี่จาน จานละ 20 เมล็ด เติมน้ำกลั่น ABA, GA₃ หรือ ABA กับ GA₃ จานละแบบ ภาพแสดงผลหลัง 72 ชั่วโมง ภาพใดเติม ABA อย่างเดียว",
    "go": "แบ่งเมล็ดถั่วเขียวเป็นสี่จาน จานละ 20 เมล็ด เติมน้ำกลั่น ABA, GA₃ หรือ ABA กับ GA₃ จานละแบบ ภาพแสดงผลหลัง 72 ชั่วโมง ภาพใดเติม GA₃ อย่างเดียว",
    "mixed": "แบ่งเมล็ดถั่วเขียวเป็นสี่จาน จานละ 20 เมล็ด เติมน้ำกลั่น ABA, GA₃ หรือ ABA กับ GA₃ จานละแบบ ภาพแสดงผลหลัง 72 ชั่วโมง ภาพใดเติมทั้ง ABA และ GA₃",
    "control": "แบ่งเมล็ดถั่วเขียวเป็นสี่จาน จานละ 20 เมล็ด เติมน้ำกลั่น ABA, GA₃ หรือ ABA กับ GA₃ จานละแบบ ภาพแสดงผลหลัง 72 ชั่วโมง ภาพใดเติมน้ำกลั่น และเป็นชุดควบคุม",
}


@question_type("biology.posn2568_q48", display_name={"th": "ABA และ GA กับการงอกของเมล็ด"},
               level=LEVEL, subject=SUBJECT, topic="ฮอร์โมนพืชและการตอบสนอง")
class GerminationDishes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DISH_PANELS), rng.choice(tuple(DISH_STEMS))
        return _panel(
            48, DISH_STEMS[case], spec, q48.solve(case=case, parts=spec.parts),
            "ABA ยับยั้งการงอก ส่วน GA₃ กระตุ้นการงอก ให้นับเมล็ดที่งอกแล้วเรียงลำดับ",
            "ฮอร์โมนพืชและการตอบสนอง", "ภาพจานเพาะเมล็ดสี่จาน A ถึง D มีจำนวนเมล็ดที่งอกต่างกัน")


DAY_STEMS = {
    "flower": "ภาพแสดงช่วงสว่างและช่วงมืดในหนึ่งวัน เบญจมาศออกดอกเมื่อมืดต่อเนื่องเกิน 10.5 ชั่วโมง ภาพใดทำให้เบญจมาศออกดอก",
    "break": "ภาพแสดงช่วงสว่างและช่วงมืดในหนึ่งวัน เบญจมาศออกดอกเมื่อมืดต่อเนื่องเกิน 10.5 ชั่วโมง ภาพใดไม่ออกดอก เพราะมีแสงสั้น ๆ คั่นกลางช่วงมืด",
    "farmer": "ภาพแสดงช่วงสว่างและช่วงมืดในหนึ่งวัน เบญจมาศออกดอกเมื่อมืดต่อเนื่องเกิน 10.5 ชั่วโมง ภาพใดเป็นวิธีที่เกษตรกรเปิดไฟต่อจากเวลาเย็น เพื่อให้ต้นโตก่อนออกดอก",
    "summer": "ภาพแสดงช่วงสว่างและช่วงมืดในหนึ่งวัน เบญจมาศออกดอกเมื่อมืดต่อเนื่องเกิน 10.5 ชั่วโมง ภาพใดไม่ออกดอก แม้ไม่ได้เปิดไฟ",
}


@question_type("biology.posn2568_q49", display_name={"th": "ความยาวช่วงมืดกับการออกดอก"},
               level=LEVEL, subject=SUBJECT, topic="ฮอร์โมนพืชและการตอบสนอง")
class DayLengths(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DAY_PANELS), rng.choice(tuple(DAY_STEMS))
        return _panel(
            49, DAY_STEMS[case], spec, q49.solve(case=case, parts=spec.parts),
            "หาช่วงมืดที่ยาวที่สุดโดยไม่มีแสงคั่น แล้วเทียบกับ 10.5 ชั่วโมง",
            "ฮอร์โมนพืชและการตอบสนอง", "ภาพแถบเวลา 24 ชั่วโมงสี่แบบ A ถึง D สีเหลืองคือช่วงสว่าง สีส้มคือช่วงเปิดไฟ")


MOVEMENT_STEMS = {
    "nastic": "ภาพแสดงการเคลื่อนไหวของพืชสี่แบบ ภาพใดไม่ใช่ tropism เพราะทิศของสิ่งเร้าไม่มีผลต่อทิศการเคลื่อนไหว",
    "coil": "ภาพแสดงการเคลื่อนไหวของพืชสี่แบบ ภาพใดคือ thigmotropism",
    "down": "ภาพแสดงการเคลื่อนไหวของพืชสี่แบบ ภาพใดคือ gravitropism",
    "sun": "ภาพแสดงการเคลื่อนไหวของพืชสี่แบบ ภาพใดคือ phototropism",
}


@question_type("biology.posn2568_q50", display_name={"th": "การเคลื่อนไหวของพืช"},
               level=LEVEL, subject=SUBJECT, topic="ฮอร์โมนพืชและการตอบสนอง")
class StimulusMovements(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MOVEMENT_PANELS), rng.choice(tuple(MOVEMENT_STEMS))
        return _panel(
            50, MOVEMENT_STEMS[case], spec, q50.solve(case=case, parts=spec.parts),
            "หาสิ่งเร้าก่อน แล้วดูว่าพืชเคลื่อนไปตามทิศของสิ่งเร้าหรือไม่",
            "ฮอร์โมนพืชและการตอบสนอง", "ภาพการเคลื่อนไหวของพืชสี่แบบ A ถึง D")


SURFACE_STEMS = {
    "best": "ภาพแสดงผิวใบของพืชสี่ต้นที่ได้รับแสงเท่ากัน ภาพใด CO₂ แพร่เข้าสู่ใบได้เร็วที่สุด",
    "drought": "ภาพแสดงผิวใบของพืชสี่ต้นที่ได้รับแสงเท่ากัน ภาพใดมีปากใบหนาแน่น แต่ตรึง CO₂ ได้น้อยเพราะขาดน้ำ",
    "sparse": "ภาพแสดงผิวใบของพืชสี่ต้นที่ได้รับแสงเท่ากัน ภาพใดมีปากใบน้อย แต่ได้รับน้ำเพียงพอ",
    "save": "ภาพแสดงผิวใบของพืชสี่ต้นที่ได้รับแสงเท่ากัน ภาพใดเสียน้ำทางปากใบน้อยที่สุด เมื่ออยู่ในภาวะแล้ง",
}


@question_type("biology.posn2568_q51", display_name={"th": "ปากใบกับการสังเคราะห์ด้วยแสง"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class StomataStates(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SURFACE_PANELS), rng.choice(tuple(SURFACE_STEMS))
        return _panel(
            51, SURFACE_STEMS[case], spec, q51.solve(case=case, parts=spec.parts),
            "CO₂ เข้าและไอน้ำออกได้เฉพาะเมื่อปากใบเปิด ให้ดูทั้งจำนวนและการเปิดปิด",
            "การสังเคราะห์ด้วยแสง", "ภาพผิวใบสี่แบบ A ถึง D มีจำนวนปากใบและการเปิดปิดต่างกัน")


LEAF_KIND_STEMS = {
    "bright": "ภาพแสดงใบไม้สี่แบบตัดตามขวาง ภาพใดเป็นใบที่เจริญในที่แสงจ้า ซึ่งหนากว่าใบในร่มของพืชชนิดเดียวกัน",
    "dim": "ภาพแสดงใบไม้สี่แบบตัดตามขวาง ภาพใดเป็นใบที่เจริญในร่ม ซึ่งบางและมีแผ่นใบกว้าง",
    "ring": "ภาพแสดงใบไม้สี่แบบตัดตามขวาง ภาพใดเป็นใบพืช C₄ ซึ่งเกิด photorespiration น้อย",
    "float": "ภาพแสดงใบไม้สี่แบบตัดตามขวาง ภาพใดเป็นใบพืชน้ำที่ลอยอยู่บนผิวน้ำ",
}


@question_type("biology.posn2568_q52", display_name={"th": "โครงสร้างใบกับแสงและที่อยู่"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class LeafKinds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LEAF_PANELS), rng.choice(tuple(LEAF_KIND_STEMS))
        return _panel(
            52, LEAF_KIND_STEMS[case], spec, q52.solve(case=case, parts=spec.parts),
            "ดูความหนา จำนวนชั้นของเซลล์ยาวด้านบน และการเรียงตัวของเซลล์รอบท่อลำเลียง",
            "การสังเคราะห์ด้วยแสง", "ภาพตัดขวางใบสี่แบบ A ถึง D")


CHLOROPLAST_STEMS = {
    "fix": "ภาพแสดงปฏิกิริยาแสงและวัฏจักร Calvin ในคลอโรพลาสต์ หมายเลขใดคือ Rubisco ซึ่งเติม CO₂ ให้ RuBP",
    "atp": "ภาพแสดงปฏิกิริยาแสงและวัฏจักร Calvin ในคลอโรพลาสต์ หมายเลขใดให้โปรตอนไหลจาก lumen ไปยัง stroma เพื่อสร้าง ATP",
    "nadph": "ภาพแสดงปฏิกิริยาแสงและวัฏจักร Calvin ในคลอโรพลาสต์ หมายเลขใดสร้าง NADPH ที่ใช้ในวัฏจักร Calvin",
    "oxygen": "ภาพแสดงปฏิกิริยาแสงและวัฏจักร Calvin ในคลอโรพลาสต์ หมายเลขใดเป็นจุดที่เกิดแก๊สออกซิเจน",
}


@question_type("biology.posn2568_q53", display_name={"th": "ปฏิกิริยาแสงและวัฏจักร Calvin"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class LightAndCalvin(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHLOROPLAST_PLATES), rng.choice(tuple(CHLOROPLAST_STEMS))
        return _numbered(
            53, CHLOROPLAST_STEMS[case], spec, q53.solve(case=case, parts=spec.parts),
            "ปฏิกิริยาแสงเกิดที่เยื่อไทลาคอยด์ ส่วนการตรึงคาร์บอนเกิดในสโตรมา",
            "การสังเคราะห์ด้วยแสง", "แผนภาพเยื่อไทลาคอยด์และวัฏจักร Calvin มีหมายเลข 1 ถึง 4")


GUT_STEMS = {
    "grind": "ภาพแสดงทางเดินอาหารของคน กระต่าย ไก่ และวัว โดยไม่เรียงตามลำดับ ภาพใดมีกึ๋นสำหรับบดเมล็ดพืช",
    "hind": "ภาพแสดงทางเดินอาหารของคน กระต่าย ไก่ และวัว โดยไม่เรียงตามลำดับ ภาพใดหมักเซลลูโลสในซีกัมขนาดใหญ่ และไม่มีกึ๋น",
    "fore": "ภาพแสดงทางเดินอาหารของคน กระต่าย ไก่ และวัว โดยไม่เรียงตามลำดับ ภาพใดหมักเซลลูโลสในกระเพาะก่อนถึงลำไส้เล็ก",
    "none": "ภาพแสดงทางเดินอาหารของคน กระต่าย ไก่ และวัว โดยไม่เรียงตามลำดับ ภาพใดหมักเซลลูโลสได้น้อยที่สุด เพราะมีซีกัมขนาดเล็ก",
}


@question_type("biology.posn2568_q54", display_name={"th": "ทางเดินอาหารของสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class GutPlans(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GUT_PANELS), rng.choice(tuple(GUT_STEMS))
        return _panel(
            54, GUT_STEMS[case], spec, q54.solve(case=case, parts=spec.parts),
            "ดูจำนวนห้องของกระเพาะ ขนาดของซีกัม และส่วนที่มีก้อนกรวด",
            "ระบบย่อยอาหาร", "ภาพทางเดินอาหารสี่แบบ A ถึง D สีเขียวคือซีกัมขนาดใหญ่หรือซีกัมคู่")


GLAND_STEMS = {
    "sugar": "ภาพแสดงอวัยวะที่เกี่ยวข้องกับการย่อยอาหารในลำไส้เล็ก ภาพขยายคือผิวด้านในของลำไส้เล็ก หมายเลขใดมีเอนไซม์ย่อยน้ำตาลโมเลกุลคู่",
    "make": "ภาพแสดงอวัยวะที่เกี่ยวข้องกับการย่อยอาหารในลำไส้เล็ก ภาพขยายคือผิวด้านในของลำไส้เล็ก หมายเลขใดสร้างน้ำดี",
    "store": "ภาพแสดงอวัยวะที่เกี่ยวข้องกับการย่อยอาหารในลำไส้เล็ก ภาพขยายคือผิวด้านในของลำไส้เล็ก หมายเลขใดเก็บน้ำดี แต่ไม่ได้สร้างเอง",
    "juice": "ภาพแสดงอวัยวะที่เกี่ยวข้องกับการย่อยอาหารในลำไส้เล็ก ภาพขยายคือผิวด้านในของลำไส้เล็ก หมายเลขใดหลั่ง lipase และ chymotrypsinogen ที่ยังไม่ทำงาน",
}


@question_type("biology.posn2568_q55", display_name={"th": "น้ำย่อยและน้ำดีในลำไส้เล็ก"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class BileAndJuice(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GLAND_PLATES), rng.choice(tuple(GLAND_STEMS))
        return _numbered(
            55, GLAND_STEMS[case], spec, q55.solve(case=case, parts=spec.parts),
            "น้ำดีไม่ใช่เอนไซม์และมาจากตับ ส่วนเอนไซม์มาจากตับอ่อนและผิวลำไส้เล็ก",
            "ระบบย่อยอาหาร", "ภาพตับ ถุงน้ำดี ตับอ่อน และลำไส้เล็ก มีหมายเลข 1 ถึง 4")


BREATHER_STEMS = {
    "adult": "ภาพแสดงสัตว์สี่ชนิดและอวัยวะแลกเปลี่ยนแก๊ส ภาพใดแลกเปลี่ยนแก๊สด้วยปอดร่วมกับผิวหนัง",
    "young": "ภาพแสดงสัตว์สี่ชนิดและอวัยวะแลกเปลี่ยนแก๊ส ภาพใดคือตัวอ่อนของสัตว์สะเทินน้ำสะเทินบก ซึ่งหายใจด้วยเหงือก",
    "tubes": "ภาพแสดงสัตว์สี่ชนิดและอวัยวะแลกเปลี่ยนแก๊ส ภาพใดส่ง O₂ ถึงเซลล์โดยไม่ต้องอาศัยเลือด",
    "skin": "ภาพแสดงสัตว์สี่ชนิดและอวัยวะแลกเปลี่ยนแก๊ส ภาพใดแลกเปลี่ยนแก๊สผ่านผิวหนังที่ชื้นเพียงอย่างเดียว",
}


@question_type("biology.posn2568_q56", display_name={"th": "อวัยวะแลกเปลี่ยนแก๊สของสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหายใจ")
class BreathingAnimals(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BREATHER_PANELS), rng.choice(tuple(BREATHER_STEMS))
        return _panel(
            56, BREATHER_STEMS[case], spec, q56.solve(case=case, parts=spec.parts),
            "ดูว่าอวัยวะที่วาดไว้อยู่ภายในหรือภายนอกตัว และต่อกับเลือดหรือไม่",
            "ระบบหายใจ", "ภาพกบ ลูกอ๊อด ตั๊กแตน และไส้เดือน A ถึง D พร้อมอวัยวะแลกเปลี่ยนแก๊ส")


SWALLOW_STEMS = {
    "nerve": "ภาพแสดงการกลืนอาหาร หมายเลขใดหลั่งน้ำลายมากขึ้น เมื่อถูกกระตุ้นด้วยประสาท parasympathetic",
    "wave": "ภาพแสดงการกลืนอาหาร หมายเลขใดเกิด peristalsis เพื่อดันก้อนอาหารลงไป",
    "ring": "ภาพแสดงการกลืนอาหาร หมายเลขใดคือกล้ามเนื้อหูรูด ที่กันไม่ให้อาหารไหลย้อนกลับ",
    "acid": "ภาพแสดงการกลืนอาหาร หมายเลขใดคลุกเคล้าอาหารกับกรดและเพปซิน",
}


@question_type("biology.posn2568_q57", display_name={"th": "การกลืนและทางเดินอาหารส่วนต้น"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class SwallowingPath(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SWALLOW_PLATES), rng.choice(tuple(SWALLOW_STEMS))
        return _numbered(
            57, SWALLOW_STEMS[case], spec, q57.solve(case=case, parts=spec.parts),
            "ตามก้อนอาหารจากปากลงไปทีละส่วน",
            "ระบบย่อยอาหาร", "ภาพศีรษะและลำตัวด้านข้าง แสดงทางเดินอาหารส่วนต้น มีหมายเลข 1 ถึง 4")


BIRD_STEMS = {
    "swap": "ภาพแสดงทางเดินอากาศในตัวนก หมายเลขใดเป็นที่แลกเปลี่ยนแก๊ส โดยอากาศไหลผ่านทางเดียว",
    "fresh": "ภาพแสดงทางเดินอากาศในตัวนก หมายเลขใดคือถุงลมที่รับอากาศใหม่ก่อนส่งเข้าปอด",
    "used": "ภาพแสดงทางเดินอากาศในตัวนก หมายเลขใดคือถุงลมที่รับอากาศซึ่งผ่านปอดแล้ว",
    "pipe": "ภาพแสดงทางเดินอากาศในตัวนก หมายเลขใดมีทั้งอากาศเข้าและอากาศออก",
}


@question_type("biology.posn2568_q58", display_name={"th": "ทางเดินอากาศของนก"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหายใจ")
class BirdAirPath(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BIRD_PLATES), rng.choice(tuple(BIRD_STEMS))
        return _numbered(
            58, BIRD_STEMS[case], spec, q58.solve(case=case, parts=spec.parts),
            "ตามลูกศรตั้งแต่ปากจนกลับออกมา ถุงลมไม่แลกเปลี่ยนแก๊ส",
            "ระบบหายใจ", "ภาพนกด้านข้างแสดงท่อลม ปอด และถุงลม มีหมายเลข 1 ถึง 4")


AIR_SAC_STEMS = {
    "pressure": "ภาพแสดงถุงลมและหลอดเลือดฝอยในปอดสี่แบบ จุดสีฟ้าคือ O₂ ภาพใดคือปอดของคนที่อยู่บนภูเขาสูง ซึ่งความดันย่อยของ O₂ ต่ำ",
    "distance": "ภาพแสดงถุงลมและหลอดเลือดฝอยในปอดสี่แบบ จุดสีฟ้าคือ O₂ ภาพใด O₂ แพร่ได้ช้า เพราะมีระยะทางไกลขึ้น",
    "area": "ภาพแสดงถุงลมและหลอดเลือดฝอยในปอดสี่แบบ จุดสีฟ้าคือ O₂ ภาพใด O₂ แพร่ได้น้อย เพราะพื้นที่ผิวลดลง",
    "good": "ภาพแสดงถุงลมและหลอดเลือดฝอยในปอดสี่แบบ จุดสีฟ้าคือ O₂ ภาพใด O₂ แพร่เข้าสู่เลือดได้เร็วที่สุด",
}


@question_type("biology.posn2568_q59", display_name={"th": "ปัจจัยที่มีผลต่อการแลกเปลี่ยนแก๊ส"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหายใจ")
class AirSacStates(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(AIR_SAC_PANELS), rng.choice(tuple(AIR_SAC_STEMS))
        return _panel(
            59, AIR_SAC_STEMS[case], spec, q59.solve(case=case, parts=spec.parts),
            "การแพร่เร็วเมื่อความดันย่อยต่างกันมาก พื้นที่ผิวมาก และผนังบาง",
            "ระบบหายใจ", "ภาพถุงลมกับหลอดเลือดฝอยสี่แบบ A ถึง D มีจำนวน O₂ ความหนาผนัง และรอยพับต่างกัน")


FISH_STEMS = {
    "after": "ภาพแสดงการไหลเวียนเลือดของปลา สีแดงคือเลือดที่มี O₂ มาก สีน้ำเงินคือเลือดที่มี O₂ น้อย หมายเลขใดคือเลือดที่ผ่านเหงือกแล้ว ซึ่งมี O₂ เพิ่มขึ้นแต่ความดันลดลง",
    "before": "ภาพแสดงการไหลเวียนเลือดของปลา สีแดงคือเลือดที่มี O₂ มาก สีน้ำเงินคือเลือดที่มี O₂ น้อย หมายเลขใดคือหลอดเลือดที่มีความดันสูงที่สุด ก่อนถึงเหงือก",
    "back": "ภาพแสดงการไหลเวียนเลือดของปลา สีแดงคือเลือดที่มี O₂ มาก สีน้ำเงินคือเลือดที่มี O₂ น้อย หมายเลขใดคือหลอดเลือดที่มีความดันต่ำที่สุด",
    "pump": "ภาพแสดงการไหลเวียนเลือดของปลา สีแดงคือเลือดที่มี O₂ มาก สีน้ำเงินคือเลือดที่มี O₂ น้อย หมายเลขใดสูบเฉพาะเลือดที่มี O₂ น้อย",
}


@question_type("biology.posn2568_q60", display_name={"th": "การไหลเวียนเลือดผ่านเหงือกปลา"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class FishBloodPath(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FISH_PLATES), rng.choice(tuple(FISH_STEMS))
        return _numbered(
            60, FISH_STEMS[case], spec, q60.solve(case=case, parts=spec.parts),
            "เลือดผ่านหัวใจครั้งเดียวต่อหนึ่งรอบ ความดันลดลงทุกครั้งที่ผ่านหลอดเลือดฝอย",
            "ระบบหมุนเวียนเลือด", "แผนภาพหัวใจ เหงือก และหลอดเลือดของปลา มีหมายเลข 1 ถึง 4")


DIVE_STEMS = {
    "slowest": "ภาพแสดงแมวน้ำสี่ช่วงเวลา กราฟใต้ภาพคือคลื่นไฟฟ้าหัวใจใน 10 วินาที ภาพใดใช้ O₂ ของร่างกายอย่างประหยัดที่สุด เพราะหัวใจเต้นช้าที่สุด",
    "slowing": "ภาพแสดงแมวน้ำสี่ช่วงเวลา กราฟใต้ภาพคือคลื่นไฟฟ้าหัวใจใน 10 วินาที ภาพใดหัวใจเต้นประมาณ 30 ครั้งต่อนาที",
    "refill": "ภาพแสดงแมวน้ำสี่ช่วงเวลา กราฟใต้ภาพคือคลื่นไฟฟ้าหัวใจใน 10 วินาที ภาพใดหัวใจเต้นเร็วเพื่อรับ O₂ ทดแทนหลังดำน้ำ",
    "rest": "ภาพแสดงแมวน้ำสี่ช่วงเวลา กราฟใต้ภาพคือคลื่นไฟฟ้าหัวใจใน 10 วินาที ภาพใดหัวใจเต้นประมาณ 60 ครั้งต่อนาที",
}


@question_type("biology.posn2568_q61", display_name={"th": "อัตราการเต้นของหัวใจขณะดำน้ำ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class SealDive(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DIVE_PANELS), rng.choice(tuple(DIVE_STEMS))
        return _panel(
            61, DIVE_STEMS[case], spec, q61.solve(case=case, parts=spec.parts),
            "นับยอดสูงของกราฟใน 10 วินาที แล้วคูณด้วย 6",
            "ระบบหมุนเวียนเลือด", "ภาพแมวน้ำที่ผิวน้ำและใต้น้ำ A ถึง D พร้อมคลื่นไฟฟ้าหัวใจ")


WHITE_CELL_STEMS = {
    "pus": "ภาพแสดงเซลล์เม็ดเลือดขาวสี่ชนิดหลังย้อมสี ภาพใดคือเซลล์ที่จับกินแบคทีเรีย และพบมากในหนอง",
    "histamine": "ภาพแสดงเซลล์เม็ดเลือดขาวสี่ชนิดหลังย้อมสี ภาพใดคือ basophil ซึ่งหลั่ง histamine",
    "worm": "ภาพแสดงเซลล์เม็ดเลือดขาวสี่ชนิดหลังย้อมสี ภาพใดคือเซลล์ที่เพิ่มขึ้นมากเมื่อมีพยาธิ และมีแกรนูลติดสีส้ม",
    "memory": "ภาพแสดงเซลล์เม็ดเลือดขาวสี่ชนิดหลังย้อมสี ภาพใดคือเซลล์ที่จดจำแอนติเจน และพัฒนาเป็นเซลล์ความจำได้",
}


@question_type("biology.posn2568_q62", display_name={"th": "ชนิดของเซลล์เม็ดเลือดขาว"},
               level=LEVEL, subject=SUBJECT, topic="ระบบภูมิคุ้มกัน")
class WhiteBloodCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WHITE_CELL_PANELS), rng.choice(tuple(WHITE_CELL_STEMS))
        return _panel(
            62, WHITE_CELL_STEMS[case], spec, q62.solve(case=case, parts=spec.parts),
            "ดูจำนวนพูของนิวเคลียสก่อน แล้วดูขนาดและสีของแกรนูล",
            "ระบบภูมิคุ้มกัน", "ภาพเซลล์เม็ดเลือดขาวสี่ชนิด A ถึง D ท่ามกลางเม็ดเลือดแดง")


GRAFT_STEMS = {
    "kill": "ภาพแสดงเซลล์ของผู้รับการปลูกถ่ายอวัยวะสี่แบบ ภาพใดคือเซลล์ที่จดจำ MHC แล้วทำลายเซลล์ของอวัยวะโดยตรง",
    "help": "ภาพแสดงเซลล์ของผู้รับการปลูกถ่ายอวัยวะสี่แบบ ภาพใดคือเซลล์ที่จดจำ MHC แล้วหลั่ง cytokine กระตุ้นเซลล์อื่น",
    "body": "ภาพแสดงเซลล์ของผู้รับการปลูกถ่ายอวัยวะสี่แบบ ภาพใดคือเซลล์ที่หลั่งแอนติบอดี",
    "eat": "ภาพแสดงเซลล์ของผู้รับการปลูกถ่ายอวัยวะสี่แบบ ภาพใดกำลังจับกินชิ้นส่วนเซลล์",
}


@question_type("biology.posn2568_q63", display_name={"th": "การปฏิเสธอวัยวะที่ปลูกถ่าย"},
               level=LEVEL, subject=SUBJECT, topic="ระบบภูมิคุ้มกัน")
class GraftAttack(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GRAFT_PANELS), rng.choice(tuple(GRAFT_STEMS))
        return _panel(
            63, GRAFT_STEMS[case], spec, q63.solve(case=case, parts=spec.parts),
            "T cell ใช้ตัวรับบนผิวเซลล์จับกับ MHC โดยตรง",
            "ระบบภูมิคุ้มกัน", "ภาพเซลล์ภูมิคุ้มกันสี่แบบ A ถึง D กับเซลล์ของอวัยวะที่ปลูกถ่าย")


ALLERGY_STEMS = {
    "last": "ภาพแสดงการเกิดภูมิแพ้ต่อสารก่อภูมิแพ้ชนิดหนึ่ง หมายเลขไม่ได้เรียงตามลำดับ หมายเลขใดทำให้จาม น้ำมูกไหล และตาแดง",
    "first": "ภาพแสดงการเกิดภูมิแพ้ต่อสารก่อภูมิแพ้ชนิดหนึ่ง หมายเลขไม่ได้เรียงตามลำดับ หมายเลขใดเกิดขึ้นก่อน เมื่อได้รับสารก่อภูมิแพ้ครั้งแรก",
    "arm": "ภาพแสดงการเกิดภูมิแพ้ต่อสารก่อภูมิแพ้ชนิดหนึ่ง หมายเลขไม่ได้เรียงตามลำดับ หมายเลขใดคือขั้นที่ IgE เกาะบน mast cell โดยยังไม่มีอาการ",
    "again": "ภาพแสดงการเกิดภูมิแพ้ต่อสารก่อภูมิแพ้ชนิดหนึ่ง หมายเลขไม่ได้เรียงตามลำดับ หมายเลขใดคือขั้นที่ได้รับสารก่อภูมิแพ้อีกครั้ง และสารนั้นจับกับ IgE บน mast cell",
}


@question_type("biology.posn2568_q64", display_name={"th": "ขั้นตอนการเกิดภูมิแพ้"},
               level=LEVEL, subject=SUBJECT, topic="ระบบภูมิคุ้มกัน")
class AllergySteps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ALLERGY_PLATES), rng.choice(tuple(ALLERGY_STEMS))
        return _numbered(
            64, ALLERGY_STEMS[case], spec, q64.solve(case=case, parts=spec.parts),
            "IgE ต้องถูกสร้างและเกาะบน mast cell ก่อน จึงจะเกิดอาการเมื่อได้รับสารซ้ำ",
            "ระบบภูมิคุ้มกัน", "ภาพสี่ขั้นของการเกิดภูมิแพ้ มีหมายเลข 1 ถึง 4 แสดง IgE และ mast cell")


NEPHRON_PART_STEMS = {
    "loop": "ภาพแสดงหน่วยไตของคน ยาที่ยับยั้งการลำเลียงเกลือที่หมายเลขใด ทำให้ปัสสาวะมากและเจือจาง",
    "adh": "ภาพแสดงหน่วยไตของคน หมายเลขใดดูดกลับน้ำได้มากขึ้นเมื่อมี ADH",
    "filter": "ภาพแสดงหน่วยไตของคน หมายเลขใดกรองพลาสมาออกจากเลือด",
    "sugar": "ภาพแสดงหน่วยไตของคน หมายเลขใดดูดกลับกลูโคสและกรดแอมิโนเกือบทั้งหมด",
}


@question_type("biology.posn2568_q65", display_name={"th": "หน้าที่ของส่วนต่าง ๆ ในหน่วยไต"},
               level=LEVEL, subject=SUBJECT, topic="ระบบขับถ่าย")
class NephronParts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(NEPHRON_PLATES), rng.choice(tuple(NEPHRON_PART_STEMS))
        return _numbered(
            65, NEPHRON_PART_STEMS[case], spec, q65.solve(case=case, parts=spec.parts),
            "ห่วงเฮนเลส่วนขาขึ้นลำเลียงเกลือออก แต่ไม่ยอมให้น้ำผ่าน",
            "ระบบขับถ่าย", "แผนภาพหน่วยไตในคอร์เทกซ์และเมดัลลา มีหมายเลข 1 ถึง 4")


EXCRETORY_STEMS = {
    "meta": "ภาพแสดงอวัยวะขับถ่ายสี่แบบ ภาพใดรับของเหลวจากช่องว่างลำตัวผ่านปลายเปิดรูปกรวย",
    "proto": "ภาพแสดงอวัยวะขับถ่ายสี่แบบ ภาพใดคือ protonephridium ซึ่งมีปลายปิดและมีซิเลียโบกพัด",
    "gut": "ภาพแสดงอวัยวะขับถ่ายสี่แบบ ภาพใดพบในแมลง และส่งของเสียเข้าสู่ทางเดินอาหาร",
    "press": "ภาพแสดงอวัยวะขับถ่ายสี่แบบ ภาพใดกรองของเหลวโดยใช้ความดันเลือด ในกลุ่มหลอดเลือดฝอย",
}


@question_type("biology.posn2568_q66", display_name={"th": "อวัยวะขับถ่ายของสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบขับถ่าย")
class ExcretoryOrgans(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EXCRETORY_PANELS), rng.choice(tuple(EXCRETORY_STEMS))
        return _panel(
            66, EXCRETORY_STEMS[case], spec, q66.solve(case=case, parts=spec.parts),
            "ดูปลายด้านรับของเหลวว่าปิด เปิดเป็นกรวย หรือหุ้มหลอดเลือด",
            "ระบบขับถ่าย", "ภาพอวัยวะขับถ่ายสี่แบบ A ถึง D")


WATER_ADH_STEMS = {
    "dry": "ภาพแสดงท่อรวมของไตและปัสสาวะที่ได้ในสี่ภาวะ ภาพใดเกิดกับคนที่ขาดน้ำดื่มในทะเลทราย",
    "full": "ภาพแสดงท่อรวมของไตและปัสสาวะที่ได้ในสี่ภาวะ ภาพใดเกิดหลังดื่มน้ำปริมาณมาก",
    "deaf": "ภาพแสดงท่อรวมของไตและปัสสาวะที่ได้ในสี่ภาวะ ภาพใดเกิดกับคนที่ท่อรวมไม่ตอบสนองต่อ ADH",
    "normal": "ภาพแสดงท่อรวมของไตและปัสสาวะที่ได้ในสี่ภาวะ ภาพใดเกิดกับคนที่ได้รับน้ำพอดี",
}


@question_type("biology.posn2568_q67", display_name={"th": "ADH กับการรักษาสมดุลน้ำ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบขับถ่าย")
class WaterAndAdh(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WATER_PANELS), rng.choice(tuple(WATER_ADH_STEMS))
        return _panel(
            67, WATER_ADH_STEMS[case], spec, q67.solve(case=case, parts=spec.parts),
            "ADH ทำให้ท่อรวมดูดกลับน้ำ ให้ดูทั้งจำนวน ADH และปริมาณปัสสาวะ",
            "ระบบขับถ่าย", "ภาพท่อรวมของไตสี่ภาวะ A ถึง D พร้อมถ้วยปัสสาวะ")


NERVE_ROUTE_STEMS = {
    "rest": "ภาพแสดงวิถีประสาทสั่งการสี่แบบ ภาพใดทำให้หัวใจเต้นช้าลง โดยใช้สารสื่อประสาทชนิดเดียวกันทั้งสองจุด",
    "alert": "ภาพแสดงวิถีประสาทสั่งการสี่แบบ ภาพใดคือประสาท sympathetic ที่ทำให้หัวใจเต้นเร็วขึ้น",
    "gland": "ภาพแสดงวิถีประสาทสั่งการสี่แบบ ภาพใดหลั่งสารเข้าสู่กระแสเลือด เพื่อตอบสนองต่อความเครียดระยะสั้น",
    "will": "ภาพแสดงวิถีประสาทสั่งการสี่แบบ ภาพใดควบคุมกล้ามเนื้อโครงร่าง โดยใช้เซลล์ประสาทเพียงเซลล์เดียว",
}


@question_type("biology.posn2568_q68", display_name={"th": "วิถีประสาทสั่งการและสารสื่อประสาท"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาทและอวัยวะรับความรู้สึก")
class NerveRoutes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ROUTE_PANELS), rng.choice(tuple(NERVE_ROUTE_STEMS))
        return _panel(
            68, NERVE_ROUTE_STEMS[case], spec, q68.solve(case=case, parts=spec.parts),
            "ดูความยาวของเส้นประสาทก่อนปมประสาท และสีของสารที่ปลายทาง",
            "ระบบประสาทและอวัยวะรับความรู้สึก", "ภาพวิถีประสาทสี่แบบ A ถึง D จากเซลล์ประสาทถึงอวัยวะ")


EYE_STEMS = {
    "colour": "ภาพแสดงนัยน์ตาคนตัดตามยาว หมายเลขใดสะสมสารสีที่ทำให้ตาแต่ละคนมีสีต่างกัน",
    "sharp": "ภาพแสดงนัยน์ตาคนตัดตามยาว หมายเลขใดมีเซลล์รูปกรวยหนาแน่น แต่ไม่มีเซลล์รูปแท่ง",
    "blind": "ภาพแสดงนัยน์ตาคนตัดตามยาว หมายเลขใดไม่มีเซลล์รับแสง เพราะเป็นทางออกของเส้นประสาท",
    "old": "ภาพแสดงนัยน์ตาคนตัดตามยาว หมายเลขใดยืดหยุ่นน้อยลงเมื่ออายุมาก ทำให้มองใกล้ไม่ชัด",
}


@question_type("biology.posn2568_q69", display_name={"th": "ส่วนประกอบของนัยน์ตา"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาทและอวัยวะรับความรู้สึก")
class EyeParts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EYE_PLATES), rng.choice(tuple(EYE_STEMS))
        return _numbered(
            69, EYE_STEMS[case], spec, q69.solve(case=case, parts=spec.parts),
            "แสงผ่านกระจกตา ช่องม่านตา เลนส์ แล้วตกบนจอตา",
            "ระบบประสาทและอวัยวะรับความรู้สึก", "ภาพนัยน์ตาตัดตามยาว แสงเข้าทางซ้าย มีหมายเลข 1 ถึง 4")


RECEPTOR_CELL_STEMS = {
    "mechano": "ภาพแสดงเซลล์รับความรู้สึกหรือปลายประสาทสี่แบบ ภาพใดคือ mechanoreceptor",
    "chemo": "ภาพแสดงเซลล์รับความรู้สึกหรือปลายประสาทสี่แบบ ภาพใดคือ chemoreceptor",
    "photo": "ภาพแสดงเซลล์รับความรู้สึกหรือปลายประสาทสี่แบบ ภาพใดคือ photoreceptor",
    "thermo": "ภาพแสดงเซลล์รับความรู้สึกหรือปลายประสาทสี่แบบ ภาพใดคือ thermoreceptor",
}


@question_type("biology.posn2568_q70", display_name={"th": "ชนิดของตัวรับความรู้สึก"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาทและอวัยวะรับความรู้สึก")
class ReceptorCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(RECEPTOR_PANELS), rng.choice(tuple(RECEPTOR_CELL_STEMS))
        return _panel(
            70, RECEPTOR_CELL_STEMS[case], spec, q70.solve(case=case, parts=spec.parts),
            "ดูสิ่งเร้าที่มาถึงเซลล์ เช่น แรง สารเคมี แสง หรือความร้อน",
            "ระบบประสาทและอวัยวะรับความรู้สึก", "ภาพเซลล์รับความรู้สึกสี่แบบ A ถึง D พร้อมสิ่งเร้า")


SYNAPSE_STEMS = {
    "poison": "ภาพแสดงไซแนปส์สี่แบบหลังกระแสประสาทมาถึง ภาพใดเกิดจากสาร organophosphate ซึ่งยับยั้ง cholinesterase",
    "held": "ภาพแสดงไซแนปส์สี่แบบหลังกระแสประสาทมาถึง ภาพใดเกิดจากสารพิษที่ยับยั้งการหลั่งสารสื่อประสาท",
    "plug": "ภาพแสดงไซแนปส์สี่แบบหลังกระแสประสาทมาถึง ภาพใดเกิดจากสารที่จับกับตัวรับแทนสารสื่อประสาท",
    "well": "ภาพแสดงไซแนปส์สี่แบบหลังกระแสประสาทมาถึง ภาพใดคือไซแนปส์ที่ทำงานตามปกติ",
}


@question_type("biology.posn2568_q71", display_name={"th": "สารที่มีผลต่อไซแนปส์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาทและอวัยวะรับความรู้สึก")
class SynapseStates(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SYNAPSE_PANELS), rng.choice(tuple(SYNAPSE_STEMS))
        return _panel(
            71, SYNAPSE_STEMS[case], spec, q71.solve(case=case, parts=spec.parts),
            "นับ ACh ในช่องไซแนปส์ แล้วดูว่าเอนไซม์และตัวรับทำงานหรือไม่",
            "ระบบประสาทและอวัยวะรับความรู้สึก", "ภาพไซแนปส์สี่แบบ A ถึง D แสดง ACh ตัวรับ และ cholinesterase")


LAYOUT_STEMS = {
    "ladder": "ภาพแสดงระบบประสาทของสัตว์สี่ชนิด สีเหลืองคือเนื้อเยื่อประสาท ภาพใดมีเส้นประสาทขวางคล้ายขั้นบันได",
    "net": "ภาพแสดงระบบประสาทของสัตว์สี่ชนิด สีเหลืองคือเนื้อเยื่อประสาท ภาพใดมีร่างแหประสาท และไม่มีสมอง",
    "chain": "ภาพแสดงระบบประสาทของสัตว์สี่ชนิด สีเหลืองคือเนื้อเยื่อประสาท ภาพใดมีเส้นประสาทด้านท้องที่มีปมประสาทเรียงกัน",
    "brain": "ภาพแสดงระบบประสาทของสัตว์สี่ชนิด สีเหลืองคือเนื้อเยื่อประสาท ภาพใดมีสมองขนาดใหญ่ และเส้นประสาทไปยังแมนเทิล",
}


@question_type("biology.posn2568_q72", display_name={"th": "ระบบประสาทของสัตว์ไม่มีกระดูกสันหลัง"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาทและอวัยวะรับความรู้สึก")
class NerveLayouts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LAYOUT_PANELS), rng.choice(tuple(LAYOUT_STEMS))
        return _panel(
            72, LAYOUT_STEMS[case], spec, q72.solve(case=case, parts=spec.parts),
            "ดูการเรียงตัวของเนื้อเยื่อสีเหลือง ไม่ใช่รูปร่างของสัตว์",
            "ระบบประสาทและอวัยวะรับความรู้สึก", "ภาพไฮดรา พลานาเรีย กุ้ง และหมึก A ถึง D พร้อมระบบประสาท")


PROTIST_MOTION_STEMS = {
    "none": "ภาพแสดงสิ่งมีชีวิตเซลล์เดียวสี่ชนิด ภาพใดไม่มีทั้งซิเลีย แฟลเจลลัม และซูโดโพเดียม",
    "flow": "ภาพแสดงสิ่งมีชีวิตเซลล์เดียวสี่ชนิด ภาพใดเคลื่อนที่ด้วยการไหลของไซโทพลาซึม",
    "whip": "ภาพแสดงสิ่งมีชีวิตเซลล์เดียวสี่ชนิด ภาพใดเคลื่อนที่ด้วยแฟลเจลลัม",
    "hairs": "ภาพแสดงสิ่งมีชีวิตเซลล์เดียวสี่ชนิด ภาพใดเคลื่อนที่ด้วยซิเลีย",
}


@question_type("biology.posn2568_q73", display_name={"th": "โครงสร้างที่ใช้เคลื่อนที่ของเซลล์เดียว"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสิ่งมีชีวิต")
class ProtistMotion(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SINGLE_CELL_PANELS), rng.choice(tuple(PROTIST_MOTION_STEMS))
        return _panel(
            73, PROTIST_MOTION_STEMS[case], spec, q73.solve(case=case, parts=spec.parts),
            "ดูส่วนที่ยื่นออกจากผิวเซลล์ว่าเป็นเส้นสั้น เส้นยาว หรือก้อนไซโทพลาซึม",
            "การเคลื่อนที่ของสิ่งมีชีวิต", "ภาพอะมีบา ยูกลีนา พารามีเซียม และไดอะตอม A ถึง D")


MOVER_STEMS = {
    "worm": "ภาพแสดงโครงสร้างที่สัตว์สี่ชนิดใช้ในการเคลื่อนที่ ภาพใดใช้กล้ามเนื้อวงและกล้ามเนื้อตามยาวหดตัวสลับกัน",
    "feet": "ภาพแสดงโครงสร้างที่สัตว์สี่ชนิดใช้ในการเคลื่อนที่ ภาพใดใช้ระบบท่อน้ำและทิวบ์ฟีท",
    "jet": "ภาพแสดงโครงสร้างที่สัตว์สี่ชนิดใช้ในการเคลื่อนที่ ภาพใดหดขอบร่มเพื่อพ่นน้ำออก",
    "wing": "ภาพแสดงโครงสร้างที่สัตว์สี่ชนิดใช้ในการเคลื่อนที่ ภาพใดมีกล้ามเนื้อที่ยึดกับโคนปีกโดยตรง",
}


@question_type("biology.posn2568_q74", display_name={"th": "กลไกการเคลื่อนที่ของสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสิ่งมีชีวิต")
class MovingBodies(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MOVER_PANELS), rng.choice(tuple(MOVER_STEMS))
        return _panel(
            74, MOVER_STEMS[case], spec, q74.solve(case=case, parts=spec.parts),
            "ดูลูกศรและส่วนที่เปลี่ยนรูปร่างขณะเคลื่อนที่",
            "การเคลื่อนที่ของสิ่งมีชีวิต", "ภาพแมงกะพรุน ไส้เดือนดิน ดาวทะเล และส่วนอกของแมลงปอ A ถึง D")


LEG_STEMS = {
    "kick": "ภาพแสดงขาหลังของตั๊กแตนสี่แบบ กล้ามเนื้อ extensor อยู่ด้านบน และ flexor อยู่ด้านล่าง ภาพใดคือขาขณะเหยียดออกเพื่อกระโดด",
    "fold": "ภาพแสดงขาหลังของตั๊กแตนสี่แบบ กล้ามเนื้อ extensor อยู่ด้านบน และ flexor อยู่ด้านล่าง ภาพใด flexor หดตัว แต่ extensor คลายตัว",
    "load": "ภาพแสดงขาหลังของตั๊กแตนสี่แบบ กล้ามเนื้อ extensor อยู่ด้านบน และ flexor อยู่ด้านล่าง ภาพใดกล้ามเนื้อทั้งสองหดตัวพร้อมกัน เพื่อสะสมแรงก่อนกระโดด",
    "loose": "ภาพแสดงขาหลังของตั๊กแตนสี่แบบ กล้ามเนื้อ extensor อยู่ด้านบน และ flexor อยู่ด้านล่าง ภาพใดกล้ามเนื้อทั้งสองคลายตัว",
}


@question_type("biology.posn2568_q75", display_name={"th": "กล้ามเนื้อขาหลังของตั๊กแตน"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสิ่งมีชีวิต")
class LegMuscles(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LEG_PANELS), rng.choice(tuple(LEG_STEMS))
        return _panel(
            75, LEG_STEMS[case], spec, q75.solve(case=case, parts=spec.parts),
            "กล้ามเนื้อสองมัดนี้ทำงานตรงข้ามกัน มัดที่หดตัวจะสั้นและหนา",
            "การเคลื่อนที่ของสิ่งมีชีวิต", "ภาพขาหลังตั๊กแตนสี่แบบ A ถึง D สีแดงเข้มคือกล้ามเนื้อที่หดตัว")


PITUITARY_STEMS = {
    "front": "ภาพแสดงไฮโพทาลามัสและต่อมใต้สมอง หมายเลขใดหลั่ง FSH และ LH",
    "back": "ภาพแสดงไฮโพทาลามัสและต่อมใต้สมอง หมายเลขใดปล่อย ADH และ oxytocin เข้าสู่เลือด",
    "source": "ภาพแสดงไฮโพทาลามัสและต่อมใต้สมอง หมายเลขใดคือเซลล์ที่สร้าง ADH และ oxytocin",
    "carry": "ภาพแสดงไฮโพทาลามัสและต่อมใต้สมอง หมายเลขใดนำฮอร์โมนประสาท ไปควบคุมต่อมใต้สมองส่วนหน้า",
}


@question_type("biology.posn2568_q76", display_name={"th": "ต่อมใต้สมองและไฮโพทาลามัส"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class PituitaryLobes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PITUITARY_PLATES), rng.choice(tuple(PITUITARY_STEMS))
        return _numbered(
            76, PITUITARY_STEMS[case], spec, q76.solve(case=case, parts=spec.parts),
            "ส่วนหน้ารับคำสั่งทางหลอดเลือด ส่วนหลังเป็นปลายของเซลล์ประสาท",
            "ระบบต่อมไร้ท่อ", "ภาพไฮโพทาลามัสและต่อมใต้สมองสองส่วน มีหมายเลข 1 ถึง 4")


GLAND_CLOSE_UP_STEMS = {
    "down": "ภาพแสดงต่อมไร้ท่อของคนสี่บริเวณ ภาพใดแสดงต่อมที่หลั่ง calcitonin ซึ่งลดระดับ Ca²⁺ ในเลือด",
    "up": "ภาพแสดงต่อมไร้ท่อของคนสี่บริเวณ ภาพใดแสดงต่อมสีเหลืองที่เพิ่มระดับ Ca²⁺ ในเลือด",
    "night": "ภาพแสดงต่อมไร้ท่อของคนสี่บริเวณ ภาพใดแสดงต่อมสีเหลืองที่หลั่ง melatonin มากในที่มืด",
    "stress": "ภาพแสดงต่อมไร้ท่อของคนสี่บริเวณ ภาพใดแสดงต่อมสีเหลืองที่หลั่ง epinephrine ซึ่งเร่งการสลาย glycogen",
}


@question_type("biology.posn2568_q77", display_name={"th": "ต่อมไร้ท่อและหน้าที่ของฮอร์โมน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class GlandCloseUps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CLOSE_UP_PANELS), rng.choice(tuple(GLAND_CLOSE_UP_STEMS))
        return _panel(
            77, GLAND_CLOSE_UP_STEMS[case], spec, q77.solve(case=case, parts=spec.parts),
            "ใช้ตำแหน่งบอกชนิดของต่อม เช่น อยู่หน้าหลอดลม หลังไทรอยด์ ในสมอง หรือบนไต",
            "ระบบต่อมไร้ท่อ", "ภาพต่อมไร้ท่อสี่แห่ง A ถึง D พร้อมอวัยวะข้างเคียง")


INSULIN_STEMS = {
    "resist": "ภาพแสดงเลือดกับเซลล์กล้ามเนื้อในสี่ภาวะ ภาพใดคือโรคเบาหวานแบบที่ 2 ซึ่งเซลล์ไม่ตอบสนองต่ออินซูลิน",
    "lack": "ภาพแสดงเลือดกับเซลล์กล้ามเนื้อในสี่ภาวะ ภาพใดคือโรคเบาหวานแบบที่ 1 ซึ่งเกิดจากเบตาเซลล์ถูกทำลาย",
    "meal": "ภาพแสดงเลือดกับเซลล์กล้ามเนื้อในสี่ภาวะ ภาพใดคือคนปกติหลังรับประทานอาหาร",
    "hungry": "ภาพแสดงเลือดกับเซลล์กล้ามเนื้อในสี่ภาวะ ภาพใดคือคนปกติขณะอดอาหาร",
}


@question_type("biology.posn2568_q78", display_name={"th": "อินซูลินกับโรคเบาหวาน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class InsulinStates(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(INSULIN_PANELS), rng.choice(tuple(INSULIN_STEMS))
        return _panel(
            78, INSULIN_STEMS[case], spec, q78.solve(case=case, parts=spec.parts),
            "ดูกลูโคสในเลือดก่อน ถ้าสูงให้ดูว่ามีอินซูลินหรือไม่",
            "ระบบต่อมไร้ท่อ", "ภาพเลือดและเซลล์กล้ามเนื้อสี่ภาวะ A ถึง D แสดงอินซูลิน กลูโคส และตัวรับ")


TESTIS_STEMS = {
    "lh": "ภาพแสดงอัณฑะตัดตามขวาง หมายเลขใดคือเซลล์ที่มีตัวรับของ LH และสร้าง testosterone",
    "nurse": "ภาพแสดงอัณฑะตัดตามขวาง หมายเลขใดคือเซลล์ที่ค้ำจุนเซลล์สืบพันธุ์ และตอบสนองต่อ FSH",
    "halve": "ภาพแสดงอัณฑะตัดตามขวาง หมายเลขใดคือเซลล์ที่แบ่งแบบไมโอซิส",
    "tail": "ภาพแสดงอัณฑะตัดตามขวาง หมายเลขใดคือเซลล์ที่มีแฟลเจลลัม",
}


@question_type("biology.posn2568_q79", display_name={"th": "เซลล์ในอัณฑะ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบสืบพันธุ์")
class TestisLayers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TESTIS_PLATES), rng.choice(tuple(TESTIS_STEMS))
        return _numbered(
            79, TESTIS_STEMS[case], spec, q79.solve(case=case, parts=spec.parts),
            "ไล่จากผนังหลอดสร้างอสุจิเข้าสู่กลางหลอด แล้วดูเซลล์ที่อยู่นอกหลอด",
            "ระบบสืบพันธุ์", "ภาพตัดขวางหลอดสร้างอสุจิและเซลล์ระหว่างหลอด มีหมายเลข 1 ถึง 4")


MONTH_STEMS = {
    "surge": "ภาพแสดงรังไข่และผนังมดลูกในรอบเดือน 28 วัน หมายเลขใดเป็นช่วงที่ LH สูงที่สุด",
    "yellow": "ภาพแสดงรังไข่และผนังมดลูกในรอบเดือน 28 วัน หมายเลขใดเป็นช่วงที่ progesterone สูงที่สุด",
    "low": "ภาพแสดงรังไข่และผนังมดลูกในรอบเดือน 28 วัน หมายเลขใดเป็นช่วงที่ estrogen และ progesterone ต่ำ จนผนังมดลูกหลุดลอก",
    "grow": "ภาพแสดงรังไข่และผนังมดลูกในรอบเดือน 28 วัน หมายเลขใดเป็นช่วงที่ estrogen จากฟอลลิเคิลทำให้ผนังมดลูกหนาขึ้น",
}


@question_type("biology.posn2568_q80", display_name={"th": "ฮอร์โมนกับผนังมดลูกในรอบเดือน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบสืบพันธุ์")
class UterusMonth(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MONTH_PLATES), rng.choice(tuple(MONTH_STEMS))
        return _numbered(
            80, MONTH_STEMS[case], spec, q80.solve(case=case, parts=spec.parts),
            "LH สูงสุดก่อนไข่ตก ส่วน progesterone มาจากคอร์ปัสลูเทียม",
            "ระบบสืบพันธุ์", "ภาพรังไข่และผนังมดลูกตั้งแต่วันที่ 0 ถึง 28 มีหมายเลข 1 ถึง 4")


CLEAVAGE_STEMS = {
    "disc": "ภาพแสดงคลีเวจของไข่สัตว์สี่ชนิด สีเหลืองคือไข่แดง ภาพใดคือไข่ของสัตว์ปีก ซึ่งแบ่งเซลล์เฉพาะแผ่นเล็กด้านบน",
    "even": "ภาพแสดงคลีเวจของไข่สัตว์สี่ชนิด สีเหลืองคือไข่แดง ภาพใดแบ่งตลอดทั้งไข่ และได้เซลล์ขนาดใกล้เคียงกัน",
    "uneven": "ภาพแสดงคลีเวจของไข่สัตว์สี่ชนิด สีเหลืองคือไข่แดง ภาพใดแบ่งตลอดทั้งไข่ แต่เซลล์ด้านล่างใหญ่กว่าด้านบน",
    "edge": "ภาพแสดงคลีเวจของไข่สัตว์สี่ชนิด สีเหลืองคือไข่แดง ภาพใดมีนิวเคลียสเรียงรอบขอบ โดยไข่แดงอยู่ตรงกลาง",
}


@question_type("biology.posn2568_q81", display_name={"th": "คลีเวจของไข่แบบต่าง ๆ"},
               level=LEVEL, subject=SUBJECT, topic="การเจริญของเอ็มบริโอ")
class CleavagePatterns(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CLEAVAGE_PANELS), rng.choice(tuple(CLEAVAGE_STEMS))
        return _panel(
            81, CLEAVAGE_STEMS[case], spec, q81.solve(case=case, parts=spec.parts),
            "ปริมาณและตำแหน่งของไข่แดงเป็นตัวกำหนดว่าส่วนใดของไข่แบ่งได้",
            "การเจริญของเอ็มบริโอ", "ภาพคลีเวจของไข่สี่แบบ A ถึง D")


WHY_STEMS = {
    "benefit": "ภาพแสดงงานวิจัยสี่แนวที่ถามว่า ทำไมนกจึงร้องเพลง ภาพใดศึกษา ultimate cause ด้านประโยชน์ต่อความสำเร็จในการสืบพันธุ์",
    "history": "ภาพแสดงงานวิจัยสี่แนวที่ถามว่า ทำไมนกจึงร้องเพลง ภาพใดศึกษา ultimate cause ด้านประวัติวิวัฒนาการ",
    "engine": "ภาพแสดงงานวิจัยสี่แนวที่ถามว่า ทำไมนกจึงร้องเพลง ภาพใดศึกษา proximate cause ด้านการทำงานของสมองและฮอร์โมน",
    "growing": "ภาพแสดงงานวิจัยสี่แนวที่ถามว่า ทำไมนกจึงร้องเพลง ภาพใดศึกษา proximate cause ด้านการเรียนรู้ขณะเติบโต",
}


@question_type("biology.posn2568_q82", display_name={"th": "สาเหตุใกล้และสาเหตุไกลของพฤติกรรม"},
               level=LEVEL, subject=SUBJECT, topic="พฤติกรรมของสัตว์")
class FourWhys(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WHY_PANELS), rng.choice(tuple(WHY_STEMS))
        return _panel(
            82, WHY_STEMS[case], spec, q82.solve(case=case, parts=spec.parts),
            "proximate cause ถามว่าเกิดขึ้นอย่างไร ultimate cause ถามว่ามีประโยชน์หรือวิวัฒนาการมาอย่างไร",
            "พฤติกรรมของสัตว์", "ภาพงานวิจัยเสียงร้องของนกสี่แนว A ถึง D")


INNATE_STEMS = {
    "pattern": "ภาพแสดงพฤติกรรมที่มีมาแต่กำเนิดสี่แบบ ภาพใดคือ fixed action pattern ซึ่งทำต่อจนจบแม้สิ่งเร้าหายไป",
    "reflex": "ภาพแสดงพฤติกรรมที่มีมาแต่กำเนิดสี่แบบ ภาพใดคือ reflex ซึ่งอวัยวะส่วนหนึ่งตอบสนองทันที",
    "wander": "ภาพแสดงพฤติกรรมที่มีมาแต่กำเนิดสี่แบบ ภาพใดคือ kinesis ซึ่งเคลื่อนที่โดยไม่มีทิศทางแน่นอน",
    "toward": "ภาพแสดงพฤติกรรมที่มีมาแต่กำเนิดสี่แบบ ภาพใดคือ taxis ซึ่งเคลื่อนที่อย่างมีทิศทางเข้าหาสิ่งเร้า",
}


@question_type("biology.posn2568_q83", display_name={"th": "พฤติกรรมที่มีมาแต่กำเนิด"},
               level=LEVEL, subject=SUBJECT, topic="พฤติกรรมของสัตว์")
class InnateKinds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(INNATE_PANELS), rng.choice(tuple(INNATE_STEMS))
        return _panel(
            83, INNATE_STEMS[case], spec, q83.solve(case=case, parts=spec.parts),
            "ดูว่าเคลื่อนไหวทั้งตัวหรือบางส่วน และทิศทางสัมพันธ์กับสิ่งเร้าหรือไม่",
            "พฤติกรรมของสัตว์", "ภาพห่านกลิ้งไข่ การเคาะเข่า ตัวกะปิ และผีเสื้อกลางคืน A ถึง D")


SIGNAL_STEMS = {
    "light": "ภาพแสดงการสื่อสารเพื่อหาคู่ของสัตว์สี่ชนิด ภาพใดใช้ visual communication",
    "sound": "ภาพแสดงการสื่อสารเพื่อหาคู่ของสัตว์สี่ชนิด ภาพใดใช้ auditory communication",
    "scent": "ภาพแสดงการสื่อสารเพื่อหาคู่ของสัตว์สี่ชนิด ภาพใดใช้ chemical communication",
    "touch": "ภาพแสดงการสื่อสารเพื่อหาคู่ของสัตว์สี่ชนิด ภาพใดใช้ tactile communication",
}


@question_type("biology.posn2568_q84", display_name={"th": "การสื่อสารเพื่อหาคู่"},
               level=LEVEL, subject=SUBJECT, topic="พฤติกรรมของสัตว์")
class CourtshipSignals(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SIGNAL_PANELS), rng.choice(tuple(SIGNAL_STEMS))
        return _panel(
            84, SIGNAL_STEMS[case], spec, q84.solve(case=case, parts=spec.parts),
            "ถามว่าสัตว์อีกตัวรับสัญญาณด้วยตา หู การรับกลิ่น หรือการสัมผัส",
            "พฤติกรรมของสัตว์", "ภาพหิ่งห้อย จักจั่น ผีเสื้อหนอนไหม และหอยทาก A ถึง D")


CHANGE_STEMS = {
    "copy": "ภาพแสดงพฤติกรรมของสัตว์สี่แบบ ภาพใดลูกสัตว์เรียนรู้ชนิดอาหารจากการสังเกตตัวอื่น",
    "inborn": "ภาพแสดงพฤติกรรมของสัตว์สี่แบบ ภาพใดเป็นพฤติกรรมที่มีมาแต่กำเนิด ไม่ต้องอาศัยการเรียนรู้",
    "early": "ภาพแสดงพฤติกรรมของสัตว์สี่แบบ ภาพใดคือการฝังใจ ซึ่งเกิดในระยะวิกฤติหลังฟักจากไข่",
    "used": "ภาพแสดงพฤติกรรมของสัตว์สี่แบบ ภาพใดคือความเคยชิน ซึ่งเลิกตอบสนองต่อสิ่งเร้าที่ไม่มีอันตราย",
}


@question_type("biology.posn2568_q85", display_name={"th": "พฤติกรรมที่เปลี่ยนได้ด้วยประสบการณ์"},
               level=LEVEL, subject=SUBJECT, topic="พฤติกรรมของสัตว์")
class BehaviourChanges(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHANGE_PANELS), rng.choice(tuple(CHANGE_STEMS))
        return _panel(
            85, CHANGE_STEMS[case], spec, q85.solve(case=case, parts=spec.parts),
            "ถามว่าสัตว์ที่ไม่เคยมีประสบการณ์จะทำแบบเดียวกันได้หรือไม่",
            "พฤติกรรมของสัตว์", "ภาพลิง ลูกห่านเดินตามคน นกกับหุ่นไล่กา และแมงมุมชักใย A ถึง D")


BEARER_STEMS = {
    "fused": "ภาพแสดงพืชไม่มีเมล็ดสี่สกุลและโครงสร้างที่มีอับสปอร์ ภาพใดมี synangium ซึ่งเป็นอับสปอร์ที่เชื่อมติดกัน",
    "shield": "ภาพแสดงพืชไม่มีเมล็ดสี่สกุลและโครงสร้างที่มีอับสปอร์ ภาพใดมี sporangiophore เป็นก้านรูปโล่ที่มีอับสปอร์อยู่ด้านใน",
    "two": "ภาพแสดงพืชไม่มีเมล็ดสี่สกุลและโครงสร้างที่มีอับสปอร์ ภาพใดสร้างสปอร์สองขนาด",
    "one": "ภาพแสดงพืชไม่มีเมล็ดสี่สกุลและโครงสร้างที่มีอับสปอร์ ภาพใดมีอับสปอร์ที่โคนใบ และสร้างสปอร์ขนาดเดียว",
}


@question_type("biology.posn2568_q86", display_name={"th": "โครงสร้างที่มีอับสปอร์ของพืชไม่มีเมล็ด"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class SporangiaBearers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BEARER_PANELS), rng.choice(tuple(BEARER_STEMS))
        return _panel(
            86, BEARER_STEMS[case], spec, q86.solve(case=case, parts=spec.parts),
            "ดูในวงขยายว่าอับสปอร์เชื่อมกัน ติดกับก้านรูปโล่ หรืออยู่ที่โคนใบ",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพพืชไม่มีเมล็ดสี่สกุล A ถึง D พร้อมภาพขยายอับสปอร์")


OVULE_STEMS = {
    "unsown": "ภาพแสดงสปอร์หรือออวุลของพืชสี่กลุ่ม ภาพใดเป็น heterosporous แต่ไม่สร้างเมล็ด",
    "naked": "ภาพแสดงสปอร์หรือออวุลของพืชสี่กลุ่ม ภาพใดสร้างเมล็ดแต่ไม่มีรังไข่ เช่น Pinus และ Gnetum",
    "closed": "ภาพแสดงสปอร์หรือออวุลของพืชสี่กลุ่ม ภาพใดมีออวุลอยู่ภายในรังไข่",
    "same": "ภาพแสดงสปอร์หรือออวุลของพืชสี่กลุ่ม ภาพใดเป็น homosporous",
}


@question_type("biology.posn2568_q87", display_name={"th": "สปอร์ ออวุล และรังไข่ของพืช"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class OvulesAndSpores(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(OVULE_PANELS), rng.choice(tuple(OVULE_STEMS))
        return _panel(
            87, OVULE_STEMS[case], spec, q87.solve(case=case, parts=spec.parts),
            "นับขนาดของสปอร์ก่อน แล้วดูว่าออวุลเปิดอยู่หรือมีรังไข่หุ้ม",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพสปอร์และออวุลของพืชสี่กลุ่ม A ถึง D")


SPOROPHYLL_STEMS = {
    "woody": "ภาพแสดงโครงสร้างสืบพันธุ์ของพืชมีเมล็ดสี่แบบ ภาพใดคือ ovuliferous scale ของพืชเมล็ดเปลือย",
    "anther": "ภาพแสดงโครงสร้างสืบพันธุ์ของพืชมีเมล็ดสี่แบบ ภาพใดคือโครงสร้างของพืชดอกที่เทียบได้กับ microsporophyll",
    "fruit": "ภาพแสดงโครงสร้างสืบพันธุ์ของพืชมีเมล็ดสี่แบบ ภาพใดเป็นโครงสร้างที่เจริญไปเป็นผล",
    "sacs": "ภาพแสดงโครงสร้างสืบพันธุ์ของพืชมีเมล็ดสี่แบบ ภาพใดคือ microsporophyll ในโคนเพศผู้ของสน",
}


@question_type("biology.posn2568_q88", display_name={"th": "โครงสร้างสืบพันธุ์ของพืชมีเมล็ด"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class SporophyllParts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SPOROPHYLL_PANELS), rng.choice(tuple(SPOROPHYLL_STEMS))
        return _panel(
            88, SPOROPHYLL_STEMS[case], spec, q88.solve(case=case, parts=spec.parts),
            "ดูว่าสร้างละอองเรณูหรือออวุล แล้วแยกพืชดอกกับพืชเมล็ดเปลือย",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพโครงสร้างสืบพันธุ์ของพืชมีเมล็ดสี่แบบ A ถึง D")


OPENING_STEMS = {
    "anus_first": "ภาพแสดงเอ็มบริโอของสัตว์สี่แบบ ลูกศรชี้ blastopore ภาพใดคือ deuterostome",
    "mouth_first": "ภาพแสดงเอ็มบริโอของสัตว์สี่แบบ ลูกศรชี้ blastopore ภาพใดคือ protostome",
    "pair": "ภาพแสดงเอ็มบริโอของสัตว์สี่แบบ ลูกศรชี้ blastopore ภาพใดมีเนื้อเยื่อเพียง 2 ชั้น เช่น ไฮดรา",
    "ball": "ภาพแสดงเอ็มบริโอของสัตว์สี่แบบ ลูกศรชี้ blastopore ภาพใดยังไม่เกิด gastrulation และไม่มี blastopore",
}


@question_type("biology.posn2568_q89", display_name={"th": "blastopore และชั้นเนื้อเยื่อ"},
               level=LEVEL, subject=SUBJECT, topic="การเจริญของเอ็มบริโอ")
class BlastoporeFates(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(OPENING_PANELS), rng.choice(tuple(OPENING_STEMS))
        return _panel(
            89, OPENING_STEMS[case], spec, q89.solve(case=case, parts=spec.parts),
            "นับสีของชั้นเนื้อเยื่อ แล้วอ่านว่า blastopore กลายเป็นปากหรือทวารหนัก",
            "การเจริญของเอ็มบริโอ", "ภาพเอ็มบริโอสี่แบบ A ถึง D แสดงชั้นเนื้อเยื่อและช่องเปิด")


BLOOD_PIGMENT_STEMS = {
    "tubes": "ภาพแสดงของเหลวในร่างกายของสัตว์สี่ชนิดเมื่อขยาย ภาพใดไม่ได้ใช้ระบบหมุนเวียนเลือดลำเลียงออกซิเจน",
    "copper": "ภาพแสดงของเหลวในร่างกายของสัตว์สี่ชนิดเมื่อขยาย ภาพใดใช้ haemocyanin ซึ่งมีทองแดงเป็นองค์ประกอบ",
    "loose": "ภาพแสดงของเหลวในร่างกายของสัตว์สี่ชนิดเมื่อขยาย ภาพใดมี haemoglobin ละลายอยู่ในพลาสมา",
    "packed": "ภาพแสดงของเหลวในร่างกายของสัตว์สี่ชนิดเมื่อขยาย ภาพใดมี haemoglobin อยู่ภายในเซลล์เม็ดเลือดแดง",
}


@question_type("biology.posn2568_q90", display_name={"th": "การลำเลียงออกซิเจนในสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class BloodPigments(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BLOOD_PANELS), rng.choice(tuple(BLOOD_PIGMENT_STEMS))
        return _panel(
            90, BLOOD_PIGMENT_STEMS[case], spec, q90.solve(case=case, parts=spec.parts),
            "ดูสีของของเหลว และดูว่าสารที่จับออกซิเจนอยู่ในเซลล์หรืออยู่นอกเซลล์",
            "ระบบหมุนเวียนเลือด", "ภาพผึ้ง หอยทาก ไส้เดือนดิน และปลา A ถึง D พร้อมภาพขยายของเหลวในร่างกาย")


PROKARYOTE_STEMS = {
    "bare": "ภาพแสดงผิวเซลล์ของโพรแคริโอตสี่แบบ ด้านล่างของแต่ละภาพคือไซโทพลาซึม ภาพใดคือ mycoplasma ซึ่งไม่มีผนังเซลล์",
    "thick": "ภาพแสดงผิวเซลล์ของโพรแคริโอตสี่แบบ ด้านล่างของแต่ละภาพคือไซโทพลาซึม ภาพใดคือแบคทีเรียแกรมบวก",
    "double": "ภาพแสดงผิวเซลล์ของโพรแคริโอตสี่แบบ ด้านล่างของแต่ละภาพคือไซโทพลาซึม ภาพใดคือแบคทีเรียแกรมลบ",
    "coat": "ภาพแสดงผิวเซลล์ของโพรแคริโอตสี่แบบ ด้านล่างของแต่ละภาพคือไซโทพลาซึม ภาพใดมีผนังเป็นโปรตีน ไม่มี peptidoglycan เช่น อาร์เคียบางชนิด",
}


@question_type("biology.posn2568_q91", display_name={"th": "ผนังเซลล์ของโพรแคริโอต"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class ProkaryoteCovers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PROKARYOTE_PANELS), rng.choice(tuple(PROKARYOTE_STEMS))
        return _panel(
            91, PROKARYOTE_STEMS[case], spec, q91.solve(case=case, parts=spec.parts),
            "นับชั้นเยื่อหุ้ม แล้วดูว่ามี peptidoglycan หนา บาง หรือไม่มี",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพผิวเซลล์ของโพรแคริโอตสี่แบบ A ถึง D")


FUNGUS_STEMS = {
    "sac": "ภาพแสดงฟังไจสี่กลุ่มและการสร้างสปอร์ ภาพใดสร้าง ascospore ในถุง",
    "club": "ภาพแสดงฟังไจสี่กลุ่มและการสร้างสปอร์ ภาพใดสร้าง basidiospore ที่งอกจากโครงสร้างรูปแท่ง",
    "swim": "ภาพแสดงฟังไจสี่กลุ่มและการสร้างสปอร์ ภาพใดสร้างสปอร์ที่มีแฟลเจลลัม",
    "black": "ภาพแสดงฟังไจสี่กลุ่มและการสร้างสปอร์ ภาพใดสร้างสปอร์จำนวนมากใน sporangium บนก้านชู",
}


@question_type("biology.posn2568_q92", display_name={"th": "สปอร์ของฟังไจกลุ่มต่าง ๆ"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class FungusSpores(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FUNGUS_PANELS), rng.choice(tuple(FUNGUS_STEMS))
        return _panel(
            92, FUNGUS_STEMS[case], spec, q92.solve(case=case, parts=spec.parts),
            "ดูในวงขยายว่าสปอร์อยู่ในถุง อยู่บนแท่ง หรือมีหาง",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพทรัฟเฟิล ราเขม่าดำบนข้าวโพด ราดำ และไคทริด A ถึง D พร้อมสปอร์")


LIMIT_STEMS = {
    "crowd": "ภาพแสดงเหตุการณ์สี่แบบที่ลดจำนวนประชากร ภาพใดเป็นปัจจัยที่ขึ้นกับความหนาแน่นของประชากร",
    "drown": "ภาพแสดงเหตุการณ์สี่แบบที่ลดจำนวนประชากร ภาพใดคือน้ำท่วมฉับพลัน ซึ่งไม่ขึ้นกับความหนาแน่นของประชากร",
    "wind": "ภาพแสดงเหตุการณ์สี่แบบที่ลดจำนวนประชากร ภาพใดคือพายุ ซึ่งไม่ขึ้นกับความหนาแน่นของประชากร",
    "poison": "ภาพแสดงเหตุการณ์สี่แบบที่ลดจำนวนประชากร ภาพใดเกิดจากกิจกรรมของมนุษย์ และไม่ขึ้นกับความหนาแน่นของประชากร",
}


@question_type("biology.posn2568_q93", display_name={"th": "ปัจจัยที่จำกัดจำนวนประชากร"},
               level=LEVEL, subject=SUBJECT, topic="ประชากร")
class PopulationLimits(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LIMIT_PANELS), rng.choice(tuple(LIMIT_STEMS))
        return _panel(
            93, LIMIT_STEMS[case], spec, q93.solve(case=case, parts=spec.parts),
            "ถามว่าผลกระทบต่อแต่ละตัวรุนแรงขึ้นเมื่อมีประชากรมากขึ้นหรือไม่",
            "ประชากร", "ภาพกวางแย่งอาหาร น้ำท่วม พายุ และสารเคมีไหลลงน้ำ A ถึง D")


RECAPTURE_STEMS = {
    "hundred": "ภาพแสดงกบที่จับได้ครั้งที่สองในสี่พื้นที่ โดย M คือจำนวนที่ทำเครื่องหมายไว้ครั้งแรก พื้นที่ใดมีกบประมาณ 100 ตัว",
    "sixty": "ภาพแสดงกบที่จับได้ครั้งที่สองในสี่พื้นที่ โดย M คือจำนวนที่ทำเครื่องหมายไว้ครั้งแรก พื้นที่ใดมีกบประมาณ 60 ตัว",
    "most": "ภาพแสดงกบที่จับได้ครั้งที่สองในสี่พื้นที่ โดย M คือจำนวนที่ทำเครื่องหมายไว้ครั้งแรก พื้นที่ใดมีกบประมาณ 240 ตัว",
    "eighty": "ภาพแสดงกบที่จับได้ครั้งที่สองในสี่พื้นที่ โดย M คือจำนวนที่ทำเครื่องหมายไว้ครั้งแรก พื้นที่ใดมีกบประมาณ 80 ตัว",
}


@question_type("biology.posn2568_q94", display_name={"th": "การจับแล้วปล่อยจับซ้ำ"},
               level=LEVEL, subject=SUBJECT, topic="ประชากร")
class MarkedFrogs(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(RECAPTURE_PANELS), rng.choice(tuple(RECAPTURE_STEMS))
        return _panel(
            94, RECAPTURE_STEMS[case], spec, q94.solve(case=case, parts=spec.parts),
            "ประชากรเท่ากับ M คูณจำนวนที่จับครั้งที่สอง หารด้วยจำนวนที่มีเครื่องหมาย",
            "ประชากร", "ภาพกบที่จับได้ครั้งที่สองสี่พื้นที่ A ถึง D จุดแดงคือกบที่มีเครื่องหมาย")


HABITAT_STEMS = {
    "zero": "ภาพแสดงจำนวนประชากร N เทียบกับ carrying capacity K ในสี่พื้นที่ ภาพใดมี carrying capacity เท่ากับศูนย์",
    "changed": "ภาพแสดงจำนวนประชากร N เทียบกับ carrying capacity K ในสี่พื้นที่ ภาพใดแสดงว่า carrying capacity ของพื้นที่เปลี่ยนได้",
    "over": "ภาพแสดงจำนวนประชากร N เทียบกับ carrying capacity K ในสี่พื้นที่ ภาพใดประชากรเริ่มต้นเกิน K แล้วลดลงมาสู่ระดับ K",
    "under": "ภาพแสดงจำนวนประชากร N เทียบกับ carrying capacity K ในสี่พื้นที่ ภาพใดประชากรเพิ่มขึ้นจนคงที่ใกล้ระดับ K",
}


@question_type("biology.posn2568_q95", display_name={"th": "carrying capacity ของพื้นที่"},
               level=LEVEL, subject=SUBJECT, topic="ประชากร")
class HabitatLimits(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(HABITAT_PANELS), rng.choice(tuple(HABITAT_STEMS))
        return _panel(
            95, HABITAT_STEMS[case], spec, q95.solve(case=case, parts=spec.parts),
            "ดูเส้นประ K ก่อน แล้วดูว่าเส้น N เข้าหาเส้นประจากด้านใด",
            "ประชากร", "กราฟประชากรสี่กราฟ A ถึง D เส้นประสีแดงคือ carrying capacity")


AGE_TABLE_STEMS = {
    "steady": "ภาพแสดงจำนวนสัตว์ที่ยังรอดชีวิตจาก 100 ตัวในแต่ละอายุ ภาพใดมีจำนวนที่ตายเท่ากันทุกปี",
    "old": "ภาพแสดงจำนวนสัตว์ที่ยังรอดชีวิตจาก 100 ตัวในแต่ละอายุ ภาพใดเป็นแบบ Type I ซึ่งส่วนใหญ่ตายเมื่ออายุมาก",
    "young": "ภาพแสดงจำนวนสัตว์ที่ยังรอดชีวิตจาก 100 ตัวในแต่ละอายุ ภาพใดเป็นแบบ Type III ซึ่งส่วนใหญ่ตายตั้งแต่อายุน้อย",
    "half": "ภาพแสดงจำนวนสัตว์ที่ยังรอดชีวิตจาก 100 ตัวในแต่ละอายุ ภาพใดมีอัตราการตายราวครึ่งหนึ่งของที่เหลือทุกปี",
}


@question_type("biology.posn2568_q96", display_name={"th": "แบบการรอดชีวิตจากตารางอายุ"},
               level=LEVEL, subject=SUBJECT, topic="ประชากร")
class AgeTables(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(AGE_TABLE_PANELS), rng.choice(tuple(AGE_TABLE_STEMS))
        return _panel(
            96, AGE_TABLE_STEMS[case], spec, q96.solve(case=case, parts=spec.parts),
            "หาผลต่างของจำนวนที่รอดระหว่างปี แล้วเทียบกับจำนวนที่เหลือต้นปี",
            "ประชากร", "แผนภูมิแท่งจำนวนสัตว์ที่รอดชีวิตอายุ 0 ถึง 5 ปี สี่ภาพ A ถึง D")


NEIGHBOUR_STEMS = {
    "rivals": "ภาพแสดงความสัมพันธ์ของสิ่งมีชีวิตในทะเลสี่คู่ ภาพใดเป็นการแก่งแย่งแสงและพื้นที่",
    "both": "ภาพแสดงความสัมพันธ์ของสิ่งมีชีวิตในทะเลสี่คู่ ภาพใดได้ประโยชน์ทั้งสองฝ่าย",
    "rider": "ภาพแสดงความสัมพันธ์ของสิ่งมีชีวิตในทะเลสี่คู่ ภาพใดเป็นภาวะอิงอาศัย ฝ่ายหนึ่งได้ประโยชน์ อีกฝ่ายไม่เสียประโยชน์",
    "eaten": "ภาพแสดงความสัมพันธ์ของสิ่งมีชีวิตในทะเลสี่คู่ ภาพใดฝ่ายหนึ่งกินอีกฝ่ายเป็นอาหาร",
}


@question_type("biology.posn2568_q97", display_name={"th": "ความสัมพันธ์ของสิ่งมีชีวิตในแนวปะการัง"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class ReefNeighbours(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(NEIGHBOUR_PANELS), rng.choice(tuple(NEIGHBOUR_STEMS))
        return _panel(
            97, NEIGHBOUR_STEMS[case], spec, q97.solve(case=case, parts=spec.parts),
            "ให้เครื่องหมาย + − หรือ 0 แก่แต่ละฝ่าย",
            "ระบบนิเวศ", "ภาพสาหร่ายกับปะการัง ปลาการ์ตูนกับดอกไม้ทะเล เหาฉลามกับฉลาม และดาวมงกุฎหนามกับปะการัง A ถึง D")


CHAIN_STEMS = {
    "top": "ภาพแสดงโซ่อาหารในแหล่งน้ำที่มีสารกำจัดศัตรูพืช หมายเลขใดมีสารพิษเข้มข้นที่สุดจาก biomagnification",
    "base": "ภาพแสดงโซ่อาหารในแหล่งน้ำที่มีสารกำจัดศัตรูพืช หมายเลขใดมีสารพิษเข้มข้นน้อยที่สุด",
    "second": "ภาพแสดงโซ่อาหารในแหล่งน้ำที่มีสารกำจัดศัตรูพืช หมายเลขใดคือผู้บริโภคลำดับที่สอง",
    "first": "ภาพแสดงโซ่อาหารในแหล่งน้ำที่มีสารกำจัดศัตรูพืช หมายเลขใดคือผู้บริโภคลำดับที่หนึ่ง",
}


@question_type("biology.posn2568_q98", display_name={"th": "การเพิ่มความเข้มข้นของสารพิษในโซ่อาหาร"},
               level=LEVEL, subject=SUBJECT, topic="ทรัพยากรและสิ่งแวดล้อม")
class ChainPoison(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHAIN_PLATES), rng.choice(tuple(CHAIN_STEMS))
        return _numbered(
            98, CHAIN_STEMS[case], spec, q98.solve(case=case, parts=spec.parts),
            "ไล่ตามลูกศรจากผู้ผลิต แล้วเทียบจุดสารพิษในแต่ละตัว",
            "ทรัพยากรและสิ่งแวดล้อม", "ภาพแพลงก์ตอนพืช ปลาเล็ก ปลาใหญ่ และนกในโซ่อาหาร มีหมายเลข 1 ถึง 4")


WATER_STEP_STEMS = {
    "green": "ภาพแสดงแหล่งน้ำที่ได้รับน้ำเสียในสี่ระยะ ภาพใดสาหร่ายเติบโตอย่างรวดเร็วจนคลุมผิวน้ำ",
    "rot": "ภาพแสดงแหล่งน้ำที่ได้รับน้ำเสียในสี่ระยะ ภาพใดแบคทีเรียย่อยสาหร่ายที่ตาย ทำให้ค่า BOD สูง",
    "start": "ภาพแสดงแหล่งน้ำที่ได้รับน้ำเสียในสี่ระยะ ภาพใดคือระยะแรกที่ธาตุอาหารเข้าสู่แหล่งน้ำ",
    "end": "ภาพแสดงแหล่งน้ำที่ได้รับน้ำเสียในสี่ระยะ ภาพใดค่า DO ต่ำที่สุดจนปลาตาย",
}


@question_type("biology.posn2568_q99", display_name={"th": "ผลของธาตุอาหารส่วนเกินในแหล่งน้ำ"},
               level=LEVEL, subject=SUBJECT, topic="ทรัพยากรและสิ่งแวดล้อม")
class EnrichedWater(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WATER_STEP_PANELS), rng.choice(tuple(WATER_STEP_STEMS))
        return _panel(
            99, WATER_STEP_STEMS[case], spec, q99.solve(case=case, parts=spec.parts),
            "เรียงลำดับเหตุการณ์จากธาตุอาหาร สาหร่าย แบคทีเรีย ไปถึงออกซิเจน",
            "ทรัพยากรและสิ่งแวดล้อม", "ภาพแหล่งน้ำสี่ระยะ A ถึง D แสดงธาตุอาหาร สาหร่าย แบคทีเรีย และออกซิเจน")


WOLF_STEMS = {
    "starve": "กราฟแสดงจำนวนกวางและปริมาณพืช เส้นประแนวตั้งคือเวลาที่หมาป่าถูกกำจัด หมายเลขใดเป็นช่วงที่กวางลดลงเพราะพืชไม่พอกิน",
    "most": "กราฟแสดงจำนวนกวางและปริมาณพืช เส้นประแนวตั้งคือเวลาที่หมาป่าถูกกำจัด หมายเลขใดเป็นช่วงที่มีกวางมากที่สุด",
    "wolves": "กราฟแสดงจำนวนกวางและปริมาณพืช เส้นประแนวตั้งคือเวลาที่หมาป่าถูกกำจัด หมายเลขใดเป็นช่วงที่หมาป่ายังควบคุมจำนวนกวาง",
    "free": "กราฟแสดงจำนวนกวางและปริมาณพืช เส้นประแนวตั้งคือเวลาที่หมาป่าถูกกำจัด หมายเลขใดเป็นช่วงที่กวางเพิ่มขึ้นหลังไม่มีผู้ล่า และพืชยังพอกิน",
}


@question_type("biology.posn2568_q100", display_name={"th": "ผลของการกำจัดผู้ล่าลำดับสูงสุด"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class WolvesRemoved(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WOLF_PLATES), rng.choice(tuple(WOLF_STEMS))
        return _numbered(
            100, WOLF_STEMS[case], spec, q100.solve(case=case, parts=spec.parts),
            "ดูเส้นพืชคู่กับเส้นกวาง พืชจะลดลงก่อนที่กวางจะเริ่มลดลง",
            "ระบบนิเวศ", "กราฟจำนวนกวางและปริมาณพืชก่อนและหลังกำจัดหมาป่า มีหมายเลข 1 ถึง 4")
