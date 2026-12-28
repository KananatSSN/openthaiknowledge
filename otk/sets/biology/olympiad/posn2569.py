"""Generators for reviewed POSN camp-selection biology questions (2569)."""

from otk.core.content import image, text
from otk.core.distractors import fixed
from otk.core.mistakes import named
from otk.core.question import GeneratedQuestion
from otk.core.registry import QuestionType, question_type
from otk.sets._support.microscope_diagrams import (
    EGG_PANELS, MICROMETERS, SCOPE_PANELS, SKELETON_PANELS, VIEW_PANELS,
)
from otk.sets._support.molecule_diagrams import (
    CHANGE_PANELS, GLUCAN_PANELS, RNASE_PANELS, STORE_PANELS, TAIL_PANELS,
)
from otk.sheets.posn2569_biology import q01, q02, q03, q04, q05, q06, q07, q08, q09, q10

LEVEL = {"th": "โอลิมปิก (สอวน.)"}
SUBJECT = "ชีวะ"
SHEET_ID = "posn2569_biology"
SHEET = "สอวน. ค่าย 1 ชีววิทยา (2569)"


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
            [text(named(f"biology.posn2569_q{number:02d}_{mistake}", choice))]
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


STORE_STEMS = {
    "least": "เซลล์ทั้งสี่มีขนาดเท่ากันและเก็บกลูโคสไว้ 48 หน่วยเท่ากัน ถ้าแช่ในน้ำกลั่น เซลล์ในภาพใดมีแนวโน้มดึงน้ำเข้าน้อยที่สุด",
    "most": "เซลล์ทั้งสี่มีขนาดเท่ากันและเก็บกลูโคสไว้ 48 หน่วยเท่ากัน ถ้าแช่ในน้ำกลั่น เซลล์ในภาพใดมีแนวโน้มดึงน้ำเข้ามากที่สุด",
    "half": "เซลล์ทั้งสี่มีขนาดเท่ากันและเก็บกลูโคสไว้ 48 หน่วยเท่ากัน แรงดันออสโมติกจากสารที่เก็บในภาพใดเป็นครึ่งหนึ่งของเซลล์ที่เก็บเป็นกลูโคสอิสระ",
    "sixth": "เซลล์ทั้งสี่มีขนาดเท่ากันและเก็บกลูโคสไว้ 48 หน่วยเท่ากัน แรงดันออสโมติกจากสารที่เก็บในภาพใดเป็นหนึ่งในหกของเซลล์ที่เก็บเป็นกลูโคสอิสระ",
}


@question_type("biology.posn2569_q01", display_name={"th": "การสะสมกลูโคสกับสมดุลน้ำ"},
               level=LEVEL, subject=SUBJECT, topic="สารอินทรีย์ในสิ่งมีชีวิต")
class GlucoseStores(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STORE_PANELS), rng.choice(tuple(STORE_STEMS))
        return _panel(
            1, STORE_STEMS[case], spec, q01.solve(case=case, parts=spec.parts),
            "แรงดันออสโมติกขึ้นกับจำนวนโมเลกุล ไม่ใช่จำนวนหน่วยกลูโคส ลองนับจำนวนโมเลกุลในแต่ละภาพ",
            "สารอินทรีย์ในสิ่งมีชีวิต", "ภาพเซลล์สี่เซลล์ A ถึง D เก็บกลูโคส 48 หน่วยในรูปโมเลกุลต่างกัน")


TAIL_STEMS = {
    "cold": "ภาพแสดงเยื่อหุ้มเซลล์ของแบคทีเรียสี่ชนิด สีแดงคือพันธะคู่ เยื่อหุ้มใดเหมาะกับแบคทีเรียที่อยู่ในน้ำแข็งขั้วโลก อุณหภูมิ −2 °C มากที่สุด",
    "hot": "ภาพแสดงเยื่อหุ้มเซลล์ของแบคทีเรียสี่ชนิด สีแดงคือพันธะคู่ เยื่อหุ้มใดเหมาะกับแบคทีเรียที่อยู่ในน้ำพุร้อน อุณหภูมิ 70 °C มากที่สุด",
    16: "เยื่อหุ้มเซลล์ทั้งสี่สร้างจากกรดไขมัน 18 คาร์บอนที่มีจุดหลอมเหลว 70, 16, −5 และ −11 °C สีแดงคือพันธะคู่ เยื่อหุ้มใดสร้างจากกรดไขมันที่หลอมเหลวที่ 16 °C",
    -5: "เยื่อหุ้มเซลล์ทั้งสี่สร้างจากกรดไขมัน 18 คาร์บอนที่มีจุดหลอมเหลว 70, 16, −5 และ −11 °C สีแดงคือพันธะคู่ เยื่อหุ้มใดสร้างจากกรดไขมันที่หลอมเหลวที่ −5 °C",
}


@question_type("biology.posn2569_q02", display_name={"th": "กรดไขมันกับความเหลวของเยื่อหุ้มเซลล์"},
               level=LEVEL, subject=SUBJECT, topic="เยื่อหุ้มเซลล์")
class MembraneTails(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TAIL_PANELS), rng.choice(tuple(TAIL_STEMS))
        return _panel(
            2, TAIL_STEMS[case], spec, q02.solve(case=case, parts=spec.parts),
            "พันธะคู่ทำให้สายกรดไขมันงอและเรียงชิดกันไม่ได้ คิดต่อว่าจุดหลอมเหลวจะสูงขึ้นหรือต่ำลง",
            "เยื่อหุ้มเซลล์", "ภาพเยื่อหุ้มเซลล์สี่แบบ A ถึง D หางกรดไขมันมีพันธะคู่ต่างกัน")


RNASE_STEMS = {
    "both added": "เติมทั้ง urea และ β-mercaptoethanol ลงใน ribonuclease A ที่ทำงานได้ จะได้โปรตีนรูปร่างดังภาพใด (เส้นสีเหลืองคือพันธะไดซัลไฟด์)",
    "urea only": "เติม urea เพียงอย่างเดียวลงใน ribonuclease A ที่ทำงานได้ จะได้โปรตีนรูปร่างดังภาพใด (เส้นสีเหลืองคือพันธะไดซัลไฟด์)",
    "reductant removed first": "ribonuclease A ที่คลายตัวอยู่ใน urea และ β-mercaptoethanol ถ้านำ β-mercaptoethanol ออกก่อนขณะที่ยังมี urea จะได้โปรตีนดังภาพใดเป็นส่วนใหญ่ (เส้นสีเหลืองคือพันธะไดซัลไฟด์)",
    "both removed": "ribonuclease A ที่คลายตัวอยู่ใน urea และ β-mercaptoethanol ถ้าค่อย ๆ นำสารทั้งสองออกพร้อมกันในที่มีออกซิเจน จะได้โปรตีนดังภาพใด (เส้นสีเหลืองคือพันธะไดซัลไฟด์)",
}


@question_type("biology.posn2569_q03", display_name={"th": "การคลายตัวและพับตัวของ ribonuclease"},
               level=LEVEL, subject=SUBJECT, topic="สารอินทรีย์ในสิ่งมีชีวิต")
class RibonucleaseStates(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(RNASE_PANELS), rng.choice(tuple(RNASE_STEMS))
        return _panel(
            3, RNASE_STEMS[case], spec, q03.solve(case=case, parts=spec.parts),
            "urea ทำลายพันธะไฮโดรเจนและแรงอื่นที่ช่วยพับ ส่วน β-mercaptoethanol ทำลายพันธะไดซัลไฟด์ คิดทีละสาร",
            "สารอินทรีย์ในสิ่งมีชีวิต", "ภาพสายโปรตีนสี่แบบ A ถึง D มีตำแหน่งกำมะถันแปดตำแหน่ง")


GLUCAN_STEMS = {
    "cellulase": "จะผลิต bioethanol จากฟางข้าวด้วยเอนไซม์ cellulase ของราที่ย่อยพันธะระหว่าง glucose ควรทดสอบเอนไซม์กับพอลิแซ็กคาไรด์ในภาพใด",
    "starch without branches": "พอลิแซ็กคาไรด์ในภาพใดเป็นส่วนของแป้งในพืชที่ amylase ตัดได้โดยไม่ต้องใช้เอนไซม์ตัดกิ่ง",
    "animal store": "พอลิแซ็กคาไรด์ในภาพใดสะสมในตับและกล้ามเนื้อของสัตว์",
    "pentose sugars": "เอนไซม์ xylanase จากราใช้ย่อยเฮมิเซลลูโลสในฟางข้าว ควรทดสอบกับพอลิแซ็กคาไรด์ในภาพใด",
}


@question_type("biology.posn2569_q04", display_name={"th": "พอลิแซ็กคาไรด์กับเอนไซม์ที่ย่อย"},
               level=LEVEL, subject=SUBJECT, topic="สารอินทรีย์ในสิ่งมีชีวิต")
class StrawPolymers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GLUCAN_PANELS), rng.choice(tuple(GLUCAN_STEMS))
        return _panel(
            4, GLUCAN_STEMS[case], spec, q04.solve(case=case, parts=spec.parts),
            "ดูชนิดของพันธะในสายหลัก การแตกกิ่ง และชนิดของน้ำตาล",
            "สารอินทรีย์ในสิ่งมีชีวิต", "ภาพพอลิแซ็กคาไรด์สี่ชนิด A ถึง D พร้อมชนิดของพันธะ")


CHANGE_STEMS = {
    "one change, no work": "ภาพแสดงลำดับกรดแอมิโนและโปรตีนที่พับแล้วของสายพันธุ์กลาย สีแดงคือกรดแอมิโนที่ถูกเปลี่ยน สีส้มคือสารตั้งต้น ภาพใดเปลี่ยนกรดแอมิโนเพียงหน่วยเดียวแล้วทำให้โปรตีนเสียหน้าที่",
    "one change, still works": "ภาพแสดงลำดับกรดแอมิโนและโปรตีนที่พับแล้วของสายพันธุ์กลาย สีแดงคือกรดแอมิโนที่ถูกเปลี่ยน สีส้มคือสารตั้งต้น ภาพใดเปลี่ยนกรดแอมิโนหนึ่งหน่วยแต่โปรตีนยังทำงานได้",
    "early stop": "ภาพแสดงลำดับกรดแอมิโนและโปรตีนที่พับแล้วของสายพันธุ์กลาย สีแดงคือกรดแอมิโนที่ถูกเปลี่ยน สีส้มคือสารตั้งต้น ภาพใดเกิดจากการกลายที่ทำให้มีรหัสหยุดก่อนกำหนด",
    "silent": "ภาพแสดงลำดับกรดแอมิโนและโปรตีนที่พับแล้วของสายพันธุ์กลาย สีแดงคือกรดแอมิโนที่ถูกเปลี่ยน สีส้มคือสารตั้งต้น ภาพใดเกิดจากการเปลี่ยนเบสที่ยังได้กรดแอมิโนตัวเดิม",
}


@question_type("biology.posn2569_q05", display_name={"th": "ผลของการเปลี่ยนกรดแอมิโนหนึ่งหน่วย"},
               level=LEVEL, subject=SUBJECT, topic="สารอินทรีย์ในสิ่งมีชีวิต")
class ProteinChanges(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHANGE_PANELS), rng.choice(tuple(CHANGE_STEMS))
        return _panel(
            5, CHANGE_STEMS[case], spec, q05.solve(case=case, parts=spec.parts),
            "ดูสองอย่าง คือจำนวนหน่วยที่เปลี่ยนในสาย และสารตั้งต้นยังเข้าช่องของโปรตีนได้หรือไม่",
            "สารอินทรีย์ในสิ่งมีชีวิต", "ภาพสายกรดแอมิโนและโปรตีนที่พับแล้วสี่แบบ A ถึง D")


VIEW_STEMS = {
    "stronger then opened": "ภาพซ้ายคือเซลล์พืชที่เห็นด้วยเลนส์ใกล้วัตถุ 10× ถ้าเปลี่ยนเป็นเลนส์กำลังขยายสูงขึ้น แล้วเปิดไดอะแฟรมให้กว้างขึ้นจนสว่างเท่าเดิม จะเห็นดังภาพใด",
    "stronger": "ภาพซ้ายคือเซลล์พืชที่เห็นด้วยเลนส์ใกล้วัตถุ 10× ถ้าเปลี่ยนเป็นเลนส์กำลังขยายสูงขึ้นโดยไม่ปรับแสงหรือไดอะแฟรม จะเห็นดังภาพใด",
    "closed": "ภาพซ้ายคือเซลล์พืชที่เห็นด้วยเลนส์ใกล้วัตถุ 10× ถ้าใช้เลนส์เดิมแต่หรี่ไดอะแฟรมให้แคบลง จะเห็นดังภาพใด",
    "weaker": "ภาพซ้ายคือเซลล์พืชที่เห็นด้วยเลนส์ใกล้วัตถุ 10× ถ้าเปลี่ยนเป็นเลนส์ 4× โดยไม่ปรับแสงหรือไดอะแฟรม จะเห็นดังภาพใด",
}


@question_type("biology.posn2569_q06", display_name={"th": "กำลังขยายกับความสว่างของภาพ"},
               level=LEVEL, subject=SUBJECT, topic="กล้องจุลทรรศน์")
class FieldViews(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(VIEW_PANELS), rng.choice(tuple(VIEW_STEMS))
        return _panel(
            6, VIEW_STEMS[case], spec, q06.solve(case=case, parts=spec.parts),
            "แยกคิดสองเรื่อง คือขนาดของเซลล์ในภาพและความสว่าง เลนส์กำลังขยายสูงรับแสงจากพื้นที่เล็กลง",
            "กล้องจุลทรรศน์", "ภาพเซลล์พืชผ่านเลนส์ 10× ทางซ้าย และภาพให้เลือกสี่ภาพ A ถึง D")


def _whole_lengths(spec):
    """Cell lengths, in ocular divisions, that come to a whole number of µm."""
    return [n for n in range(12, spec.ocular - 1) if n % 10 and n % spec.stage and not n * spec.stage * spec.microns % spec.ocular]


@question_type("biology.posn2569_q07", display_name={"th": "การวัดขนาดเซลล์ด้วยไมโครมิเตอร์"},
               level=LEVEL, subject=SUBJECT, topic="กล้องจุลทรรศน์")
class MicrometerScale(_Base):
    def build(self, rng, **params):
        spec = rng.choice(MICROMETERS)
        length = rng.choice(_whole_lengths(spec))
        answer = q07.solve(spec.stage, spec.microns, spec.ocular, length)
        whole = spec.stage * spec.microns
        values = {"counts_ocular_as_microns": length, "uses_the_stage_division": length * spec.microns,
                  "measures_the_whole_scale": whole, "measures_the_rest_of_the_scale": whole - answer}
        if length * spec.stage % spec.ocular == 0:
            values["counts_stage_as_microns"] = length * spec.stage // spec.ocular
        if length * spec.ocular % spec.stage == 0:
            values["turns_the_ratio_over"] = length * spec.ocular // spec.stage
        names = {value: name for name, value in values.items() if value != answer}
        below, above = [v for v in names if v < answer], [v for v in names if v > answer]
        # The answer's place among the four numbers varies, so its size gives nothing away.
        under = rng.randint(max(0, 3 - len(above)), min(3, len(below)))
        kept = [(names[v], f"{v} µm") for v in rng.sample(below, under) + rng.sample(above, 3 - under)]
        return _question(
            7, f"ภาพแสดงการเทียบสเกลของ stage micrometer กับ ocular micrometer เซลล์หนึ่งยาว {length} ช่อง"
               "ของ ocular micrometer เซลล์นี้ยาวจริงเท่าใด",
            f"{answer} µm", kept,
            "หาก่อนว่า 1 ช่องของ ocular micrometer ยาวกี่ไมโครเมตร จากช่วงที่สเกลทั้งสองตรงกันพอดี",
            "กล้องจุลทรรศน์",
            (spec.asset_id, f"ภาพสเกล stage micrometer {spec.stage} ช่อง ตรงกับ ocular micrometer {spec.ocular} ช่อง "
                            f"หนึ่งช่องของ stage micrometer ยาว {spec.microns} ไมโครเมตร"))


SCOPE_STEMS = {
    "pollen surface": "ภาพใดได้จากกล้องจุลทรรศน์อิเล็กตรอนแบบส่องกราด (SEM)",
    "live cell": "ภาพใดได้จากกล้องจุลทรรศน์แบบใช้แสงเชิงประกอบ (compound microscope)",
    "whole insect": "ภาพใดได้จากกล้องจุลทรรศน์แบบใช้แสงสเตอริโอ (stereo microscope)",
    "inside an organelle": "ภาพใดได้จากกล้องจุลทรรศน์อิเล็กตรอนแบบส่องผ่าน (TEM)",
}


@question_type("biology.posn2569_q08", display_name={"th": "การเลือกใช้กล้องจุลทรรศน์"},
               level=LEVEL, subject=SUBJECT, topic="กล้องจุลทรรศน์")
class MicroscopeImages(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SCOPE_PANELS), rng.choice(tuple(SCOPE_STEMS))
        return _panel(
            8, SCOPE_STEMS[case], spec, q08.solve(case=case, parts=spec.parts),
            "ถามสองข้อ ภาพมีสีจริงหรือเป็นขาวดำ และเห็นพื้นผิวภายนอกหรือเห็นภายในที่แสงหรืออิเล็กตรอนผ่าน",
            "กล้องจุลทรรศน์", "ภาพจากกล้องจุลทรรศน์สี่ชนิด A ถึง D")


SKELETON_STEMS = {
    "colchicine": "colchicine ยับยั้งการรวมตัวของ tubulin กิจกรรมในภาพใดจะหยุดลงโดยตรงเมื่อเซลล์ได้รับสารนี้",
    "actin with myosin": "กิจกรรมในภาพใดเกิดจาก actin ทำงานร่วมกับ myosin จนเซลล์คอดเข้าหากัน",
    "actin core": "ภาพใดแสดง actin ที่เป็นแกนค้ำส่วนยื่นของเยื่อหุ้มเซลล์ เพื่อเพิ่มพื้นที่ผิวในการดูดซึม",
    "keratin": "ภาพใดแสดงเส้นใย keratin ที่ช่วยยึดเซลล์บุผิวกับ basal lamina",
}


@question_type("biology.posn2569_q09", display_name={"th": "หน้าที่ของไซโทสเกเลตัน"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของเซลล์")
class CytoskeletonJobs(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SKELETON_PANELS), rng.choice(tuple(SKELETON_STEMS))
        return _panel(
            9, SKELETON_STEMS[case], spec, q09.solve(case=case, parts=spec.parts),
            "นึกว่าโครงสร้างในแต่ละภาพสร้างจาก microtubule, microfilament หรือ intermediate filament",
            "โครงสร้างของเซลล์", "ภาพเซลล์สี่ภาพ A ถึง D แสดงงานของไซโทสเกเลตัน")


EGG_STEMS = {
    "ovulated": "ภาพใดแสดงเซลล์ของมนุษย์ที่ตกจากรังไข่เข้าสู่ท่อนำไข่ก่อนการปฏิสนธิ",
    "before birth": "ภาพใดแสดงระยะที่เซลล์ไข่ของมนุษย์หยุดพักอยู่ตั้งแต่ก่อนเกิดจนถึงวัยเจริญพันธุ์",
    "first division": "ภาพใดแสดงเซลล์ไข่ของมนุษย์ที่กำลังจะแยก homologous chromosome ออกจากกัน",
    "just fertilised": "ภาพใดแสดงเซลล์ไข่ของมนุษย์หลังอสุจิเข้าผสม แต่นิวเคลียสทั้งสองยังไม่รวมกัน",
}


@question_type("biology.posn2569_q10", display_name={"th": "ระยะของเซลล์ไข่มนุษย์"},
               level=LEVEL, subject=SUBJECT, topic="การแบ่งเซลล์แบบไมโอซิส")
class EggCellStages(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EGG_PANELS), rng.choice(tuple(EGG_STEMS))
        return _panel(
            10, EGG_STEMS[case], spec, q10.solve(case=case, parts=spec.parts),
            "ดูจำนวน polar body และดูว่า homologous chromosome ยังเข้าคู่กันอยู่หรือไม่",
            "การแบ่งเซลล์แบบไมโอซิส", "ภาพเซลล์ไข่ของมนุษย์สี่ระยะ A ถึง D")
