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
from otk.sheets.posn2567_biology import (
    q01, q02, q03, q04, q05, q06, q07, q08, q09, q10,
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
