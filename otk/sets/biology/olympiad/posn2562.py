"""Generators for reviewed POSN camp-selection biology questions (2562)."""

from otk.core.content import image, text
from otk.core.distractors import fixed
from otk.core.mistakes import named
from otk.core.question import GeneratedQuestion
from otk.core.registry import QuestionType, question_type
from otk.sets._support.lysosome_diagrams import (
    CHAIN_PLATES, COAT_PLATES, JOB_PANELS, ROUTE_PLATES, STAGE_PANELS,
)
from otk.sets._support.glycan_diagrams import (
    BEAKER_PANELS, CHAIN_PANELS, CHROMATID_PANELS, FATE_PANELS, LIPID_PANELS,
)
from otk.sets._support.patchwork_diagrams import (
    EAR_PANELS, FAMILY_PANELS, SKIN_PANELS, SPOT_PANELS,
)
from otk.sets._support.villus_diagrams import (
    CUTTER_PANELS, JAR_PANELS, MEETING_PANELS, TUBE_PANELS, VESSEL_PANELS, VILLUS_PLATES,
)
from otk.sets._support.orchard_diagrams import (
    MANGO_PLATES, OVARY_PANELS, SHARE_PANELS, STORE_PANELS,
)
from otk.sets._support.quiver_diagrams import (
    CUT_PANELS, HEIGHT_PANELS, MIMOSA_PLATES, SIGNAL_PANELS, SPRAY_PANELS, TRACE_PANELS,
)
from otk.sets._support.axon_diagrams import (
    AXON_PANELS, CHAIN_ROUTE_PANELS, CORD_PANELS, DARK_PANELS, GAP_PANELS, SENSE_PANELS,
)
from otk.sets._support.spawn_diagrams import (
    EAR_PLATES, FLASK_PANELS, GENOME_PANELS, MUSHROOM_PLATES,
)
from otk.sets._support.renal_diagrams import (
    BLOOD_PANELS, DUCT_PANELS, PARTICLE_PANELS, SALT_PLATES,
)
from otk.sets._support.codex_diagrams import (
    CODON_PLATES, COPIER_PANELS, CYCLE_PLATES, HEAT_PANELS, SKIN_KIND_PANELS, YOUNG_PANELS,
)
from otk.sets._support.shuttle_diagrams import (
    ARM_PANELS, CELERY_PLATES, ENTRY_PANELS, SLICE_PANELS,
)
from otk.sets._support.lamella_diagrams import (
    ADDRESS_PLATES, CLIMB_PANELS, CLOCK_PANELS, DYE_PANELS, FLOW_PANELS, SUGAR_PANELS,
)
from otk.sets._support.guttation_diagrams import (
    JUICE_PANELS, PORE_DAY_PANELS, POT_PANELS,
)
from otk.sets._support.nursery_diagrams import (
    EARLY_PANELS, LIFETIME_PLATES, MEN_PANELS, PAINT_PANELS, STRIP_PLATES, SWIMMER_PANELS, WAITING_PANELS,
)
from otk.sets._support.taiga_diagrams import (
    ALIVE_PANELS, GROWTH_PANELS, LAKE_PLATES, ROCK_PLATES, TREE_PANELS, YIELD_PANELS,
)
from otk.sets._support.trapline_diagrams import (
    BENCH_PLATES, ROD_PANELS, SALMON_PLATES, TRAP_PANELS,
)
from otk.sets._support.punnett_diagrams import (
    BAG_PANELS, GRAIN_PANELS, MARKED_PANELS, SQUARE_PANELS, TRAY_PANELS,
)
from otk.sets._support.hybrid_diagrams import (
    CHILD_PANELS, HYBRID_PANELS, SKULL_PANELS, SLOT_PANELS, SPIKE_PANELS,
)
from otk.sets._support.crawler_diagrams import (
    GULLET_PLATES, POSE_PANELS, SET_PANELS, WORM_PLATES, YOUNG_DNA_PANELS,
)
from otk.sets._support.messenger_diagrams import (
    ANSWER_PLATES, EVENING_PANELS, SENDER_PLATES, SUGAR_MAP_PLATES, WAITING_PLATES,
)
from otk.sheets.posn2562_biology import (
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
SHEET_ID = "posn2562_biology"
SHEET = "สอวน. ค่าย 1 ชีววิทยา (2562)"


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
            [text(named(f"biology.posn2562_q{number:02d}_{mistake}", choice))]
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


ROUTE_STEMS = {
    "outside": "ภาพแสดงเซลล์สัตว์ที่กลืนแบคทีเรียเข้ามา หมายเลขใดไม่ได้มีหน้าที่ในการย่อยสลายสิ่งที่กลืนเข้ามา",
    "digest": "ภาพแสดงเซลล์สัตว์ที่กลืนแบคทีเรียเข้ามา หมายเลขใดคือไลโซโซม",
    "pack": "ภาพแสดงเซลล์สัตว์ที่กลืนแบคทีเรียเข้ามา หมายเลขใดบรรจุเอนไซม์ที่ใช้ย่อยสลาย",
    "bring": "ภาพแสดงเซลล์สัตว์ที่กลืนแบคทีเรียเข้ามา หมายเลขใดคือเอนโดโซมที่นำสิ่งที่กลืนไปยังไลโซโซม",
}


@question_type("biology.posn2562_q01", display_name={"th": "การย่อยสลายภายในเซลล์สัตว์"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของเซลล์")
class InsideDigestionRoute(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ROUTE_PLATES), rng.choice(tuple(ROUTE_STEMS))
        return _numbered(
            1, ROUTE_STEMS[case], spec, q01.solve(case=case, parts=spec.parts),
            "ตามแบคทีเรียที่ถูกกลืนไปจนถึงถุงที่มีเอนไซม์ แล้วดูว่าเอนไซม์มาจากไหน",
            "โครงสร้างของเซลล์", "ภาพเซลล์สัตว์ มีหมายเลข 1 ถึง 4")


COAT_STEMS = {
    "start": "ภาพแสดงการสร้างไกลโคโปรตีนของเยื่อหุ้มเซลล์ หมายเลขใดเป็นที่เริ่มเติมน้ำตาลให้โปรตีน",
    "finish": "ภาพแสดงการสร้างไกลโคโปรตีนของเยื่อหุ้มเซลล์ หมายเลขใดเป็นที่ตัดแต่งและเติมน้ำตาลจนเสร็จ",
    "gene": "ภาพแสดงการสร้างไกลโคโปรตีนของเยื่อหุ้มเซลล์ หมายเลขใดเก็บยีนของโปรตีน",
    "show": "ภาพแสดงการสร้างไกลโคโปรตีนของเยื่อหุ้มเซลล์ หมายเลขใดคือปลายทางของไกลโคโปรตีน",
}


@question_type("biology.posn2562_q02", display_name={"th": "การเติมน้ำตาลให้โปรตีน"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของเซลล์")
class SugarCoatRoute(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(COAT_PLATES), rng.choice(tuple(COAT_STEMS))
        return _numbered(
            2, COAT_STEMS[case], spec, q02.solve(case=case, parts=spec.parts),
            "ดูว่าโปรตีนเริ่มมีน้ำตาลสีเขียวติดอยู่ที่ใด และได้น้ำตาลครบที่ใด",
            "โครงสร้างของเซลล์", "ภาพเส้นทางของไกลโคโปรตีน มีหมายเลข 1 ถึง 4")


CARRIER_STEMS = {
    "krebs": "ภาพแสดงสารที่ได้จากกลูโคสหนึ่งโมเลกุลในสี่ขั้นตอน ภาพใดคือวัฏจักรเครบส์",
    "glycolysis": "ภาพแสดงสารที่ได้จากกลูโคสหนึ่งโมเลกุลในสี่ขั้นตอน ภาพใดคือไกลโคลิซิส",
    "link": "ภาพแสดงสารที่ได้จากกลูโคสหนึ่งโมเลกุลในสี่ขั้นตอน ภาพใดคือการเปลี่ยนไพรูเวตเป็นแอซีทิลโคเอนไซม์ เอ",
    "ferment": "ภาพแสดงสารที่ได้จากกลูโคสหนึ่งโมเลกุลในสี่ขั้นตอน ภาพใดคือผลรวมของการหมักซึ่งใช้ NADH กลับคืนหมด",
}


@question_type("biology.posn2562_q03", display_name={"th": "สารพลังงานสูงจากการสลายกลูโคส"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class CarriersByStage(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STAGE_PANELS), rng.choice(tuple(CARRIER_STEMS))
        return _panel(
            3, CARRIER_STEMS[case], spec, q03.solve(case=case, parts=spec.parts),
            "FADH2 เกิดในวัฏจักรเครบส์เท่านั้น",
            "การหายใจระดับเซลล์", "ภาพสารที่ได้สี่ขั้นตอน A ถึง D")


CHAIN_STEMS = {
    "last": "ภาพแสดงการถ่ายทอดอิเล็กตรอน ที่เยื่อหุ้มชั้นในของไมโทคอนเดรีย หมายเลขใดคือตัวรับอิเล็กตรอนตัวสุดท้าย",
    "iron": "ภาพแสดงการถ่ายทอดอิเล็กตรอน ที่เยื่อหุ้มชั้นในของไมโทคอนเดรีย หมายเลขใดคือไซโทโครม c ซึ่งมีเหล็กเป็นองค์ประกอบ",
    "maker": "ภาพแสดงการถ่ายทอดอิเล็กตรอน ที่เยื่อหุ้มชั้นในของไมโทคอนเดรีย หมายเลขใดคือเอนไซม์สร้าง ATP",
    "first": "ภาพแสดงการถ่ายทอดอิเล็กตรอน ที่เยื่อหุ้มชั้นในของไมโทคอนเดรีย หมายเลขใดรับอิเล็กตรอนจาก NADH โดยตรง",
}


@question_type("biology.posn2562_q04", display_name={"th": "ลูกโซ่ถ่ายทอดอิเล็กตรอน"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class ElectronChainMembers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHAIN_PLATES), rng.choice(tuple(CHAIN_STEMS))
        return _numbered(
            4, CHAIN_STEMS[case], spec, q04.solve(case=case, parts=spec.parts),
            "ตามลูกศรสีเขียวจาก NADH ไปจนถึงตัวรับสุดท้าย",
            "การหายใจระดับเซลล์", "ภาพลูกโซ่ถ่ายทอดอิเล็กตรอน มีหมายเลข 1 ถึง 4")


JOB_STEMS = {
    "hand": "ภาพแสดงการทำงานของเอนไซม์สี่ชนิด ภาพใดคือการสร้าง ATP ระดับสารตั้งต้น",
    "strip": "ภาพแสดงการทำงานของเอนไซม์สี่ชนิด ภาพใดคือปฏิกิริยาออกซิเดชันของสารตั้งต้น",
    "spend": "ภาพแสดงการทำงานของเอนไซม์สี่ชนิด ภาพใดใช้ ATP เติมหมู่ฟอสเฟตให้สารตั้งต้น",
    "split": "ภาพแสดงการทำงานของเอนไซม์สี่ชนิด ภาพใดคือปฏิกิริยาไฮโดรลิซิส",
}


@question_type("biology.posn2562_q05", display_name={"th": "การสร้าง ATP ระดับสารตั้งต้น"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class FourEnzymeJobs(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(JOB_PANELS), rng.choice(tuple(JOB_STEMS))
        return _panel(
            5, JOB_STEMS[case], spec, q05.solve(case=case, parts=spec.parts),
            "ดูลูกศรว่าย้ายฟอสเฟตหรืออิเล็กตรอน และย้ายไปทางใด",
            "การหายใจระดับเซลล์", "ภาพการทำงานของเอนไซม์สี่ภาพ A ถึง D")


FATE_STEMS = {
    "wine": "ภาพแสดงสิ่งที่เซลล์สี่แบบได้จากกลูโคสหนึ่งโมเลกุล ภาพใดคือยีสต์ที่ไม่ได้รับออกซิเจน",
    "air": "ภาพแสดงสิ่งที่เซลล์สี่แบบได้จากกลูโคสหนึ่งโมเลกุล ภาพใดคือยีสต์ที่ได้รับออกซิเจนเพียงพอ",
    "sour": "ภาพแสดงสิ่งที่เซลล์สี่แบบได้จากกลูโคสหนึ่งโมเลกุล ภาพใดคือเซลล์กล้ามเนื้อที่ขาดออกซิเจน",
    "boiled": "ภาพแสดงสิ่งที่เซลล์สี่แบบได้จากกลูโคสหนึ่งโมเลกุล ภาพใดคือยีสต์ที่ถูกต้มจนเอนไซม์เสียสภาพ",
}


@question_type("biology.posn2562_q06", display_name={"th": "การหายใจระดับเซลล์ของยีสต์"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class WhatGlucoseBecomes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FATE_PANELS), rng.choice(tuple(FATE_STEMS))
        return _panel(
            6, FATE_STEMS[case], spec, q06.solve(case=case, parts=spec.parts),
            "ยีสต์ที่ขาดออกซิเจนได้เอทานอลและคาร์บอนไดออกไซด์",
            "การหายใจระดับเซลล์", "ภาพผลจากกลูโคสสี่ภาพ A ถึง D")


CHROMATID_STEMS = {
    "second": "ภาพแสดงโครโมโซมในเซลล์ของสิ่งมีชีวิตที่มี 2n = 4 จุดสีเหลืองคือเซนโทรเมียร์ ภาพใดมีทั้งหมด 4 โครมาทิด",
    "ready": "ภาพแสดงโครโมโซมในเซลล์ของสิ่งมีชีวิตที่มี 2n = 4 จุดสีเหลืองคือเซนโทรเมียร์ ภาพใดมี 4 โครโมโซม 8 โครมาทิด",
    "parting": "ภาพแสดงโครโมโซมในเซลล์ของสิ่งมีชีวิตที่มี 2n = 4 จุดสีเหลืองคือเซนโทรเมียร์ ภาพใดมี 8 โครโมโซมหลังโครมาทิดแยกจากกัน",
    "gamete": "ภาพแสดงโครโมโซมในเซลล์ของสิ่งมีชีวิตที่มี 2n = 4 จุดสีเหลืองคือเซนโทรเมียร์ ภาพใดมีทั้งหมด 2 โครมาทิด",
}


@question_type("biology.posn2562_q07", display_name={"th": "จำนวนโครมาทิดในระยะต่าง ๆ"},
               level=LEVEL, subject=SUBJECT, topic="การแบ่งเซลล์")
class CountTheChromatids(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHROMATID_PANELS), rng.choice(tuple(CHROMATID_STEMS))
        return _panel(
            7, CHROMATID_STEMS[case], spec, q07.solve(case=case, parts=spec.parts),
            "นับเซนโทรเมียร์ได้จำนวนโครโมโซม รูปตัว X หนึ่งตัวมีสองโครมาทิด",
            "การแบ่งเซลล์", "ภาพโครโมโซมในเซลล์สี่ภาพ A ถึง D")


POLYSACCHARIDE_STEMS = {
    "chitin": "ภาพแสดงพอลิแซ็กคาไรด์สี่ชนิด ภาพใดพบในผนังเซลล์ของเห็ดรา",
    "cellulose": "ภาพแสดงพอลิแซ็กคาไรด์สี่ชนิด ภาพใดคือเซลลูโลส",
    "amylose": "ภาพแสดงพอลิแซ็กคาไรด์สี่ชนิด ภาพใดคืออะไมโลส",
    "glycogen": "ภาพแสดงพอลิแซ็กคาไรด์สี่ชนิด ภาพใดคือไกลโคเจน",
}


@question_type("biology.posn2562_q08", display_name={"th": "พอลิแซ็กคาไรด์สี่ชนิด"},
               level=LEVEL, subject=SUBJECT, topic="สารชีวโมเลกุล")
class FourSugarChains(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHAIN_PANELS), rng.choice(tuple(POLYSACCHARIDE_STEMS))
        return _panel(
            8, POLYSACCHARIDE_STEMS[case], spec, q08.solve(case=case, parts=spec.parts),
            "ไคทินมีหมู่ที่มีไนโตรเจน เซลลูโลสเป็นเส้นตรงเรียงขนานกัน อะไมโลสขดเป็นเกลียว",
            "สารชีวโมเลกุล", "ภาพสายน้ำตาลสี่ชนิด A ถึง D")


BEAKER_STEMS = {
    "pulled": "ภาพแสดงเซลล์เม็ดเลือดแดง และเซลล์ใบสาหร่ายหางกระรอก ในของเหลวสองชนิด ภาพใดเซลล์อยู่ในภาวะพลาสโมไลซิส",
    "firm": "ภาพแสดงเซลล์เม็ดเลือดแดง และเซลล์ใบสาหร่ายหางกระรอก ในของเหลวสองชนิด ภาพใดเซลล์มีแรงดันเต่งสูง",
    "burst": "ภาพแสดงเซลล์เม็ดเลือดแดง และเซลล์ใบสาหร่ายหางกระรอก ในของเหลวสองชนิด ภาพใดเซลล์แตกเพราะไม่มีผนังเซลล์",
    "shrunk": "ภาพแสดงเซลล์เม็ดเลือดแดง และเซลล์ใบสาหร่ายหางกระรอก ในของเหลวสองชนิด ภาพใดเซลล์เม็ดเลือดแดงเหี่ยว",
}


@question_type("biology.posn2562_q09", display_name={"th": "ออสโมซิสของเซลล์พืชและสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงสารผ่านเซลล์")
class CellsInTwoBeakers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BEAKER_PANELS), rng.choice(tuple(BEAKER_STEMS))
        return _panel(
            9, BEAKER_STEMS[case], spec, q09.solve(case=case, parts=spec.parts),
            "น้ำออกจากเซลล์เมื่อข้างนอกเข้มข้นกว่า ผนังเซลล์กันไม่ให้เซลล์พืชแตก",
            "การลำเลียงสารผ่านเซลล์", "ภาพเซลล์ในของเหลวสี่ภาพ A ถึง D")


LIPID_STEMS = {
    "sugary": "ภาพแสดงลิพิดสี่ชนิด ภาพใดคือไกลโคลิพิด",
    "fat": "ภาพแสดงลิพิดสี่ชนิด ภาพใดคือไตรเอซิลกลีเซอรอล",
    "phospho": "ภาพแสดงลิพิดสี่ชนิด ภาพใดคือฟอสโฟลิพิด",
    "sterol": "ภาพแสดงลิพิดสี่ชนิด ภาพใดคือคอเลสเตอรอล",
}


@question_type("biology.posn2562_q10", display_name={"th": "ลิพิดสี่ชนิด"},
               level=LEVEL, subject=SUBJECT, topic="สารชีวโมเลกุล")
class FourLipidShapes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LIPID_PANELS), rng.choice(tuple(LIPID_STEMS))
        return _panel(
            10, LIPID_STEMS[case], spec, q10.solve(case=case, parts=spec.parts),
            "นับหางกรดไขมัน แล้วดูว่าส่วนหัวเป็นอะไร",
            "สารชีวโมเลกุล", "ภาพลิพิดสี่ชนิด A ถึง D")


FAMILY_STEMS = {
    "limited": "ภาพแสดงพันธุประวัติของสี่ครอบครัว หญิงที่มีเลข 0 ไม่มีแอลลีลก่อโรค ภาพใดอธิบายได้ว่ายีนอยู่บนออโตโซม แต่แสดงอาการเฉพาะเพศชาย",
    "y": "ภาพแสดงพันธุประวัติของสี่ครอบครัว หญิงที่มีเลข 0 ไม่มีแอลลีลก่อโรค ภาพใดเข้ากับยีนก่อโรคบนโครโมโซม Y",
    "x": "ภาพแสดงพันธุประวัติของสี่ครอบครัว หญิงที่มีเลข 0 ไม่มีแอลลีลก่อโรค ภาพใดเข้ากับแอลลีลด้อยบนโครโมโซม X",
    "both": "ภาพแสดงพันธุประวัติของสี่ครอบครัว หญิงที่มีเลข 0 ไม่มีแอลลีลก่อโรค ภาพใดเข้ากับแอลลีลเด่นบนออโตโซม ที่แสดงอาการได้ทั้งสองเพศ",
}


@question_type("biology.posn2562_q11", display_name={"th": "พันธุประวัติของสี่ครอบครัว"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class WhoHasItInFourFamilies(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FAMILY_PANELS), rng.choice(tuple(FAMILY_STEMS))
        return _panel(
            11, FAMILY_STEMS[case], spec, q11.solve(case=case, parts=spec.parts),
            "ดูว่าหญิงเป็นโรคหรือไม่ พ่อส่งต่อให้ลูกชายได้หรือไม่ และส่งผ่านลูกสาวที่ปกติได้หรือไม่",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพพันธุประวัติสี่ครอบครัว A ถึง D")


EAR_STEMS = {
    "three": "ความยาวหูกระต่ายควบคุมด้วยยีน 5 คู่ แอลลีลเด่นแต่ละแอลลีลทำให้หูยาวขึ้นเท่ากัน หูสั้นที่สุด 15 เซนติเมตร และยาวที่สุด 30 เซนติเมตร ภาพใดแสดงกระต่ายที่หูยาว 24 เซนติเมตร",
    "half": "ความยาวหูกระต่ายควบคุมด้วยยีน 5 คู่ แอลลีลเด่นแต่ละแอลลีลทำให้หูยาวขึ้นเท่ากัน หูสั้นที่สุด 15 เซนติเมตร และยาวที่สุด 30 เซนติเมตร ภาพใดแสดงกระต่ายที่หูยาว 22.5 เซนติเมตร",
    "none": "ความยาวหูกระต่ายควบคุมด้วยยีน 5 คู่ แอลลีลเด่นแต่ละแอลลีลทำให้หูยาวขึ้นเท่ากัน หูสั้นที่สุด 15 เซนติเมตร และยาวที่สุด 30 เซนติเมตร ภาพใดแสดงกระต่ายที่หูยาว 15 เซนติเมตร",
    "all": "ความยาวหูกระต่ายควบคุมด้วยยีน 5 คู่ แอลลีลเด่นแต่ละแอลลีลทำให้หูยาวขึ้นเท่ากัน หูสั้นที่สุด 15 เซนติเมตร และยาวที่สุด 30 เซนติเมตร ภาพใดแสดงกระต่ายที่หูยาว 30 เซนติเมตร",
}


@question_type("biology.posn2562_q12", display_name={"th": "ยีนหลายคู่กับความยาวหูกระต่าย"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class FiveGenesForEars(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EAR_PANELS), rng.choice(tuple(EAR_STEMS))
        return _panel(
            12, EAR_STEMS[case], spec, q12.solve(case=case, parts=spec.parts),
            "แอลลีลเด่น 10 แอลลีลทำให้หูยาวขึ้น 15 เซนติเมตร จึงเพิ่มแอลลีลละ 1.5 เซนติเมตร",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพกระต่ายและแอลลีลสี่แบบ A ถึง D")


SKIN_STEMS = {
    "marked": "แม่เป็นโรคผิวหนังที่เกิดจากแอลลีลเด่นบนโครโมโซม X ส่วนพ่อปกติ ภาพแสดงลูกที่เป็นไปได้ ภาพใดคือลูกสาวที่มีปานเป็นบางบริเวณ",
    "lost": "แม่เป็นโรคผิวหนังที่เกิดจากแอลลีลเด่นบนโครโมโซม X ส่วนพ่อปกติ ภาพแสดงลูกที่เป็นไปได้ ภาพใดคือลูกชายที่มักแท้งก่อนคลอด",
    "boy": "แม่เป็นโรคผิวหนังที่เกิดจากแอลลีลเด่นบนโครโมโซม X ส่วนพ่อปกติ ภาพแสดงลูกที่เป็นไปได้ ภาพใดคือลูกชายปกติ",
    "girl": "แม่เป็นโรคผิวหนังที่เกิดจากแอลลีลเด่นบนโครโมโซม X ส่วนพ่อปกติ ภาพแสดงลูกที่เป็นไปได้ ภาพใดคือลูกสาวปกติ",
}


@question_type("biology.posn2562_q13", display_name={"th": "โรคที่เกิดจากแอลลีลเด่นบนโครโมโซม X"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class PatchySkinChildren(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SKIN_PANELS), rng.choice(tuple(SKIN_STEMS))
        return _panel(
            13, SKIN_STEMS[case], spec, q13.solve(case=case, parts=spec.parts),
            "ดูว่ามีโครโมโซม Y หรือไม่ แล้วดูว่ามีแถบสีแดงหรือไม่",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพโครโมโซมและเซลล์ผิวหนังของลูกสี่คน A ถึง D")


SPOT_STEMS = {
    "twice": "พืช ABC/abc ผสมกับพืช abc/abc ภาพแสดงโครโมโซมที่ลูกได้จากพืชต้นแรก และดอกของลูก ภาพใดเกิดจากครอสซิงโอเวอร์สองครั้ง จึงพบน้อยที่สุด",
    "whole": "พืช ABC/abc ผสมกับพืช abc/abc ภาพแสดงโครโมโซมที่ลูกได้จากพืชต้นแรก และดอกของลูก ภาพใดไม่เกิดครอสซิงโอเวอร์",
    "near": "พืช ABC/abc ผสมกับพืช abc/abc ภาพแสดงโครโมโซมที่ลูกได้จากพืชต้นแรก และดอกของลูก ภาพใดเกิดครอสซิงโอเวอร์ระหว่าง A กับ B เท่านั้น",
    "far": "พืช ABC/abc ผสมกับพืช abc/abc ภาพแสดงโครโมโซมที่ลูกได้จากพืชต้นแรก และดอกของลูก ภาพใดเกิดครอสซิงโอเวอร์ระหว่าง B กับ C เท่านั้น",
}


@question_type("biology.posn2562_q14", display_name={"th": "ยีนสามตำแหน่งบนโครโมโซมเดียวกัน"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class SpotsFromThreeGenes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SPOT_PANELS), rng.choice(tuple(SPOT_STEMS))
        return _panel(
            14, SPOT_STEMS[case], spec, q14.solve(case=case, parts=spec.parts),
            "นับจุดที่โครโมโซมเปลี่ยนสี จุดเปลี่ยนหนึ่งแห่งคือครอสซิงโอเวอร์หนึ่งครั้ง",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพโครโมโซมและดอกไม้สี่ภาพ A ถึง D")


TUBE_STEMS = {
    "rumen": "ภาพแสดงส่วนของทางเดินอาหารสี่ภาพ ภาพใดคือกระเพาะของวัวส่วนที่เกิดการหมัก",
    "gullet": "ภาพแสดงส่วนของทางเดินอาหารสี่ภาพ ภาพใดคือหลอดอาหารซึ่งเป็นเพียงทางผ่าน",
    "small": "ภาพแสดงส่วนของทางเดินอาหารสี่ภาพ ภาพใดเป็นบริเวณที่ดูดซึมสารอาหารมากที่สุด",
    "large": "ภาพแสดงส่วนของทางเดินอาหารสี่ภาพ ภาพใดคือลำไส้ใหญ่",
}


@question_type("biology.posn2562_q15", display_name={"th": "หน้าที่ของทางเดินอาหารแต่ละส่วน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class WorkOfFourTubes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TUBE_PANELS), rng.choice(tuple(TUBE_STEMS))
        return _panel(
            15, TUBE_STEMS[case], spec, q15.solve(case=case, parts=spec.parts),
            "มองหาจุลินทรีย์ วิลลัส หรือลูกศรน้ำ",
            "ระบบย่อยอาหาร", "ภาพส่วนของทางเดินอาหารสี่ภาพ A ถึง D")


MILK_STEMS = {
    "brush": "ภาพแสดงการย่อยและดูดซึมนมที่ผนังลำไส้เล็ก หมายเลขใดคือบริเวณที่เอนไซม์แล็กเทสย่อยแล็กโทส",
    "lacteal": "ภาพแสดงการย่อยและดูดซึมนมที่ผนังลำไส้เล็ก หมายเลขใดรับไขมันที่ดูดซึมแล้ว",
    "capillary": "ภาพแสดงการย่อยและดูดซึมนมที่ผนังลำไส้เล็ก หมายเลขใดรับกาแล็กโทสที่ดูดซึมแล้ว",
    "droplet": "ภาพแสดงการย่อยและดูดซึมนมที่ผนังลำไส้เล็ก หมายเลขใดคือหยดไขมันที่มีน้ำดีหุ้ม",
}


@question_type("biology.posn2562_q16", display_name={"th": "การย่อยและดูดซึมนม"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class MilkAtTheVillus(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(VILLUS_PLATES), rng.choice(tuple(MILK_STEMS))
        return _numbered(
            16, MILK_STEMS[case], spec, q16.solve(case=case, parts=spec.parts),
            "ตามน้ำตาลสองสีและหยดไขมันสีเหลืองจากช่องลำไส้เข้าไปในวิลลัส",
            "ระบบย่อยอาหาร", "ภาพวิลลัสในลำไส้เล็ก มีหมายเลข 1 ถึง 4")


CUTTER_STEMS = {
    "starch": "ภาพแสดงการทำให้อาหารมีขนาดเล็กลงสี่แบบ ภาพใดแสดงการย่อยแป้ง",
    "fat": "ภาพแสดงการทำให้อาหารมีขนาดเล็กลงสี่แบบ ภาพใดไม่ได้ใช้เอนไซม์",
    "grass": "ภาพแสดงการทำให้อาหารมีขนาดเล็กลงสี่แบบ ภาพใดอธิบายว่าวัวได้พลังงานจากหญ้าอย่างไร",
    "protein": "ภาพแสดงการทำให้อาหารมีขนาดเล็กลงสี่แบบ ภาพใดแสดงการทำงานของโปรตีเอส",
}


@question_type("biology.posn2562_q17", display_name={"th": "การย่อยสารอาหารชนิดต่าง ๆ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class CuttersOfFood(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CUTTER_PANELS), rng.choice(tuple(CUTTER_STEMS))
        return _panel(
            17, CUTTER_STEMS[case], spec, q17.solve(case=case, parts=spec.parts),
            "ดูชนิดของสารที่ถูกตัด และดูว่าเอนไซม์มาจากที่ใด",
            "ระบบย่อยอาหาร", "ภาพการย่อยอาหารสี่ภาพ A ถึง D")


JAR_STEMS = {
    "pulled": "ภาพแสดงแบบจำลองการหายใจ ลูกโป่งแทนปอด แผ่นยางแทนกะบังลม ภาพใดตรงกับการหายใจเข้า",
    "pushed": "ภาพแสดงแบบจำลองการหายใจ ลูกโป่งแทนปอด แผ่นยางแทนกะบังลม ภาพใดตรงกับการหายใจออก",
    "leak": "ภาพแสดงแบบจำลองการหายใจ ลูกโป่งแทนปอด แผ่นยางแทนกะบังลม ภาพใดตรงกับผนังทรวงอกที่ทะลุจนปอดแฟบ",
    "rest": "ภาพแสดงแบบจำลองการหายใจ ลูกโป่งแทนปอด แผ่นยางแทนกะบังลม ภาพใดยังไม่มีแรงดึงหรือดันแผ่นยาง",
}


@question_type("biology.posn2562_q18", display_name={"th": "แบบจำลองการหายใจ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหายใจ")
class BalloonJarLungs(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(JAR_PANELS), rng.choice(tuple(JAR_STEMS))
        return _panel(
            18, JAR_STEMS[case], spec, q18.solve(case=case, parts=spec.parts),
            "ดึงแผ่นยางลง ปริมาตรในขวดเพิ่ม ความดันลด อากาศจึงเข้าลูกโป่ง",
            "ระบบหายใจ", "ภาพขวดแก้วกับลูกโป่งสี่ภาพ A ถึง D")


MEETING_STEMS = {
    "general": "ภาพแสดงการตอบสนองของร่างกายเมื่อพบเชื้อเดิมสองครั้ง ภาพใดตรงกับการอักเสบ ซึ่งเกิดทันทีและเท่ากันทุกครั้ง",
    "specific": "ภาพแสดงการตอบสนองของร่างกายเมื่อพบเชื้อเดิมสองครั้ง ภาพใดแสดงผลของเซลล์ความจำ",
    "forgetful": "ภาพแสดงการตอบสนองของร่างกายเมื่อพบเชื้อเดิมสองครั้ง ภาพใดเริ่มตอบสนองช้าทั้งสองครั้งเพราะไม่มีเซลล์ความจำ",
    "absent": "ภาพแสดงการตอบสนองของร่างกายเมื่อพบเชื้อเดิมสองครั้ง ภาพใดร่างกายไม่ตอบสนองเลย",
}


@question_type("biology.posn2562_q19", display_name={"th": "ภูมิคุ้มกันแบบจำเพาะและไม่จำเพาะ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบภูมิคุ้มกัน")
class TwoMeetingsWithAGerm(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MEETING_PANELS), rng.choice(tuple(MEETING_STEMS))
        return _panel(
            19, MEETING_STEMS[case], spec, q19.solve(case=case, parts=spec.parts),
            "ดูว่าเริ่มตอบสนองเร็วเพียงใด และครั้งที่สองแรงกว่าครั้งแรกหรือไม่",
            "ระบบภูมิคุ้มกัน", "ภาพกราฟการตอบสนองสี่ภาพ A ถึง D")


VESSEL_STEMS = {
    "speed": "ภาพแสดงค่าที่วัดได้ จากหลอดเลือดแดงใหญ่ จนถึงหลอดเลือดดำใหญ่ แต่ละภาพใช้มาตราส่วนของตนเอง ภาพใดคือความเร็วของเลือด",
    "pressure": "ภาพแสดงค่าที่วัดได้ จากหลอดเลือดแดงใหญ่ จนถึงหลอดเลือดดำใหญ่ แต่ละภาพใช้มาตราส่วนของตนเอง ภาพใดคือความดันเลือด",
    "area": "ภาพแสดงค่าที่วัดได้ จากหลอดเลือดแดงใหญ่ จนถึงหลอดเลือดดำใหญ่ แต่ละภาพใช้มาตราส่วนของตนเอง ภาพใดคือพื้นที่หน้าตัดรวม",
    "volume": "ภาพแสดงค่าที่วัดได้ จากหลอดเลือดแดงใหญ่ จนถึงหลอดเลือดดำใหญ่ แต่ละภาพใช้มาตราส่วนของตนเอง ภาพใดคือปริมาณเลือดที่อยู่ในหลอดเลือดแต่ละชนิด",
}


@question_type("biology.posn2562_q20", display_name={"th": "ความดันและความเร็วเลือดในหลอดเลือด"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class CurvesAlongTheVessels(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(VESSEL_PANELS), rng.choice(tuple(VESSEL_STEMS))
        return _panel(
            20, VESSEL_STEMS[case], spec, q20.solve(case=case, parts=spec.parts),
            "ความดันลดลงตลอดทาง ส่วนเลือดไหลช้าที่สุดที่หลอดเลือดฝอย",
            "ระบบหมุนเวียนเลือด", "ภาพกราฟสี่ภาพ A ถึง D ตลอดหลอดเลือด")


TRACE_STEMS = {
    "lost": "ภาพแสดงคลื่นไฟฟ้าหัวใจของคนสี่คนในเวลาเท่ากัน ภาพใดแสดงว่าไซโนเอเทรียลโนดหยุดทำงาน",
    "excited": "ภาพแสดงคลื่นไฟฟ้าหัวใจของคนสี่คนในเวลาเท่ากัน ภาพใดคือหัวใจที่ถูกกระตุ้นด้วยระบบประสาทซิมพาเทติก",
    "blocked": "ภาพแสดงคลื่นไฟฟ้าหัวใจของคนสี่คนในเวลาเท่ากัน ภาพใดสัญญาณจากหัวใจห้องบนบางครั้งไปไม่ถึงห้องล่าง",
    "calm": "ภาพแสดงคลื่นไฟฟ้าหัวใจของคนสี่คนในเวลาเท่ากัน ภาพใดคือหัวใจปกติขณะพัก",
}


@question_type("biology.posn2562_q21", display_name={"th": "คลื่นไฟฟ้าหัวใจ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class FourHeartTraces(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TRACE_PANELS), rng.choice(tuple(TRACE_STEMS))
        return _panel(
            21, TRACE_STEMS[case], spec, q21.solve(case=case, parts=spec.parts),
            "นับคลื่นเล็กที่มาก่อน แล้วนับยอดสูง",
            "ระบบหมุนเวียนเลือด", "ภาพคลื่นไฟฟ้าหัวใจสี่ภาพ A ถึง D")


OVARY_STEMS = {
    "below": "ภาพแสดงดอกไม้ผ่าตามยาวสี่แบบ ภาพใดมีรังไข่อยู่ใต้วงกลีบแบบเดียวกับดอกทับทิม",
    "above": "ภาพแสดงดอกไม้ผ่าตามยาวสี่แบบ ภาพใดมีรังไข่เดี่ยวอยู่เหนือวงกลีบแบบเดียวกับดอกมะเขือ",
    "lotus": "ภาพแสดงดอกไม้ผ่าตามยาวสี่แบบ ภาพใดคือดอกบัวหลวงที่รังไข่ฝังอยู่ในฐานรองดอก",
    "cup": "ภาพแสดงดอกไม้ผ่าตามยาวสี่แบบ ภาพใดมีรังไข่หลายอันอยู่ในฐานดอกรูปถ้วย",
}


@question_type("biology.posn2562_q22", display_name={"th": "ตำแหน่งรังไข่ของดอก"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class OvaryAboveOrBelow(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(OVARY_PANELS), rng.choice(tuple(OVARY_STEMS))
        return _panel(
            22, OVARY_STEMS[case], spec, q22.solve(case=case, parts=spec.parts),
            "หาจุดที่กลีบติดกับดอก แล้วดูว่ารังไข่อยู่เหนือหรือใต้จุดนั้น",
            "การสืบพันธุ์ของพืชดอก", "ภาพดอกผ่าตามยาวสี่ภาพ A ถึง D")


SHARE_STEMS = {
    "apart": "ภาพแสดงพืชสองต้นของชนิดเดียวกันและดอกที่พบ ภาพใดคือพืชที่ดอกเพศผู้และดอกเพศเมียอยู่ต่างต้น",
    "together": "ภาพแสดงพืชสองต้นของชนิดเดียวกันและดอกที่พบ ภาพใดคือพืชที่ดอกเพศผู้และดอกเพศเมีย แยกดอกแต่อยู่ร่วมต้น",
    "perfect": "ภาพแสดงพืชสองต้นของชนิดเดียวกันและดอกที่พบ ภาพใดทุกดอกเป็นดอกสมบูรณ์เพศ",
    "mixed": "ภาพแสดงพืชสองต้นของชนิดเดียวกันและดอกที่พบ ภาพใดมีดอกสมบูรณ์เพศและดอกเพศผู้อยู่ในต้นเดียวกัน",
}


@question_type("biology.posn2562_q23", display_name={"th": "ดอกแยกเพศและพืชแยกต้น"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class WhoHasWhichFlowers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SHARE_PANELS), rng.choice(tuple(SHARE_STEMS))
        return _panel(
            23, SHARE_STEMS[case], spec, q23.solve(case=case, parts=spec.parts),
            "ดูทีละดอกว่ามีเกสรสีเหลือง สีเขียว หรือทั้งสองอย่าง",
            "การสืบพันธุ์ของพืชดอก", "ภาพพืชสองต้นสี่ภาพ A ถึง D")


MANGO_STEMS = {
    "coat": "ภาพแสดงผลมะม่วงผ่าตามยาว หมายเลขใดเจริญมาจากผนังออวุล",
    "stone": "ภาพแสดงผลมะม่วงผ่าตามยาว หมายเลขใดคือผนังผลชั้นใน",
    "flesh": "ภาพแสดงผลมะม่วงผ่าตามยาว หมายเลขใดคือผนังผลชั้นกลาง",
    "skin": "ภาพแสดงผลมะม่วงผ่าตามยาว หมายเลขใดคือผนังผลชั้นนอก",
}


@question_type("biology.posn2562_q24", display_name={"th": "ส่วนของผลและเมล็ด"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class MangoCutOpen(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MANGO_PLATES), rng.choice(tuple(MANGO_STEMS))
        return _numbered(
            24, MANGO_STEMS[case], spec, q24.solve(case=case, parts=spec.parts),
            "ผนังรังไข่เจริญเป็นผนังผลสามชั้น ผนังออวุลเจริญเป็นเปลือกหุ้มเมล็ด",
            "การสืบพันธุ์ของพืชดอก", "ภาพผลมะม่วงผ่าตามยาว มีหมายเลข 1 ถึง 4")


STORE_STEMS = {
    "pine": "ภาพแสดงแหล่งอาหารของเอ็มบริโอพืชสี่แบบ ภาพใดคือเมล็ดของพืชเมล็ดเปลือย",
    "grain": "ภาพแสดงแหล่งอาหารของเอ็มบริโอพืชสี่แบบ ภาพใดมีเอนโดสเปิร์มจากการปฏิสนธิซ้อน",
    "bean": "ภาพแสดงแหล่งอาหารของเอ็มบริโอพืชสี่แบบ ภาพใดเก็บอาหารไว้ในใบเลี้ยง",
    "fern": "ภาพแสดงแหล่งอาหารของเอ็มบริโอพืชสี่แบบ ภาพใดไม่มีเมล็ด",
}


@question_type("biology.posn2562_q25", display_name={"th": "แหล่งอาหารของเอ็มบริโอพืช"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class StoresForTheEmbryo(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STORE_PANELS), rng.choice(tuple(STORE_STEMS))
        return _panel(
            25, STORE_STEMS[case], spec, q25.solve(case=case, parts=spec.parts),
            "ดูจำนวนชุดโครโมโซมของแหล่งอาหาร แล้วดูว่ามีเปลือกหุ้มเมล็ดหรือไม่",
            "การสืบพันธุ์ของพืชดอก", "ภาพเอ็มบริโอและแหล่งอาหารสี่ภาพ A ถึง D")


MIMOSA_STEMS = {
    "joint": "ภาพแสดงใบไมยราบหลังถูกสัมผัส หมายเลขใดคือพัลไวนัส",
    "lower": "ภาพแสดงใบไมยราบหลังถูกสัมผัส หมายเลขใดคือเซลล์ที่สูญเสียแรงดันเต่ง",
    "upper": "ภาพแสดงใบไมยราบหลังถูกสัมผัส หมายเลขใดคือเซลล์ที่ยังเต่งอยู่",
    "leaflet": "ภาพแสดงใบไมยราบหลังถูกสัมผัส หมายเลขใดคือใบย่อยที่หุบแล้ว",
}


@question_type("biology.posn2562_q26", display_name={"th": "การหุบของใบไมยราบ"},
               level=LEVEL, subject=SUBJECT, topic="การตอบสนองของพืช")
class MimosaJoint(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MIMOSA_PLATES), rng.choice(tuple(MIMOSA_STEMS))
        return _numbered(
            26, MIMOSA_STEMS[case], spec, q26.solve(case=case, parts=spec.parts),
            "ก้านใบตกเพราะเซลล์ด้านล่างของโคนก้านเสียน้ำ",
            "การตอบสนองของพืช", "ภาพใบไมยราบและภาพขยายโคนก้านใบ มีหมายเลข 1 ถึง 4")


SIGNAL_STEMS = {
    "pull": "ภาพแสดงการเคลื่อนไหวของพืชต่อสิ่งเร้าสี่แบบ ภาพใดคือการตอบสนองต่อแรงโน้มถ่วง",
    "warm": "ภาพแสดงการเคลื่อนไหวของพืชต่อสิ่งเร้าสี่แบบ ภาพใดทิศการเคลื่อนไหวไม่สัมพันธ์กับทิศของสิ่งเร้า",
    "sun": "ภาพแสดงการเคลื่อนไหวของพืชต่อสิ่งเร้าสี่แบบ ภาพใดคือโฟโททรอปิซึม",
    "wet": "ภาพแสดงการเคลื่อนไหวของพืชต่อสิ่งเร้าสี่แบบ ภาพใดคือไฮโดรทรอปิซึม",
}


@question_type("biology.posn2562_q27", display_name={"th": "ทรอปิซึมและนาสติก"},
               level=LEVEL, subject=SUBJECT, topic="การตอบสนองของพืช")
class BentByWhichSignal(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SIGNAL_PANELS), rng.choice(tuple(SIGNAL_STEMS))
        return _panel(
            27, SIGNAL_STEMS[case], spec, q27.solve(case=case, parts=spec.parts),
            "ดูว่าส่วนของพืชโค้งเข้าหาหรือหนีสิ่งเร้า หรือเพียงบานออก",
            "การตอบสนองของพืช", "ภาพการเคลื่อนไหวของพืชสี่ภาพ A ถึง D")


SPRAY_STEMS = {
    "leaf": "ภาพแสดงผลของการให้น้ำเปล่าเทียบกับฮอร์โมนพืชสี่ชนิด ภาพใดแสดงการชะลอการแก่ของใบ",
    "cutting": "ภาพแสดงผลของการให้น้ำเปล่าเทียบกับฮอร์โมนพืชสี่ชนิด ภาพใดใช้ในการปักชำกิ่ง",
    "dwarf": "ภาพแสดงผลของการให้น้ำเปล่าเทียบกับฮอร์โมนพืชสี่ชนิด ภาพใดแสดงการยืดของลำต้น",
    "seed": "ภาพแสดงผลของการให้น้ำเปล่าเทียบกับฮอร์โมนพืชสี่ชนิด ภาพใดแสดงการยับยั้งการงอกของเมล็ด",
}


@question_type("biology.posn2562_q28", display_name={"th": "ผลของฮอร์โมนพืช"},
               level=LEVEL, subject=SUBJECT, topic="การตอบสนองของพืช")
class FourSprays(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SPRAY_PANELS), rng.choice(tuple(SPRAY_STEMS))
        return _panel(
            28, SPRAY_STEMS[case], spec, q28.solve(case=case, parts=spec.parts),
            "เทียบด้านซ้ายที่ได้น้ำเปล่ากับด้านขวาที่ได้ฮอร์โมน",
            "การตอบสนองของพืช", "ภาพเทียบผลของน้ำกับฮอร์โมนสี่ภาพ A ถึง D")


HEIGHT_STEMS = {
    "raised": "ภาพแสดงผิวใบสี่แบบเมื่อลมและแสงเท่ากัน ภาพใดคายน้ำได้มากที่สุด",
    "hairy": "ภาพแสดงผิวใบสี่แบบเมื่อลมและแสงเท่ากัน ภาพใดคายน้ำได้น้อยที่สุด",
    "level": "ภาพแสดงผิวใบสี่แบบเมื่อลมและแสงเท่ากัน ภาพใดคือปากใบแบบทั่วไปที่อยู่ระดับเดียวกับผิวใบ",
    "sunken": "ภาพแสดงผิวใบสี่แบบเมื่อลมและแสงเท่ากัน ภาพใดคือปากใบจมที่ไม่มีขนปกคลุม",
}


@question_type("biology.posn2562_q29", display_name={"th": "ตำแหน่งปากใบกับการคายน้ำ"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class StomataHeights(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(HEIGHT_PANELS), rng.choice(tuple(HEIGHT_STEMS))
        return _panel(
            29, HEIGHT_STEMS[case], spec, q29.solve(case=case, parts=spec.parts),
            "อากาศชื้นที่ค้างอยู่เหนือปากใบทำให้คายน้ำช้าลง",
            "การลำเลียงของพืช", "ภาพผิวใบตัดขวางสี่ภาพ A ถึง D")


CUT_STEMS = {
    "below": "ภาพแสดงการตัดก้านสมองที่ระดับต่างกัน และการหายใจหลังตัด ภาพใดแสดงว่าเมดัลลาส่งคำสั่งไปยังกล้ามเนื้อหายใจไม่ได้",
    "high": "ภาพแสดงการตัดก้านสมองที่ระดับต่างกัน และการหายใจหลังตัด ภาพใดแสดงว่าสมองส่วนกลาง ไม่จำเป็นต่อจังหวะการหายใจ",
    "low": "ภาพแสดงการตัดก้านสมองที่ระดับต่างกัน และการหายใจหลังตัด ภาพใดเหลือเมดัลลาทำงานลำพังโดยไม่มีพอนส์",
    "middle": "ภาพแสดงการตัดก้านสมองที่ระดับต่างกัน และการหายใจหลังตัด ภาพใดหายใจเข้าค้างไว้นานหลังเสียพอนส์ส่วนบน",
}


@question_type("biology.posn2562_q30", display_name={"th": "ก้านสมองกับการหายใจ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class CutsInTheBrainstem(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CUT_PANELS), rng.choice(tuple(CUT_STEMS))
        return _panel(
            30, CUT_STEMS[case], spec, q30.solve(case=case, parts=spec.parts),
            "ดูว่าส่วนใดยังต่ออยู่กับไขสันหลังใต้รอยตัด",
            "ระบบประสาท", "ภาพก้านสมองที่ถูกตัดและกราฟการหายใจสี่ภาพ A ถึง D")


CHAIN_ROUTE_STEMS = {
    "fight": "ภาพแสดงเส้นทางประสาทสั่งการจากไขสันหลังสี่แบบ ภาพใดคือระบบประสาทซิมพาเทติกที่ไปยังหัวใจ",
    "rest": "ภาพแสดงเส้นทางประสาทสั่งการจากไขสันหลังสี่แบบ ภาพใดคือระบบประสาทพาราซิมพาเทติก",
    "will": "ภาพแสดงเส้นทางประสาทสั่งการจากไขสันหลังสี่แบบ ภาพใดคือระบบประสาทโซมาติก",
    "gland": "ภาพแสดงเส้นทางประสาทสั่งการจากไขสันหลังสี่แบบ ภาพใดคือการกระตุ้นต่อมหมวกไตชั้นใน",
}


@question_type("biology.posn2562_q31", display_name={"th": "เส้นทางประสาทสั่งการ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class FourWaysOutOfTheCord(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHAIN_ROUTE_PANELS), rng.choice(tuple(CHAIN_ROUTE_STEMS))
        return _panel(
            31, CHAIN_ROUTE_STEMS[case], spec, q31.solve(case=case, parts=spec.parts),
            "ดูว่ามีเซลล์ประสาทกี่เซลล์ และปมประสาทอยู่ใกล้ไขสันหลังหรือใกล้อวัยวะ",
            "ระบบประสาท", "ภาพเส้นทางประสาทสี่ภาพ A ถึง D")


AXON_STEMS = {
    "thick_wrapped": "ภาพแสดงแอกซอนสี่เส้น และระยะที่กระแสประสาทเดินทางได้ในเวลาเท่ากัน ภาพใดกระแสประสาทเคลื่อนที่เร็วที่สุด",
    "thin_bare": "ภาพแสดงแอกซอนสี่เส้น และระยะที่กระแสประสาทเดินทางได้ในเวลาเท่ากัน ภาพใดกระแสประสาทเคลื่อนที่ช้าที่สุด",
    "thin_wrapped": "ภาพแสดงแอกซอนสี่เส้น และระยะที่กระแสประสาทเดินทางได้ในเวลาเท่ากัน ภาพใดเป็นแอกซอนเล็กที่เร็วกว่าแอกซอนใหญ่ เพราะมีเยื่อไมอีลิน",
    "thick_bare": "ภาพแสดงแอกซอนสี่เส้น และระยะที่กระแสประสาทเดินทางได้ในเวลาเท่ากัน ภาพใดเร็วขึ้นด้วยขนาดใหญ่เพียงอย่างเดียว แบบเดียวกับแอกซอนยักษ์ของหมึก",
}


@question_type("biology.posn2562_q32", display_name={"th": "ความเร็วของกระแสประสาท"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class FourAxonsRace(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(AXON_PANELS), rng.choice(tuple(AXON_STEMS))
        return _panel(
            32, AXON_STEMS[case], spec, q32.solve(case=case, parts=spec.parts),
            "ดูแถบสีแดงใต้แอกซอน แล้วเทียบความหนาและเยื่อหุ้ม",
            "ระบบประสาท", "ภาพแอกซอนสี่ภาพ A ถึง D")


GAP_STEMS = {
    "cut": "ภาพแสดงการกำจัดสารสื่อประสาทออกจากไซแนปส์ ภาพใดตรงกับการสลายแอซิทิลโคลีนด้วยเอนไซม์",
    "back": "ภาพแสดงการกำจัดสารสื่อประสาทออกจากไซแนปส์ ภาพใดสารสื่อประสาทถูกดูดกลับเข้าเซลล์ก่อนไซแนปส์",
    "glia": "ภาพแสดงการกำจัดสารสื่อประสาทออกจากไซแนปส์ ภาพใดเซลล์เกลียช่วยเก็บสารสื่อประสาท",
    "stuck": "ภาพแสดงการกำจัดสารสื่อประสาทออกจากไซแนปส์ ภาพใดเซลล์หลังไซแนปส์จะถูกกระตุ้นต่อเนื่อง",
}


@question_type("biology.posn2562_q33", display_name={"th": "การกำจัดสารสื่อประสาท"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class ClearingTheGap(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GAP_PANELS), rng.choice(tuple(GAP_STEMS))
        return _panel(
            33, GAP_STEMS[case], spec, q33.solve(case=case, parts=spec.parts),
            "ดูลูกศรสีแดงหรือเอนไซม์ในช่องไซแนปส์",
            "ระบบประสาท", "ภาพไซแนปส์สี่ภาพ A ถึง D")


CORD_STEMS = {
    "back": "ภาพแสดงการตัดเส้นประสาทใกล้ไขสันหลัง ข้างที่ตัดเชื่อมกับผิวหนังและกล้ามเนื้อ ภาพใดผิวหนังไม่รู้สึกแต่กล้ามเนื้อยังขยับได้",
    "front": "ภาพแสดงการตัดเส้นประสาทใกล้ไขสันหลัง ข้างที่ตัดเชื่อมกับผิวหนังและกล้ามเนื้อ ภาพใดผิวหนังรู้สึกแต่กล้ามเนื้อขยับไม่ได้",
    "mixed": "ภาพแสดงการตัดเส้นประสาทใกล้ไขสันหลัง ข้างที่ตัดเชื่อมกับผิวหนังและกล้ามเนื้อ ภาพใดทั้งไม่รู้สึกและขยับไม่ได้",
    "whole": "ภาพแสดงการตัดเส้นประสาทใกล้ไขสันหลัง ข้างที่ตัดเชื่อมกับผิวหนังและกล้ามเนื้อ ภาพใดยังรู้สึกและขยับได้ตามปกติ",
}


@question_type("biology.posn2562_q34", display_name={"th": "รากประสาทไขสันหลัง"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class FourCutsNearTheCord(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CORD_PANELS), rng.choice(tuple(CORD_STEMS))
        return _panel(
            34, CORD_STEMS[case], spec, q34.solve(case=case, parts=spec.parts),
            "เส้นสีน้ำเงินนำความรู้สึกเข้าทางรากบน เส้นสีแดงนำคำสั่งออกทางรากล่าง",
            "ระบบประสาท", "ภาพไขสันหลังและเส้นประสาทสี่ภาพ A ถึง D")


SENSE_STEMS = {
    "taste": "ภาพแสดงเส้นทางรับความรู้สึกสี่ชนิดเข้าสู่สมอง ภาพใดคือเส้นทางรับรส",
    "smell": "ภาพแสดงเส้นทางรับความรู้สึกสี่ชนิดเข้าสู่สมอง ภาพใดไปถึงสมองส่วนหน้าโดยไม่ผ่านทาลามัสก่อน",
    "sight": "ภาพแสดงเส้นทางรับความรู้สึกสี่ชนิดเข้าสู่สมอง ภาพใดคือเส้นทางการมองเห็น",
    "hearing": "ภาพแสดงเส้นทางรับความรู้สึกสี่ชนิดเข้าสู่สมอง ภาพใดคือเส้นทางการได้ยิน",
}


@question_type("biology.posn2562_q35", display_name={"th": "เส้นทางรับความรู้สึกสู่สมอง"},
               level=LEVEL, subject=SUBJECT, topic="อวัยวะรับความรู้สึก")
class FourSensePaths(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SENSE_PANELS), rng.choice(tuple(SENSE_STEMS))
        return _panel(
            35, SENSE_STEMS[case], spec, q35.solve(case=case, parts=spec.parts),
            "เริ่มจากอวัยวะรับความรู้สึก แล้วตามจุดสีเหลืองไปจนถึงจุดสีแดง",
            "อวัยวะรับความรู้สึก", "ภาพสมองและเส้นทางประสาทสี่ภาพ A ถึง D")


DARK_STEMS = {
    "no_rods": "ภาพแสดงความสว่างต่ำสุดที่คนสี่คนมองเห็นหลังเข้าห้องมืด ภาพใดคือคนที่เซลล์รูปแท่งไม่ทำงาน",
    "no_cones": "ภาพแสดงความสว่างต่ำสุดที่คนสี่คนมองเห็นหลังเข้าห้องมืด ภาพใดคือคนที่มีแต่เซลล์รูปแท่ง จึงแยกสีไม่ได้",
    "slow_rods": "ภาพแสดงความสว่างต่ำสุดที่คนสี่คนมองเห็นหลังเข้าห้องมืด ภาพใดคือคนขาดวิตามินเอที่ปรับตาในที่มืดได้ช้า",
    "normal": "ภาพแสดงความสว่างต่ำสุดที่คนสี่คนมองเห็นหลังเข้าห้องมืด ภาพใดคือคนที่ตาปกติ",
}


@question_type("biology.posn2562_q36", display_name={"th": "เซลล์รูปแท่งและเซลล์รูปกรวย"},
               level=LEVEL, subject=SUBJECT, topic="อวัยวะรับความรู้สึก")
class SeeingInTheDarkCurves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DARK_PANELS), rng.choice(tuple(DARK_STEMS))
        return _panel(
            36, DARK_STEMS[case], spec, q36.solve(case=case, parts=spec.parts),
            "เส้นสีส้มคือเซลล์รูปกรวย เส้นสีน้ำเงินคือเซลล์รูปแท่งซึ่งไวแสงกว่า",
            "อวัยวะรับความรู้สึก", "ภาพกราฟการปรับตาในที่มืดสี่ภาพ A ถึง D")


EAR_PART_STEMS = {
    "ampulla": "ภาพแสดงโครงสร้างของหูชั้นใน หมายเลขใดรับรู้การหมุนของศีรษะ",
    "otolith": "ภาพแสดงโครงสร้างของหูชั้นใน หมายเลขใดมีผลึกแคลเซียมและรับรู้การเอียงของศีรษะ",
    "cochlea": "ภาพแสดงโครงสร้างของหูชั้นใน หมายเลขใดรับคลื่นเสียง",
    "nerve": "ภาพแสดงโครงสร้างของหูชั้นใน หมายเลขใดคือเส้นประสาทสมองคู่ที่ 8",
}


@question_type("biology.posn2562_q37", display_name={"th": "โครงสร้างของหูชั้นใน"},
               level=LEVEL, subject=SUBJECT, topic="อวัยวะรับความรู้สึก")
class InnerEarParts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EAR_PLATES), rng.choice(tuple(EAR_PART_STEMS))
        return _numbered(
            37, EAR_PART_STEMS[case], spec, q37.solve(case=case, parts=spec.parts),
            "ท่อครึ่งวงกลมรับการหมุน ถุงที่มีผลึกรับการเอียง ท่อรูปก้นหอยรับเสียง",
            "อวัยวะรับความรู้สึก", "ภาพหูชั้นใน มีหมายเลข 1 ถึง 4")


GENOME_STEMS = {
    "archaeon": "ภาพแสดงสารพันธุกรรมของสิ่งมีชีวิตและไวรัส ภาพใดคืออาร์เคียซึ่งมีโปรตีนคล้ายฮิสโตนแต่ไม่มีนิวเคลียส",
    "bacterium": "ภาพแสดงสารพันธุกรรมของสิ่งมีชีวิตและไวรัส ภาพใดคือแบคทีเรีย",
    "nucleus": "ภาพแสดงสารพันธุกรรมของสิ่งมีชีวิตและไวรัส ภาพใดคือยูแคริโอต",
    "phage": "ภาพแสดงสารพันธุกรรมของสิ่งมีชีวิตและไวรัส ภาพใดคือไวรัสที่ติดเชื้อแบคทีเรีย",
}


@question_type("biology.posn2562_q38", display_name={"th": "จีโนมของสิ่งมีชีวิตและไวรัส"},
               level=LEVEL, subject=SUBJECT, topic="อาณาจักรมอเนอรา")
class DnaOfFourKinds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GENOME_PANELS), rng.choice(tuple(GENOME_STEMS))
        return _panel(
            38, GENOME_STEMS[case], spec, q38.solve(case=case, parts=spec.parts),
            "ดูว่าดีเอ็นเอเป็นวงหรือเส้น มีนิวเคลียสหรือไม่ และพันรอบโปรตีนหรือไม่",
            "อาณาจักรมอเนอรา", "ภาพสารพันธุกรรมสี่ภาพ A ถึง D")


FLASK_STEMS = {
    "virus": "ภาพแสดงขวดเพาะเลี้ยงสองขวดในแต่ละภาพ ขวดซ้ายมีอาหารอย่างเดียว ขวดขวามีเซลล์ที่มีชีวิตด้วย ภาพใดคือเชื้อที่เพิ่มจำนวนได้เฉพาะเมื่ออยู่กับเซลล์ เช่น ไวรัส",
    "free": "ภาพแสดงขวดเพาะเลี้ยงสองขวดในแต่ละภาพ ขวดซ้ายมีอาหารอย่างเดียว ขวดขวามีเซลล์ที่มีชีวิตด้วย ภาพใดคือแบคทีเรียที่เจริญได้เองและไม่ถูกเซลล์กำจัด",
    "eaten": "ภาพแสดงขวดเพาะเลี้ยงสองขวดในแต่ละภาพ ขวดซ้ายมีอาหารอย่างเดียว ขวดขวามีเซลล์ที่มีชีวิตด้วย ภาพใดคือแบคทีเรียที่ถูกเซลล์กลืนกินจนหมด",
    "dead": "ภาพแสดงขวดเพาะเลี้ยงสองขวดในแต่ละภาพ ขวดซ้ายมีอาหารอย่างเดียว ขวดขวามีเซลล์ที่มีชีวิตด้วย ภาพใดคือเชื้อที่ตายแล้วก่อนใส่ลงขวด",
}


@question_type("biology.posn2562_q39", display_name={"th": "ปรสิตภายในเซลล์อย่างแท้จริง"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class BrothWithAndWithoutCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FLASK_PANELS), rng.choice(tuple(FLASK_STEMS))
        return _panel(
            39, FLASK_STEMS[case], spec, q39.solve(case=case, parts=spec.parts),
            "ขวดที่ขุ่นและมีจุดสีม่วงคือขวดที่เชื้อเพิ่มจำนวน",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพขวดเพาะเลี้ยงสี่ภาพ A ถึง D")


MUSHROOM_STEMS = {
    "gill": "ภาพแสดงโครงสร้างของเห็ด หมายเลขใดเป็นบริเวณที่สร้างสปอร์",
    "threads": "ภาพแสดงโครงสร้างของเห็ด หมายเลขใดคือไมซีเลียมที่ดูดซึมอาหาร",
    "cap": "ภาพแสดงโครงสร้างของเห็ด หมายเลขใดคือหมวกเห็ด",
    "stalk": "ภาพแสดงโครงสร้างของเห็ด หมายเลขใดคือก้านดอกเห็ด",
}


@question_type("biology.posn2562_q40", display_name={"th": "โครงสร้างของเห็ด"},
               level=LEVEL, subject=SUBJECT, topic="อาณาจักรฟังไจ")
class MushroomParts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MUSHROOM_PLATES), rng.choice(tuple(MUSHROOM_STEMS))
        return _numbered(
            40, MUSHROOM_STEMS[case], spec, q40.solve(case=case, parts=spec.parts),
            "สปอร์ร่วงจากครีบใต้หมวก เส้นใยใต้ดินดูดซึมอาหาร",
            "อาณาจักรฟังไจ", "ภาพเห็ดเหนือดินและใต้ดิน มีหมายเลข 1 ถึง 4")


CYCLE_STEMS = {
    "meiosis": "ภาพแสดงวัฏจักรชีวิตของเฟิน หมายเลขใดเกิดการแบ่งเซลล์แบบไมโอซิส",
    "gametes": "ภาพแสดงวัฏจักรชีวิตของเฟิน หมายเลขใดคือการสร้างเซลล์สืบพันธุ์",
    "join": "ภาพแสดงวัฏจักรชีวิตของเฟิน หมายเลขใดคือการปฏิสนธิ",
    "spore": "ภาพแสดงวัฏจักรชีวิตของเฟิน หมายเลขใดคือการเจริญของสปอร์เป็นแกมีโทไฟต์",
}


@question_type("biology.posn2562_q41", display_name={"th": "วัฏจักรชีวิตแบบสลับ"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class PlantLifeWheel(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CYCLE_PLATES), rng.choice(tuple(CYCLE_STEMS))
        return _numbered(
            41, CYCLE_STEMS[case], spec, q41.solve(case=case, parts=spec.parts),
            "แถบบนมีโครโมโซมสองชุด แถบล่างมีชุดเดียว ดูว่าลูกศรใดข้ามแถบ",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพวัฏจักรชีวิตของเฟิน มีหมายเลข 1 ถึง 4")


PARTICLE_STEMS = {
    "minus": "ภาพแสดงการกรองอนุภาคสี่ชนิดที่โกลเมอรูลัส แต่ละภาพเริ่มด้วยอนุภาค 10 อนุภาค ภาพใดตรงกับแอลบูมินซึ่งมีประจุลบ",
    "small": "ภาพแสดงการกรองอนุภาคสี่ชนิดที่โกลเมอรูลัส แต่ละภาพเริ่มด้วยอนุภาค 10 อนุภาค ภาพใดตรงกับกลูโคสหรือโซเดียมไอออน",
    "plus": "ภาพแสดงการกรองอนุภาคสี่ชนิดที่โกลเมอรูลัส แต่ละภาพเริ่มด้วยอนุภาค 10 อนุภาค ภาพใดประจุของอนุภาคช่วยให้ผ่านได้มากขึ้น",
    "plain": "ภาพแสดงการกรองอนุภาคสี่ชนิดที่โกลเมอรูลัส แต่ละภาพเริ่มด้วยอนุภาค 10 อนุภาค ภาพใดเป็นอนุภาคใหญ่ที่ไม่มีประจุ",
}


@question_type("biology.posn2562_q42", display_name={"th": "การกรองที่โกลเมอรูลัส"},
               level=LEVEL, subject=SUBJECT, topic="ระบบขับถ่าย")
class SieveInTheKidney(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PARTICLE_PANELS), rng.choice(tuple(PARTICLE_STEMS))
        return _panel(
            42, PARTICLE_STEMS[case], spec, q42.solve(case=case, parts=spec.parts),
            "ผนังกรองมีประจุลบ จึงผลักประจุลบและดึงดูดประจุบวก",
            "ระบบขับถ่าย", "ภาพการกรองอนุภาคสี่ภาพ A ถึง D")


DUCT_STEMS = {
    "thirsty": "ภาพแสดงเซลล์ผนังท่อรวมสี่แบบ ภาพใดดูดน้ำกลับได้มากและได้ปัสสาวะเข้มข้น",
    "full": "ภาพแสดงเซลล์ผนังท่อรวมสี่แบบ ภาพใดคือคนที่เพิ่งดื่มน้ำมากจนไม่มีฮอร์โมนแอนติไดยูเรติก",
    "deaf": "ภาพแสดงเซลล์ผนังท่อรวมสี่แบบ ภาพใดคือเบาจืดที่เกิดจากตัวรับฮอร์โมนเสีย",
    "washed": "ภาพแสดงเซลล์ผนังท่อรวมสี่แบบ ภาพใดมีช่องน้ำที่ผิวเซลล์ แต่น้ำไม่ถูกดูดกลับเพราะเนื้อไตไม่เค็ม",
}


@question_type("biology.posn2562_q43", display_name={"th": "ฮอร์โมนแอนติไดยูเรติกกับท่อรวม"},
               level=LEVEL, subject=SUBJECT, topic="ระบบขับถ่าย")
class PoresInTheDuctWall(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DUCT_PANELS), rng.choice(tuple(DUCT_STEMS))
        return _panel(
            43, DUCT_STEMS[case], spec, q43.solve(case=case, parts=spec.parts),
            "ดูว่ามีฮอร์โมนหรือไม่ ช่องน้ำอยู่ที่ผิวเซลล์หรือไม่ และเนื้อเยื่อรอบท่อเค็มหรือไม่",
            "ระบบขับถ่าย", "ภาพเซลล์ท่อรวมสี่ภาพ A ถึง D")


BLOOD_STEMS = {
    "slow_breath": "ภาพแสดงเลือดของคนสี่คนบนตาชั่ง ค่าปกติคือ CO2 40 mmHg, HCO3- 24 mmol/L และ pH 7.40 ภาพใดคือภาวะเลือดเป็นกรดเพราะหายใจช้าเกินไป",
    "acid_made": "ภาพแสดงเลือดของคนสี่คนบนตาชั่ง ค่าปกติคือ CO2 40 mmHg, HCO3- 24 mmol/L และ pH 7.40 ภาพใดคือภาวะเลือดเป็นกรดเพราะไตขับกรดไม่ได้",
    "fast_breath": "ภาพแสดงเลือดของคนสี่คนบนตาชั่ง ค่าปกติคือ CO2 40 mmHg, HCO3- 24 mmol/L และ pH 7.40 ภาพใดคือภาวะเลือดเป็นเบสเพราะหายใจเร็วเกินไป",
    "acid_lost": "ภาพแสดงเลือดของคนสี่คนบนตาชั่ง ค่าปกติคือ CO2 40 mmHg, HCO3- 24 mmol/L และ pH 7.40 ภาพใดคือภาวะเลือดเป็นเบสเพราะอาเจียนจนเสียกรด",
}


@question_type("biology.posn2562_q44", display_name={"th": "สมดุลกรดเบสของเลือด"},
               level=LEVEL, subject=SUBJECT, topic="ระบบขับถ่าย")
class AcidBaseScales(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BLOOD_PANELS), rng.choice(tuple(BLOOD_STEMS))
        return _panel(
            44, BLOOD_STEMS[case], spec, q44.solve(case=case, parts=spec.parts),
            "ดูก่อนว่า pH ต่ำหรือสูงกว่า 7.40 แล้วดูว่า CO2 หรือ HCO3- ผิดจากปกติ",
            "ระบบขับถ่าย", "ภาพตาชั่งสี่ภาพ A ถึง D")


YOUNG_STEMS = {
    "trochophore": "ภาพแสดงตัวอ่อนของสัตว์สี่ไฟลัม ภาพใดคือโทรโคฟอร์ซึ่งพบทั้งในมอลลัสก์และแอนเนลิด",
    "nauplius": "ภาพแสดงตัวอ่อนของสัตว์สี่ไฟลัม ภาพใดคือตัวอ่อนของสัตว์ที่ลอกคราบ",
    "pluteus": "ภาพแสดงตัวอ่อนของสัตว์สี่ไฟลัม ภาพใดคือตัวอ่อนของเม่นทะเลซึ่งเป็นดิวเทอโรสโตม",
    "planula": "ภาพแสดงตัวอ่อนของสัตว์สี่ไฟลัม ภาพใดคือพลานูลาของไนดาเรีย",
}


@question_type("biology.posn2562_q45", display_name={"th": "ตัวอ่อนของสัตว์ต่างไฟลัม"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class YoungOfFourPhyla(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(YOUNG_PANELS), rng.choice(tuple(YOUNG_STEMS))
        return _panel(
            45, YOUNG_STEMS[case], spec, q45.solve(case=case, parts=spec.parts),
            "มองหาแถบขนรอบกลางลำตัว ขาเป็นข้อ แขนยาว หรือขนทั่วตัว",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพตัวอ่อนสัตว์สี่ภาพ A ถึง D")


SKIN_KIND_STEMS = {
    "lizard": "ภาพแสดงผิวหนังตัดขวางของสัตว์มีกระดูกสันหลังสี่กลุ่ม ภาพใดคือผิวหนังของสัตว์เลื้อยคลาน",
    "frog": "ภาพแสดงผิวหนังตัดขวางของสัตว์มีกระดูกสันหลังสี่กลุ่ม ภาพใดคือผิวหนังที่ใช้แลกเปลี่ยนแก๊สได้",
    "bird": "ภาพแสดงผิวหนังตัดขวางของสัตว์มีกระดูกสันหลังสี่กลุ่ม ภาพใดคือผิวหนังของสัตว์ปีก",
    "mammal": "ภาพแสดงผิวหนังตัดขวางของสัตว์มีกระดูกสันหลังสี่กลุ่ม ภาพใดคือผิวหนังของสัตว์เลี้ยงลูกด้วยน้ำนม",
}


@question_type("biology.posn2562_q46", display_name={"th": "ผิวหนังของสัตว์มีกระดูกสันหลัง"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class FourAnimalSkins(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SKIN_KIND_PANELS), rng.choice(tuple(SKIN_KIND_STEMS))
        return _panel(
            46, SKIN_KIND_STEMS[case], spec, q46.solve(case=case, parts=spec.parts),
            "ดูสิ่งที่งอกจากผิวและต่อมที่อยู่ใต้ผิว",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพผิวหนังตัดขวางสี่ภาพ A ถึง D")


SALT_STEMS = {
    "adrenal": "ภาพแสดงการปรับตัวของร่างกายเมื่อความดันเลือดต่ำ หมายเลขใดหลั่งแอลโดสเตอโรนเพื่อเก็บโซเดียม",
    "kidney": "ภาพแสดงการปรับตัวของร่างกายเมื่อความดันเลือดต่ำ หมายเลขใดหลั่งเรนิน",
    "liver": "ภาพแสดงการปรับตัวของร่างกายเมื่อความดันเลือดต่ำ หมายเลขใดสร้างแองจิโอเทนซิโนเจน",
    "vessel": "ภาพแสดงการปรับตัวของร่างกายเมื่อความดันเลือดต่ำ หมายเลขใดหดตัวเมื่อได้รับแองจิโอเทนซิน",
}


@question_type("biology.posn2562_q47", display_name={"th": "การปรับความดันเลือดด้วยโซเดียม"},
               level=LEVEL, subject=SUBJECT, topic="ระบบขับถ่าย")
class SaltSavingChain(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SALT_PLATES), rng.choice(tuple(SALT_STEMS))
        return _numbered(
            47, SALT_STEMS[case], spec, q47.solve(case=case, parts=spec.parts),
            "เริ่มจากไตที่หลั่งเรนิน แล้วตามลูกศรไปต่อมหมวกไตและหลอดเลือด",
            "ระบบขับถ่าย", "ภาพตับ ไต ต่อมหมวกไต และหลอดเลือด มีหมายเลข 1 ถึง 4")


WHEEL_STEMS = {
    "start": "ภาพแสดงวงล้อรหัสพันธุกรรม อ่านรหัสบน mRNA จากวงในออกไปวงนอก หมายเลขใดตรงกับรหัสเริ่มต้น AUG",
    "stop": "ภาพแสดงวงล้อรหัสพันธุกรรม อ่านรหัสบน mRNA จากวงในออกไปวงนอก หมายเลขใดเป็นรหัสที่ไม่กำหนดกรดอะมิโน",
    "single": "ภาพแสดงวงล้อรหัสพันธุกรรม อ่านรหัสบน mRNA จากวงในออกไปวงนอก หมายเลขใดตรงกับรหัส UGG",
    "four": "ภาพแสดงวงล้อรหัสพันธุกรรม อ่านรหัสบน mRNA จากวงในออกไปวงนอก หมายเลขใดคือกรดอะมิโนที่มีรหัสขึ้นต้นด้วย GG ทั้งสี่รหัส",
}


@question_type("biology.posn2562_q48", display_name={"th": "รหัสพันธุกรรม"},
               level=LEVEL, subject=SUBJECT, topic="สารพันธุกรรม")
class CodonWheel(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CODON_PLATES), rng.choice(tuple(WHEEL_STEMS))
        return _numbered(
            48, WHEEL_STEMS[case], spec, q48.solve(case=case, parts=spec.parts),
            "เริ่มที่ตัวอักษรวงในสุด แล้วขยับออกทีละวง",
            "สารพันธุกรรม", "ภาพวงล้อรหัสพันธุกรรม มีหมายเลข 1 ถึง 4")


COPIER_STEMS = {
    "rna_maker": "ภาพแสดงเอนไซม์สี่ชนิดที่สร้างสายใหม่จากแม่แบบ ภาพใดคือการถอดรหัส",
    "dna_maker": "ภาพแสดงเอนไซม์สี่ชนิดที่สร้างสายใหม่จากแม่แบบ ภาพใดคือการจำลองดีเอ็นเอ",
    "back_copier": "ภาพแสดงเอนไซม์สี่ชนิดที่สร้างสายใหม่จากแม่แบบ ภาพใดคือการทำงานของรีเวิร์สทรานสคริปเทส",
    "rna_copier": "ภาพแสดงเอนไซม์สี่ชนิดที่สร้างสายใหม่จากแม่แบบ ภาพใดพบในไวรัสที่จำลองอาร์เอ็นเอจากอาร์เอ็นเอ",
}


@question_type("biology.posn2562_q49", display_name={"th": "เอนไซม์สร้างสายพอลินิวคลีโอไทด์"},
               level=LEVEL, subject=SUBJECT, topic="สารพันธุกรรม")
class FourCopyingEnzymes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(COPIER_PANELS), rng.choice(tuple(COPIER_STEMS))
        return _panel(
            49, COPIER_STEMS[case], spec, q49.solve(case=case, parts=spec.parts),
            "ดูสีของแม่แบบและสีของสายใหม่ แล้วดูว่ามีไพรเมอร์หรือไม่",
            "สารพันธุกรรม", "ภาพเอนไซม์สี่ภาพ A ถึง D")


HEAT_STEMS = {
    "spring": "ภาพแสดงอัตราการทำงานของเอนไซม์สี่ชนิด ที่อุณหภูมิต่างกัน ภาพใดเหมาะกับดีเอ็นเอพอลิเมอเรสที่ใช้ทำพีซีอาร์",
    "human": "ภาพแสดงอัตราการทำงานของเอนไซม์สี่ชนิด ที่อุณหภูมิต่างกัน ภาพใดคือเอนไซม์ในร่างกายคน",
    "polar": "ภาพแสดงอัตราการทำงานของเอนไซม์สี่ชนิด ที่อุณหภูมิต่างกัน ภาพใดคือเอนไซม์ของแบคทีเรียในทะเลขั้วโลก",
    "compost": "ภาพแสดงอัตราการทำงานของเอนไซม์สี่ชนิด ที่อุณหภูมิต่างกัน ภาพใดคือเอนไซม์ที่ทำงานได้ดีที่สุดที่ 55 องศาเซลเซียส",
}


@question_type("biology.posn2562_q50", display_name={"th": "เอนไซม์ทนความร้อนกับพีซีอาร์"},
               level=LEVEL, subject=SUBJECT, topic="เทคโนโลยีทางดีเอ็นเอ")
class BestHeatOfFourEnzymes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(HEAT_PANELS), rng.choice(tuple(HEAT_STEMS))
        return _panel(
            50, HEAT_STEMS[case], spec, q50.solve(case=case, parts=spec.parts),
            "อ่านอุณหภูมิที่ยอดของกราฟ พีซีอาร์ต่อสายที่ประมาณ 72 องศาเซลเซียส",
            "เทคโนโลยีทางดีเอ็นเอ", "ภาพกราฟเอนไซม์กับอุณหภูมิสี่ภาพ A ถึง D")


ENTRY_STEMS = {
    "naked": "ภาพแสดงวิธีที่แบคทีเรียได้รับดีเอ็นเอสี่แบบ ภาพใดคือทรานส์ฟอร์เมชันซึ่งใช้ในการโคลนยีน",
    "virus": "ภาพแสดงวิธีที่แบคทีเรียได้รับดีเอ็นเอสี่แบบ ภาพใดคือทรานส์ดักชัน",
    "bridge": "ภาพแสดงวิธีที่แบคทีเรียได้รับดีเอ็นเอสี่แบบ ภาพใดคือคอนจูเกชัน",
    "split": "ภาพแสดงวิธีที่แบคทีเรียได้รับดีเอ็นเอสี่แบบ ภาพใดดีเอ็นเอส่งต่อจากเซลล์แม่ไปยังเซลล์ลูก",
}


@question_type("biology.posn2562_q51", display_name={"th": "การนำยีนเข้าสู่แบคทีเรีย"},
               level=LEVEL, subject=SUBJECT, topic="เทคโนโลยีทางดีเอ็นเอ")
class GenesIntoBacteria(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ENTRY_PANELS), rng.choice(tuple(ENTRY_STEMS))
        return _panel(
            51, ENTRY_STEMS[case], spec, q51.solve(case=case, parts=spec.parts),
            "ดูว่าดีเอ็นเอมาจากนอกเซลล์โดยตรง จากไวรัส จากเซลล์ข้างเคียง หรือจากการแบ่งเซลล์",
            "เทคโนโลยีทางดีเอ็นเอ", "ภาพแบคทีเรียสี่ภาพ A ถึง D")


SLICE_STEMS = {
    "two": "ภาพแสดงรังไข่ของดอกไม้สี่ชนิดเมื่อตัดขวาง ภาพใดมีสองคาร์เพลเชื่อมกัน",
    "one": "ภาพแสดงรังไข่ของดอกไม้สี่ชนิดเมื่อตัดขวาง ภาพใดมีคาร์เพลเดียวเหมือนฝักถั่ว",
    "three": "ภาพแสดงรังไข่ของดอกไม้สี่ชนิดเมื่อตัดขวาง ภาพใดมีสามคาร์เพล",
    "five": "ภาพแสดงรังไข่ของดอกไม้สี่ชนิดเมื่อตัดขวาง ภาพใดเห็นออวุลจำนวนมากที่สุด",
}


@question_type("biology.posn2562_q52", display_name={"th": "คาร์เพลและออวุลในรังไข่"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class CarpelsInASlice(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SLICE_PANELS), rng.choice(tuple(SLICE_STEMS))
        return _panel(
            52, SLICE_STEMS[case], spec, q52.solve(case=case, parts=spec.parts),
            "นับช่องในรังไข่ แต่ละช่องคือหนึ่งคาร์เพล แล้วนับออวุล",
            "การสืบพันธุ์ของพืชดอก", "ภาพรังไข่ตัดขวางสี่ภาพ A ถึง D")


CELERY_STEMS = {
    "skin": "ภาพแสดงก้านใบขึ้นฉ่ายตัดขวางและภาพขยาย หมายเลขใดคือเอพิเดอร์มิส",
    "corner": "ภาพแสดงก้านใบขึ้นฉ่ายตัดขวางและภาพขยาย หมายเลขใดคือคอลเลงคิมา",
    "wood": "ภาพแสดงก้านใบขึ้นฉ่ายตัดขวางและภาพขยาย หมายเลขใดคือไซเล็ม",
    "ground": "ภาพแสดงก้านใบขึ้นฉ่ายตัดขวางและภาพขยาย หมายเลขใดคือพาเรงคิมา",
}


@question_type("biology.posn2562_q53", display_name={"th": "เนื้อเยื่อของก้านใบขึ้นฉ่าย"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อพืช")
class CeleryStalkCut(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CELERY_PLATES), rng.choice(tuple(CELERY_STEMS))
        return _numbered(
            53, CELERY_STEMS[case], spec, q53.solve(case=case, parts=spec.parts),
            "ดูตำแหน่งและความหนาของผนังเซลล์ คอลเลงคิมามีผนังหนาที่มุม",
            "เนื้อเยื่อพืช", "ภาพก้านใบขึ้นฉ่าย มีหมายเลข 1 ถึง 4")


ADDRESS_STEMS = {
    "stack": "ภาพแสดงคลอโรพลาสต์ผ่าให้เห็นภายใน หมายเลขใดคือบริเวณที่พบระบบแสง II เป็นหลัก",
    "bridge": "ภาพแสดงคลอโรพลาสต์ผ่าให้เห็นภายใน หมายเลขใดคือสโตรมาลาเมลลา",
    "fluid": "ภาพแสดงคลอโรพลาสต์ผ่าให้เห็นภายใน หมายเลขใดเกิดวัฏจักรคัลวิน",
    "inside": "ภาพแสดงคลอโรพลาสต์ผ่าให้เห็นภายใน หมายเลขใดคือช่องที่สะสมโปรตอน",
}


@question_type("biology.posn2562_q54", display_name={"th": "ตำแหน่งในคลอโรพลาสต์"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class ChloroplastAddress(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ADDRESS_PLATES), rng.choice(tuple(ADDRESS_STEMS))
        return _numbered(
            54, ADDRESS_STEMS[case], spec, q54.solve(case=case, parts=spec.parts),
            "กรานาคือถุงแบนที่ซ้อนกัน สโตรมาลาเมลลาเชื่อมระหว่างกรานา สโตรมาคือของเหลวรอบนอก",
            "การสังเคราะห์ด้วยแสง", "ภาพคลอโรพลาสต์ มีหมายเลข 1 ถึง 4")


FLOW_STEMS = {
    "ring": "ภาพแสดงปฏิกิริยาแสงบนเยื่อไทลาคอยด์สี่แบบ ภาพใดคือการถ่ายทอดอิเล็กตรอนแบบวัฏจักร",
    "whole": "ภาพแสดงปฏิกิริยาแสงบนเยื่อไทลาคอยด์สี่แบบ ภาพใดคือการถ่ายทอดอิเล็กตรอน แบบไม่เป็นวัฏจักรที่สมบูรณ์",
    "cut": "ภาพแสดงปฏิกิริยาแสงบนเยื่อไทลาคอยด์สี่แบบ ภาพใดไม่มีการถ่ายทอดอิเล็กตรอนเลย",
    "leaky": "ภาพแสดงปฏิกิริยาแสงบนเยื่อไทลาคอยด์สี่แบบ ภาพใดได้ออกซิเจนแต่ไม่ได้ ATP",
}


@question_type("biology.posn2562_q55", display_name={"th": "การถ่ายทอดอิเล็กตรอนแบบวัฏจักร"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class LightFlowBlocked(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FLOW_PANELS), rng.choice(tuple(FLOW_STEMS))
        return _panel(
            55, FLOW_STEMS[case], spec, q55.solve(case=case, parts=spec.parts),
            "ดูว่าระบบแสงใดถูกยับยั้ง ลูกศรอิเล็กตรอนวนกลับหรือไม่ และได้สารใดออกมา",
            "การสังเคราะห์ด้วยแสง", "ภาพเยื่อไทลาคอยด์สี่ภาพ A ถึง D")


SUGAR_STEMS = {
    "pgal": "ภาพแสดงโครงคาร์บอนของสารสี่ชนิดที่พบในใบพืช ภาพใดคือ PGAL ซึ่งเป็นน้ำตาลที่ออกจากวัฏจักรคัลวิน",
    "rubp": "ภาพแสดงโครงคาร์บอนของสารสี่ชนิดที่พบในใบพืช ภาพใดคือสารที่รับคาร์บอนไดออกไซด์ในวัฏจักรคัลวิน",
    "glucose": "ภาพแสดงโครงคาร์บอนของสารสี่ชนิดที่พบในใบพืช ภาพใดคือกลูโคส",
    "sucrose": "ภาพแสดงโครงคาร์บอนของสารสี่ชนิดที่พบในใบพืช ภาพใดคือน้ำตาลที่ลำเลียงในโฟลเอ็ม",
}


@question_type("biology.posn2562_q56", display_name={"th": "น้ำตาลจากวัฏจักรคัลวิน"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class SugarsOfTheLeaf(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SUGAR_PANELS), rng.choice(tuple(SUGAR_STEMS))
        return _panel(
            56, SUGAR_STEMS[case], spec, q56.solve(case=case, parts=spec.parts),
            "นับอะตอมคาร์บอนและหมู่ฟอสเฟต",
            "การสังเคราะห์ด้วยแสง", "ภาพโครงคาร์บอนสี่ภาพ A ถึง D")


CLOCK_STEMS = {
    "cam": "ภาพแสดงปากใบของพืชสี่ต้นในเวลากลางวัน และกลางคืน ภาพใดคือพืช CAM",
    "c4": "ภาพแสดงปากใบของพืชสี่ต้นในเวลากลางวัน และกลางคืน ภาพใดคือพืช C4 เช่น ข้าวโพด",
    "c3": "ภาพแสดงปากใบของพืชสี่ต้นในเวลากลางวัน และกลางคืน ภาพใดคือพืช C3 เช่น ข้าว",
    "dry": "ภาพแสดงปากใบของพืชสี่ต้นในเวลากลางวัน และกลางคืน ภาพใดคือพืชที่ขาดน้ำรุนแรงจนปิดปากใบตลอดวัน",
}


@question_type("biology.posn2562_q57", display_name={"th": "ปากใบของพืช C3 C4 และ CAM"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class PoresByDayAndNight(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CLOCK_PANELS), rng.choice(tuple(CLOCK_STEMS))
        return _panel(
            57, CLOCK_STEMS[case], spec, q57.solve(case=case, parts=spec.parts),
            "ดูว่าปากใบเปิดเวลาใด แล้วนับคาร์บอนของสารตัวแรก",
            "การสังเคราะห์ด้วยแสง", "ภาพปากใบกลางวันและกลางคืนสี่ภาพ A ถึง D")


ARM_STEMS = {
    "four": "ภาพแสดงรากพืชสี่ชนิดตัดขวาง ภาพใดมีไซเล็มสี่แฉก",
    "many": "ภาพแสดงรากพืชสี่ชนิดตัดขวาง ภาพใดคือรากพืชใบเลี้ยงเดี่ยว",
    "three": "ภาพแสดงรากพืชสี่ชนิดตัดขวาง ภาพใดมีไซเล็มสามแฉก",
    "two": "ภาพแสดงรากพืชสี่ชนิดตัดขวาง ภาพใดมีไซเล็มสองแฉก",
}


@question_type("biology.posn2562_q58", display_name={"th": "การเรียงไซเล็มในราก"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของพืช")
class ArmsOfTheXylem(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ARM_PANELS), rng.choice(tuple(ARM_STEMS))
        return _panel(
            58, ARM_STEMS[case], spec, q58.solve(case=case, parts=spec.parts),
            "นับแฉกของไซเล็มจากกลางราก รากพืชใบเลี้ยงเดี่ยวมีหลายแฉกและมีไส้ไม้ตรงกลาง",
            "โครงสร้างของพืช", "ภาพรากตัดขวางสี่ภาพ A ถึง D")


DYE_STEMS = {
    "split": "ภาพแสดงดอกไม้สีขาวที่แช่ก้านในน้ำสี่แบบ ภาพใดแสดงว่าไซเล็มแต่ละส่วนของก้าน ส่งน้ำไปยังกลีบคนละด้าน",
    "red": "ภาพแสดงดอกไม้สีขาวที่แช่ก้านในน้ำสี่แบบ ภาพใดไซเล็มนำสีแดงขึ้นไปทั่วทั้งดอก",
    "plain": "ภาพแสดงดอกไม้สีขาวที่แช่ก้านในน้ำสี่แบบ ภาพใดคือชุดควบคุมที่ใช้น้ำเปล่า",
    "waxed": "ภาพแสดงดอกไม้สีขาวที่แช่ก้านในน้ำสี่แบบ ภาพใดไซเล็มถูกอุดด้วยขี้ผึ้ง น้ำสีจึงขึ้นไปไม่ได้",
}


@question_type("biology.posn2562_q59", display_name={"th": "ไซเล็มกับการลำเลียงน้ำสี"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class DyedWhiteFlowers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DYE_PANELS), rng.choice(tuple(DYE_STEMS))
        return _panel(
            59, DYE_STEMS[case], spec, q59.solve(case=case, parts=spec.parts),
            "ดูสีของน้ำในแก้ว แล้วดูว่าสีขึ้นไปถึงกลีบใด",
            "การลำเลียงของพืช", "ภาพดอกไม้แช่น้ำสี่ภาพ A ถึง D")


CLIMB_STEMS = {
    "leaves": "ภาพแสดงแรงที่ทำให้น้ำขึ้นที่สูงสี่แบบ ภาพใดคือแรงหลักที่นำน้ำขึ้นสู่ยอดไม้สูง",
    "roots": "ภาพแสดงแรงที่ทำให้น้ำขึ้นที่สูงสี่แบบ ภาพใดคือแรงดันราก",
    "tubes": "ภาพแสดงแรงที่ทำให้น้ำขึ้นที่สูงสี่แบบ ภาพใดคือแรงแคพิลลารี",
    "pump": "ภาพแสดงแรงที่ทำให้น้ำขึ้นที่สูงสี่แบบ ภาพใดน้ำขึ้นเพราะความดันอากาศ",
}


@question_type("biology.posn2562_q60", display_name={"th": "แรงที่ทำให้น้ำขึ้นที่สูง"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class FourWaysWaterClimbs(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CLIMB_PANELS), rng.choice(tuple(CLIMB_STEMS))
        return _panel(
            60, CLIMB_STEMS[case], spec, q60.solve(case=case, parts=spec.parts),
            "ดูว่าน้ำถูกดึงจากด้านบน ถูกดันจากด้านล่าง หรือไต่ขึ้นเองในหลอดเล็ก",
            "การลำเลียงของพืช", "ภาพน้ำขึ้นที่สูงสี่ภาพ A ถึง D")


POT_STEMS = {
    "weeping": "ภาพแสดงต้นไม้กระถางสี่ต้น พร้อมภาพขยายปากใบ ภาพใดน้ำเคลื่อนขึ้นด้วยแรงดันรากจนเกิดกัตเทชัน",
    "steaming": "ภาพแสดงต้นไม้กระถางสี่ต้น พร้อมภาพขยายปากใบ ภาพใดน้ำเคลื่อนขึ้นด้วยแรงดึงจากการคายน้ำโดยดินยังชุ่ม",
    "drooping": "ภาพแสดงต้นไม้กระถางสี่ต้น พร้อมภาพขยายปากใบ ภาพใดพืชเหี่ยวเพราะคายน้ำเร็วกว่าที่รากดูดได้",
    "waiting": "ภาพแสดงต้นไม้กระถางสี่ต้น พร้อมภาพขยายปากใบ ภาพใดปากใบปิดและดินแห้ง",
}


@question_type("biology.posn2562_q61", display_name={"th": "แรงดันรากกับกัตเทชัน"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class FourPottedPlants(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(POT_PANELS), rng.choice(tuple(POT_STEMS))
        return _panel(
            61, POT_STEMS[case], spec, q61.solve(case=case, parts=spec.parts),
            "ดูว่าปากใบเปิดหรือปิด แล้วดูว่าน้ำออกจากใบเป็นหยดหรือเป็นไอ",
            "การลำเลียงของพืช", "ภาพต้นไม้กระถางสี่ภาพ A ถึง D")


PORE_DAY_STEMS = {
    "turned": "ภาพแสดงความกว้างของปากใบตลอดวัน ภายใต้การให้แสงสี่แบบ ภาพใดแสดงว่าปากใบเปิดตามแสง แม้เปลี่ยนเวลาให้แสงเป็นกลางคืน",
    "sun": "ภาพแสดงความกว้างของปากใบตลอดวัน ภายใต้การให้แสงสี่แบบ ภาพใดคือพืชทั่วไปในวันที่น้ำเพียงพอ",
    "dark": "ภาพแสดงความกว้างของปากใบตลอดวัน ภายใต้การให้แสงสี่แบบ ภาพใดคือพืชที่อยู่ในห้องมืดตลอดวัน",
    "noon": "ภาพแสดงความกว้างของปากใบตลอดวัน ภายใต้การให้แสงสี่แบบ ภาพใดปากใบแคบลงตอนเที่ยงเพราะอากาศร้อนและแห้ง",
}


@question_type("biology.posn2562_q62", display_name={"th": "แสงกับการเปิดปากใบ"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class PoreWidthThroughTheDay(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PORE_DAY_PANELS), rng.choice(tuple(PORE_DAY_STEMS))
        return _panel(
            62, PORE_DAY_STEMS[case], spec, q62.solve(case=case, parts=spec.parts),
            "เทียบแถบสว่างและแถบมืดใต้กราฟกับช่วงที่ปากใบกว้าง",
            "การลำเลียงของพืช", "ภาพกราฟความกว้างปากใบสี่ภาพ A ถึง D")


JUICE_STEMS = {
    "phloem": "ภาพแสดงจุดน้ำตาลบนกระดาษโครมาโทกราฟี ของน้ำจากพืชสี่แหล่ง ภาพใดตรงกับน้ำในโฟลเอ็ม",
    "xylem": "ภาพแสดงจุดน้ำตาลบนกระดาษโครมาโทกราฟี ของน้ำจากพืชสี่แหล่ง ภาพใดตรงกับน้ำในไซเล็มของต้นไม้ฤดูร้อน",
    "barley": "ภาพแสดงจุดน้ำตาลบนกระดาษโครมาโทกราฟี ของน้ำจากพืชสี่แหล่ง ภาพใดตรงกับเมล็ดข้าวบาร์เลย์งอกที่กำลังย่อยแป้ง",
    "fruit": "ภาพแสดงจุดน้ำตาลบนกระดาษโครมาโทกราฟี ของน้ำจากพืชสี่แหล่ง ภาพใดตรงกับน้ำผลไม้สุกที่มีน้ำตาลสามชนิด",
}


@question_type("biology.posn2562_q63", display_name={"th": "น้ำตาลในโฟลเอ็ม"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงของพืช")
class SugarSpotsOnPaper(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(JUICE_PANELS), rng.choice(tuple(JUICE_STEMS))
        return _panel(
            63, JUICE_STEMS[case], spec, q63.solve(case=case, parts=spec.parts),
            "เทียบระดับของจุดในช่องน้ำจากพืชกับจุดน้ำตาลที่รู้ชื่อ",
            "การลำเลียงของพืช", "ภาพกระดาษโครมาโทกราฟีสี่ภาพ A ถึง D")


SWIMMER_STEMS = {
    "capless": "ภาพแสดงอสุจิสี่ตัวที่เยื่อหุ้มเซลล์ไข่ ภาพใดว่ายมาถึงได้แต่ย่อยเยื่อหุ้มไข่ไม่ได้",
    "powerless": "ภาพแสดงอสุจิสี่ตัวที่เยื่อหุ้มเซลล์ไข่ ภาพใดไม่เคลื่อนที่เพราะสร้าง ATP ไม่ได้",
    "tailless": "ภาพแสดงอสุจิสี่ตัวที่เยื่อหุ้มเซลล์ไข่ ภาพใดไม่เคลื่อนที่เพราะไม่มีแฟลเจลลัม",
    "whole": "ภาพแสดงอสุจิสี่ตัวที่เยื่อหุ้มเซลล์ไข่ ภาพใดผ่านเยื่อหุ้มไข่เข้าไปได้",
}


@question_type("biology.posn2562_q64", display_name={"th": "หน้าที่ของอะโครโซม"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และฮอร์โมน")
class SpermMeetTheCoat(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SWIMMER_PANELS), rng.choice(tuple(SWIMMER_STEMS))
        return _panel(
            64, SWIMMER_STEMS[case], spec, q64.solve(case=case, parts=spec.parts),
            "ตรวจทีละส่วน ถุงเอนไซม์ที่หัว ไมโทคอนเดรีย และหาง",
            "การสืบพันธุ์และฮอร์โมน", "ภาพอสุจิสี่ภาพ A ถึง D")


PAINT_STEMS = {
    "inner": "ภาพแสดงการย้อมสีเนื้อเยื่อของเอ็มบริโอ และตำแหน่งสีในลูกอ๊อด ภาพใดคือการย้อมเอนโดเดิร์ม",
    "outer": "ภาพแสดงการย้อมสีเนื้อเยื่อของเอ็มบริโอ และตำแหน่งสีในลูกอ๊อด ภาพใดคือการย้อมเอกโทเดิร์ม",
    "middle": "ภาพแสดงการย้อมสีเนื้อเยื่อของเอ็มบริโอ และตำแหน่งสีในลูกอ๊อด ภาพใดสีไปอยู่ที่หัวใจและกล้ามเนื้อ",
    "rod": "ภาพแสดงการย้อมสีเนื้อเยื่อของเอ็มบริโอ และตำแหน่งสีในลูกอ๊อด ภาพใดสีไปอยู่ที่โนโทคอร์ด",
}


@question_type("biology.posn2562_q65", display_name={"th": "อวัยวะจากเนื้อเยื่อเอ็มบริโอ"},
               level=LEVEL, subject=SUBJECT, topic="การเจริญของเอ็มบริโอ")
class DyedLayerTadpoles(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PAINT_PANELS), rng.choice(tuple(PAINT_STEMS))
        return _panel(
            65, PAINT_STEMS[case], spec, q65.solve(case=case, parts=spec.parts),
            "ดูชั้นที่ติดสีในเอ็มบริโอ แล้วดูอวัยวะที่ติดสีในลูกอ๊อด",
            "การเจริญของเอ็มบริโอ", "ภาพเอ็มบริโอและลูกอ๊อดสี่ภาพ A ถึง D")


LIFETIME_STEMS = {
    "girl_birth": "ภาพแสดงเซลล์สืบพันธุ์ของเพศหญิงและเพศชาย ตามช่วงอายุ หมายเลขใดคือเซลล์ที่พบในรังไข่ของเด็กหญิงแรกเกิด",
    "boy_birth": "ภาพแสดงเซลล์สืบพันธุ์ของเพศหญิงและเพศชาย ตามช่วงอายุ หมายเลขใดคือเซลล์ที่พบในอัณฑะของเด็กชายแรกเกิด",
    "girl_early": "ภาพแสดงเซลล์สืบพันธุ์ของเพศหญิงและเพศชาย ตามช่วงอายุ หมายเลขใดคือโอโอโกเนียม",
    "man": "ภาพแสดงเซลล์สืบพันธุ์ของเพศหญิงและเพศชาย ตามช่วงอายุ หมายเลขใดคือสเปอร์มาโทไซต์ปฐมภูมิ",
}


@question_type("biology.posn2562_q66", display_name={"th": "เซลล์สืบพันธุ์เมื่อแรกเกิด"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และฮอร์โมน")
class EggAndSpermLifetimes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LIFETIME_PLATES), rng.choice(tuple(LIFETIME_STEMS))
        return _numbered(
            66, LIFETIME_STEMS[case], spec, q66.solve(case=case, parts=spec.parts),
            "ดูเส้นประที่แรกเกิดและแถวของแต่ละเพศ",
            "การสืบพันธุ์และฮอร์โมน", "ภาพเส้นเวลาเซลล์สืบพันธุ์ มีหมายเลข 1 ถึง 4")


MEN_STEMS = {
    "taking": "ภาพแสดงระดับ LH และเทสโทสเตอโรนในเลือดของชายสี่คน ภาพใดคือชายที่ฉีดเทสโทสเตอโรนเพื่อสร้างกล้ามเนื้อ",
    "testis": "ภาพแสดงระดับ LH และเทสโทสเตอโรนในเลือดของชายสี่คน ภาพใดคือชายที่อัณฑะทำงานไม่ได้",
    "gland": "ภาพแสดงระดับ LH และเทสโทสเตอโรนในเลือดของชายสี่คน ภาพใดคือชายที่ต่อมใต้สมองทำงานไม่ได้",
    "usual": "ภาพแสดงระดับ LH และเทสโทสเตอโรนในเลือดของชายสี่คน ภาพใดคือชายที่ระดับฮอร์โมนปกติทั้งสองชนิด",
}


@question_type("biology.posn2562_q67", display_name={"th": "การยับยั้งย้อนกลับของเทสโทสเตอโรน"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และฮอร์โมน")
class FourMenTwoHormones(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MEN_PANELS), rng.choice(tuple(MEN_STEMS))
        return _panel(
            67, MEN_STEMS[case], spec, q67.solve(case=case, parts=spec.parts),
            "LH กระตุ้นการสร้างเทสโทสเตอโรน และเทสโทสเตอโรนยับยั้ง LH ย้อนกลับ",
            "การสืบพันธุ์และฮอร์โมน", "ภาพกราฟแท่งฮอร์โมนสี่ภาพ A ถึง D")


STRIP_STEMS = {
    "grow": "ภาพแสดงฟอลลิเคิลในรังไข่และเยื่อบุมดลูก ในหนึ่งรอบเดือน หมายเลขใดเกิดจากการกระตุ้นของ FSH โดยตรง",
    "burst": "ภาพแสดงฟอลลิเคิลในรังไข่และเยื่อบุมดลูก ในหนึ่งรอบเดือน หมายเลขใดเกิดจากการหลั่ง LH ปริมาณสูง",
    "build": "ภาพแสดงฟอลลิเคิลในรังไข่และเยื่อบุมดลูก ในหนึ่งรอบเดือน หมายเลขใดเยื่อบุมดลูกหนาขึ้นใหม่เพราะอีสโทรเจน",
    "hold": "ภาพแสดงฟอลลิเคิลในรังไข่และเยื่อบุมดลูก ในหนึ่งรอบเดือน หมายเลขใดเยื่อบุมดลูกคงความหนาไว้ เพราะโพรเจสเทอโรน",
}


@question_type("biology.posn2562_q68", display_name={"th": "ฮอร์โมนในรอบเดือน"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์และฮอร์โมน")
class FollicleOverLining(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STRIP_PLATES), rng.choice(tuple(STRIP_STEMS))
        return _numbered(
            68, STRIP_STEMS[case], spec, q68.solve(case=case, parts=spec.parts),
            "แถบบนคือรังไข่ แถบล่างคือเยื่อบุมดลูก การตกไข่อยู่ราววันที่ 14",
            "การสืบพันธุ์และฮอร์โมน", "ภาพรังไข่และเยื่อบุมดลูก มีหมายเลข 1 ถึง 4")


EARLY_STEMS = {
    "blastula": "ภาพแสดงระยะการเจริญของเอ็มบริโอสัตว์เมื่อผ่าครึ่ง ภาพใดคือบลาสทูลา",
    "gastrula": "ภาพแสดงระยะการเจริญของเอ็มบริโอสัตว์เมื่อผ่าครึ่ง ภาพใดคือแกสทรูลา",
    "morula": "ภาพแสดงระยะการเจริญของเอ็มบริโอสัตว์เมื่อผ่าครึ่ง ภาพใดคือมอรูลา",
    "zygote": "ภาพแสดงระยะการเจริญของเอ็มบริโอสัตว์เมื่อผ่าครึ่ง ภาพใดคือระยะแรกสุดหลังการปฏิสนธิ",
}


@question_type("biology.posn2562_q69", display_name={"th": "ลำดับการเจริญของเอ็มบริโอ"},
               level=LEVEL, subject=SUBJECT, topic="การเจริญของเอ็มบริโอ")
class CutOpenEarlyStages(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EARLY_PANELS), rng.choice(tuple(EARLY_STEMS))
        return _panel(
            69, EARLY_STEMS[case], spec, q69.solve(case=case, parts=spec.parts),
            "นับเซลล์ก่อน แล้วดูว่าภายในตัน กลวง หรือมีหลายชั้น",
            "การเจริญของเอ็มบริโอ", "ภาพระยะเอ็มบริโอสี่ภาพ A ถึง D")


WAITING_STEMS = {
    "second": "ภาพแสดงเซลล์ของสัตว์ที่มี 2n = 4 ภาพใดคือเซลล์ไข่ที่ตกแล้วและรอการปฏิสนธิในท่อนำไข่",
    "first": "ภาพแสดงเซลล์ของสัตว์ที่มี 2n = 4 ภาพใดคือโอโอไซต์ปฐมภูมิในระยะเมทาเฟส I",
    "done": "ภาพแสดงเซลล์ของสัตว์ที่มี 2n = 4 ภาพใดคือนิวเคลียสไข่ที่แบ่งไมโอซิสเสร็จแล้ว ยังไม่รวมกับของอสุจิ",
    "joined": "ภาพแสดงเซลล์ของสัตว์ที่มี 2n = 4 ภาพใดเห็นนิวเคลียสของไข่และอสุจิอยู่ด้วยกัน",
}


@question_type("biology.posn2562_q70", display_name={"th": "ระยะของเซลล์ไข่ก่อนปฏิสนธิ"},
               level=LEVEL, subject=SUBJECT, topic="การแบ่งเซลล์")
class EggWaitingInTheTube(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WAITING_PANELS), rng.choice(tuple(WAITING_STEMS))
        return _panel(
            70, WAITING_STEMS[case], spec, q70.solve(case=case, parts=spec.parts),
            "นับโครโมโซม ดูว่าแต่ละแท่งมีสองโครมาทิดหรือไม่ และนับโพลาร์บอดี",
            "การแบ่งเซลล์", "ภาพเซลล์ไข่สี่ภาพ A ถึง D")


ROD_STEMS = {
    "human": "ภาพแสดงตำแหน่งของโนโทคอร์ดในสัตว์สี่ชนิด ภาพใดโนโทคอร์ดเหลืออยู่เพียงแกนของหมอนรองกระดูก",
    "lancelet": "ภาพแสดงตำแหน่งของโนโทคอร์ดในสัตว์สี่ชนิด ภาพใดคือแอมฟิออกซัส ซึ่งมีโนโทคอร์ดยาวถึงปลายหัว",
    "squirt": "ภาพแสดงตำแหน่งของโนโทคอร์ดในสัตว์สี่ชนิด ภาพใดคือตัวอ่อนเพรียงหัวหอม ซึ่งเสียโนโทคอร์ดเมื่อโตเต็มวัย",
    "lamprey": "ภาพแสดงตำแหน่งของโนโทคอร์ดในสัตว์สี่ชนิด ภาพใดมีโนโทคอร์ดร่วมกับกระดูกอ่อนชิ้นเล็กเรียงด้านบน",
}


@question_type("biology.posn2562_q71", display_name={"th": "โนโทคอร์ดในสัตว์มีแกนสันหลัง"},
               level=LEVEL, subject=SUBJECT, topic="การเจริญของเอ็มบริโอ")
class WhereTheRodLies(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ROD_PANELS), rng.choice(tuple(ROD_STEMS))
        return _panel(
            71, ROD_STEMS[case], spec, q71.solve(case=case, parts=spec.parts),
            "ตามแท่งสีม่วง ดูว่ายาวตลอดตัว อยู่เฉพาะหาง หรือเหลือเป็นหย่อม",
            "การเจริญของเอ็มบริโอ", "ภาพโนโทคอร์ดในสัตว์สี่ภาพ A ถึง D")


TREE_STEMS = {
    "spruce": "ภาพแสดงทรงพุ่มของไม้สี่แบบในไบโอมต่างกัน ภาพใดมีทรงพุ่มที่ช่วยให้หิมะเลื่อนหลุด",
    "acacia": "ภาพแสดงทรงพุ่มของไม้สี่แบบในไบโอมต่างกัน ภาพใดคือไม้ในทุ่งหญ้าสะวันนา",
    "kapok": "ภาพแสดงทรงพุ่มของไม้สี่แบบในไบโอมต่างกัน ภาพใดคือไม้ในป่าดิบชื้นที่มีรากค้ำจุน",
    "willow": "ภาพแสดงทรงพุ่มของไม้สี่แบบในไบโอมต่างกัน ภาพใดคือไม้ในทุนดราที่เตี้ยติดดินเพื่อหลบลม",
}


@question_type("biology.posn2562_q72", display_name={"th": "ทรงพุ่มของไม้ในไบโอม"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class FourTreeShapes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TREE_PANELS), rng.choice(tuple(TREE_STEMS))
        return _panel(
            72, TREE_STEMS[case], spec, q72.solve(case=case, parts=spec.parts),
            "ดูรูปทรงของเรือนยอด ความสูง และพื้นดินรอบต้น",
            "ระบบนิเวศ", "ภาพทรงต้นไม้สี่ภาพ A ถึง D")


LAKE_STEMS = {
    "open": "ภาพแสดงทะเลสาบน้ำจืดผ่าให้เห็นภายใน หมายเลขใดคือเขตที่พบแพลงก์ตอนพืชมากที่สุด",
    "shore": "ภาพแสดงทะเลสาบน้ำจืดผ่าให้เห็นภายใน หมายเลขใดคือเขตชายฝั่งซึ่งมีพืชมีรากยึดพื้น",
    "deep": "ภาพแสดงทะเลสาบน้ำจืดผ่าให้เห็นภายใน หมายเลขใดคือเขตน้ำลึกที่แสงส่องไม่ถึง",
    "bed": "ภาพแสดงทะเลสาบน้ำจืดผ่าให้เห็นภายใน หมายเลขใดคือเขตพื้นท้องน้ำ",
}


@question_type("biology.posn2562_q73", display_name={"th": "เขตของแหล่งน้ำนิ่ง"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class LakeCutOpen(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LAKE_PLATES), rng.choice(tuple(LAKE_STEMS))
        return _numbered(
            73, LAKE_STEMS[case], spec, q73.solve(case=case, parts=spec.parts),
            "ดูเส้นที่แสงส่องถึง แล้วดูว่าอยู่ริมฝั่ง กลางน้ำ หรือที่พื้น",
            "ระบบนิเวศ", "ภาพทะเลสาบผ่าตามขวาง มีหมายเลข 1 ถึง 4")


GROWTH_STEMS = {
    "doubling": "ภาพแสดงจำนวนสัตว์สี่ประชากรที่นับทุกช่วงเวลาเท่ากัน ภาพใดคือการเพิ่มแบบเอ็กโพเนนเชียล",
    "levelling": "ภาพแสดงจำนวนสัตว์สี่ประชากรที่นับทุกช่วงเวลาเท่ากัน ภาพใดคือการเพิ่มที่คงตัวเมื่อถึงขีดจำกัดของสิ่งแวดล้อม",
    "steady": "ภาพแสดงจำนวนสัตว์สี่ประชากรที่นับทุกช่วงเวลาเท่ากัน ภาพใดจำนวนที่เพิ่มในแต่ละช่วงเท่ากันทุกช่วง",
    "crash": "ภาพแสดงจำนวนสัตว์สี่ประชากรที่นับทุกช่วงเวลาเท่ากัน ภาพใดประชากรเพิ่มเร็วเกินไปแล้วลดลงอย่างรวดเร็ว",
}


@question_type("biology.posn2562_q74", display_name={"th": "การเพิ่มประชากรแบบเอ็กโพเนนเชียล"},
               level=LEVEL, subject=SUBJECT, topic="ประชากร")
class FourGrowthCounts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GROWTH_PANELS), rng.choice(tuple(GROWTH_STEMS))
        return _panel(
            74, GROWTH_STEMS[case], spec, q74.solve(case=case, parts=spec.parts),
            "เทียบจำนวนของช่วงที่ติดกัน ดูว่าคูณด้วยค่าเดิมหรือบวกด้วยค่าเดิม",
            "ประชากร", "ภาพกราฟจำนวนประชากรสี่ภาพ A ถึง D")


ALIVE_STEMS = {
    "cared": "ภาพแสดงลูกสัตว์ 10 ตัวที่ติดตามตั้งแต่เกิดจนแก่ของสัตว์สี่ชนิด ภาพใดมีกราฟการรอดชีวิตแบบที่ 1 เพราะพ่อแม่เลี้ยงดูลูกนาน",
    "scattered": "ภาพแสดงลูกสัตว์ 10 ตัวที่ติดตามตั้งแต่เกิดจนแก่ของสัตว์สี่ชนิด ภาพใดมีกราฟการรอดชีวิตแบบที่ 3 เช่น หอยนางรม",
    "even": "ภาพแสดงลูกสัตว์ 10 ตัวที่ติดตามตั้งแต่เกิดจนแก่ของสัตว์สี่ชนิด ภาพใดมีอัตราตายใกล้เคียงกันทุกช่วงอายุ",
    "stepped": "ภาพแสดงลูกสัตว์ 10 ตัวที่ติดตามตั้งแต่เกิดจนแก่ของสัตว์สี่ชนิด ภาพใดไม่มีการตายในช่วงจากวัยอ่อนถึงโตเต็มวัย",
}


@question_type("biology.posn2562_q75", display_name={"th": "การรอดชีวิตของประชากร"},
               level=LEVEL, subject=SUBJECT, topic="ประชากร")
class TenYoungOverTime(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ALIVE_PANELS), rng.choice(tuple(ALIVE_STEMS))
        return _panel(
            75, ALIVE_STEMS[case], spec, q75.solve(case=case, parts=spec.parts),
            "นับตัวที่ยังมีชีวิตในแต่ละแถว ดูว่าตายมากในช่วงใด",
            "ประชากร", "ภาพลูกสัตว์สิบตัวสี่ภาพ A ถึง D")


ROCK_STEMS = {
    "crust": "ภาพแสดงการเปลี่ยนแปลงแทนที่จากหินเปล่าจนเป็นป่า หมายเลขใดคือกลุ่มผู้บุกเบิก",
    "forest": "ภาพแสดงการเปลี่ยนแปลงแทนที่จากหินเปล่าจนเป็นป่า หมายเลขใดคือสังคมขั้นสุดซึ่งต้นอ่อนทนร่มได้",
    "grass": "ภาพแสดงการเปลี่ยนแปลงแทนที่จากหินเปล่าจนเป็นป่า หมายเลขใดเข้ามาแทนที่ทันทีหลังจากเริ่มมีดินบางๆ",
    "bush": "ภาพแสดงการเปลี่ยนแปลงแทนที่จากหินเปล่าจนเป็นป่า หมายเลขใดเข้ามาแทนที่ทุ่งหญ้า ก่อนจะเป็นป่า",
}


@question_type("biology.posn2562_q76", display_name={"th": "การเปลี่ยนแปลงแทนที่แบบปฐมภูมิ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class BareRockToForest(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ROCK_PLATES), rng.choice(tuple(ROCK_STEMS))
        return _numbered(
            76, ROCK_STEMS[case], spec, q76.solve(case=case, parts=spec.parts),
            "ดูความหนาของดินจากซ้ายไปขวา",
            "ระบบนิเวศ", "ภาพการเปลี่ยนแปลงแทนที่ มีหมายเลข 1 ถึง 4")


TRAP_STEMS = {
    "pitcher": "ภาพแสดงใบที่เปลี่ยนไปเป็นกับดักของพืชกินแมลงสี่ชนิด ภาพใดคือหม้อข้าวหม้อแกงลิง",
    "snap": "ภาพแสดงใบที่เปลี่ยนไปเป็นกับดักของพืชกินแมลงสี่ชนิด ภาพใดคือกาบหอยแครง",
    "sticky": "ภาพแสดงใบที่เปลี่ยนไปเป็นกับดักของพืชกินแมลงสี่ชนิด ภาพใดคือหยาดน้ำค้าง",
    "bladder": "ภาพแสดงใบที่เปลี่ยนไปเป็นกับดักของพืชกินแมลงสี่ชนิด ภาพใดคือสาหร่ายข้าวเหนียวซึ่งดูดเหยื่อเข้าถุง",
}


@question_type("biology.posn2562_q77", display_name={"th": "กับดักของพืชกินแมลง"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของพืช")
class FourLeafTraps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TRAP_PANELS), rng.choice(tuple(TRAP_STEMS))
        return _panel(
            77, TRAP_STEMS[case], spec, q77.solve(case=case, parts=spec.parts),
            "ดูว่ากับดักเป็นหม้อ ฝาพับ ขนเหนียว หรือถุงใต้น้ำ",
            "โครงสร้างของพืช", "ภาพกับดักของพืชกินแมลงสี่ภาพ A ถึง D")


SALMON_STEMS = {
    "hatch": "ภาพแสดงการเดินทางตลอดชีวิตของปลาแซลมอน หมายเลขใดคือช่วงที่เกิดการฝังใจกับกลิ่นของลำธาร",
    "return": "ภาพแสดงการเดินทางตลอดชีวิตของปลาแซลมอน หมายเลขใดคือช่วงที่ปลาใช้กลิ่นที่จำได้หาทางไปวางไข่",
    "leave": "ภาพแสดงการเดินทางตลอดชีวิตของปลาแซลมอน หมายเลขใดคือช่วงที่ปลาวัยอ่อนว่ายออกสู่ทะเล",
    "feed": "ภาพแสดงการเดินทางตลอดชีวิตของปลาแซลมอน หมายเลขใดคือช่วงที่ปลาเจริญเติบโตนานที่สุด",
}


@question_type("biology.posn2562_q78", display_name={"th": "การฝังใจของปลาแซลมอน"},
               level=LEVEL, subject=SUBJECT, topic="พฤติกรรมของสัตว์")
class SalmonRoundTrip(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SALMON_PLATES), rng.choice(tuple(SALMON_STEMS))
        return _numbered(
            78, SALMON_STEMS[case], spec, q78.solve(case=case, parts=spec.parts),
            "การฝังใจเกิดในช่วงสั้นๆ ตอนอายุน้อย",
            "พฤติกรรมของสัตว์", "ภาพการเดินทางของปลาแซลมอน มีหมายเลข 1 ถึง 4")


YIELD_STEMS = {
    "ocean": "ภาพแสดงพื้นที่ และมวลสารอินทรีย์ที่สร้างต่อตารางเมตรต่อปี ของระบบนิเวศสี่แห่ง ภาพใดสร้างสารอินทรีย์รวมต่อปีมากที่สุด",
    "reef": "ภาพแสดงพื้นที่ และมวลสารอินทรีย์ที่สร้างต่อตารางเมตรต่อปี ของระบบนิเวศสี่แห่ง ภาพใดสร้างสารอินทรีย์รวมต่อปีน้อยที่สุด",
    "forest": "ภาพแสดงพื้นที่ และมวลสารอินทรีย์ที่สร้างต่อตารางเมตรต่อปี ของระบบนิเวศสี่แห่ง ภาพใดสร้างสารอินทรีย์รวมต่อปีมากเป็นอันดับสอง",
    "savanna": "ภาพแสดงพื้นที่ และมวลสารอินทรีย์ที่สร้างต่อตารางเมตรต่อปี ของระบบนิเวศสี่แห่ง ภาพใดสร้างสารอินทรีย์รวม 13,500 ล้านตันต่อปี",
}


@question_type("biology.posn2562_q79", display_name={"th": "ผลผลิตปฐมภูมิของระบบนิเวศ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class AreaAndRateBars(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(YIELD_PANELS), rng.choice(tuple(YIELD_STEMS))
        return _panel(
            79, YIELD_STEMS[case], spec, q79.solve(case=case, parts=spec.parts),
            "ผลผลิตรวมเท่ากับพื้นที่คูณมวลที่สร้างต่อตารางเมตร",
            "ระบบนิเวศ", "ภาพกราฟแท่งพื้นที่และอัตราการสร้างสี่ภาพ A ถึง D")


BENCH_STEMS = {
    "cut": "ภาพแสดงขั้นตอนการผสมถั่วลันเตาของเมนเดล หมายเลขใดคือขั้นที่ป้องกันไม่ให้ดอกแม่ ผสมในดอกเดียวกัน",
    "dust": "ภาพแสดงขั้นตอนการผสมถั่วลันเตาของเมนเดล หมายเลขใดคือการผสมข้ามต้น",
    "self": "ภาพแสดงขั้นตอนการผสมถั่วลันเตาของเมนเดล หมายเลขใดคือการปล่อยให้รุ่น F1 ผสมในดอกเดียวกัน",
    "count": "ภาพแสดงขั้นตอนการผสมถั่วลันเตาของเมนเดล หมายเลขใดคือขั้นที่ลักษณะด้อยปรากฏขึ้นอีกครั้ง",
}


@question_type("biology.posn2562_q80", display_name={"th": "ขั้นตอนการทดลองของเมนเดล"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class MendelPeaBench(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BENCH_PLATES), rng.choice(tuple(BENCH_STEMS))
        return _numbered(
            80, BENCH_STEMS[case], spec, q80.solve(case=case, parts=spec.parts),
            "รุ่นพ่อแม่ผสมข้ามต้น รุ่น F1 ผสมในดอกเดียวกัน",
            "พันธุศาสตร์ของเมนเดล", "ภาพขั้นตอนการผสมถั่วลันเตา มีหมายเลข 1 ถึง 4")


BAG_STEMS = {
    "mixed": "ภาพแสดงถุงเซลล์ไข่ถุงละ 12 เซลล์ของถั่วลันเตา T คือต้นสูง t คือต้นเตี้ย ภาพใดตรงกับต้น F1 จากการผสมพันธุ์แท้ต้นสูงกับพันธุ์แท้ต้นเตี้ย",
    "tall": "ภาพแสดงถุงเซลล์ไข่ถุงละ 12 เซลล์ของถั่วลันเตา T คือต้นสูง t คือต้นเตี้ย ภาพใดตรงกับต้นสูงพันธุ์แท้",
    "short": "ภาพแสดงถุงเซลล์ไข่ถุงละ 12 เซลล์ของถั่วลันเตา T คือต้นสูง t คือต้นเตี้ย ภาพใดตรงกับต้นเตี้ย",
    "pooled": "ภาพแสดงถุงเซลล์ไข่ถุงละ 12 เซลล์ของถั่วลันเตา T คือต้นสูง t คือต้นเตี้ย ภาพใดได้จากการรวมไข่ของต้น TT และต้น Tt ในจำนวนเท่ากัน",
}


@question_type("biology.posn2562_q81", display_name={"th": "ความน่าจะเป็นของเซลล์สืบพันธุ์"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class GameteMarbleBags(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BAG_PANELS), rng.choice(tuple(BAG_STEMS))
        return _panel(
            81, BAG_STEMS[case], spec, q81.solve(case=case, parts=spec.parts),
            "เซลล์สืบพันธุ์แต่ละเซลล์ได้แอลลีลเพียงหนึ่งจากสองแอลลีลของต้นแม่",
            "พันธุศาสตร์ของเมนเดล", "ภาพถุงเซลล์ไข่สี่ภาพ A ถึง D")


SKULL_STEMS = {
    "lucy": "ภาพแสดงกะโหลกด้านข้างของไพรเมตสี่ชนิด พร้อมปริมาตรสมองและแนวกระดูกสันหลัง ภาพใดตรงกับลูซีซึ่งเดินสองขาแต่สมองยังเล็ก",
    "chimp": "ภาพแสดงกะโหลกด้านข้างของไพรเมตสี่ชนิด พร้อมปริมาตรสมองและแนวกระดูกสันหลัง ภาพใดคือสัตว์ที่เดินสี่ขาเป็นหลัก",
    "modern": "ภาพแสดงกะโหลกด้านข้างของไพรเมตสี่ชนิด พร้อมปริมาตรสมองและแนวกระดูกสันหลัง ภาพใดคือมนุษย์ปัจจุบัน",
    "erectus": "ภาพแสดงกะโหลกด้านข้างของไพรเมตสี่ชนิด พร้อมปริมาตรสมองและแนวกระดูกสันหลัง ภาพใดคือ Homo erectus",
}


@question_type("biology.posn2562_q82", display_name={"th": "ลูซีกับการเดินสองขา"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการของประชากร")
class FourSkullsSide(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SKULL_PANELS), rng.choice(tuple(SKULL_STEMS))
        return _panel(
            82, SKULL_STEMS[case], spec, q82.solve(case=case, parts=spec.parts),
            "กระดูกสันหลังที่ต่อใต้กะโหลกแสดงว่าลำตัวตั้งตรง",
            "วิวัฒนาการของประชากร", "ภาพกะโหลกสี่ภาพ A ถึง D")


SQUARE_STEMS = {
    "three": "ภาพแสดงตารางผสมของยีนหนึ่งคู่สี่แบบ ภาพใดได้ลูกที่มีจีโนไทป์สามแบบ",
    "fixed": "ภาพแสดงตารางผสมของยีนหนึ่งคู่สี่แบบ ภาพใดได้ลูกเป็นเฮเทอโรไซกัสทั้งหมด",
    "half": "ภาพแสดงตารางผสมของยีนหนึ่งคู่สี่แบบ ภาพใดได้ลูกลักษณะด้อยครึ่งหนึ่ง",
    "never": "ภาพแสดงตารางผสมของยีนหนึ่งคู่สี่แบบ ภาพใดได้ลูกจีโนไทป์สองแบบ แต่ไม่มีลูกลักษณะด้อย",
}


@question_type("biology.posn2562_q83", display_name={"th": "การผสมหลายยีนทีละคู่"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class OneGeneSquares(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SQUARE_PANELS), rng.choice(tuple(SQUARE_STEMS))
        return _panel(
            83, SQUARE_STEMS[case], spec, q83.solve(case=case, parts=spec.parts),
            "นับจีโนไทป์ที่ต่างกันในสี่ช่อง แล้วดูว่ามีช่องตัวพิมพ์เล็กคู่หรือไม่",
            "พันธุศาสตร์ของเมนเดล", "ภาพตารางผสมสี่ภาพ A ถึง D")


TRAY_STEMS = {
    "selfed": "ภาพแสดงถาดเมล็ดถั่วลันเตาถาดละ 16 เมล็ด เมล็ดเหลืองและกลมเป็นลักษณะเด่น ภาพใดได้จากการผสม YyRr กับ YyRr",
    "tested": "ภาพแสดงถาดเมล็ดถั่วลันเตาถาดละ 16 เมล็ด เมล็ดเหลืองและกลมเป็นลักษณะเด่น ภาพใดได้จากการผสม YyRr กับ yyrr",
    "one_gene": "ภาพแสดงถาดเมล็ดถั่วลันเตาถาดละ 16 เมล็ด เมล็ดเหลืองและกลมเป็นลักษณะเด่น ภาพใดได้จากการผสม YYRr กับ YYRr",
    "first": "ภาพแสดงถาดเมล็ดถั่วลันเตาถาดละ 16 เมล็ด เมล็ดเหลืองและกลมเป็นลักษณะเด่น ภาพใดได้จากการผสม YYRR กับ yyrr",
}


@question_type("biology.posn2562_q84", display_name={"th": "อัตราส่วนฟีโนไทป์สองลักษณะ"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class TraysOfSixteenPeas(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TRAY_PANELS), rng.choice(tuple(TRAY_STEMS))
        return _panel(
            84, TRAY_STEMS[case], spec, q84.solve(case=case, parts=spec.parts),
            "นับเมล็ดแต่ละแบบในถาด แล้วเทียบกับอัตราส่วนที่คาดไว้",
            "พันธุศาสตร์ของเมนเดล", "ภาพถาดเมล็ดถั่วสี่ภาพ A ถึง D")


MARKED_STEMS = {
    "new_pure": "ภาพแสดงตาราง 64 ช่องจากการผสม TtPpRr กับ TtPpRr ช่องสีส้มคือลูกที่นับ ภาพใดนับลูกที่เป็นโฮโมไซกัสทุกยีน และมีลักษณะต่างจากพ่อแม่",
    "old_look": "ภาพแสดงตาราง 64 ช่องจากการผสม TtPpRr กับ TtPpRr ช่องสีส้มคือลูกที่นับ ภาพใดนับลูกที่มีลักษณะเหมือนพ่อแม่ทั้งสามลักษณะ",
    "old_pure": "ภาพแสดงตาราง 64 ช่องจากการผสม TtPpRr กับ TtPpRr ช่องสีส้มคือลูกที่นับ ภาพใดนับลูกที่เป็นโฮโมไซกัสทุกยีน และมีลักษณะเหมือนพ่อแม่",
    "new_look": "ภาพแสดงตาราง 64 ช่องจากการผสม TtPpRr กับ TtPpRr ช่องสีส้มคือลูกที่นับ ภาพใดนับลูกที่มีลักษณะด้อยอย่างน้อยหนึ่งลักษณะ",
}


@question_type("biology.posn2562_q85", display_name={"th": "ความน่าจะเป็นของสามยีน"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class SixtyFourSquares(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MARKED_PANELS), rng.choice(tuple(MARKED_STEMS))
        return _panel(
            85, MARKED_STEMS[case], spec, q85.solve(case=case, parts=spec.parts),
            "โฮโมไซกัสทุกยีนเกิดเมื่อเรณูและไข่มีแอลลีลเหมือนกันทุกตัว จึงอยู่บนแนวทแยง",
            "พันธุศาสตร์ของเมนเดล", "ภาพตาราง 64 ช่องสี่ภาพ A ถึง D")


GRAIN_STEMS = {
    "free": "ภาพแสดงเรณูที่สร้างจากถั่วลันเตาสี่ต้น ภาพใดคือต้น TtRr ที่ยีนอยู่บนโครโมโซมต่างคู่กัน",
    "tied": "ภาพแสดงเรณูที่สร้างจากถั่วลันเตาสี่ต้น ภาพใดคือต้น TtRr ที่ยีนอยู่ชิดกันบนโครโมโซมเดียวกัน",
    "half_pure": "ภาพแสดงเรณูที่สร้างจากถั่วลันเตาสี่ต้น ภาพใดคือต้น TTRr",
    "pure": "ภาพแสดงเรณูที่สร้างจากถั่วลันเตาสี่ต้น ภาพใดคือต้น TTRR",
}


@question_type("biology.posn2562_q86", display_name={"th": "การสร้างเรณูแบบแยกอิสระ"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class PollenGrainTypes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GRAIN_PANELS), rng.choice(tuple(GRAIN_STEMS))
        return _panel(
            86, GRAIN_STEMS[case], spec, q86.solve(case=case, parts=spec.parts),
            "นับแบบของเรณู แล้วดูว่ายีนทั้งสองอยู่บนโครโมโซมแท่งเดียวกันหรือไม่",
            "พันธุศาสตร์ของเมนเดล", "ภาพเรณูสี่ภาพ A ถึง D")


CHILD_STEMS = {
    "blend": "ภาพแสดงลูกจากการผสมดอกสีแดงพันธุ์แท้ กับดอกสีขาวพันธุ์แท้สี่แบบ ภาพใดคือความเด่นไม่สมบูรณ์",
    "both": "ภาพแสดงลูกจากการผสมดอกสีแดงพันธุ์แท้ กับดอกสีขาวพันธุ์แท้สี่แบบ ภาพใดคือความเด่นร่วม",
    "red": "ภาพแสดงลูกจากการผสมดอกสีแดงพันธุ์แท้ กับดอกสีขาวพันธุ์แท้สี่แบบ ภาพใดแสดงว่าสีแดงเด่นสมบูรณ์ต่อสีขาว",
    "white": "ภาพแสดงลูกจากการผสมดอกสีแดงพันธุ์แท้ กับดอกสีขาวพันธุ์แท้สี่แบบ ภาพใดแสดงว่าสีขาวเด่นสมบูรณ์ต่อสีแดง",
}


@question_type("biology.posn2562_q87", display_name={"th": "ความเด่นไม่สมบูรณ์"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class ChildOfRedAndWhite(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHILD_PANELS), rng.choice(tuple(CHILD_STEMS))
        return _panel(
            87, CHILD_STEMS[case], spec, q87.solve(case=case, parts=spec.parts),
            "ดูสีของดอกลูก เหมือนพ่อแม่ต้นใด อยู่กึ่งกลาง หรือเห็นทั้งสองสี",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพดอกพ่อแม่และดอกลูกสี่ภาพ A ถึง D")


SLOT_STEMS = {
    "unlike": "ภาพแสดงแอลลีลของยีนหนึ่งในเซลล์ร่างกายสี่แบบ ภาพใดคือเฮเทอโรไซกัสในสิ่งมีชีวิตที่เป็นดิพลอยด์",
    "alike": "ภาพแสดงแอลลีลของยีนหนึ่งในเซลล์ร่างกายสี่แบบ ภาพใดคือโฮโมไซกัส",
    "single": "ภาพแสดงแอลลีลของยีนหนึ่งในเซลล์ร่างกายสี่แบบ ภาพใดคือยีนบนโครโมโซม X ของเพศชาย",
    "triple": "ภาพแสดงแอลลีลของยีนหนึ่งในเซลล์ร่างกายสี่แบบ ภาพใดพบแอลลีลเกินสองแบบได้เพราะเป็นทริพลอยด์",
}


@question_type("biology.posn2562_q88", display_name={"th": "มัลติเพิลแอลลีลในสิ่งมีชีวิตหนึ่งตัว"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class AlleleSlotsInACell(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SLOT_PANELS), rng.choice(tuple(SLOT_STEMS))
        return _panel(
            88, SLOT_STEMS[case], spec, q88.solve(case=case, parts=spec.parts),
            "นับแท่งโครโมโซมที่มียีนนี้ แล้วนับสีของแอลลีล",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพเซลล์สี่ภาพ A ถึง D")


SPIKE_STEMS = {
    "meet": "ภาพแสดงความยาวช่อดอกของพ่อแม่ (บน) และลูก (ล่าง) ซึ่งถ่ายทอดแบบเด่นไม่สมบูรณ์ ภาพใดคือการผสม SS (สั้น) กับ LL (ยาว)",
    "spread": "ภาพแสดงความยาวช่อดอกของพ่อแม่ (บน) และลูก (ล่าง) ซึ่งถ่ายทอดแบบเด่นไม่สมบูรณ์ ภาพใดคือการผสม SL กับ SL",
    "lean": "ภาพแสดงความยาวช่อดอกของพ่อแม่ (บน) และลูก (ล่าง) ซึ่งถ่ายทอดแบบเด่นไม่สมบูรณ์ ภาพใดคือการผสม SL กับ LL (ยาว)",
    "steady": "ภาพแสดงความยาวช่อดอกของพ่อแม่ (บน) และลูก (ล่าง) ซึ่งถ่ายทอดแบบเด่นไม่สมบูรณ์ ภาพใดคือการผสม LL (ยาว) กับ LL (ยาว)",
}


@question_type("biology.posn2562_q89", display_name={"th": "ความยาวช่อดอกแบบเด่นไม่สมบูรณ์"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class FlowerSpikeFamilies(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SPIKE_PANELS), rng.choice(tuple(SPIKE_STEMS))
        return _panel(
            89, SPIKE_STEMS[case], spec, q89.solve(case=case, parts=spec.parts),
            "SS ช่อสั้น SL ช่อยาวปานกลาง LL ช่อยาว",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพช่อดอกพ่อแม่และลูกสี่ภาพ A ถึง D")


HYBRID_STEMS = {
    "breakdown": "ภาพแสดงชะตาของลูกผสมระหว่างพืชสองสปีชีส์ ภาพใดคือลูกผสมล้มเหลว",
    "sterile": "ภาพแสดงชะตาของลูกผสมระหว่างพืชสองสปีชีส์ ภาพใดคือลูกผสมเป็นหมัน",
    "dies": "ภาพแสดงชะตาของลูกผสมระหว่างพืชสองสปีชีส์ ภาพใดคือลูกผสมตายก่อนถึงวัยเจริญพันธุ์",
    "fits": "ภาพแสดงชะตาของลูกผสมระหว่างพืชสองสปีชีส์ ภาพใดไม่มีการแยกกันทางการสืบพันธุ์หลังระยะไซโกต",
}


@question_type("biology.posn2562_q90", display_name={"th": "กลไกแยกทางการสืบพันธุ์หลังระยะไซโกต"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการของประชากร")
class FateOfAHybridPlant(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(HYBRID_PANELS), rng.choice(tuple(HYBRID_STEMS))
        return _panel(
            90, HYBRID_STEMS[case], spec, q90.solve(case=case, parts=spec.parts),
            "ตามจากรุ่น F1 ว่าโตหรือไม่ ให้เมล็ดหรือไม่ แล้วรุ่น F2 แข็งแรงหรือไม่",
            "วิวัฒนาการของประชากร", "ภาพลูกผสมสี่ภาพ A ถึง D")


YOUNG_DNA_STEMS = {
    "slip": "ภาพเทียบลำดับเบสช่วงเดียวกันของต้นแม่กับต้นลูกสี่แบบ ภาพใดคือต้นโคลนที่เกิดมิวเทชันเฉพาะที่หนึ่งเบส",
    "clone": "ภาพเทียบลำดับเบสช่วงเดียวกันของต้นแม่กับต้นลูกสี่แบบ ภาพใดคือต้นโคลนที่เหมือนต้นแม่ทุกเบส",
    "gamma": "ภาพเทียบลำดับเบสช่วงเดียวกันของต้นแม่กับต้นลูกสี่แบบ ภาพใดเป็นผลของรังสีแกมมา ที่ทำให้ดีเอ็นเอขาดหายไปช่วงหนึ่ง",
    "added": "ภาพเทียบลำดับเบสช่วงเดียวกันของต้นแม่กับต้นลูกสี่แบบ ภาพใดมีเบสแทรกเพิ่มเข้ามา",
}


@question_type("biology.posn2562_q91", display_name={"th": "มิวเทชันในสิ่งมีชีวิตโคลน"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่นอกเหนือกฎของเมนเดล")
class ParentAndYoungStrips(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(YOUNG_DNA_PANELS), rng.choice(tuple(YOUNG_DNA_STEMS))
        return _panel(
            91, YOUNG_DNA_STEMS[case], spec, q91.solve(case=case, parts=spec.parts),
            "เทียบทีละเบสจากซ้ายไปขวา ดูว่าเหมือน เปลี่ยน หาย หรือเพิ่ม",
            "ลักษณะที่นอกเหนือกฎของเมนเดล", "ภาพลำดับเบสสี่ภาพ A ถึง D")


SET_STEMS = {
    "same": "ภาพแสดงชุดโครโมโซมในเซลล์ใบของพืชสี่ต้น ภาพใดคือเททระพลอยด์ที่เกิดภายในสปีชีส์เดียวกัน",
    "joined": "ภาพแสดงชุดโครโมโซมในเซลล์ใบของพืชสี่ต้น ภาพใดคือพอลิพลอยด์ที่เกิดจากการผสมข้ามสปีชีส์",
    "three": "ภาพแสดงชุดโครโมโซมในเซลล์ใบของพืชสี่ต้น ภาพใดคือทริพลอยด์ซึ่งมักเป็นหมัน เช่น แตงโมไร้เมล็ด",
    "plain": "ภาพแสดงชุดโครโมโซมในเซลล์ใบของพืชสี่ต้น ภาพใดคือดิพลอยด์",
}


@question_type("biology.posn2562_q92", display_name={"th": "พอลิพลอยดี"},
               level=LEVEL, subject=SUBJECT, topic="การแบ่งเซลล์")
class ChromosomeSetsInFourPlants(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SET_PANELS), rng.choice(tuple(SET_STEMS))
        return _panel(
            92, SET_STEMS[case], spec, q92.solve(case=case, parts=spec.parts),
            "นับจำนวนแท่งที่ยาวเท่ากันในหนึ่งแถว แล้วดูว่ามีกี่สี",
            "การแบ่งเซลล์", "ภาพชุดโครโมโซมสี่ภาพ A ถึง D")


SENDER_STEMS = {
    "front": "ภาพแสดงต่อมไร้ท่อบริเวณศีรษะและคอ พร้อมภาพขยายต่อมใต้สมอง หมายเลขใดหลั่งเอ็นดอร์ฟิน",
    "back": "ภาพแสดงต่อมไร้ท่อบริเวณศีรษะและคอ พร้อมภาพขยายต่อมใต้สมอง หมายเลขใดปล่อยออกซิโทซินเข้าสู่เลือด",
    "pineal": "ภาพแสดงต่อมไร้ท่อบริเวณศีรษะและคอ พร้อมภาพขยายต่อมใต้สมอง หมายเลขใดหลั่งเมลาโทนิน",
    "thyroid": "ภาพแสดงต่อมไร้ท่อบริเวณศีรษะและคอ พร้อมภาพขยายต่อมใต้สมอง หมายเลขใดหลั่งแคลซิโทนิน",
}


@question_type("biology.posn2562_q93", display_name={"th": "แหล่งสร้างฮอร์โมนบริเวณศีรษะและคอ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class FourMessengerGlands(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SENDER_PLATES), rng.choice(tuple(SENDER_STEMS))
        return _numbered(
            93, SENDER_STEMS[case], spec, q93.solve(case=case, parts=spec.parts),
            "ต่อมใต้สมองส่วนหน้าหันไปทางใบหน้า ต่อมไพเนียลอยู่ลึกด้านหลังสมอง ต่อมไทรอยด์อยู่ที่คอ",
            "ระบบต่อมไร้ท่อ", "ภาพต่อมไร้ท่อที่ศีรษะและคอ มีหมายเลข 1 ถึง 4")


WAITING_SPOT_STEMS = {
    "surface": "ภาพแสดงตัวรับสี่แห่งของเซลล์เป้าหมาย หมายเลขใดคือตัวรับของฮอร์โมนพอลิเปปไทด์",
    "fluid": "ภาพแสดงตัวรับสี่แห่งของเซลล์เป้าหมาย หมายเลขใดคือตัวรับที่อยู่ในไซโทซอล",
    "nucleus": "ภาพแสดงตัวรับสี่แห่งของเซลล์เป้าหมาย หมายเลขใดคือตัวรับที่จับอยู่กับดีเอ็นเอในนิวเคลียส",
    "gate": "ภาพแสดงตัวรับสี่แห่งของเซลล์เป้าหมาย หมายเลขใดคือตัวรับที่เปิดช่องให้ไอออนผ่าน",
}


@question_type("biology.posn2562_q94", display_name={"th": "ตำแหน่งของตัวรับฮอร์โมน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class WhereTheReceptorWaits(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WAITING_PLATES), rng.choice(tuple(WAITING_SPOT_STEMS))
        return _numbered(
            94, WAITING_SPOT_STEMS[case], spec, q94.solve(case=case, parts=spec.parts),
            "สารที่ละลายในไขมันผ่านเยื่อหุ้มเซลล์ได้ ส่วนพอลิเปปไทด์ผ่านไม่ได้",
            "ระบบต่อมไร้ท่อ", "ภาพเซลล์เป้าหมาย มีหมายเลข 1 ถึง 4")


GULLET_STEMS = {
    "behind": "ภาพแสดงอาหารเคลื่อนลงหลอดอาหาร พร้อมภาพขยายกล้ามเนื้อเรียบที่ผนัง หมายเลขใดกล้ามเนื้อวงกำลังหดตัวเพื่อดันอาหาร",
    "ahead": "ภาพแสดงอาหารเคลื่อนลงหลอดอาหาร พร้อมภาพขยายกล้ามเนื้อเรียบที่ผนัง หมายเลขใดกล้ามเนื้อวงคลายตัวเพื่อรับอาหาร",
    "gate": "ภาพแสดงอาหารเคลื่อนลงหลอดอาหาร พร้อมภาพขยายกล้ามเนื้อเรียบที่ผนัง หมายเลขใดคือกล้ามเนื้อหูรูด",
    "store": "ภาพแสดงอาหารเคลื่อนลงหลอดอาหาร พร้อมภาพขยายกล้ามเนื้อเรียบที่ผนัง หมายเลขใดคือกระเพาะอาหาร",
}


@question_type("biology.posn2562_q95", display_name={"th": "เพอริสทัลซิสของหลอดอาหาร"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class FoodDownTheGullet(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GULLET_PLATES), rng.choice(tuple(GULLET_STEMS))
        return _numbered(
            95, GULLET_STEMS[case], spec, q95.solve(case=case, parts=spec.parts),
            "ท่อแคบลงตรงที่กล้ามเนื้อวงหดตัว อาหารอยู่ใต้ตำแหน่งนั้น",
            "ระบบย่อยอาหาร", "ภาพหลอดอาหารและกระเพาะอาหาร มีหมายเลข 1 ถึง 4")


EVENING_STEMS = {
    "usual": "ภาพแสดงระดับน้ำตาลในเลือดของคนสี่คน ตั้งแต่ 18.00 น. ถึง 06.00 น. ภาพใดคือคนปกติที่กินอาหารมื้อเดียวเวลา 18.00 น.",
    "diabetes": "ภาพแสดงระดับน้ำตาลในเลือดของคนสี่คน ตั้งแต่ 18.00 น. ถึง 06.00 น. ภาพใดคือผู้ป่วยเบาหวาน",
    "snack": "ภาพแสดงระดับน้ำตาลในเลือดของคนสี่คน ตั้งแต่ 18.00 น. ถึง 06.00 น. ภาพใดคือคนปกติที่กินอาหารอีกครั้งตอนเที่ยงคืน",
    "no_supper": "ภาพแสดงระดับน้ำตาลในเลือดของคนสี่คน ตั้งแต่ 18.00 น. ถึง 06.00 น. ภาพใดคือคนที่ไม่ได้กินอาหารเย็น",
}


@question_type("biology.posn2562_q96", display_name={"th": "กราฟน้ำตาลในเลือด"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class SugarThroughTheNight(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EVENING_PANELS), rng.choice(tuple(EVENING_STEMS))
        return _panel(
            96, EVENING_STEMS[case], spec, q96.solve(case=case, parts=spec.parts),
            "ดูยอดกราฟ จำนวนครั้งที่ขึ้น และระดับเมื่อเช้า แถบสีเขียวคือช่วงปกติ",
            "ระบบต่อมไร้ท่อ", "ภาพกราฟน้ำตาลในเลือดสี่ภาพ A ถึง D")


SUGAR_MAP_STEMS = {
    "muscle": "ภาพแสดงเส้นทางของน้ำตาลหลังมื้ออาหาร หมายเลขใดคือกล้ามเนื้อซึ่งรับน้ำตาลเข้าเซลล์ เพราะอินซูลิน",
    "pancreas": "ภาพแสดงเส้นทางของน้ำตาลหลังมื้ออาหาร หมายเลขใดหลั่งอินซูลิน",
    "liver": "ภาพแสดงเส้นทางของน้ำตาลหลังมื้ออาหาร หมายเลขใดคือตับซึ่งเก็บน้ำตาลเป็นไกลโคเจน",
    "gut": "ภาพแสดงเส้นทางของน้ำตาลหลังมื้ออาหาร หมายเลขใดดูดซึมน้ำตาลจากอาหารเข้าสู่เลือด",
}


@question_type("biology.posn2562_q97", display_name={"th": "การทำงานของอินซูลิน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class SugarAfterAMeal(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SUGAR_MAP_PLATES), rng.choice(tuple(SUGAR_MAP_STEMS))
        return _numbered(
            97, SUGAR_MAP_STEMS[case], spec, q97.solve(case=case, parts=spec.parts),
            "ดูทิศลูกศร เข้าหรือออกจากหลอดเลือด และดูว่าลูกกุญแจสีน้ำเงินมาจากที่ใด",
            "ระบบต่อมไร้ท่อ", "ภาพลำไส้ ตับอ่อน กล้ามเนื้อ และตับ มีหมายเลข 1 ถึง 4")


POSE_STEMS = {
    "reach": "ภาพแสดงกล้ามเนื้อแขนในสี่ท่า (ต้นแขน: ไบเซ็ปส์อยู่บน ไตรเซ็ปส์อยู่ล่าง) ภาพใดไตรเซ็ปส์และกล้ามเนื้อเหยียดนิ้วหดตัว",
    "curl": "ภาพแสดงกล้ามเนื้อแขนในสี่ท่า (ต้นแขน: ไบเซ็ปส์อยู่บน ไตรเซ็ปส์อยู่ล่าง) ภาพใดไบเซ็ปส์และกล้ามเนื้องอนิ้วหดตัว",
    "stop": "ภาพแสดงกล้ามเนื้อแขนในสี่ท่า (ต้นแขน: ไบเซ็ปส์อยู่บน ไตรเซ็ปส์อยู่ล่าง) ภาพใดไบเซ็ปส์และกล้ามเนื้อเหยียดนิ้วหดตัว",
    "punch": "ภาพแสดงกล้ามเนื้อแขนในสี่ท่า (ต้นแขน: ไบเซ็ปส์อยู่บน ไตรเซ็ปส์อยู่ล่าง) ภาพใดไตรเซ็ปส์และกล้ามเนื้องอนิ้วหดตัว",
}


@question_type("biology.posn2562_q98", display_name={"th": "กล้ามเนื้อแขนทำงานตรงข้ามกัน"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสิ่งมีชีวิต")
class FourArmPoses(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(POSE_PANELS), rng.choice(tuple(POSE_STEMS))
        return _panel(
            98, POSE_STEMS[case], spec, q98.solve(case=case, parts=spec.parts),
            "ข้อศอกงอเพราะไบเซ็ปส์หด เหยียดเพราะไตรเซ็ปส์หด มือกำเพราะกล้ามเนื้องอนิ้วหด",
            "การเคลื่อนที่ของสิ่งมีชีวิต", "ภาพแขนสี่ท่า A ถึง D")


ANSWER_STEMS = {
    "tail": "ภาพแสดงผลของไทรอกซินต่ออวัยวะต่างๆ ในลูกอ๊อดตัวเดียวกัน หมายเลขใดเซลล์ตอบสนองด้วยการตายของเซลล์ จนอวัยวะหดหายไป",
    "leg": "ภาพแสดงผลของไทรอกซินต่ออวัยวะต่างๆ ในลูกอ๊อดตัวเดียวกัน หมายเลขใดเซลล์แบ่งตัวและสร้างกระดูกเพื่อใช้กระโดด",
    "gut": "ภาพแสดงผลของไทรอกซินต่ออวัยวะต่างๆ ในลูกอ๊อดตัวเดียวกัน หมายเลขใดสั้นลงเมื่อเปลี่ยนจากกินพืชเป็นกินสัตว์",
    "lung": "ภาพแสดงผลของไทรอกซินต่ออวัยวะต่างๆ ในลูกอ๊อดตัวเดียวกัน หมายเลขใดเจริญขึ้นเพื่อหายใจในอากาศ",
}


@question_type("biology.posn2562_q99", display_name={"th": "ฮอร์โมนเดียวแต่ตอบสนองต่างกัน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class ThyroxineInOneTadpole(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ANSWER_PLATES), rng.choice(tuple(ANSWER_STEMS))
        return _numbered(
            99, ANSWER_STEMS[case], spec, q99.solve(case=case, parts=spec.parts),
            "คิดว่ากบเต็มวัยต่างจากลูกอ๊อดอย่างไรในแต่ละอวัยวะ",
            "ระบบต่อมไร้ท่อ", "ภาพลูกอ๊อดผ่าให้เห็นอวัยวะ มีหมายเลข 1 ถึง 4")


WORM_STEMS = {
    "thin": "ภาพแสดงไส้เดือนดินกำลังเคลื่อนที่ พร้อมภาพผ่าสองบริเวณ หมายเลขใดกล้ามเนื้อวงหดตัว และกล้ามเนื้อตามยาวคลายตัว",
    "thick": "ภาพแสดงไส้เดือนดินกำลังเคลื่อนที่ พร้อมภาพผ่าสองบริเวณ หมายเลขใดกล้ามเนื้อตามยาวหดตัว และกล้ามเนื้อวงคลายตัว",
    "bristle": "ภาพแสดงไส้เดือนดินกำลังเคลื่อนที่ พร้อมภาพผ่าสองบริเวณ หมายเลขใดคือเดือยซึ่งใช้ยึดดิน",
    "fluid": "ภาพแสดงไส้เดือนดินกำลังเคลื่อนที่ พร้อมภาพผ่าสองบริเวณ หมายเลขใดคือของเหลวในช่องลำตัว ซึ่งทำหน้าที่เป็นโครงร่าง",
}


@question_type("biology.posn2562_q100", display_name={"th": "การเคลื่อนที่ของไส้เดือนดิน"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสิ่งมีชีวิต")
class WormOnTheMove(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WORM_PLATES), rng.choice(tuple(WORM_STEMS))
        return _numbered(
            100, WORM_STEMS[case], spec, q100.solve(case=case, parts=spec.parts),
            "กล้ามเนื้อวงหดทำให้ปล้องผอมและยาว กล้ามเนื้อตามยาวหดทำให้ปล้องอ้วนและสั้น",
            "การเคลื่อนที่ของสิ่งมีชีวิต", "ภาพไส้เดือนดินกำลังเคลื่อนที่ มีหมายเลข 1 ถึง 4")
