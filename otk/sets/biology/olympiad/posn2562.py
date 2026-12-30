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
from otk.sheets.posn2562_biology import (
    q01, q02, q03, q04, q05, q06, q07, q08, q09, q10,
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
