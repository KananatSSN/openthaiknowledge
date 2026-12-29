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
from otk.sheets.posn2568_biology import (
    q01, q02, q03, q04, q05, q06, q07, q08, q09, q10,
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
