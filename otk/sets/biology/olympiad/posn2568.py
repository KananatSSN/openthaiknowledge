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
from otk.sheets.posn2568_biology import (
    q01, q02, q03, q04, q05, q06, q07, q08, q09, q10,
    q11, q12, q13, q14, q15, q16, q17, q18, q19, q20,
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
