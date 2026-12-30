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
from otk.sets._support.husk_diagrams import (
    ANTHER_PLATES, FRUIT_PANELS, SHOWY_PANELS, STAGE_PANELS, WAKER_PANELS,
)
from otk.sets._support.tendril_diagrams import (
    CURVE_PLATES, MOVE_PANELS, NEURON_PLATES, SHOOT_PANELS, STRESS_PANELS,
)
from otk.sets._support.ganglion_diagrams import (
    CORD_PLATES, NERVE_PANELS, PUPIL_PANELS, SYNAPSE_PANELS, TRACE_PANELS,
)
from otk.sets._support.spore_diagrams import (
    CELL_PANELS, MIDLINE_PLATES, PLAN_PANELS, SPEECH_PLATES, SPORE_PANELS,
)
from otk.sets._support.chimera_diagrams import (
    FILTER_PANELS, ION_PANELS, MESSAGE_PANELS, PHAGE_PANELS, WATER_PANELS,
)
from otk.sets._support.polyp_diagrams import (
    CHILL_PANELS, HYDRA_PANELS, PART_PANELS, PIPE_PANELS, PROTIST_PANELS,
)
from otk.sets._support.phloem_diagrams import (
    CURVE_PANELS, CUT_PANELS, GROWTH_PANELS, LEAF_PANELS, WOOD_PLATES,
)
from otk.sets._support.stroma_diagrams import (
    COPY_PANELS, CYCLE_PLATES, LIGHT_PLATES, PLASMID_PANELS, SUGAR_PANELS,
)
from otk.sets._support.sieve_diagrams import (
    BAST_PLATES, FLOW_PANELS, LANE_PANELS, SIGNAL_PANELS, PSI_PANELS,
)
from otk.sets._support.zona_diagrams import (
    AGE_PANELS, COAT_PLATES, LAYER_PLATES, SAC_PLATES, SPERM_PLATES,
)
from otk.sets._support.streak_diagrams import (
    CATCH_PANELS, LICK_PANELS, LOGISTIC_PLATES, STREAK_PLATES, SURVIVAL_PANELS,
)
from otk.sets._support.detritus_diagrams import (
    BARRIER_PANELS, EATER_PANELS, LEARNING_PANELS, MIX_PANELS, PARTNER_PANELS,
)
from otk.sets._support.mosaic_diagrams import (
    COIN_PANELS, COUNT_PANELS, CROSS_PANELS, PARTING_PANELS, TRAIT_PANELS,
)
from otk.sets._support.allele_diagrams import (
    BLOOD_PANELS, FLOWER_PANELS, SHIFT_PANELS, VIRUS_PANELS, YOUNG_PANELS,
)
from otk.sets._support.sinew_diagrams import (
    CHANGE_PANELS, HOUR_PANELS, MOVER_PANELS, MUSCLE_PLATES, ROCK_PLATES,
)
from otk.sets._support.frogling_diagrams import (
    ACID_PLATES, ENTRY_PANELS, STEROID_PLATES, TADPOLE_PANELS, TARGET_PANELS,
)
from otk.sheets.posn2564_biology import (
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


CURVE_STEMS = {
    "memory": "กราฟแสดงระดับแอนติบอดีในเลือด ของผู้ที่ได้รับเชื้อโรคชนิดเดียวกันสองครั้ง หมายเลขใดคือผลจากเซลล์ความจำ ที่พัฒนาเป็นเซลล์พลาสมาอย่างรวดเร็ว",
    "primary": "กราฟแสดงระดับแอนติบอดีในเลือด ของผู้ที่ได้รับเชื้อโรคชนิดเดียวกันสองครั้ง หมายเลขใดคือระดับสูงสุดของการตอบสนองครั้งแรก",
    "lag": "กราฟแสดงระดับแอนติบอดีในเลือด ของผู้ที่ได้รับเชื้อโรคชนิดเดียวกันสองครั้ง หมายเลขใดคือช่วงที่เซลล์บีกำลังเพิ่มจำนวน หลังพบเชื้อครั้งแรก",
    "rest": "กราฟแสดงระดับแอนติบอดีในเลือด ของผู้ที่ได้รับเชื้อโรคชนิดเดียวกันสองครั้ง หมายเลขใดคือช่วงที่แอนติบอดีลดลงแล้ว แต่ยังมีเซลล์ความจำ",
}


@question_type("biology.posn2564_q21", display_name={"th": "แอนติบอดีและเซลล์ความจำ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบภูมิคุ้มกัน")
class ResponseCurvePoints(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CURVE_PLATES), rng.choice(tuple(CURVE_STEMS))
        return _numbered(
            21, CURVE_STEMS[case], spec, q21.solve(case=case, parts=spec.parts),
            "การตอบสนองครั้งที่สองเร็วและสูงกว่าครั้งแรก",
            "ระบบภูมิคุ้มกัน", "กราฟระดับแอนติบอดี มีหมายเลข 1 ถึง 4")


WAKER_STEMS = {
    "fire": "ภาพแสดงเมล็ดสี่แบบกับสิ่งที่ทำให้งอก ภาพใดคือเมล็ดเปลือกแข็งที่งอกได้หลังไฟป่า",
    "none": "ภาพแสดงเมล็ดสี่แบบกับสิ่งที่ทำให้งอก ภาพใดคือเมล็ดที่ไม่มีการพักตัว",
    "wash": "ภาพแสดงเมล็ดสี่แบบกับสิ่งที่ทำให้งอก ภาพใดคือการล้างสารยับยั้งการงอกออก",
    "gut": "ภาพแสดงเมล็ดสี่แบบกับสิ่งที่ทำให้งอก ภาพใดที่เอนไซม์และกรดทำให้เปลือกเมล็ดบางลง",
}


@question_type("biology.posn2564_q22", display_name={"th": "การทำลายการพักตัวของเมล็ด"},
               level=LEVEL, subject=SUBJECT, topic="การตอบสนองของพืช")
class SeedWakers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WAKER_PANELS), rng.choice(tuple(WAKER_STEMS))
        return _panel(
            22, WAKER_STEMS[case], spec, q22.solve(case=case, parts=spec.parts),
            "ดูว่าสิ่งใดเปลี่ยนไป: เปลือกแตก สารถูกล้าง เปลือกบางลง หรือไม่ต้องรอ",
            "การตอบสนองของพืช", "ภาพเมล็ดสี่แบบ A ถึง D")


NASTIC_STEMS = {
    "nastic": "ภาพแสดงการเคลื่อนไหวของพืชสี่แบบ ภาพใดคือ nastic movement",
    "touch": "ภาพแสดงการเคลื่อนไหวของพืชสี่แบบ ภาพใดคือ thigmotropism",
    "chemical": "ภาพแสดงการเคลื่อนไหวของพืชสี่แบบ ภาพใดคือ chemotropism",
    "water": "ภาพแสดงการเคลื่อนไหวของพืชสี่แบบ ภาพใดคือ hydrotropism",
}


@question_type("biology.posn2564_q23", display_name={"th": "การเคลื่อนไหวของพืช"},
               level=LEVEL, subject=SUBJECT, topic="การตอบสนองของพืช")
class PlantMoves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MOVE_PANELS), rng.choice(tuple(NASTIC_STEMS))
        return _panel(
            23, NASTIC_STEMS[case], spec, q23.solve(case=case, parts=spec.parts),
            "ถ้าทิศการเคลื่อนไหวไม่ขึ้นกับทิศของสิ่งเร้า เรียกว่า nastic movement",
            "การตอบสนองของพืช", "ภาพการเคลื่อนไหวของพืชสี่แบบ A ถึง D")


SHOOT_STEMS = {
    "bend": "ภาพแสดงออกซินในยอดอ่อนของพืชสี่ต้น ภาพใดด้านที่ไม่ได้รับแสงยืดตัวมากกว่า ยอดจึงเอนเข้าหาแสง",
    "none": "ภาพแสดงออกซินในยอดอ่อนของพืชสี่ต้น ภาพใดยอดไม่เอนเพราะไม่มีแหล่งสร้างออกซิน",
    "blind": "ภาพแสดงออกซินในยอดอ่อนของพืชสี่ต้น ภาพใดยอดไม่เอนเพราะปลายยอดรับแสงไม่ได้",
    "even": "ภาพแสดงออกซินในยอดอ่อนของพืชสี่ต้น ภาพใดยอดตั้งตรงเพราะได้รับแสงจากด้านบน",
}


@question_type("biology.posn2564_q24", display_name={"th": "ออกซินกับการเอนเข้าหาแสง"},
               level=LEVEL, subject=SUBJECT, topic="การตอบสนองของพืช")
class AuxinInFourShoots(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SHOOT_PANELS), rng.choice(tuple(SHOOT_STEMS))
        return _panel(
            24, SHOOT_STEMS[case], spec, q24.solve(case=case, parts=spec.parts),
            "ออกซินสะสมด้านที่ไม่ได้รับแสงและทำให้เซลล์ยอดยืดตัว",
            "การตอบสนองของพืช", "ภาพยอดอ่อนของพืชสี่ต้น A ถึง D")


SHOWY_STEMS = {
    "three": "ภาพแสดงดอกหรือช่อดอกของพืชสี่ชนิด ภาพใดมีใบประดับสีสดสามใบล้อมดอกขนาดเล็ก",
    "none": "ภาพแสดงดอกหรือช่อดอกของพืชสี่ชนิด ภาพใดส่วนที่มีสีสดคือกลีบดอก ไม่ใช่ใบประดับ",
    "spathe": "ภาพแสดงดอกหรือช่อดอกของพืชสี่ชนิด ภาพใดมีใบประดับแผ่นเดียวรองรับช่อดอกแบบแท่ง",
    "rows": "ภาพแสดงดอกหรือช่อดอกของพืชสี่ชนิด ภาพใดมีใบประดับหลายใบหุ้มดอกที่เรียงเป็นแถว",
}


@question_type("biology.posn2564_q25", display_name={"th": "ใบประดับของดอก"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class BractsOrPetals(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SHOWY_PANELS), rng.choice(tuple(SHOWY_STEMS))
        return _panel(
            25, SHOWY_STEMS[case], spec, q25.solve(case=case, parts=spec.parts),
            "ใบประดับอยู่นอกดอก ให้หาดอกจริงที่มีเกสรก่อน",
            "การสืบพันธุ์ของพืชดอก", "ภาพดอกหรือช่อดอกของพืชสี่ชนิด A ถึง D")


STRESS_STEMS = {
    "cold": "ภาพแสดงการปรับตัวของพืชในสภาวะเครียดสี่แบบ ภาพใดคือการเพิ่มกรดไขมันไม่อิ่มตัว เพื่อให้เยื่อหุ้มไม่แข็งตัวเมื่อหนาว",
    "dry": "ภาพแสดงการปรับตัวของพืชในสภาวะเครียดสี่แบบ ภาพใดคือผลของกรดแอบไซซิกเมื่อขาดน้ำ",
    "wet": "ภาพแสดงการปรับตัวของพืชในสภาวะเครียดสี่แบบ ภาพใดคือผลของเอทิลีนเมื่อน้ำท่วมขัง",
    "salt": "ภาพแสดงการปรับตัวของพืชในสภาวะเครียดสี่แบบ ภาพใดคือการลดค่าชลศักย์ในรากเพื่อดูดน้ำจากดินเค็ม",
}


@question_type("biology.posn2564_q26", display_name={"th": "การตอบสนองต่อความเครียดของพืช"},
               level=LEVEL, subject=SUBJECT, topic="การตอบสนองของพืช")
class StressAnswers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STRESS_PANELS), rng.choice(tuple(STRESS_STEMS))
        return _panel(
            26, STRESS_STEMS[case], spec, q26.solve(case=case, parts=spec.parts),
            "ดูว่าภาพแสดงปากใบ ช่องอากาศ สารละลายในเซลล์ หรือเยื่อหุ้มเซลล์",
            "การตอบสนองของพืช", "ภาพการปรับตัวของพืชสี่แบบ A ถึง D")


STAGE_STEMS = {
    "ripe": "ภาพแสดงการพัฒนาของถุงเอ็มบริโอสี่ระยะ ภาพใดคือถุงเอ็มบริโอที่พัฒนาเต็มที่",
    "twice": "ภาพแสดงการพัฒนาของถุงเอ็มบริโอสี่ระยะ ภาพใดคือถุงเอ็มบริโอหลังไมโทซิสครั้งที่สอง",
    "once": "ภาพแสดงการพัฒนาของถุงเอ็มบริโอสี่ระยะ ภาพใดคือถุงเอ็มบริโอหลังไมโทซิสครั้งแรก",
    "start": "ภาพแสดงการพัฒนาของถุงเอ็มบริโอสี่ระยะ ภาพใดคือเมกะสปอร์ก่อนไมโทซิส",
}


@question_type("biology.posn2564_q27", display_name={"th": "จำนวนนิวเคลียสในถุงเอ็มบริโอ"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class SacGrowthStages(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STAGE_PANELS), rng.choice(tuple(STAGE_STEMS))
        return _panel(
            27, STAGE_STEMS[case], spec, q27.solve(case=case, parts=spec.parts),
            "นิวเคลียสเพิ่มเป็นสองเท่าทุกครั้งที่แบ่งแบบไมโทซิส",
            "การสืบพันธุ์ของพืชดอก", "ภาพถุงเอ็มบริโอสี่ระยะ A ถึง D")


FRUIT_STEMS = {
    "group": "ภาพแสดงผลของพืชสี่ชนิด ภาพใดคือผลกลุ่มที่เกิดจากดอกเดียวซึ่งมีหลายรังไข่",
    "joined": "ภาพแสดงผลของพืชสี่ชนิด ภาพใดคือผลรวมที่เกิดจากดอกหลายดอก",
    "pod": "ภาพแสดงผลของพืชสี่ชนิด ภาพใดคือผลเดี่ยวที่มีหลายเมล็ด",
    "stone": "ภาพแสดงผลของพืชสี่ชนิด ภาพใดคือผลเดี่ยวที่มีเมล็ดเดียว",
}


@question_type("biology.posn2564_q28", display_name={"th": "ผลเดี่ยว ผลกลุ่ม และผลรวม"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class FourFruitKinds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FRUIT_PANELS), rng.choice(tuple(FRUIT_STEMS))
        return _panel(
            28, FRUIT_STEMS[case], spec, q28.solve(case=case, parts=spec.parts),
            "ถามว่าเกิดจากกี่ดอก แล้วแต่ละดอกมีกี่รังไข่",
            "การสืบพันธุ์ของพืชดอก", "ภาพผลของพืชสี่ชนิด A ถึง D")


ANTHER_STEMS = {
    "mother": "ภาพแสดงอับเรณูตัดขวาง หมายเลขใดคือไมโครสปอร์มาเทอร์เซลล์",
    "feeds": "ภาพแสดงอับเรณูตัดขวาง หมายเลขใดคือชั้นเซลล์ที่ให้อาหารแก่ละอองเรณู",
    "veins": "ภาพแสดงอับเรณูตัดขวาง หมายเลขใดคือมัดท่อลำเลียง",
    "skin": "ภาพแสดงอับเรณูตัดขวาง หมายเลขใดคือเอพิเดอร์มิส",
}


@question_type("biology.posn2564_q29", display_name={"th": "โครงสร้างภายในอับเรณู"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class AntherCut(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ANTHER_PLATES), rng.choice(tuple(ANTHER_STEMS))
        return _numbered(
            29, ANTHER_STEMS[case], spec, q29.solve(case=case, parts=spec.parts),
            "ไมโครสปอร์มาเทอร์เซลล์อยู่ภายในถุงเรณู ชั้นที่ล้อมติดกันคือทาพีตัม",
            "การสืบพันธุ์ของพืชดอก", "ภาพอับเรณูตัดขวาง มีหมายเลข 1 ถึง 4")


NEURON_STEMS = {
    "myelin": "ภาพแสดงเซลล์ประสาท หมายเลขใดคือส่วนที่มีเยื่อไมอีลินหุ้ม",
    "nissl": "ภาพแสดงเซลล์ประสาท หมายเลขใดคือส่วนที่มีนิวเคลียสและนิสเซิลบอดี (Nissl body)",
    "takes": "ภาพแสดงเซลล์ประสาท หมายเลขใดรับสัญญาณเข้าสู่เซลล์",
    "gives": "ภาพแสดงเซลล์ประสาท หมายเลขใดปล่อยสารสื่อประสาท",
}


@question_type("biology.posn2564_q30", display_name={"th": "ส่วนประกอบของเซลล์ประสาท"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class NeuronParts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(NEURON_PLATES), rng.choice(tuple(NEURON_STEMS))
        return _numbered(
            30, NEURON_STEMS[case], spec, q30.solve(case=case, parts=spec.parts),
            "สัญญาณเข้าทางเดนไดรต์ ผ่านตัวเซลล์ ไปตามแอกซอน แล้วถึงปลายแอกซอน",
            "ระบบประสาท", "ภาพเซลล์ประสาท มีหมายเลข 1 ถึง 4")


SYNAPSE_STEMS = {
    "stays": "ภาพแสดงไซแนปส์ระหว่างเซลล์ประสาทกับกล้ามเนื้อสี่แบบ ภาพใดคือผลของสารที่ยับยั้งเอนไซม์ อะซิติลโคลีนเอสเทอเรส",
    "blocked": "ภาพแสดงไซแนปส์ระหว่างเซลล์ประสาทกับกล้ามเนื้อสี่แบบ ภาพใดคือผลของสารที่จับตัวรับแทนสารสื่อประสาท",
    "silent": "ภาพแสดงไซแนปส์ระหว่างเซลล์ประสาทกับกล้ามเนื้อสี่แบบ ภาพใดคือผลของสารพิษที่ยับยั้งการหลั่งสารสื่อประสาท",
    "normal": "ภาพแสดงไซแนปส์ระหว่างเซลล์ประสาทกับกล้ามเนื้อสี่แบบ ภาพใดคือไซแนปส์ที่ทำงานปกติ",
}


@question_type("biology.posn2564_q31", display_name={"th": "ความผิดปกติที่ไซแนปส์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class SynapseFaults(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SYNAPSE_PANELS), rng.choice(tuple(SYNAPSE_STEMS))
        return _panel(
            31, SYNAPSE_STEMS[case], spec, q31.solve(case=case, parts=spec.parts),
            "ดูว่ามีสารสื่อประสาท เอนไซม์ และไอออนไหลเข้าหรือไม่",
            "ระบบประสาท", "ภาพไซแนปส์สี่แบบ A ถึง D")


CORD_STEMS = {
    "white": "ภาพแสดงไขสันหลังตัดขวางและเส้นประสาทไขสันหลัง หมายเลขใดคือเนื้อขาว (white matter)",
    "grey": "ภาพแสดงไขสันหลังตัดขวางและเส้นประสาทไขสันหลัง หมายเลขใดคือเนื้อเทา (gray matter)",
    "ganglion": "ภาพแสดงไขสันหลังตัดขวางและเส้นประสาทไขสันหลัง หมายเลขใดคือปมประสาทที่มีตัวเซลล์ประสาทรับความรู้สึก",
    "nerve": "ภาพแสดงไขสันหลังตัดขวางและเส้นประสาทไขสันหลัง หมายเลขใดคือเส้นประสาทไขสันหลัง ที่มีทั้งใยรับความรู้สึกและใยสั่งการ",
}


@question_type("biology.posn2564_q32", display_name={"th": "เนื้อขาวและเนื้อเทา"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class SpinalCordCut(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CORD_PLATES), rng.choice(tuple(CORD_STEMS))
        return _numbered(
            32, CORD_STEMS[case], spec, q32.solve(case=case, parts=spec.parts),
            "เนื้อเทารูปปีกผีเสื้ออยู่ด้านใน เนื้อขาวล้อมรอบ ปมประสาทอยู่นอกไขสันหลัง",
            "ระบบประสาท", "ภาพไขสันหลังตัดขวาง มีหมายเลข 1 ถึง 4")


PUPIL_STEMS = {
    "rest": "ภาพแสดงขนาดรูม่านตาและคลื่นไฟฟ้าหัวใจของคนสี่คน ปกติรูม่านตากว้างประมาณ 5 มิลลิเมตร และหัวใจเต้น 5 ครั้งในช่วงเวลาที่แสดง ภาพใดแสดงผลของระบบประสาทพาราซิมพาเทติก",
    "alarm": "ภาพแสดงขนาดรูม่านตาและคลื่นไฟฟ้าหัวใจของคนสี่คน ปกติรูม่านตากว้างประมาณ 5 มิลลิเมตร และหัวใจเต้น 5 ครั้งในช่วงเวลาที่แสดง ภาพใดแสดงผลของระบบประสาทซิมพาเทติก",
    "drops": "ภาพแสดงขนาดรูม่านตาและคลื่นไฟฟ้าหัวใจของคนสี่คน ปกติรูม่านตากว้างประมาณ 5 มิลลิเมตร และหัวใจเต้น 5 ครั้งในช่วงเวลาที่แสดง ภาพใดคือคนที่หยอดยาขยายม่านตาเท่านั้น",
    "torch": "ภาพแสดงขนาดรูม่านตาและคลื่นไฟฟ้าหัวใจของคนสี่คน ปกติรูม่านตากว้างประมาณ 5 มิลลิเมตร และหัวใจเต้น 5 ครั้งในช่วงเวลาที่แสดง ภาพใดคือคนที่ถูกส่องไฟเข้าตาเท่านั้น",
}


@question_type("biology.posn2564_q33", display_name={"th": "ผลของระบบประสาทอัตโนวัติ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class PupilAndPulse(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PUPIL_PANELS), rng.choice(tuple(PUPIL_STEMS))
        return _panel(
            33, PUPIL_STEMS[case], spec, q33.solve(case=case, parts=spec.parts),
            "ดูทั้งขนาดรูม่านตาและจำนวนครั้งที่หัวใจเต้น เทียบกับค่าปกติ",
            "ระบบประสาท", "ภาพดวงตาและคลื่นไฟฟ้าหัวใจสี่ภาพ A ถึง D")


SPEECH_STEMS = {
    "speak": "ภาพแสดงบริเวณต่าง ๆ ของสมองซีกซ้าย ผู้ป่วยเข้าใจคำพูดแต่เปล่งเสียงพูดไม่ได้ น่าจะบาดเจ็บที่หมายเลขใด",
    "grasp": "ภาพแสดงบริเวณต่าง ๆ ของสมองซีกซ้าย ผู้ป่วยได้ยินเสียงแต่ไม่เข้าใจคำพูด น่าจะบาดเจ็บที่หมายเลขใด",
    "see": "ภาพแสดงบริเวณต่าง ๆ ของสมองซีกซ้าย ผู้ป่วยตาปกติแต่มองไม่เห็นภาพ น่าจะบาดเจ็บที่หมายเลขใด",
    "touch": "ภาพแสดงบริเวณต่าง ๆ ของสมองซีกซ้าย ผู้ป่วยไม่รับรู้การสัมผัสที่ผิวหนัง น่าจะบาดเจ็บที่หมายเลขใด",
}


@question_type("biology.posn2564_q34", display_name={"th": "บริเวณของสมองที่เกี่ยวกับการพูด"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class SpeechAreas(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SPEECH_PLATES), rng.choice(tuple(SPEECH_STEMS))
        return _numbered(
            34, SPEECH_STEMS[case], spec, q34.solve(case=case, parts=spec.parts),
            "สมองส่วนหน้าควบคุมการพูด ส่วนข้างแปลเสียง ส่วนท้ายรับภาพ ส่วนบนรับสัมผัส",
            "ระบบประสาท", "ภาพสมองซีกซ้าย มีหมายเลข 1 ถึง 4")


NERVE_STEMS = {
    "eight": "ภาพแสดงเส้นประสาทสมองสี่คู่ ภาพใดคือเส้นประสาทสมองคู่ที่ 8 (CN VIII)",
    "two": "ภาพแสดงเส้นประสาทสมองสี่คู่ ภาพใดคือเส้นประสาทสมองคู่ที่ 2 (CN II)",
    "three": "ภาพแสดงเส้นประสาทสมองสี่คู่ ภาพใดคือเส้นประสาทสมองคู่ที่ 3 (CN III)",
    "five": "ภาพแสดงเส้นประสาทสมองสี่คู่ ภาพใดคือเส้นประสาทสมองคู่ที่ 5 (CN V)",
}


@question_type("biology.posn2564_q35", display_name={"th": "เส้นประสาทสมอง"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class FourHeadNerves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(NERVE_PANELS), rng.choice(tuple(NERVE_STEMS))
        return _panel(
            35, NERVE_STEMS[case], spec, q35.solve(case=case, parts=spec.parts),
            "คู่ที่ 2 รับภาพ คู่ที่ 3 กลอกตา คู่ที่ 5 รับความรู้สึกที่ใบหน้า คู่ที่ 8 ได้ยินและทรงตัว",
            "ระบบประสาท", "ภาพเส้นประสาทสมองสี่คู่ A ถึง D")


MIDLINE_STEMS = {
    "breath": "ภาพแสดงสมองผ่ากลาง หมายเลขใดเป็นศูนย์ควบคุมจังหวะการหายใจ",
    "heat": "ภาพแสดงสมองผ่ากลาง หมายเลขใดควบคุมอุณหภูมิของร่างกาย ความหิว และความกระหายน้ำ",
    "balance": "ภาพแสดงสมองผ่ากลาง หมายเลขใดควบคุมการทรงตัว",
    "gland": "ภาพแสดงสมองผ่ากลาง หมายเลขใดคือต่อมไร้ท่อที่หลั่งฮอร์โมนหลายชนิด",
}


@question_type("biology.posn2564_q36", display_name={"th": "ไฮโพทาลามัสและเมดัลลา"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class BrainMidline(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MIDLINE_PLATES), rng.choice(tuple(MIDLINE_STEMS))
        return _numbered(
            36, MIDLINE_STEMS[case], spec, q36.solve(case=case, parts=spec.parts),
            "ไฮโพทาลามัสอยู่ใต้ทาลามัสและมีต่อมใต้สมองห้อยอยู่ เมดัลลาอยู่ล่างสุดต่อกับไขสันหลัง",
            "ระบบประสาท", "ภาพสมองผ่ากลาง มีหมายเลข 1 ถึง 4")


TRACE_STEMS = {
    "rod": "กราฟแสดงศักย์เยื่อเซลล์ของเซลล์สี่เซลล์ ภาพใดคือเซลล์รูปแท่งในเรตินาเมื่อได้รับแสง",
    "impulse": "กราฟแสดงศักย์เยื่อเซลล์ของเซลล์สี่เซลล์ ภาพใดคือแอกชันโพเทนเชียล",
    "excite": "กราฟแสดงศักย์เยื่อเซลล์ของเซลล์สี่เซลล์ ภาพใดคือเซลล์ประสาทที่ถูกกระตุ้น แต่ไม่ถึงระดับเทรชโฮลด์",
    "hold": "กราฟแสดงศักย์เยื่อเซลล์ของเซลล์สี่เซลล์ ภาพใดคือเซลล์ประสาทที่ถูกยับยั้ง",
}


@question_type("biology.posn2564_q37", display_name={"th": "ศักย์เยื่อเซลล์รูปแท่งเมื่อได้รับแสง"},
               level=LEVEL, subject=SUBJECT, topic="อวัยวะรับความรู้สึก")
class FourVoltageTraces(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TRACE_PANELS), rng.choice(tuple(TRACE_STEMS))
        return _panel(
            37, TRACE_STEMS[case], spec, q37.solve(case=case, parts=spec.parts),
            "ไฮเพอร์โพลาไรเซชันคือศักย์เป็นลบมากขึ้น เซลล์รูปแท่งในที่มืดมีศักย์ประมาณ −40 มิลลิโวลต์",
            "อวัยวะรับความรู้สึก", "กราฟศักย์เยื่อเซลล์สี่กราฟ A ถึง D")


GERM_STEMS = {
    "phage": "ภาพแสดงเซลล์และไวรัสสี่ชนิด ภาพใดคือแบคเทอริโอเฟจซึ่งมีสารพันธุกรรมเป็น DNA",
    "rna": "ภาพแสดงเซลล์และไวรัสสี่ชนิด ภาพใดคือไวรัสที่มีสารพันธุกรรมเป็น RNA",
    "bare": "ภาพแสดงเซลล์และไวรัสสี่ชนิด ภาพใดคือเซลล์ที่ไม่มีเยื่อหุ้มนิวเคลียส",
    "nucleus": "ภาพแสดงเซลล์และไวรัสสี่ชนิด ภาพใดคือเซลล์ยูแคริโอต",
}


@question_type("biology.posn2564_q38", display_name={"th": "เซลล์กับไวรัส"},
               level=LEVEL, subject=SUBJECT, topic="อาณาจักรมอเนอรา")
class CellsAndViruses(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CELL_PANELS), rng.choice(tuple(GERM_STEMS))
        return _panel(
            38, GERM_STEMS[case], spec, q38.solve(case=case, parts=spec.parts),
            "ดูว่ามีไซโทพลาซึมหรือไม่ มีนิวเคลียสหรือไม่ และสีของสารพันธุกรรม",
            "อาณาจักรมอเนอรา", "ภาพเซลล์และไวรัสสี่ชนิด A ถึง D")


SPORE_STEMS = {
    "zygo": "ภาพแสดงการสร้างสปอร์ของฟังไจสี่กลุ่ม ภาพใดคือราดำที่ไฮฟาไม่มีผนังกั้น",
    "basidium": "ภาพแสดงการสร้างสปอร์ของฟังไจสี่กลุ่ม ภาพใดสร้างเบสิดิโอสปอร์",
    "ascus": "ภาพแสดงการสร้างสปอร์ของฟังไจสี่กลุ่ม ภาพใดสร้างแอสโคสปอร์",
    "swims": "ภาพแสดงการสร้างสปอร์ของฟังไจสี่กลุ่ม ภาพใดคือไคทริดที่มีสปอร์เคลื่อนที่ได้",
}


@question_type("biology.posn2564_q39", display_name={"th": "กลุ่มของฟังไจกับสปอร์"},
               level=LEVEL, subject=SUBJECT, topic="อาณาจักรฟังไจ")
class SporeMakers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SPORE_PANELS), rng.choice(tuple(SPORE_STEMS))
        return _panel(
            39, SPORE_STEMS[case], spec, q39.solve(case=case, parts=spec.parts),
            "นับสปอร์และดูที่เกิด: บนฐาน ในถุง ในผนังหนา หรือว่ายน้ำได้",
            "อาณาจักรฟังไจ", "ภาพการสร้างสปอร์ของฟังไจสี่กลุ่ม A ถึง D")


PLAN_STEMS = {
    "jointed": "ภาพแสดงสัตว์สี่ชนิด ภาพใดมีโครงร่างแข็งภายนอกที่มีไคทิน รยางค์เป็นข้อต่อ และระบบเลือดแบบเปิด",
    "closed": "ภาพแสดงสัตว์สี่ชนิด ภาพใดมีลำตัวเป็นปล้องและมีระบบเลือดแบบปิด",
    "foot": "ภาพแสดงสัตว์สี่ชนิด ภาพใดมีเปลือกหินปูน และใช้เท้ากล้ามเนื้อแผ่นเดียวเคลื่อนที่",
    "water": "ภาพแสดงสัตว์สี่ชนิด ภาพใดใช้ระบบท่อน้ำและทิวบ์ฟีตในการเคลื่อนที่",
}


@question_type("biology.posn2564_q40", display_name={"th": "ลักษณะของไฟลัมสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class FourBodyPlans(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PLAN_PANELS), rng.choice(tuple(PLAN_STEMS))
        return _panel(
            40, PLAN_STEMS[case], spec, q40.solve(case=case, parts=spec.parts),
            "ดูสิ่งปกคลุมร่างกายและรยางค์ก่อน แล้วจึงนึกถึงระบบเลือด",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพสัตว์สี่ชนิด A ถึง D")


PROTIST_STEMS = {
    "partner": "ภาพแสดงโพรทิสต์สี่ชนิด ภาพใดมีการดำรงชีวิตแบบพึ่งพากับสัตว์",
    "mass": "ภาพแสดงโพรทิสต์สี่ชนิด ภาพใดคือระยะพลาสโมเดียมของราเมือก",
    "colony": "ภาพแสดงโพรทิสต์สี่ชนิด ภาพใดคือโพรทิสต์ที่อยู่รวมกันเป็นโคโลนี",
    "glass": "ภาพแสดงโพรทิสต์สี่ชนิด ภาพใดคือไดอะตอมซึ่งมีผนังเซลล์เป็นซิลิกา",
}


@question_type("biology.posn2564_q41", display_name={"th": "ความหลากหลายของโพรทิสต์"},
               level=LEVEL, subject=SUBJECT, topic="อาณาจักรโพรทิสตา")
class PartnerOrThief(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PROTIST_PANELS), rng.choice(tuple(PROTIST_STEMS))
        return _panel(
            41, PROTIST_STEMS[case], spec, q41.solve(case=case, parts=spec.parts),
            "ดูว่าเป็นเซลล์เดียว โคโลนี หรือมวลที่มีหลายนิวเคลียส และอาศัยอยู่ที่ใด",
            "อาณาจักรโพรทิสตา", "ภาพโพรทิสต์สี่ชนิด A ถึง D")


PART_STEMS = {
    "one_set": "ภาพแสดงโครงสร้างของพืชสี่แบบ ส่วนที่สีจางไม่ใช่ส่วนที่ถาม ภาพใดคือแกมีโทไฟต์ที่มีโครโมโซมชุดเดียว",
    "two_sets": "ภาพแสดงโครงสร้างของพืชสี่แบบ ส่วนที่สีจางไม่ใช่ส่วนที่ถาม ภาพใดคือสปอโรไฟต์ของมอส",
    "naked": "ภาพแสดงโครงสร้างของพืชสี่แบบ ส่วนที่สีจางไม่ใช่ส่วนที่ถาม ภาพใดคือเมล็ดของแปะก๊วยที่ไม่มีรังไข่หุ้ม",
    "fruit": "ภาพแสดงโครงสร้างของพืชสี่แบบ ส่วนที่สีจางไม่ใช่ส่วนที่ถาม ภาพใดคือผลของพืชดอก",
}


@question_type("biology.posn2564_q42", display_name={"th": "วัฏจักรชีวิตของมอสและเมล็ดของพืช"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class MossAndSeeds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PART_PANELS), rng.choice(tuple(PART_STEMS))
        return _panel(
            42, PART_STEMS[case], spec, q42.solve(case=case, parts=spec.parts),
            "ต้นมอสสีเขียวเป็นแกมีโทไฟต์ ก้านและแคปซูลเป็นสปอโรไฟต์ แปะก๊วยเป็นพืชเมล็ดเปลือย",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพโครงสร้างของพืชสี่แบบ A ถึง D")


HYDRA_STEMS = {
    "sexual": "ภาพแสดงไฮดราสี่ตัว ภาพใดคือการสืบพันธุ์แบบอาศัยเพศ",
    "bud": "ภาพแสดงไฮดราสี่ตัว ภาพใดคือการแตกหน่อ",
    "eating": "ภาพแสดงไฮดราสี่ตัว ภาพใดคือการจับเหยื่อเข้าสู่ช่องแกสโตรวาสคิวลาร์",
    "emptying": "ภาพแสดงไฮดราสี่ตัว ภาพใดคือการขับกากอาหารออกทางช่องปาก",
}


@question_type("biology.posn2564_q43", display_name={"th": "การดำรงชีวิตของไฮดรา"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class PolypLife(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(HYDRA_PANELS), rng.choice(tuple(HYDRA_STEMS))
        return _panel(
            43, HYDRA_STEMS[case], spec, q43.solve(case=case, parts=spec.parts),
            "ดูสิ่งที่งอกจากข้างลำตัว และดูทิศของสิ่งที่ผ่านช่องปาก",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพไฮดราสี่ตัว A ถึง D")


CHILL_STEMS = {
    "skin": "ภาพแสดงการตอบสนองต่อความเย็นของร่างกายสี่แบบ ภาพใดลดการสูญเสียความร้อนโดยให้เลือดไปที่ผิวน้อยลง",
    "adrenal": "ภาพแสดงการตอบสนองต่อความเย็นของร่างกายสี่แบบ ภาพใดคือต่อมที่หลั่งเอพิเนฟริน",
    "thyroid": "ภาพแสดงการตอบสนองต่อความเย็นของร่างกายสี่แบบ ภาพใดคือต่อมที่หลั่งไทรอกซินเพื่อเพิ่มเมแทบอลิซึม",
    "shiver": "ภาพแสดงการตอบสนองต่อความเย็นของร่างกายสี่แบบ ภาพใดสร้างความร้อนโดยการหดตัวถี่ ๆ",
}


@question_type("biology.posn2564_q44", display_name={"th": "การตอบสนองต่อความเย็น"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class ColdBody(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHILL_PANELS), rng.choice(tuple(CHILL_STEMS))
        return _panel(
            44, CHILL_STEMS[case], spec, q44.solve(case=case, parts=spec.parts),
            "ต่อมหมวกไตอยู่บนไต ต่อมไทรอยด์อยู่หน้าหลอดลม",
            "ระบบต่อมไร้ท่อ", "ภาพอวัยวะสี่แบบ A ถึง D")


FILTER_STEMS = {
    "stopped": "ภาพแสดงแรงดันที่โกลเมอรูลัสของคนสี่คน หน่วยเป็นมิลลิเมตรปรอท ภาพใดแรงดันกรองสุทธิเป็นศูนย์",
    "most": "ภาพแสดงแรงดันที่โกลเมอรูลัสของคนสี่คน หน่วยเป็นมิลลิเมตรปรอท ภาพใดกรองได้เร็วที่สุด",
    "ten": "ภาพแสดงแรงดันที่โกลเมอรูลัสของคนสี่คน หน่วยเป็นมิลลิเมตรปรอท ภาพใดมีแรงดันกรองสุทธิ 10 มิลลิเมตรปรอท",
    "three": "ภาพแสดงแรงดันที่โกลเมอรูลัสของคนสี่คน หน่วยเป็นมิลลิเมตรปรอท ภาพใดมีแรงดันกรองสุทธิ 3 มิลลิเมตรปรอท",
}


@question_type("biology.posn2564_q45", display_name={"th": "แรงดันกรองที่โกลเมอรูลัส"},
               level=LEVEL, subject=SUBJECT, topic="ระบบขับถ่าย")
class ThroughTheFilter(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FILTER_PANELS), rng.choice(tuple(FILTER_STEMS))
        return _panel(
            45, FILTER_STEMS[case], spec, q45.solve(case=case, parts=spec.parts),
            "แรงดันกรองสุทธิ = แรงดันเลือด − แรงดันในโบว์แมนส์แคปซูล − แรงดึงของโปรตีนในเลือด",
            "ระบบขับถ่าย", "ภาพโกลเมอรูลัสสี่ภาพ A ถึง D")


ION_STEMS = {
    "potassium": "ภาพแสดงสารสี่ชนิดในเซลล์และนอกเซลล์ ภาพใดคือโพแทสเซียม",
    "sodium": "ภาพแสดงสารสี่ชนิดในเซลล์และนอกเซลล์ ภาพใดคือโซเดียม",
    "chloride": "ภาพแสดงสารสี่ชนิดในเซลล์และนอกเซลล์ ภาพใดคือคลอไรด์",
    "protein": "ภาพแสดงสารสี่ชนิดในเซลล์และนอกเซลล์ ภาพใดคือโปรตีนประจุลบในไซโทซอล",
}


@question_type("biology.posn2564_q46", display_name={"th": "อิเล็กโทรไลต์ในเซลล์และนอกเซลล์"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงสารผ่านเซลล์")
class SaltsInAndOut(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ION_PANELS), rng.choice(tuple(ION_STEMS))
        return _panel(
            46, ION_STEMS[case], spec, q46.solve(case=case, parts=spec.parts),
            "ดูประจุก่อน แล้วดูว่าอยู่ในเซลล์หรือนอกเซลล์มากกว่า",
            "การลำเลียงสารผ่านเซลล์", "ภาพสารสี่ชนิดในและนอกเซลล์ A ถึง D")


WATER_STEMS = {
    "dry": "ภาพแสดงท่อรวมและปริมาณปัสสาวะของคนสี่คน ภาพใดคือคนที่ร่างกายขาดน้ำ",
    "drank": "ภาพแสดงท่อรวมและปริมาณปัสสาวะของคนสี่คน ภาพใดคือคนที่เพิ่งดื่มน้ำมาก",
    "deaf": "ภาพแสดงท่อรวมและปริมาณปัสสาวะของคนสี่คน ภาพใดคือคนที่ท่อรวมไม่ตอบสนองต่อ ADH",
    "usual": "ภาพแสดงท่อรวมและปริมาณปัสสาวะของคนสี่คน ภาพใดคือคนที่ดื่มน้ำพอดีและท่อรวมทำงานปกติ",
}


@question_type("biology.posn2564_q47", display_name={"th": "ADH กับปริมาณปัสสาวะ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบขับถ่าย")
class WaterAndUrine(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WATER_PANELS), rng.choice(tuple(WATER_STEMS))
        return _panel(
            47, WATER_STEMS[case], spec, q47.solve(case=case, parts=spec.parts),
            "ADH ทำให้ท่อรวมดูดน้ำกลับมากขึ้น ปัสสาวะจึงน้อยและเข้มข้น",
            "ระบบขับถ่าย", "ภาพท่อรวมและปัสสาวะสี่ภาพ A ถึง D")


PHAGE_STEMS = {
    "young_a": "ภาพแสดงไวรัสสี่แบบ ไวรัสแต่ละตัวประกอบจาก DNA และโปรตีนหุ้ม ภาพใดคือไวรัสรุ่นถัดไป เมื่อไวรัสที่มี DNA ชนิด A และโปรตีนชนิด B เข้าสู่เซลล์",
    "young_b": "ภาพแสดงไวรัสสี่แบบ ไวรัสแต่ละตัวประกอบจาก DNA และโปรตีนหุ้ม ภาพใดคือไวรัสรุ่นถัดไป เมื่อไวรัสที่มี DNA ชนิด B และโปรตีนชนิด A เข้าสู่เซลล์",
    "mixed_a": "ภาพแสดงไวรัสสี่แบบ ไวรัสแต่ละตัวประกอบจาก DNA และโปรตีนหุ้ม ภาพใดคือไวรัสลูกผสมที่จะให้รุ่นถัดไปเป็นชนิด A ทั้งหมด",
    "mixed_b": "ภาพแสดงไวรัสสี่แบบ ไวรัสแต่ละตัวประกอบจาก DNA และโปรตีนหุ้ม ภาพใดคือไวรัสลูกผสมที่จะให้รุ่นถัดไปเป็นชนิด B ทั้งหมด",
}


@question_type("biology.posn2564_q48", display_name={"th": "ไวรัสที่มี DNA และโปรตีนต่างชนิดกัน"},
               level=LEVEL, subject=SUBJECT, topic="อาณาจักรมอเนอรา")
class MixedPhage(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PHAGE_PANELS), rng.choice(tuple(PHAGE_STEMS))
        return _panel(
            48, PHAGE_STEMS[case], spec, q48.solve(case=case, parts=spec.parts),
            "DNA เข้าสู่เซลล์และสั่งสร้างทั้ง DNA และโปรตีนของรุ่นถัดไป ส่วนโปรตีนหุ้มเดิมอยู่นอกเซลล์",
            "อาณาจักรมอเนอรา", "ภาพไวรัสสี่แบบ A ถึง D")


MESSAGE_STEMS = {
    "load": "ภาพแสดงขั้นตอนการแสดงออกของยีนในยีสต์ ภาพใดคือการเติมกรดอะมิโนที่จำเพาะให้ tRNA",
    "splice": "ภาพแสดงขั้นตอนการแสดงออกของยีนในยีสต์ ภาพใดคือการตัดแต่ง pre-mRNA",
    "copy": "ภาพแสดงขั้นตอนการแสดงออกของยีนในยีสต์ ภาพใดคือการถอดรหัส",
    "read": "ภาพแสดงขั้นตอนการแสดงออกของยีนในยีสต์ ภาพใดคือการแปลรหัส",
}


@question_type("biology.posn2564_q49", display_name={"th": "การแสดงออกของยีนในยูแคริโอต"},
               level=LEVEL, subject=SUBJECT, topic="สารพันธุกรรม")
class YeastMessage(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MESSAGE_PANELS), rng.choice(tuple(MESSAGE_STEMS))
        return _panel(
            49, MESSAGE_STEMS[case], spec, q49.solve(case=case, parts=spec.parts),
            "มองหา DNA สองสาย ท่อนที่ถูกตัดออก tRNA หรือไรโบโซม",
            "สารพันธุกรรม", "ภาพขั้นตอนการแสดงออกของยีนสี่ขั้น A ถึง D")


PIPE_STEMS = {
    "sieve": "ภาพแสดงเซลล์พืชสี่ชนิดเมื่อเจริญเต็มที่ ภาพใดไม่มีนิวเคลียสและไม่มีผนังเซลล์ทุติยภูมิ",
    "vessel": "ภาพแสดงเซลล์พืชสี่ชนิดเมื่อเจริญเต็มที่ ภาพใดมีปลายเซลล์เปิดทะลุให้น้ำไหลต่อเนื่อง",
    "tracheid": "ภาพแสดงเซลล์พืชสี่ชนิดเมื่อเจริญเต็มที่ ภาพใดปลายเรียวและส่งน้ำผ่านรูบนผนังเท่านั้น",
    "nucleus": "ภาพแสดงเซลล์พืชสี่ชนิดเมื่อเจริญเต็มที่ ภาพใดยังมีนิวเคลียสของตนเอง",
}


@question_type("biology.posn2564_q50", display_name={"th": "เซลล์ในเนื้อเยื่อลำเลียง"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อพืช")
class TwoPipeCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PIPE_PANELS), rng.choice(tuple(PIPE_STEMS))
        return _panel(
            50, PIPE_STEMS[case], spec, q50.solve(case=case, parts=spec.parts),
            "ผนังทุติยภูมิหนาเป็นสีน้ำตาล เซลล์หลอดตะแกรงมีเซลล์คอมพาเนียนอยู่ข้าง ๆ",
            "เนื้อเยื่อพืช", "ภาพเซลล์พืชสี่ชนิด A ถึง D")


PLASMID_STEMS = {
    "carry": "ภาพแสดงการใช้พลาสมิดโคลนยีนสี่ขั้นตอน ภาพใดคือขั้นที่พลาสมิดพายีนใหม่เข้าสู่เซลล์",
    "cut": "ภาพแสดงการใช้พลาสมิดโคลนยีนสี่ขั้นตอน ภาพใดคือการใช้เอนไซม์ตัดจำเพาะ",
    "seal": "ภาพแสดงการใช้พลาสมิดโคลนยีนสี่ขั้นตอน ภาพใดคือการใช้ DNA ไลเกส",
    "select": "ภาพแสดงการใช้พลาสมิดโคลนยีนสี่ขั้นตอน ภาพใดคือการคัดเลือกเซลล์ที่ได้รับพลาสมิด",
}


@question_type("biology.posn2564_q51", display_name={"th": "พลาสมิดกับการโคลนยีน"},
               level=LEVEL, subject=SUBJECT, topic="เทคโนโลยีทางดีเอ็นเอ")
class PlasmidUses(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PLASMID_PANELS), rng.choice(tuple(PLASMID_STEMS))
        return _panel(
            51, PLASMID_STEMS[case], spec, q51.solve(case=case, parts=spec.parts),
            "ลำดับคือ ตัด เชื่อม นำเข้าเซลล์ แล้วคัดเลือกบนอาหารที่มียาปฏิชีวนะ",
            "เทคโนโลยีทางดีเอ็นเอ", "ภาพการใช้พลาสมิดสี่ขั้นตอน A ถึง D")


COPY_STEMS = {
    "rna": "ภาพแสดงการสร้าง DNA ในหลอดทดลองสามขั้นตอนและในเซลล์หนึ่งภาพ ภาพใดใช้ไพรเมอร์ที่เป็น RNA",
    "pair": "ภาพแสดงการสร้าง DNA ในหลอดทดลองสามขั้นตอนและในเซลล์หนึ่งภาพ ภาพใดคือขั้นที่ไพรเมอร์จับกับสาย DNA แม่แบบ",
    "part": "ภาพแสดงการสร้าง DNA ในหลอดทดลองสามขั้นตอนและในเซลล์หนึ่งภาพ ภาพใดคือขั้นแยกสาย DNA ด้วยความร้อน",
    "build": "ภาพแสดงการสร้าง DNA ในหลอดทดลองสามขั้นตอนและในเซลล์หนึ่งภาพ ภาพใดคือขั้นที่เอนไซม์ทนความร้อนต่อสาย DNA",
}


@question_type("biology.posn2564_q52", display_name={"th": "ขั้นตอนของพีซีอาร์"},
               level=LEVEL, subject=SUBJECT, topic="เทคโนโลยีทางดีเอ็นเอ")
class CopyingInATube(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(COPY_PANELS), rng.choice(tuple(COPY_STEMS))
        return _panel(
            52, COPY_STEMS[case], spec, q52.solve(case=case, parts=spec.parts),
            "พีซีอาร์มีสามขั้น: 95 แยกสาย 55 ไพรเมอร์จับ 72 ต่อสาย",
            "เทคโนโลยีทางดีเอ็นเอ", "ภาพการสร้าง DNA สี่ภาพ A ถึง D")


CUT_STEMS = {
    "mono_root": "ภาพแสดงรากและลำต้นอ่อนของพืชตัดขวาง ภาพใดคือรากของพืชใบเลี้ยงเดี่ยว",
    "di_root": "ภาพแสดงรากและลำต้นอ่อนของพืชตัดขวาง ภาพใดคือรากของพืชใบเลี้ยงคู่",
    "mono_stem": "ภาพแสดงรากและลำต้นอ่อนของพืชตัดขวาง ภาพใดคือลำต้นของพืชใบเลี้ยงเดี่ยว",
    "di_stem": "ภาพแสดงรากและลำต้นอ่อนของพืชตัดขวาง ภาพใดคือลำต้นของพืชใบเลี้ยงคู่",
}


@question_type("biology.posn2564_q53", display_name={"th": "โครงสร้างภายในของรากและลำต้น"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อพืช")
class RootAndStemCuts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CUT_PANELS), rng.choice(tuple(CUT_STEMS))
        return _panel(
            53, CUT_STEMS[case], spec, q53.solve(case=case, parts=spec.parts),
            "รากมีเนื้อเยื่อลำเลียงรวมอยู่กลาง ลำต้นมีมัดท่อลำเลียงแยกเป็นมัด",
            "เนื้อเยื่อพืช", "ภาพรากและลำต้นตัดขวางสี่ภาพ A ถึง D")


LEAF_STEMS = {
    "floating": "ภาพแสดงใบของพืชสี่ชนิดตัดขวาง ภาพใดคือใบที่ลอยอยู่บนผิวน้ำ",
    "sunk": "ภาพแสดงใบของพืชสี่ชนิดตัดขวาง ภาพใดคือใบที่จมอยู่ใต้น้ำ",
    "desert": "ภาพแสดงใบของพืชสี่ชนิดตัดขวาง ภาพใดคือใบของพืชในที่แห้งแล้ง",
    "land": "ภาพแสดงใบของพืชสี่ชนิดตัดขวาง ภาพใดคือใบของพืชบกทั่วไป",
}


@question_type("biology.posn2564_q54", display_name={"th": "โครงสร้างใบกับสิ่งแวดล้อม"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของพืช")
class WetAndDryLeaf(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LEAF_PANELS), rng.choice(tuple(LEAF_STEMS))
        return _panel(
            54, LEAF_STEMS[case], spec, q54.solve(case=case, parts=spec.parts),
            "ดูความหนาของคิวทิเคิลสีเหลือง ตำแหน่งปากใบ และช่องอากาศ",
            "โครงสร้างของพืช", "ภาพใบตัดขวางสี่ชนิด A ถึง D")


GROWTH_STEMS = {
    "wider": "ภาพแสดงการเปลี่ยนแปลงของพืชสี่แบบ ภาพใดคือการเติบโตทุติยภูมิ",
    "bud": "ภาพแสดงการเปลี่ยนแปลงของพืชสี่แบบ ภาพใดคือการเจริญของตาข้าง",
    "sprout": "ภาพแสดงการเปลี่ยนแปลงของพืชสี่แบบ ภาพใดคือการงอกของราก",
    "fading": "ภาพแสดงการเปลี่ยนแปลงของพืชสี่แบบ ภาพใดคือการสลายของคลอโรฟิลล์ในใบแก่",
}


@question_type("biology.posn2564_q55", display_name={"th": "การเติบโตทุติยภูมิ"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อพืช")
class GrowingWider(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GROWTH_PANELS), rng.choice(tuple(GROWTH_STEMS))
        return _panel(
            55, GROWTH_STEMS[case], spec, q55.solve(case=case, parts=spec.parts),
            "การเติบโตทุติยภูมิเกิดจากแคมเบียมและทำให้หนาขึ้น",
            "เนื้อเยื่อพืช", "ภาพการเปลี่ยนแปลงของพืชสี่แบบ A ถึง D")


LIGHT_STEMS = {
    "donor": "ภาพแสดงปฏิกิริยาแสงที่เยื่อไทลาคอยด์ หมายเลขใดคือบริเวณที่น้ำให้อิเล็กตรอน",
    "taker": "ภาพแสดงปฏิกิริยาแสงที่เยื่อไทลาคอยด์ หมายเลขใดคือบริเวณที่ NADP⁺ รับอิเล็กตรอน",
    "atp": "ภาพแสดงปฏิกิริยาแสงที่เยื่อไทลาคอยด์ หมายเลขใดสร้าง ATP จากการไหลของโปรตอน",
    "again": "ภาพแสดงปฏิกิริยาแสงที่เยื่อไทลาคอยด์ หมายเลขใดคือระบบแสง I ที่กระตุ้นอิเล็กตรอนอีกครั้ง",
}


@question_type("biology.posn2564_q56", display_name={"th": "น้ำในปฏิกิริยาแสง"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class WaterSplitting(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LIGHT_PLATES), rng.choice(tuple(LIGHT_STEMS))
        return _numbered(
            56, LIGHT_STEMS[case], spec, q56.solve(case=case, parts=spec.parts),
            "อิเล็กตรอนเริ่มจากน้ำ ผ่านระบบแสง II ระบบแสง I แล้วไปที่ NADP⁺",
            "การสังเคราะห์ด้วยแสง", "ภาพเยื่อไทลาคอยด์ มีหมายเลข 1 ถึง 4")


CYCLE_STEMS = {
    "sugar": "ภาพแสดงวัฏจักรคัลวิน วงกลม C คืออะตอมคาร์บอน หมายเลขใดคือน้ำตาลที่เป็นผลิตภัณฑ์โดยตรงของวัฏจักร",
    "acid": "ภาพแสดงวัฏจักรคัลวิน วงกลม C คืออะตอมคาร์บอน หมายเลขใดคือ 3-ฟอสโฟกลีเซอเรต (3-PGA) ซึ่งเกิดหลังตรึง CO₂",
    "taker": "ภาพแสดงวัฏจักรคัลวิน วงกลม C คืออะตอมคาร์บอน หมายเลขใดคือ RuBP ซึ่งเป็นตัวรับ CO₂",
    "six": "ภาพแสดงวัฏจักรคัลวิน วงกลม C คืออะตอมคาร์บอน หมายเลขใดคือสารที่สร้างขึ้นภายหลังจากน้ำตาลคาร์บอน 3 อะตอมสองโมเลกุล",
}


@question_type("biology.posn2564_q57", display_name={"th": "ผลิตภัณฑ์ของวัฏจักรคัลวิน"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class CalvinProducts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CYCLE_PLATES), rng.choice(tuple(CYCLE_STEMS))
        return _numbered(
            57, CYCLE_STEMS[case], spec, q57.solve(case=case, parts=spec.parts),
            "CO₂ รวมกับสารคาร์บอน 5 ได้กรดคาร์บอน 3 แล้วใช้ ATP และ NADPH เปลี่ยนเป็นน้ำตาลคาร์บอน 3",
            "การสังเคราะห์ด้วยแสง", "ภาพวัฏจักรคัลวิน มีหมายเลข 1 ถึง 4")


SUGAR_STEMS = {
    "travel": "ภาพแสดงคาร์โบไฮเดรตสี่ชนิดในพืช ภาพใดคือสารที่พืชส่วนใหญ่ลำเลียงในโฟลเอ็ม",
    "store": "ภาพแสดงคาร์โบไฮเดรตสี่ชนิดในพืช ภาพใดคือสารที่พืชสะสมไว้ในพลาสติด",
    "leaves": "ภาพแสดงคาร์โบไฮเดรตสี่ชนิดในพืช ภาพใดคือสารที่ออกจากคลอโรพลาสต์สู่ไซโทซอล",
    "fuel": "ภาพแสดงคาร์โบไฮเดรตสี่ชนิดในพืช ภาพใดคือสารตั้งต้นของไกลโคลิซิส",
}


@question_type("biology.posn2564_q58", display_name={"th": "คาร์โบไฮเดรตที่พืชลำเลียง"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class SugarInTheSieve(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SUGAR_PANELS), rng.choice(tuple(SUGAR_STEMS))
        return _panel(
            58, SUGAR_STEMS[case], spec, q58.solve(case=case, parts=spec.parts),
            "น้ำตาลที่ลำเลียงเป็นไดแซ็กคาไรด์ คือมีสองวง",
            "การลำเลียงของพืช", "ภาพคาร์โบไฮเดรตสี่ชนิด A ถึง D")


WARMING_STEMS = {
    "cool": "กราฟแสดงอัตราการสังเคราะห์ด้วยแสง ของพืชสี่ชนิดที่อุณหภูมิต่าง ๆ พืชในภาพใดจะได้รับผลเสียก่อนชนิดอื่น เมื่ออากาศร้อนขึ้นจาก 15 องศาเซลเซียส",
    "hot": "กราฟแสดงอัตราการสังเคราะห์ด้วยแสง ของพืชสี่ชนิดที่อุณหภูมิต่าง ๆ ภาพใดคือพืชที่ทนร้อนที่สุด",
    "mild": "กราฟแสดงอัตราการสังเคราะห์ด้วยแสง ของพืชสี่ชนิดที่อุณหภูมิต่าง ๆ ภาพใดคือพืชที่สังเคราะห์ด้วยแสงได้ดีที่สุดที่ 25 องศาเซลเซียส",
    "warm": "กราฟแสดงอัตราการสังเคราะห์ด้วยแสง ของพืชสี่ชนิดที่อุณหภูมิต่าง ๆ ภาพใดคือพืชที่สังเคราะห์ด้วยแสงได้ดีที่สุดที่ 35 องศาเซลเซียส",
}


@question_type("biology.posn2564_q59", display_name={"th": "อุณหภูมิกับการสังเคราะห์ด้วยแสง"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class WarmingCurves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CURVE_PANELS), rng.choice(tuple(WARMING_STEMS))
        return _panel(
            59, WARMING_STEMS[case], spec, q59.solve(case=case, parts=spec.parts),
            "อ่านอุณหภูมิที่จุดสูงสุดของกราฟ เลยจุดนั้นไปอัตราจะลดลง",
            "การสังเคราะห์ด้วยแสง", "กราฟอัตราการสังเคราะห์ด้วยแสงสี่กราฟ A ถึง D")


WOOD_STEMS = {
    "alive": "ภาพแสดงเซลล์ในเนื้อเยื่อลำเลียงน้ำ หมายเลขใดยังมีชีวิตเมื่อเจริญเต็มที่",
    "wide": "ภาพแสดงเซลล์ในเนื้อเยื่อลำเลียงน้ำ หมายเลขใดคือเวสเซล",
    "narrow": "ภาพแสดงเซลล์ในเนื้อเยื่อลำเลียงน้ำ หมายเลขใดคือเทรคีด",
    "support": "ภาพแสดงเซลล์ในเนื้อเยื่อลำเลียงน้ำ หมายเลขใดคือไฟเบอร์ที่ให้ความแข็งแรง",
}


@question_type("biology.posn2564_q60", display_name={"th": "เซลล์ในไซเลม"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อพืช")
class WaterPipeWalls(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WOOD_PLATES), rng.choice(tuple(WOOD_STEMS))
        return _numbered(
            60, WOOD_STEMS[case], spec, q60.solve(case=case, parts=spec.parts),
            "เวสเซลกว้าง เทรคีดปลายเรียว ไฟเบอร์ผนังหนามาก พาเรงคิมามีนิวเคลียส",
            "เนื้อเยื่อพืช", "ภาพเนื้อเยื่อลำเลียงน้ำ มีหมายเลข 1 ถึง 4")


BAST_STEMS = {
    "dead": "ภาพแสดงเซลล์ในเนื้อเยื่อลำเลียงอาหาร หมายเลขใดเป็นเซลล์ที่ไม่มีชีวิตเมื่อเจริญเต็มที่",
    "sugar": "ภาพแสดงเซลล์ในเนื้อเยื่อลำเลียงอาหาร หมายเลขใดคือเซลล์หลอดตะแกรงที่ลำเลียงน้ำตาล",
    "helper": "ภาพแสดงเซลล์ในเนื้อเยื่อลำเลียงอาหาร หมายเลขใดคือเซลล์คอมพาเนียน",
    "store": "ภาพแสดงเซลล์ในเนื้อเยื่อลำเลียงอาหาร หมายเลขใดคือเซลล์พาเรงคิมาที่สะสมอาหาร",
}


@question_type("biology.posn2564_q61", display_name={"th": "เซลล์ในโฟลเอ็ม"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อพืช")
class FoodPipeTissue(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BAST_PLATES), rng.choice(tuple(BAST_STEMS))
        return _numbered(
            61, BAST_STEMS[case], spec, q61.solve(case=case, parts=spec.parts),
            "หลอดตะแกรงมีแผ่นตะแกรงคั่น เซลล์คอมพาเนียนอยู่ชิดกันและมีนิวเคลียสใหญ่",
            "เนื้อเยื่อพืช", "ภาพเนื้อเยื่อลำเลียงอาหาร มีหมายเลข 1 ถึง 4")


FLOW_STEMS = {
    "spring": "ภาพแสดงการลำเลียงในพืชสี่ภาวะ ภาพใดลำเลียงน้ำตาลขึ้นสู่ยอดที่กำลังผลิใบ",
    "pull": "ภาพแสดงการลำเลียงในพืชสี่ภาวะ ภาพใดน้ำขึ้นสู่ยอดด้วยแรงดึงจากการคายน้ำ",
    "push": "ภาพแสดงการลำเลียงในพืชสี่ภาวะ ภาพใดน้ำขึ้นด้วยแรงดันรากและเกิดหยดน้ำที่ขอบใบ",
    "summer": "ภาพแสดงการลำเลียงในพืชสี่ภาวะ ภาพใดลำเลียงน้ำตาลจากใบลงสู่ราก",
}


@question_type("biology.posn2564_q62", display_name={"th": "การลำเลียงน้ำและอาหารในพืช"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class UpAndDownPipes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FLOW_PANELS), rng.choice(tuple(FLOW_STEMS))
        return _panel(
            62, FLOW_STEMS[case], spec, q62.solve(case=case, parts=spec.parts),
            "สีของลูกศรบอกว่าเป็นน้ำหรือน้ำตาล ดูทิศทางและช่วงเวลา",
            "การลำเลียงของพืช", "ภาพการลำเลียงในพืชสี่ภาวะ A ถึง D")


PSI_STEMS = {
    "firm": "ภาพแสดงค่าศักย์ของตัวละลาย (Ψs) และศักย์แรงดัน (Ψp) ของน้ำสี่แห่ง ภาพใดมีศักย์น้ำ −0.2 เมกะพาสคัล",
    "limp": "ภาพแสดงค่าศักย์ของตัวละลาย (Ψs) และศักย์แรงดัน (Ψp) ของน้ำสี่แห่ง ภาพใดมีศักย์น้ำ −0.8 เมกะพาสคัล",
    "highest": "ภาพแสดงค่าศักย์ของตัวละลาย (Ψs) และศักย์แรงดัน (Ψp) ของน้ำสี่แห่ง ภาพใดมีศักย์น้ำสูงที่สุด",
    "lowest": "ภาพแสดงค่าศักย์ของตัวละลาย (Ψs) และศักย์แรงดัน (Ψp) ของน้ำสี่แห่ง ภาพใดมีศักย์น้ำต่ำที่สุด",
}


@question_type("biology.posn2564_q63", display_name={"th": "ศักย์น้ำของเซลล์พืช"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class WaterPotentialSteps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PSI_PANELS), rng.choice(tuple(PSI_STEMS))
        return _panel(
            63, PSI_STEMS[case], spec, q63.solve(case=case, parts=spec.parts),
            "ศักย์น้ำ Ψ = Ψs + Ψp น้ำไหลจากที่ศักย์สูงไปที่ศักย์ต่ำ",
            "การลำเลียงของพืช", "ภาพน้ำและเซลล์สี่แห่ง A ถึง D")


LANE_STEMS = {
    "primary": "ชายจีโนไทป์ Aa แอลลีล A ให้ชิ้น DNA ขนาด 1000 คู่เบส แอลลีล a ให้ขนาด 500 คู่เบส ภาพแสดงแถบ DNA จากเซลล์อัณฑะสี่เซลล์ ภาพใดคือสเปอร์มาโทไซต์ระยะแรก",
    "secondary": "ชายจีโนไทป์ Aa แอลลีล A ให้ชิ้น DNA ขนาด 1000 คู่เบส แอลลีล a ให้ขนาด 500 คู่เบส ภาพแสดงแถบ DNA จากเซลล์อัณฑะสี่เซลล์ ภาพใดคือสเปอร์มาโทไซต์ระยะที่สอง",
    "sperm": "ชายจีโนไทป์ Aa แอลลีล A ให้ชิ้น DNA ขนาด 1000 คู่เบส แอลลีล a ให้ขนาด 500 คู่เบส ภาพแสดงแถบ DNA จากเซลล์อัณฑะสี่เซลล์ ภาพใดคือสเปิร์ม",
    "body": "ชายจีโนไทป์ Aa แอลลีล A ให้ชิ้น DNA ขนาด 1000 คู่เบส แอลลีล a ให้ขนาด 500 คู่เบส ภาพแสดงแถบ DNA จากเซลล์อัณฑะสี่เซลล์ ภาพใดคือสเปอร์มาโทโกเนียมก่อนจำลอง DNA",
}


@question_type("biology.posn2564_q64", display_name={"th": "แถบ DNA ของเซลล์ในอัณฑะ"},
               level=LEVEL, subject=SUBJECT, topic="การแบ่งเซลล์")
class SpermGelLanes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LANE_PANELS), rng.choice(tuple(LANE_STEMS))
        return _panel(
            64, LANE_STEMS[case], spec, q64.solve(case=case, parts=spec.parts),
            "แถบหนาคือมีสองชุดหลังจำลอง DNA แถบเดียวคือแยกฮอมอโลกัสโครโมโซมแล้ว",
            "การแบ่งเซลล์", "ภาพเจลสี่ภาพ A ถึง D")


SIGNAL_STEMS = {
    "hcg": "ภาพแสดงการทำงานของฮอร์โมนเพศหญิงสี่ชนิด ภาพใดคือ hCG ที่ยับยั้งการสลายของคอร์ปัสลูเทียม",
    "fsh": "ภาพแสดงการทำงานของฮอร์โมนเพศหญิงสี่ชนิด ภาพใดคือ FSH",
    "estrogen": "ภาพแสดงการทำงานของฮอร์โมนเพศหญิงสี่ชนิด ภาพใดคืออีสโทรเจน",
    "lh": "ภาพแสดงการทำงานของฮอร์โมนเพศหญิงสี่ชนิด ภาพใดคือการเพิ่มขึ้นอย่างรวดเร็วของ LH",
}


@question_type("biology.posn2564_q65", display_name={"th": "ฮอร์โมนกับคอร์ปัสลูเทียม"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และฮอร์โมน")
class FourCycleSignals(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SIGNAL_PANELS), rng.choice(tuple(SIGNAL_STEMS))
        return _panel(
            65, SIGNAL_STEMS[case], spec, q65.solve(case=case, parts=spec.parts),
            "ดูแหล่งสร้างทางซ้าย แล้วดูผลที่อวัยวะทางขวา",
            "การสืบพันธุ์และฮอร์โมน", "ภาพการทำงานของฮอร์โมนสี่ชนิด A ถึง D")


AGE_STEMS = {
    "settles": "ภาพแสดงการเจริญของมนุษย์สี่ระยะ ภาพใดคือระยะที่เริ่มฝังตัวที่ผนังมดลูก",
    "first": "ภาพแสดงการเจริญของมนุษย์สี่ระยะ ภาพใดคือไซโกตหลังการปฏิสนธิ",
    "ball": "ภาพแสดงการเจริญของมนุษย์สี่ระยะ ภาพใดคือมอรูลา",
    "late": "ภาพแสดงการเจริญของมนุษย์สี่ระยะ ภาพใดคือระยะฟีตัส",
}


@question_type("biology.posn2564_q66", display_name={"th": "ระยะเอ็มบริโอที่ฝังตัว"},
               level=LEVEL, subject=SUBJECT, topic="การเจริญของเอ็มบริโอ")
class HumanEmbryoAges(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(AGE_PANELS), rng.choice(tuple(AGE_STEMS))
        return _panel(
            66, AGE_STEMS[case], spec, q66.solve(case=case, parts=spec.parts),
            "ระยะที่ฝังตัวมีช่องว่างภายในและมีกลุ่มเซลล์ด้านใน",
            "การเจริญของเอ็มบริโอ", "ภาพการเจริญของมนุษย์สี่ระยะ A ถึง D")


PART_OF_SPERM_STEMS = {
    "nucleus": "ภาพแสดงสเปิร์มของมนุษย์และหางตัดขวาง หมายเลขใดมีโครมาทินที่ขดแน่นมาก",
    "cap": "ภาพแสดงสเปิร์มของมนุษย์และหางตัดขวาง หมายเลขใดมีเอนไซม์สลายโซนาเพลลูซิดา",
    "power": "ภาพแสดงสเปิร์มของมนุษย์และหางตัดขวาง หมายเลขใดมีเอนไซม์ไพรูเวตดีไฮโดรจีเนส",
    "tail": "ภาพแสดงสเปิร์มของมนุษย์และหางตัดขวาง หมายเลขใดมีไมโครทิวบูลเรียงตัวแบบ 9 + 2",
}


@question_type("biology.posn2564_q67", display_name={"th": "ส่วนประกอบของสเปิร์ม"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และฮอร์โมน")
class FourPartsOfASperm(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SPERM_PLATES), rng.choice(tuple(PART_OF_SPERM_STEMS))
        return _numbered(
            67, PART_OF_SPERM_STEMS[case], spec, q67.solve(case=case, parts=spec.parts),
            "ปลายหัวเป็นอะโครโซม กลางหัวเป็นนิวเคลียส ส่วนกลางมีไมโทคอนเดรีย",
            "การสืบพันธุ์และฮอร์โมน", "ภาพสเปิร์ม มีหมายเลข 1 ถึง 4")


COAT_STEMS = {
    "zona": "ภาพแสดงเซลล์ไข่ของมนุษย์และสิ่งที่ล้อมรอบ หมายเลขใดชักนำให้สเปิร์มเกิดปฏิกิริยาอะโครโซม",
    "polar": "ภาพแสดงเซลล์ไข่ของมนุษย์และสิ่งที่ล้อมรอบ หมายเลขใดคือโพลาร์บอดี",
    "space": "ภาพแสดงเซลล์ไข่ของมนุษย์และสิ่งที่ล้อมรอบ หมายเลขใดคือช่องระหว่าง เยื่อหุ้มเซลล์ไข่กับโซนาเพลลูซิดา",
    "egg": "ภาพแสดงเซลล์ไข่ของมนุษย์และสิ่งที่ล้อมรอบ หมายเลขใดคือไซโทพลาซึมของเซลล์ไข่",
}


@question_type("biology.posn2564_q68", display_name={"th": "สิ่งที่ห่อหุ้มเซลล์ไข่"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และฮอร์โมน")
class EggCoats(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(COAT_PLATES), rng.choice(tuple(COAT_STEMS))
        return _numbered(
            68, COAT_STEMS[case], spec, q68.solve(case=case, parts=spec.parts),
            "โซนาเพลลูซิดาเป็นชั้นใสหนาที่ล้อมเซลล์ไข่",
            "การสืบพันธุ์และฮอร์โมน", "ภาพเซลล์ไข่ มีหมายเลข 1 ถึง 4")


LAYER_STEMS = {
    "rod": "ภาพแสดงเอ็มบริโอกบผ่าตามยาว หมายเลขใดเจริญจากมีโซเดิร์ม",
    "gut": "ภาพแสดงเอ็มบริโอกบผ่าตามยาว หมายเลขใดเจริญจากเอนโดเดิร์ม",
    "tube": "ภาพแสดงเอ็มบริโอกบผ่าตามยาว หมายเลขใดจะเจริญเป็นสมองและไขสันหลัง",
    "skin": "ภาพแสดงเอ็มบริโอกบผ่าตามยาว หมายเลขใดจะเจริญเป็นหนังกำพร้า",
}


@question_type("biology.posn2564_q69", display_name={"th": "เนื้อเยื่อชั้นต่าง ๆ ของเอ็มบริโอ"},
               level=LEVEL, subject=SUBJECT, topic="การเจริญของเอ็มบริโอ")
class FrogLayers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LAYER_PLATES), rng.choice(tuple(LAYER_STEMS))
        return _numbered(
            69, LAYER_STEMS[case], spec, q69.solve(case=case, parts=spec.parts),
            "จากหลังลงไป: ผิว ท่อประสาท โนโทคอร์ด ทางเดินอาหาร",
            "การเจริญของเอ็มบริโอ", "ภาพเอ็มบริโอกบ มีหมายเลข 1 ถึง 4")


SAC_STEMS = {
    "outer": "ภาพแสดงเอ็มบริโอไก่ในไข่ หมายเลขใดคือคอเรียน",
    "waste": "ภาพแสดงเอ็มบริโอไก่ในไข่ หมายเลขใดเก็บของเสียที่มีไนโตรเจน",
    "guard": "ภาพแสดงเอ็มบริโอไก่ในไข่ หมายเลขใดคือถุงน้ำคร่ำที่ป้องกันเอ็มบริโอ",
    "food": "ภาพแสดงเอ็มบริโอไก่ในไข่ หมายเลขใดคือถุงไข่แดง",
}


@question_type("biology.posn2564_q70", display_name={"th": "เยื่อหุ้มเอ็มบริโอ"},
               level=LEVEL, subject=SUBJECT, topic="การเจริญของเอ็มบริโอ")
class FourChickSacs(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SAC_PLATES), rng.choice(tuple(SAC_STEMS))
        return _numbered(
            70, SAC_STEMS[case], spec, q70.solve(case=case, parts=spec.parts),
            "ถุงน้ำคร่ำล้อมตัวเอ็มบริโอ คอเรียนอยู่นอกสุดใต้เปลือกไข่",
            "การเจริญของเอ็มบริโอ", "ภาพเอ็มบริโอไก่ มีหมายเลข 1 ถึง 4")


STREAK_STEMS = {
    "middle": "ภาพแสดงเอ็มบริโอไก่ตัดขวางขณะเซลล์เคลื่อนเข้าด้านใน หมายเลขใดคือมีโซเดิร์ม",
    "groove": "ภาพแสดงเอ็มบริโอไก่ตัดขวางขณะเซลล์เคลื่อนเข้าด้านใน หมายเลขใดคือพริมิทีฟสตรีก",
    "top": "ภาพแสดงเอ็มบริโอไก่ตัดขวางขณะเซลล์เคลื่อนเข้าด้านใน หมายเลขใดจะเจริญเป็นผิวหนังและระบบประสาท",
    "floor": "ภาพแสดงเอ็มบริโอไก่ตัดขวางขณะเซลล์เคลื่อนเข้าด้านใน หมายเลขใดคือชั้นที่จะเป็นเอนโดเดิร์ม",
}


@question_type("biology.posn2564_q71", display_name={"th": "เอ็มบริโอระยะแกสตรูลา"},
               level=LEVEL, subject=SUBJECT, topic="การเจริญของเอ็มบริโอ")
class PrimitiveStreak(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STREAK_PLATES), rng.choice(tuple(STREAK_STEMS))
        return _numbered(
            71, STREAK_STEMS[case], spec, q71.solve(case=case, parts=spec.parts),
            "เซลล์จากชั้นบนเคลื่อนลงทางร่องกลาง แล้วแทรกอยู่ระหว่างชั้นบนกับชั้นล่าง",
            "การเจริญของเอ็มบริโอ", "ภาพเอ็มบริโอไก่ตัดขวาง มีหมายเลข 1 ถึง 4")


CATCH_STEMS = {
    "hundred": "จับปลาในบ่อมาทำเครื่องหมายสีแดงแล้วปล่อยคืน ภาพแสดงปลาที่จับได้ครั้งที่สองจากบ่อสี่บ่อ ภาพใดประมาณได้ว่าบ่อมีปลา 100 ตัว",
    "fifty": "จับปลาในบ่อมาทำเครื่องหมายสีแดงแล้วปล่อยคืน ภาพแสดงปลาที่จับได้ครั้งที่สองจากบ่อสี่บ่อ ภาพใดประมาณได้ว่าบ่อมีปลา 50 ตัว",
    "many": "จับปลาในบ่อมาทำเครื่องหมายสีแดงแล้วปล่อยคืน ภาพแสดงปลาที่จับได้ครั้งที่สองจากบ่อสี่บ่อ ภาพใดประมาณได้ว่าบ่อมีปลามากที่สุด",
    "seventy": "จับปลาในบ่อมาทำเครื่องหมายสีแดงแล้วปล่อยคืน ภาพแสดงปลาที่จับได้ครั้งที่สองจากบ่อสี่บ่อ ภาพใดประมาณได้ว่าบ่อมีปลา 72 ตัว",
}


@question_type("biology.posn2564_q72", display_name={"th": "การทำเครื่องหมายและจับซ้ำ"},
               level=LEVEL, subject=SUBJECT, topic="ประชากร")
class MarkAndRecapture(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CATCH_PANELS), rng.choice(tuple(CATCH_STEMS))
        return _panel(
            72, CATCH_STEMS[case], spec, q72.solve(case=case, parts=spec.parts),
            "จำนวนทั้งหมด = จำนวนที่ทำเครื่องหมาย × จำนวนที่จับได้ครั้งที่สอง ÷ จำนวนที่มีเครื่องหมาย",
            "ประชากร", "ภาพปลาที่จับได้สี่บ่อ A ถึง D")


SURVIVAL_STEMS = {
    "early": "กราฟแสดงการรอดชีวิตของสิ่งมีชีวิตสี่ชนิด แกนตั้งเป็นสเกลลอการิทึม ภาพใดคือการรอดชีวิตแบบที่ 3 เช่น หอยแครง",
    "late": "กราฟแสดงการรอดชีวิตของสิ่งมีชีวิตสี่ชนิด แกนตั้งเป็นสเกลลอการิทึม ภาพใดคือการรอดชีวิตแบบที่ 1 เช่น มนุษย์",
    "steady": "กราฟแสดงการรอดชีวิตของสิ่งมีชีวิตสี่ชนิด แกนตั้งเป็นสเกลลอการิทึม ภาพใดคือการรอดชีวิตแบบที่ 2 เช่น ไฮดรา",
    "stage": "กราฟแสดงการรอดชีวิตของสิ่งมีชีวิตสี่ชนิด แกนตั้งเป็นสเกลลอการิทึม ภาพใดมีการตายมากเป็นช่วง ๆ เช่น ผีเสื้อที่ตายมากในบางระยะ",
}


@question_type("biology.posn2564_q73", display_name={"th": "กราฟการรอดชีวิต"},
               level=LEVEL, subject=SUBJECT, topic="ประชากร")
class ThreeSurvivalCurves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SURVIVAL_PANELS), rng.choice(tuple(SURVIVAL_STEMS))
        return _panel(
            73, SURVIVAL_STEMS[case], spec, q73.solve(case=case, parts=spec.parts),
            "แบบที่ 3 ตายมากตั้งแต่อายุน้อย แบบที่ 2 มีอัตราการตายคงที่ จึงเป็นเส้นตรงบนสเกลลอการิทึม",
            "ประชากร", "กราฟการรอดชีวิตสี่ภาพ A ถึง D")


LOGISTIC_STEMS = {
    "slowing": "กราฟแสดงการเติบโตของประชากรแบบลอจิสติก หมายเลขใดที่ประชากรยังเพิ่มขึ้น แต่อัตราการเติบโตกำลังลดลง",
    "half": "กราฟแสดงการเติบโตของประชากรแบบลอจิสติก หมายเลขใดมีอัตราการเติบโตของประชากรสูงที่สุด",
    "full": "กราฟแสดงการเติบโตของประชากรแบบลอจิสติก หมายเลขใดมีอัตราการเติบโตเป็นศูนย์",
    "start": "กราฟแสดงการเติบโตของประชากรแบบลอจิสติก หมายเลขใดที่อัตราการเติบโตกำลังเพิ่มขึ้น",
}


@question_type("biology.posn2564_q74", display_name={"th": "การเติบโตแบบลอจิสติก"},
               level=LEVEL, subject=SUBJECT, topic="ประชากร")
class LogisticPlaces(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LOGISTIC_PLATES), rng.choice(tuple(LOGISTIC_STEMS))
        return _numbered(
            74, LOGISTIC_STEMS[case], spec, q74.solve(case=case, parts=spec.parts),
            "ความชันของกราฟคืออัตราการเติบโต ความชันสูงที่สุดเมื่อประชากรเท่ากับ K/2",
            "ประชากร", "กราฟลอจิสติก มีหมายเลข 1 ถึง 4")


LICK_STEMS = {
    "lick": "กราฟแสดงประชากรสัตว์ป่าในพื้นที่สี่แห่ง ภาพใดคือผลของการสร้างโป่งเทียม ที่ช่วยให้พื้นที่รองรับสัตว์ได้มากขึ้น",
    "less": "กราฟแสดงประชากรสัตว์ป่าในพื้นที่สี่แห่ง ภาพใดคือผลเมื่อแหล่งอาหารในพื้นที่ลดลงถาวร",
    "storm": "กราฟแสดงประชากรสัตว์ป่าในพื้นที่สี่แห่ง ภาพใดคือผลของน้ำท่วมฉับพลัน ที่ขีดจำกัดของพื้นที่ไม่เปลี่ยน",
    "same": "กราฟแสดงประชากรสัตว์ป่าในพื้นที่สี่แห่ง ภาพใดคือพื้นที่ที่ไม่มีการเปลี่ยนแปลง",
}


@question_type("biology.posn2564_q75", display_name={"th": "ขีดจำกัดของพื้นที่"},
               level=LEVEL, subject=SUBJECT, topic="ประชากร")
class SaltLickChanges(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LICK_PANELS), rng.choice(tuple(LICK_STEMS))
        return _panel(
            75, LICK_STEMS[case], spec, q75.solve(case=case, parts=spec.parts),
            "เส้นประคือจำนวนที่พื้นที่รองรับได้ ดูว่าเส้นประเลื่อนหรือไม่",
            "ประชากร", "กราฟประชากรสัตว์สี่ภาพ A ถึง D")


EATER_STEMS = {
    "worm": "ภาพแสดงสิ่งมีชีวิตสี่ชนิดกำลังได้อาหาร ภาพใดคือผู้บริโภคซากอินทรีย์ (detritivore)",
    "rot": "ภาพแสดงสิ่งมีชีวิตสี่ชนิดกำลังได้อาหาร ภาพใดคือผู้สลายสารอินทรีย์ (decomposer)",
    "green": "ภาพแสดงสิ่งมีชีวิตสี่ชนิดกำลังได้อาหาร ภาพใดคือผู้บริโภคพืช",
    "hunter": "ภาพแสดงสิ่งมีชีวิตสี่ชนิดกำลังได้อาหาร ภาพใดคือผู้ล่า",
}


@question_type("biology.posn2564_q76", display_name={"th": "ผู้บริโภคซากอินทรีย์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class DetritusEaters(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EATER_PANELS), rng.choice(tuple(EATER_STEMS))
        return _panel(
            76, EATER_STEMS[case], spec, q76.solve(case=case, parts=spec.parts),
            "ดูว่าอาหารยังมีชีวิตหรือไม่ และย่อยภายในหรือภายนอกร่างกาย",
            "ระบบนิเวศ", "ภาพสิ่งมีชีวิตสี่ชนิด A ถึง D")


PARTNER_STEMS = {
    "both": "ภาพแสดงสิ่งมีชีวิตที่อยู่ร่วมกันสี่แบบ ภาพใดเป็นภาวะพึ่งพากันหรือได้ประโยชน์ร่วมกันทั้งสองฝ่าย",
    "one": "ภาพแสดงสิ่งมีชีวิตที่อยู่ร่วมกันสี่แบบ ภาพใดเป็นภาวะอิงอาศัย",
    "steal": "ภาพแสดงสิ่งมีชีวิตที่อยู่ร่วมกันสี่แบบ ภาพใดเป็นภาวะปรสิต",
    "rival": "ภาพแสดงสิ่งมีชีวิตที่อยู่ร่วมกันสี่แบบ ภาพใดเป็นภาวะแก่งแย่งแข่งขัน",
}


@question_type("biology.posn2564_q77", display_name={"th": "ความสัมพันธ์ระหว่างสิ่งมีชีวิต"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class ForestPartners(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PARTNER_PANELS), rng.choice(tuple(PARTNER_STEMS))
        return _panel(
            77, PARTNER_STEMS[case], spec, q77.solve(case=case, parts=spec.parts),
            "ถามทีละฝ่ายว่าได้ เสีย หรือไม่ได้ไม่เสียประโยชน์",
            "ระบบนิเวศ", "ภาพสิ่งมีชีวิตอยู่ร่วมกันสี่ภาพ A ถึง D")


BARRIER_STEMS = {
    "travel": "ภาพแสดงสาเหตุสี่แบบที่หอยไม่แพร่ไปถึงที่ใหม่ ภาพใดคือถูกจำกัดด้วยความสามารถในการอพยพ",
    "eaten": "ภาพแสดงสาเหตุสี่แบบที่หอยไม่แพร่ไปถึงที่ใหม่ ภาพใดคือถูกจำกัดด้วยผู้ล่า",
    "cold": "ภาพแสดงสาเหตุสี่แบบที่หอยไม่แพร่ไปถึงที่ใหม่ ภาพใดคือถูกจำกัดด้วยปัจจัยทางกายภาพของแหล่งที่อยู่",
    "food": "ภาพแสดงสาเหตุสี่แบบที่หอยไม่แพร่ไปถึงที่ใหม่ ภาพใดคือถูกจำกัดด้วยอาหาร",
}


@question_type("biology.posn2564_q78", display_name={"th": "ปัจจัยที่จำกัดการแพร่กระจาย"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class SnailBarriers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BARRIER_PANELS), rng.choice(tuple(BARRIER_STEMS))
        return _panel(
            78, BARRIER_STEMS[case], spec, q78.solve(case=case, parts=spec.parts),
            "ถ้าย้ายไปแล้วอยู่ได้ดี สิ่งที่เคยจำกัดคือการเดินทาง",
            "ระบบนิเวศ", "ภาพหอยกับสิ่งกีดขวางสี่ภาพ A ถึง D")


LEARNING_STEMS = {
    "pair": "กราฟแสดงพฤติกรรมของสัตว์เมื่อถูกกระตุ้นซ้ำ 10 ครั้ง ภาพใดคือการเรียนรู้แบบมีเงื่อนไข (classical conditioning)",
    "fade": "กราฟแสดงพฤติกรรมของสัตว์เมื่อถูกกระตุ้นซ้ำ 10 ครั้ง ภาพใดคือความเคยชิน (habituation)",
    "maze": "กราฟแสดงพฤติกรรมของสัตว์เมื่อถูกกระตุ้นซ้ำ 10 ครั้ง ภาพใดคือการลองผิดลองถูก (trial and error)",
    "reflex": "กราฟแสดงพฤติกรรมของสัตว์เมื่อถูกกระตุ้นซ้ำ 10 ครั้ง ภาพใดคือรีเฟล็กซ์ที่มีมาแต่กำเนิด",
}


@question_type("biology.posn2564_q79", display_name={"th": "การเรียนรู้ของสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="พฤติกรรมของสัตว์")
class FourLearnings(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LEARNING_PANELS), rng.choice(tuple(LEARNING_STEMS))
        return _panel(
            79, LEARNING_STEMS[case], spec, q79.solve(case=case, parts=spec.parts),
            "รีเฟล็กซ์ไม่เปลี่ยนตามการฝึก ความเคยชินตอบสนองน้อยลง การมีเงื่อนไขตอบสนองต่อสิ่งเร้าใหม่มากขึ้น",
            "พฤติกรรมของสัตว์", "กราฟพฤติกรรมสี่ภาพ A ถึง D")


MIX_STEMS = {
    "mixed": "ภาพแสดงโครโมโซมในเซลล์สี่เซลล์ของสิ่งมีชีวิตที่มี 2n = 4 ภาพใดคือเซลล์จากไมโอซิส ที่มีโครโมโซมคละกันจากพ่อและแม่",
    "alike": "ภาพแสดงโครโมโซมในเซลล์สี่เซลล์ของสิ่งมีชีวิตที่มี 2n = 4 ภาพใดคือเซลล์จากไมโอซิสที่โครโมโซมทุกแท่งมาจากแม่",
    "body": "ภาพแสดงโครโมโซมในเซลล์สี่เซลล์ของสิ่งมีชีวิตที่มี 2n = 4 ภาพใดคือเซลล์ร่างกายที่มีโครโมโซมครบสองชุด",
    "faulty": "ภาพแสดงโครโมโซมในเซลล์สี่เซลล์ของสิ่งมีชีวิตที่มี 2n = 4 ภาพใดคือเซลล์ที่ฮอมอโลกัสโครโมโซมคู่ยาวไม่แยกจากกัน",
}


@question_type("biology.posn2564_q80", display_name={"th": "การรวมกลุ่มอย่างอิสระของโครโมโซม"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class MixingOrNot(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MIX_PANELS), rng.choice(tuple(MIX_STEMS))
        return _panel(
            80, MIX_STEMS[case], spec, q80.solve(case=case, parts=spec.parts),
            "สีบอกว่ามาจากพ่อหรือแม่ เซลล์จากไมโอซิสมีโครโมโซมขนาดละหนึ่งแท่ง",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ภาพโครโมโซมในเซลล์สี่ภาพ A ถึง D")


COUNT_STEMS = {
    "hidden": "กราฟแสดงจำนวนลูกถั่วลันเตา 400 ต้นตามสีดอกจากการผสมสี่แบบ ภาพใดคือการผสม Pp กับ Pp เมื่อสีม่วงข่มสมบูรณ์",
    "test": "กราฟแสดงจำนวนลูกถั่วลันเตา 400 ต้นตามสีดอกจากการผสมสี่แบบ ภาพใดคือการผสมทดสอบ Pp กับ pp",
    "blend": "กราฟแสดงจำนวนลูกถั่วลันเตา 400 ต้นตามสีดอกจากการผสมสี่แบบ ภาพใดคือการผสม Pp กับ Pp เมื่อข่มไม่สมบูรณ์",
    "pure": "กราฟแสดงจำนวนลูกถั่วลันเตา 400 ต้นตามสีดอกจากการผสมสี่แบบ ภาพใดคือการผสม PP กับ pp เมื่อสีม่วงข่มสมบูรณ์",
}


@question_type("biology.posn2564_q81", display_name={"th": "อัตราส่วนลูกกับกฎการแยก"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class FourCrossCounts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(COUNT_PANELS), rng.choice(tuple(COUNT_STEMS))
        return _panel(
            81, COUNT_STEMS[case], spec, q81.solve(case=case, parts=spec.parts),
            "เขียนตารางการรวมเซลล์สืบพันธุ์ก่อน แล้วเทียบอัตราส่วนลักษณะ",
            "พันธุศาสตร์ของเมนเดล", "กราฟจำนวนลูกสี่ภาพ A ถึง D")


PARTING_STEMS = {
    "homologs": "ภาพแสดงการแบ่งเซลล์ของสิ่งมีชีวิตที่มี 2n = 4 ภาพใดฮอมอโลกัสโครโมโซม กำลังแยกจากกันตามกฎการแยก",
    "sisters": "ภาพแสดงการแบ่งเซลล์ของสิ่งมีชีวิตที่มี 2n = 4 ภาพใดคือแอนาเฟส II",
    "body": "ภาพแสดงการแบ่งเซลล์ของสิ่งมีชีวิตที่มี 2n = 4 ภาพใดคือแอนาเฟสของไมโทซิส",
    "pairing": "ภาพแสดงการแบ่งเซลล์ของสิ่งมีชีวิตที่มี 2n = 4 ภาพใดคือเมทาเฟส I ที่ฮอมอโลกัสโครโมโซมเรียงเป็นคู่",
}


@question_type("biology.posn2564_q82", display_name={"th": "การแยกของโครโมโซมกับกฎเมนเดล"},
               level=LEVEL, subject=SUBJECT, topic="การแบ่งเซลล์")
class FourPartings(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PARTING_PANELS), rng.choice(tuple(PARTING_STEMS))
        return _panel(
            82, PARTING_STEMS[case], spec, q82.solve(case=case, parts=spec.parts),
            "ดูว่าแต่ละขั้วได้โครโมโซมสองโครมาทิดหรือหนึ่งโครมาทิด และนับจำนวนชุด",
            "การแบ่งเซลล์", "ภาพการแบ่งเซลล์สี่ภาพ A ถึง D")


CROSS_STEMS = {
    "first": "ภาพแสดงการผสมถั่วลันเตาสี่แบบ P คือดอกสีม่วง p คือดอกสีขาว ภาพใดคือการผสมรุ่น P ของเมนเดล",
    "second": "ภาพแสดงการผสมถั่วลันเตาสี่แบบ P คือดอกสีม่วง p คือดอกสีขาว ภาพใดคือการผสมที่ให้ลูกรุ่น F2 ของเมนเดล",
    "test": "ภาพแสดงการผสมถั่วลันเตาสี่แบบ P คือดอกสีม่วง p คือดอกสีขาว ภาพใดคือการผสมทดสอบ",
    "pure": "ภาพแสดงการผสมถั่วลันเตาสี่แบบ P คือดอกสีม่วง p คือดอกสีขาว ภาพใดให้ลูกดอกสีขาวทุกต้น",
}


@question_type("biology.posn2564_q83", display_name={"th": "ลำดับการผสมของเมนเดล"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class FourPeaCrosses(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CROSS_PANELS), rng.choice(tuple(CROSS_STEMS))
        return _panel(
            83, CROSS_STEMS[case], spec, q83.solve(case=case, parts=spec.parts),
            "ลูกศรวนกลับคือผสมในดอกเดียวกัน ลูกศรข้ามคือผสมข้ามต้น",
            "พันธุศาสตร์ของเมนเดล", "ภาพการผสมถั่วสี่ภาพ A ถึง D")


COIN_STEMS = {
    "both": "โยนเหรียญ 1 บาท 2 เหรียญ (สีเงิน) และเหรียญ 5 บาท 2 เหรียญ (สีทอง) พร้อมกัน H คือหัว T คือก้อย ภาพใดคือผลที่มีความน่าจะเป็น 0.25",
    "heads": "โยนเหรียญ 1 บาท 2 เหรียญ (สีเงิน) และเหรียญ 5 บาท 2 เหรียญ (สีทอง) พร้อมกัน H คือหัว T คือก้อย ภาพใดคือผลที่มีความน่าจะเป็น 1/16",
    "small": "โยนเหรียญ 1 บาท 2 เหรียญ (สีเงิน) และเหรียญ 5 บาท 2 เหรียญ (สีทอง) พร้อมกัน H คือหัว T คือก้อย ภาพใดที่เฉพาะเหรียญ 1 บาทออกทั้งหัวและก้อย",
    "big": "โยนเหรียญ 1 บาท 2 เหรียญ (สีเงิน) และเหรียญ 5 บาท 2 เหรียญ (สีทอง) พร้อมกัน H คือหัว T คือก้อย ภาพใดที่เฉพาะเหรียญ 5 บาทออกทั้งหัวและก้อย",
}


@question_type("biology.posn2564_q84", display_name={"th": "ความน่าจะเป็นของเหตุการณ์อิสระ"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class CoinsInPairs(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(COIN_PANELS), rng.choice(tuple(COIN_STEMS))
        return _panel(
            84, COIN_STEMS[case], spec, q84.solve(case=case, parts=spec.parts),
            "เหรียญสองเหรียญออกหัวและก้อยอย่างละหนึ่งได้สองทางจากสี่ทาง แล้วคูณกันเพราะเป็นอิสระ",
            "พันธุศาสตร์ของเมนเดล", "ภาพเหรียญสี่ภาพ A ถึง D")


TRAIT_STEMS = {
    "free": "กราฟแสดงจำนวนเมล็ดถั่วลันเตา 1,600 เมล็ดตามสีและรูปร่างจากการผสมสี่แบบ ภาพใดคือการผสม YyRr กับ YyRr เมื่อยีนรวมกลุ่มอย่างอิสระ",
    "equal": "กราฟแสดงจำนวนเมล็ดถั่วลันเตา 1,600 เมล็ดตามสีและรูปร่างจากการผสมสี่แบบ ภาพใดคือการผสม YyRr กับ yyrr เมื่อยีนรวมกลุ่มอย่างอิสระ",
    "half": "กราฟแสดงจำนวนเมล็ดถั่วลันเตา 1,600 เมล็ดตามสีและรูปร่างจากการผสมสี่แบบ ภาพใดคือการผสม YyRr กับ yyRr เมื่อยีนรวมกลุ่มอย่างอิสระ",
    "tied": "กราฟแสดงจำนวนเมล็ดถั่วลันเตา 1,600 เมล็ดตามสีและรูปร่างจากการผสมสี่แบบ ภาพใดคือยีนสองคู่อยู่ชิดกันบนโครโมโซมเดียวกัน จึงไม่แยกจากกัน",
}


@question_type("biology.posn2564_q85", display_name={"th": "อัตราส่วนกฎการรวมกลุ่มอย่างอิสระ"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class TwoTraitCounts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TRAIT_PANELS), rng.choice(tuple(TRAIT_STEMS))
        return _panel(
            85, TRAIT_STEMS[case], spec, q85.solve(case=case, parts=spec.parts),
            "แยกคิดทีละลักษณะ แล้วนำอัตราส่วนมาคูณกัน",
            "พันธุศาสตร์ของเมนเดล", "กราฟจำนวนเมล็ดสี่ภาพ A ถึง D")


BLOOD_ALLELE_STEMS = {
    "hidden": "ภาพแสดงแอลลีลหมู่เลือด ABO บนโครโมโซมคู่หนึ่งของคนสี่คน ภาพใดคือคนหมู่เลือด A ที่เป็นเฮเทอโรไซกัส",
    "both": "ภาพแสดงแอลลีลหมู่เลือด ABO บนโครโมโซมคู่หนึ่งของคนสี่คน ภาพใดคือคนหมู่เลือด AB",
    "none": "ภาพแสดงแอลลีลหมู่เลือด ABO บนโครโมโซมคู่หนึ่งของคนสี่คน ภาพใดคือคนหมู่เลือด O",
    "twin": "ภาพแสดงแอลลีลหมู่เลือด ABO บนโครโมโซมคู่หนึ่งของคนสี่คน ภาพใดคือคนหมู่เลือด B",
}


@question_type("biology.posn2564_q86", display_name={"th": "จีโนไทป์หมู่เลือด ABO"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class AboAllelePairs(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BLOOD_PANELS), rng.choice(tuple(BLOOD_ALLELE_STEMS))
        return _panel(
            86, BLOOD_ALLELE_STEMS[case], spec, q86.solve(case=case, parts=spec.parts),
            "แอลลีล IA และ IB ข่มร่วมกัน และต่างข่มแอลลีล i",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพโครโมโซมสี่คู่ A ถึง D")


FLOWER_STEMS = {
    "blend": "ภาพแสดงพ่อแม่และลูกรุ่นแรกของดอกไม้สี่ชนิด ภาพใดเป็นการข่มไม่สมบูรณ์",
    "cover": "ภาพแสดงพ่อแม่และลูกรุ่นแรกของดอกไม้สี่ชนิด ภาพใดเป็นการข่มสมบูรณ์",
    "patch": "ภาพแสดงพ่อแม่และลูกรุ่นแรกของดอกไม้สี่ชนิด ภาพใดเป็นการข่มร่วมกัน",
    "team": "ภาพแสดงพ่อแม่และลูกรุ่นแรกของดอกไม้สี่ชนิด ภาพใดลักษณะลูกเกิดจากยีนสองคู่ที่ทำงานร่วมกัน",
}


@question_type("biology.posn2564_q87", display_name={"th": "การข่มไม่สมบูรณ์"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class FourMixedOffspring(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FLOWER_PANELS), rng.choice(tuple(FLOWER_STEMS))
        return _panel(
            87, FLOWER_STEMS[case], spec, q87.solve(case=case, parts=spec.parts),
            "ข่มไม่สมบูรณ์ลูกมีลักษณะกึ่งกลาง ข่มร่วมกันลูกแสดงทั้งสองลักษณะ",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพการผสมดอกไม้สี่ภาพ A ถึง D")


YOUNG_STEMS = {
    "parent": "ผสมพืช TtRr กับ TtRr T ต้นสูงข่มต้นเตี้ยสมบูรณ์ ส่วน Rr ดอกสีชมพูเพราะข่มไม่สมบูรณ์ ภาพใดคือลูกที่มีความน่าจะเป็น 0.375",
    "red": "ผสมพืช TtRr กับ TtRr T ต้นสูงข่มต้นเตี้ยสมบูรณ์ ส่วน Rr ดอกสีชมพูเพราะข่มไม่สมบูรณ์ ภาพใดคือลูกที่มีความน่าจะเป็น 3/16",
    "shortpink": "ผสมพืช TtRr กับ TtRr T ต้นสูงข่มต้นเตี้ยสมบูรณ์ ส่วน Rr ดอกสีชมพูเพราะข่มไม่สมบูรณ์ ภาพใดคือลูกที่มีความน่าจะเป็น 1/8",
    "rare": "ผสมพืช TtRr กับ TtRr T ต้นสูงข่มต้นเตี้ยสมบูรณ์ ส่วน Rr ดอกสีชมพูเพราะข่มไม่สมบูรณ์ ภาพใดคือลูกที่มีความน่าจะเป็น 1/16",
}


@question_type("biology.posn2564_q88", display_name={"th": "ความน่าจะเป็นของสองลักษณะ"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class TallPinkOffspring(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(YOUNG_PANELS), rng.choice(tuple(YOUNG_STEMS))
        return _panel(
            88, YOUNG_STEMS[case], spec, q88.solve(case=case, parts=spec.parts),
            "ต้นสูงต่อต้นเตี้ยเป็น 3 : 1 ดอกแดงต่อชมพูต่อขาวเป็น 1 : 2 : 1 แล้วคูณกัน",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพต้นไม้สี่ต้น A ถึง D")


VIRUS_STEMS = {
    "corona": "ภาพแสดงไวรัสสี่ชนิดและสารพันธุกรรมภายใน ภาพใดคือโคโรนาไวรัสที่มี RNA หนึ่งสาย",
    "flu": "ภาพแสดงไวรัสสี่ชนิดและสารพันธุกรรมภายใน ภาพใดคือไวรัสไข้หวัดใหญ่ที่มี RNA แปดท่อน",
    "phage": "ภาพแสดงไวรัสสี่ชนิดและสารพันธุกรรมภายใน ภาพใดคือไวรัสที่มี DNA เป็นสารพันธุกรรม",
    "hiv": "ภาพแสดงไวรัสสี่ชนิดและสารพันธุกรรมภายใน ภาพใดคือ HIV ที่มีเอนไซม์สร้าง DNA จาก RNA",
}


@question_type("biology.posn2564_q89", display_name={"th": "สารพันธุกรรมของไวรัส"},
               level=LEVEL, subject=SUBJECT, topic="สารพันธุกรรม")
class FourVirusKinds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(VIRUS_PANELS), rng.choice(tuple(VIRUS_STEMS))
        return _panel(
            89, VIRUS_STEMS[case], spec, q89.solve(case=case, parts=spec.parts),
            "สีส้มคือ RNA สีน้ำเงินคือ DNA นับจำนวนสายและหาเอนไซม์",
            "สารพันธุกรรม", "ภาพไวรัสสี่ชนิด A ถึง D")


SHIFT_STEMS = {
    "river": "ภาพแสดงเหตุการณ์สี่แบบ ที่เปลี่ยนความถี่แอลลีลในประชากรแมลง ภาพใดคือการแบ่งแยกทางภูมิศาสตร์",
    "bird": "ภาพแสดงเหตุการณ์สี่แบบ ที่เปลี่ยนความถี่แอลลีลในประชากรแมลง ภาพใดคือการคัดเลือกโดยธรรมชาติ",
    "newcomer": "ภาพแสดงเหตุการณ์สี่แบบ ที่เปลี่ยนความถี่แอลลีลในประชากรแมลง ภาพใดคือการถ่ายเทยีนระหว่างประชากร",
    "crash": "ภาพแสดงเหตุการณ์สี่แบบ ที่เปลี่ยนความถี่แอลลีลในประชากรแมลง ภาพใดคือปรากฏการณ์คอขวดที่เกิดโดยบังเอิญ",
}


@question_type("biology.posn2564_q90", display_name={"th": "การเปลี่ยนแปลงความถี่แอลลีล"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการของประชากร")
class FourWaysAllelesShift(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SHIFT_PANELS), rng.choice(tuple(SHIFT_STEMS))
        return _panel(
            90, SHIFT_STEMS[case], spec, q90.solve(case=case, parts=spec.parts),
            "ถามว่าใครรอดเพราะลักษณะ ใครรอดเพราะบังเอิญ และมีการเดินทางหรือสิ่งกีดขวางหรือไม่",
            "วิวัฒนาการของประชากร", "ภาพประชากรแมลงสี่ภาพ A ถึง D")


CHANGE_STEMS = {
    "trained": "ภาพแสดงลักษณะของสิ่งมีชีวิตสี่แบบ (ในจานเพาะเชื้อ 1 และ 2 คือแผ่นยาปฏิชีวนะ) ภาพใดไม่ใช่การปรับตัวที่ถ่ายทอดทางพันธุกรรม",
    "hidden": "ภาพแสดงลักษณะของสิ่งมีชีวิตสี่แบบ (ในจานเพาะเชื้อ 1 และ 2 คือแผ่นยาปฏิชีวนะ) ภาพใดคือการพรางตัว (camouflage)",
    "resist": "ภาพแสดงลักษณะของสิ่งมีชีวิตสี่แบบ (ในจานเพาะเชื้อ 1 และ 2 คือแผ่นยาปฏิชีวนะ) ภาพใดคือการดื้อยาปฏิชีวนะ",
    "beaks": "ภาพแสดงลักษณะของสิ่งมีชีวิตสี่แบบ (ในจานเพาะเชื้อ 1 และ 2 คือแผ่นยาปฏิชีวนะ) ภาพใดคือรูปร่างที่เหมาะกับชนิดของอาหาร",
}


@question_type("biology.posn2564_q91", display_name={"th": "การปรับตัวทางวิวัฒนาการ"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการของประชากร")
class AdaptedOrNot(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHANGE_PANELS), rng.choice(tuple(CHANGE_STEMS))
        return _panel(
            91, CHANGE_STEMS[case], spec, q91.solve(case=case, parts=spec.parts),
            "การปรับตัวเกิดในประชากรผ่านการคัดเลือก และส่งต่อถึงลูกหลานได้",
            "วิวัฒนาการของประชากร", "ภาพสิ่งมีชีวิตสี่ภาพ A ถึง D")


ROCK_STEMS = {
    "oldest": "ภาพแสดงซากดึกดำบรรพ์ในชั้นหินที่ไม่ถูกพลิกกลับ หมายเลขใดมีอายุเก่าแก่ที่สุด",
    "newest": "ภาพแสดงซากดึกดำบรรพ์ในชั้นหินที่ไม่ถูกพลิกกลับ หมายเลขใดมีอายุน้อยที่สุด",
    "second": "ภาพแสดงซากดึกดำบรรพ์ในชั้นหินที่ไม่ถูกพลิกกลับ หมายเลขใดเกิดก่อนหมายเลขอื่นเป็นลำดับที่สอง",
    "reptile": "ภาพแสดงซากดึกดำบรรพ์ในชั้นหินที่ไม่ถูกพลิกกลับ หมายเลขใดคือไดโนเสาร์",
}


@question_type("biology.posn2564_q92", display_name={"th": "ซากดึกดำบรรพ์ในชั้นหิน"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการของประชากร")
class RockLayers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ROCK_PLATES), rng.choice(tuple(ROCK_STEMS))
        return _numbered(
            92, ROCK_STEMS[case], spec, q92.solve(case=case, parts=spec.parts),
            "ชั้นหินด้านล่างทับถมก่อน จึงเก่ากว่าชั้นบน",
            "วิวัฒนาการของประชากร", "ภาพชั้นหินสี่ชั้น มีหมายเลข 1 ถึง 4")


MUSCLE_STEMS = {
    "tendon": "ภาพแสดงกล้ามเนื้อที่ยึดกับกระดูก หมายเลขใดคือเอ็นกล้ามเนื้อ",
    "fibre": "ภาพแสดงกล้ามเนื้อที่ยึดกับกระดูก หมายเลขใดคือเส้นใยกล้ามเนื้อหนึ่งเซลล์",
    "bundle": "ภาพแสดงกล้ามเนื้อที่ยึดกับกระดูก หมายเลขใดคือมัดของเส้นใยกล้ามเนื้อ",
    "bone": "ภาพแสดงกล้ามเนื้อที่ยึดกับกระดูก หมายเลขใดคือกระดูก",
}


@question_type("biology.posn2564_q93", display_name={"th": "กล้ามเนื้อ เอ็น และกระดูก"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสิ่งมีชีวิต")
class MuscleTendonBone(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MUSCLE_PLATES), rng.choice(tuple(MUSCLE_STEMS))
        return _numbered(
            93, MUSCLE_STEMS[case], spec, q93.solve(case=case, parts=spec.parts),
            "เอ็นกล้ามเนื้อสีขาวเชื่อมปลายกล้ามเนื้อกับกระดูก",
            "การเคลื่อนที่ของสิ่งมีชีวิต", "ภาพกล้ามเนื้อยึดกับกระดูก มีหมายเลข 1 ถึง 4")


MOVER_STEMS = {
    "will": "ภาพแสดงเส้นประสาทจากไขสันหลังไปยังอวัยวะสี่แบบ ภาพใดควบคุมโดยระบบประสาทโซมาติก",
    "heart": "ภาพแสดงเส้นประสาทจากไขสันหลังไปยังอวัยวะสี่แบบ ภาพใดคือกล้ามเนื้อลายที่อยู่นอกอำนาจจิตใจ",
    "smooth": "ภาพแสดงเส้นประสาทจากไขสันหลังไปยังอวัยวะสี่แบบ ภาพใดคือกล้ามเนื้อเรียบ",
    "gland": "ภาพแสดงเส้นประสาทจากไขสันหลังไปยังอวัยวะสี่แบบ ภาพใดที่เส้นประสาทกระตุ้นให้ต่อมหลั่งสาร",
}


@question_type("biology.posn2564_q94", display_name={"th": "ระบบประสาทโซมาติกและอัตโนวัติ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class WhatEachNerveMoves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MOVER_PANELS), rng.choice(tuple(MOVER_STEMS))
        return _panel(
            94, MOVER_STEMS[case], spec, q94.solve(case=case, parts=spec.parts),
            "เส้นประสาทอัตโนวัติมีปมประสาทคั่นระหว่างทาง ส่วนโซมาติกไปถึงกล้ามเนื้อโดยตรง",
            "ระบบประสาท", "ภาพเส้นประสาทไปยังอวัยวะสี่ภาพ A ถึง D")


HOUR_STEMS = {
    "run": "กราฟแสดงระดับน้ำตาลและกลูคากอนในเลือดสี่ภาวะ ภาพใดคือการออกกำลังกายต่อเนื่องหลายชั่วโมง",
    "meal": "กราฟแสดงระดับน้ำตาลและกลูคากอนในเลือดสี่ภาวะ ภาพใดคือช่วงหลังกินข้าว",
    "shot": "กราฟแสดงระดับน้ำตาลและกลูคากอนในเลือดสี่ภาวะ ภาพใดคือการฉีดกลูคากอนเข้าเลือดต่อเนื่อง",
    "rest": "กราฟแสดงระดับน้ำตาลและกลูคากอนในเลือดสี่ภาวะ ภาพใดคือการนั่งพักที่ระดับน้ำตาลคงที่",
}


@question_type("biology.posn2564_q95", display_name={"th": "น้ำตาลและกลูคากอนเมื่อออกกำลังกายนาน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class SugarAndGlucagon(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(HOUR_PANELS), rng.choice(tuple(HOUR_STEMS))
        return _panel(
            95, HOUR_STEMS[case], spec, q95.solve(case=case, parts=spec.parts),
            "กลูคากอนหลั่งมากขึ้นเมื่อน้ำตาลในเลือดลดลง และทำให้น้ำตาลสูงขึ้น",
            "ระบบต่อมไร้ท่อ", "กราฟน้ำตาลและกลูคากอนสี่ภาพ A ถึง D")


ENTRY_STEMS = {
    "steroid": "ภาพแสดงวิธีที่สารสื่อสารสี่ชนิดออกฤทธิ์ต่อเซลล์ ภาพใดคืออีสโทรเจน",
    "peptide": "ภาพแสดงวิธีที่สารสื่อสารสี่ชนิดออกฤทธิ์ต่อเซลล์ ภาพใดคือฮอร์โมนเพปไทด์ที่จับตัวรับบนผิวเซลล์",
    "carried": "ภาพแสดงวิธีที่สารสื่อสารสี่ชนิดออกฤทธิ์ต่อเซลล์ ภาพใดเข้าสู่เซลล์โดยอาศัยโปรตีนตัวพา",
    "gate": "ภาพแสดงวิธีที่สารสื่อสารสี่ชนิดออกฤทธิ์ต่อเซลล์ ภาพใดคือสารที่ทำให้ช่องไอออนเปิด",
}


@question_type("biology.posn2564_q96", display_name={"th": "การออกฤทธิ์ของฮอร์โมน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class HowHormonesEnter(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ENTRY_PANELS), rng.choice(tuple(ENTRY_STEMS))
        return _panel(
            96, ENTRY_STEMS[case], spec, q96.solve(case=case, parts=spec.parts),
            "สารที่ละลายในลิพิดผ่านเยื่อหุ้มเซลล์ได้เองโดยไม่ต้องใช้โปรตีน",
            "ระบบต่อมไร้ท่อ", "ภาพสารสื่อสารกับเซลล์สี่ภาพ A ถึง D")


ORGANELLE_STEMS = {
    "smooth": "ภาพแสดงเซลล์ที่สร้างฮอร์โมนสเตอรอยด์ หมายเลขใดคือออร์แกเนลล์ที่พบมากเพราะสร้างสเตอรอยด์",
    "rough": "ภาพแสดงเซลล์ที่สร้างฮอร์โมนสเตอรอยด์ หมายเลขใดคือเอนโดพลาสมิกเรติคูลัมแบบขรุขระ",
    "power": "ภาพแสดงเซลล์ที่สร้างฮอร์โมนสเตอรอยด์ หมายเลขใดคือไมโทคอนเดรีย",
    "drop": "ภาพแสดงเซลล์ที่สร้างฮอร์โมนสเตอรอยด์ หมายเลขใดคือหยดไขมันที่สะสมวัตถุดิบ",
}


@question_type("biology.posn2564_q97", display_name={"th": "ออร์แกเนลล์ของเซลล์สร้างสเตอรอยด์"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของเซลล์")
class SteroidMakingCell(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STEROID_PLATES), rng.choice(tuple(ORGANELLE_STEMS))
        return _numbered(
            97, ORGANELLE_STEMS[case], spec, q97.solve(case=case, parts=spec.parts),
            "แบบเรียบเป็นร่างแหท่อไม่มีจุดไรโบโซม แบบขรุขระเป็นแผ่นที่มีไรโบโซมเกาะ",
            "โครงสร้างของเซลล์", "ภาพเซลล์ มีหมายเลข 1 ถึง 4")


TARGET_STEMS = {
    "prolactin": "ภาพแสดงฮอร์โมนจากต่อมใต้สมองส่วนหน้า กับอวัยวะเป้าหมาย ภาพใดคือโพรแลกทิน",
    "tsh": "ภาพแสดงฮอร์โมนจากต่อมใต้สมองส่วนหน้า กับอวัยวะเป้าหมาย ภาพใดคือ TSH",
    "acth": "ภาพแสดงฮอร์โมนจากต่อมใต้สมองส่วนหน้า กับอวัยวะเป้าหมาย ภาพใดคือ ACTH",
    "growth": "ภาพแสดงฮอร์โมนจากต่อมใต้สมองส่วนหน้า กับอวัยวะเป้าหมาย ภาพใดคือโกรทฮอร์โมน",
}


@question_type("biology.posn2564_q98", display_name={"th": "ฮอร์โมนจากต่อมใต้สมองส่วนหน้า"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class FrontPituitaryTargets(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TARGET_PANELS), rng.choice(tuple(TARGET_STEMS))
        return _panel(
            98, TARGET_STEMS[case], spec, q98.solve(case=case, parts=spec.parts),
            "ดูอวัยวะทางขวาของแต่ละภาพ",
            "ระบบต่อมไร้ท่อ", "ภาพต่อมใต้สมองกับอวัยวะเป้าหมายสี่ภาพ A ถึง D")


ACID_STEMS = {
    "source": "ภาพแสดงทางเดินอาหารส่วนต้นและอวัยวะข้างเคียง หมายเลขใดหลั่งซีครีทินเมื่ออาหารที่เป็นกรดผ่านเข้ามา",
    "answer": "ภาพแสดงทางเดินอาหารส่วนต้นและอวัยวะข้างเคียง หมายเลขใดหลั่งโซเดียมไฮโดรเจนคาร์บอเนตมาก เมื่อได้รับซีครีทิน",
    "acid": "ภาพแสดงทางเดินอาหารส่วนต้นและอวัยวะข้างเคียง หมายเลขใดหลั่งกรดไฮโดรคลอริก",
    "bile": "ภาพแสดงทางเดินอาหารส่วนต้นและอวัยวะข้างเคียง หมายเลขใดเก็บน้ำดี",
}


@question_type("biology.posn2564_q99", display_name={"th": "การหลั่งซีครีทิน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class GutHormoneTriggers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ACID_PLATES), rng.choice(tuple(ACID_STEMS))
        return _numbered(
            99, ACID_STEMS[case], spec, q99.solve(case=case, parts=spec.parts),
            "ซีครีทินสร้างจากผนังลำไส้เล็กส่วนต้น แล้วไปกระตุ้นตับอ่อน",
            "ระบบย่อยอาหาร", "ภาพทางเดินอาหารส่วนต้น มีหมายเลข 1 ถึง 4")


TADPOLE_STEMS = {
    "removed": "ภาพแสดงการทดลองกับลูกอ๊อดสี่ชุด ภาพใดคือลูกอ๊อดที่ถูกตัดต่อมไทรอยด์ และไม่เกิดเมทามอร์โฟซิส",
    "early": "ภาพแสดงการทดลองกับลูกอ๊อดสี่ชุด ภาพใดแสดงว่าไทรอกซินที่มากเกิน เร่งให้เป็นกบเร็วขณะตัวยังเล็ก",
    "rescued": "ภาพแสดงการทดลองกับลูกอ๊อดสี่ชุด ภาพใดแสดงว่าไทรอกซินทดแทนต่อมที่ถูกตัดได้",
    "normal": "ภาพแสดงการทดลองกับลูกอ๊อดสี่ชุด ภาพใดคือชุดควบคุม",
}


@question_type("biology.posn2564_q100", display_name={"th": "ไทรอยด์กับเมทามอร์โฟซิส"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class TadpolesAndThyroid(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TADPOLE_PANELS), rng.choice(tuple(TADPOLE_STEMS))
        return _panel(
            100, TADPOLE_STEMS[case], spec, q100.solve(case=case, parts=spec.parts),
            "ดูว่ามีต่อมไทรอยด์หรือไม่ และเติมไทรอกซินหรือไม่",
            "ระบบต่อมไร้ท่อ", "ภาพการทดลองลูกอ๊อดสี่ภาพ A ถึง D")
