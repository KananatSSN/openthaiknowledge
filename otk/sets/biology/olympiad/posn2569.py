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
from otk.sets._support.division_diagrams import (
    BLOCK_PANELS, EXCHANGE_PANELS, GAMETE_PANELS, MASS_GRAPHS, STAGE_PANELS,
)
from otk.sets._support.pathway_diagrams import (
    CROSSING_PLATES, FERMENT_PLATES, KREBS_PLATES, ROUTE_PLATES, TRACER_PLATES,
)
from otk.sets._support.chromosome_diagrams import (
    ANAPHASE_PANELS, DNA_PLATES, FORK_PANELS, GENE_PLATES, MEIOSIS_PANELS, PLACE_PANELS,
)
from otk.sets._support.cross_diagrams import (
    FLY_PANELS, FRUIT_PANELS, GRID_PANELS, RATIO_PANELS,
)
from otk.sets._support.cloning_diagrams import (
    GEL_PLATES, MAP_PANELS, PCR_CARDS, PLASMID_PLATES,
)
from otk.sets._support.population_diagrams import (
    BARRIER_PANELS, COUPLE_PANELS, FLOCKS, GENOTYPE_PANELS, LIMB_PANELS, PET_PANELS,
)
from otk.sets._support.botany_diagrams import (
    MERISTEM_PLATES, ORIGIN_PANELS, POLLEN_PLATES, SAC_PANELS, SIDE_ROOT_PLATES,
)
from otk.sets._support.wood_diagrams import (
    CELL_PANELS, LEAF_CELL_PLATES, RING_PLATES, SECONDARY_PLATES, STEM_PANELS,
)
from otk.sets._support.chloroplast_diagrams import (
    CALVIN_PLATES, LEAF_PLATES, MEMBRANE_PLATES, MUTANT_PANELS, NADPH_GRAPHS,
)
from otk.sets._support.growth_diagrams import (
    CULTURE_PANELS, DROUGHT_GRAPHS, FLOW_MODEL_PLATES, HORMONE_TEST_PANELS, ROOT_PATH_PLATES,
)
from otk.sets._support.breath_diagrams import (
    BIRD_PLATES, BREATHING_PANELS, GILL_PANELS, PH_GRAPHS, SYSTEM_PANELS,
)
from otk.sets._support.digestion_diagrams import (
    GASTRIN_PANELS, GUT_PANELS, INTESTINE_PLATES, JUICE_PANELS, PROTEASE_PLATES,
)
from otk.sets._support.circuit_diagrams import (
    CIRCUIT_PANELS, FLOW_PANELS, LYMPH_PLATES, VOLUME_PANELS,
)
from otk.sets._support.defence_diagrams import (
    ANTIBODY_GRAPHS, IMMUNE_PANELS, SKIN_PLATES,
)
from otk.sets._support.kidney_diagrams import (
    DUCT_PLATES, FLUID_PANELS, HANDLING_PANELS,
)
from otk.sets._support.action_diagrams import (
    AXIS_PANELS, BRIDGE_PANELS, GUT_MOVE_PANELS, SWIMMER_PANELS, THYROID_PLATES,
)
from otk.sets._support.sense_diagrams import (
    HEARING_PLATES, INSECT_PLATES, REFLEX_PLATES, RETINA_PLATES, TREE_PLATES,
)
from otk.sets._support.brood_diagrams import (
    CLAM_CHARTS, CUCKOO_PANELS, FERTILISING_PANELS, FLY_CELL_PANELS, GASTRULA_PANELS,
)
from otk.sets._support.endocrine_diagrams import (
    CALCIUM_PLATES, CYCLE_GRAPHS, EGG_LINE_PANELS, RECEPTOR_PANELS, TESTIS_PANELS,
)
from otk.sets._support.lineage_diagrams import (
    BIRTH_PANELS, BODY_PANELS, CYCAD_PLATES, SEED_PANELS, VERTEBRATE_PANELS,
)
from otk.sets._support.thallus_diagrams import (
    ALGA_PANELS, LIVERWORT_PLATES, PARTNER_PANELS, PROTIST_LIGHT_PANELS, ROT_PANELS,
)
from otk.sets._support.census_diagrams import (
    FRAME_PANELS, ORCHARD_GRAPHS, PARTNERSHIP_PANELS, SURVIVAL_GRAPHS, YEAST_GRAPHS,
)
from otk.sets._support.habitat_diagrams import (
    BIOME_PANELS, FIRE_PANELS, FOREST_PANELS, SPACING_PANELS, WETLAND_PLATES,
)
from otk.sheets.posn2569_biology import (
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
    q101, q102, q103, q104, q105, q106, q107, q108, q109, q110,
    q111, q112, q113, q114, q115, q116, q117, q118, q119, q120,
)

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
    "half": "เซลล์ทั้งสี่มีขนาดเท่ากันและเก็บกลูโคสไว้ 48 หน่วยเท่ากัน แรงดันออสโมติกจากสารที่เก็บในภาพใด เป็นครึ่งหนึ่งของเซลล์ที่เก็บเป็นกลูโคสอิสระ",
    "sixth": "เซลล์ทั้งสี่มีขนาดเท่ากันและเก็บกลูโคสไว้ 48 หน่วยเท่ากัน แรงดันออสโมติกจากสารที่เก็บในภาพใด เป็นหนึ่งในหกของเซลล์ที่เก็บเป็นกลูโคสอิสระ",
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
    "one change, no work": "ภาพแสดงลำดับกรดแอมิโน และโปรตีนที่พับแล้วของสายพันธุ์กลาย สีแดงคือกรดแอมิโนที่ถูกเปลี่ยน สีส้มคือสารตั้งต้น ภาพใดเปลี่ยนกรดแอมิโนเพียงหน่วยเดียว แล้วทำให้โปรตีนเสียหน้าที่",
    "one change, still works": "ภาพแสดงลำดับกรดแอมิโน และโปรตีนที่พับแล้วของสายพันธุ์กลาย สีแดงคือกรดแอมิโนที่ถูกเปลี่ยน สีส้มคือสารตั้งต้น ภาพใดเปลี่ยนกรดแอมิโนหนึ่งหน่วยแต่โปรตีนยังทำงานได้",
    "early stop": "ภาพแสดงลำดับกรดแอมิโน และโปรตีนที่พับแล้วของสายพันธุ์กลาย สีแดงคือกรดแอมิโนที่ถูกเปลี่ยน สีส้มคือสารตั้งต้น ภาพใดเกิดจากการกลายที่ทำให้มีรหัสหยุดก่อนกำหนด",
    "silent": "ภาพแสดงลำดับกรดแอมิโน และโปรตีนที่พับแล้วของสายพันธุ์กลาย สีแดงคือกรดแอมิโนที่ถูกเปลี่ยน สีส้มคือสารตั้งต้น ภาพใดเกิดจากการเปลี่ยนเบสที่ยังได้กรดแอมิโนตัวเดิม",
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
    "stronger": "ภาพซ้ายคือเซลล์พืชที่เห็นด้วยเลนส์ใกล้วัตถุ 10× ถ้าเปลี่ยนเป็นเลนส์กำลังขยายสูงขึ้น โดยไม่ปรับแสงหรือไดอะแฟรม จะเห็นดังภาพใด",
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
    "ovulated": "ภาพใดแสดงเซลล์ของมนุษย์ที่ตกจากรังไข่เข้าสู่ท่อนำไข่ ก่อนการปฏิสนธิ",
    "before birth": "ภาพใดแสดงระยะที่เซลล์ไข่ของมนุษย์หยุดพักอยู่ ตั้งแต่ก่อนเกิดจนถึงวัยเจริญพันธุ์",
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


def _numbered(number, stem, spec, answer, hint, topic, alt):
    """A question whose choices are the four numbers on a plate."""
    return _question(
        number, stem, f"หมายเลข {answer}",
        [(f"picks_{part}", f"หมายเลข {i + 1}")
         for i, part in enumerate(spec.parts) if i + 1 != answer],
        hint, topic, (spec.asset_id, alt))


ROUTE_STEMS = {
    "finished and packed": "โปรตีนที่จะส่งออกนอกเซลล์ถูกตัดแต่งสายคาร์โบไฮเดรต คัดแยก และบรรจุลงเวสิเคิลที่หมายเลขใด",
    "membrane protein": "โปรตีนที่จะไปอยู่บนเยื่อหุ้มเซลล์ ส่วนใหญ่ถูกสังเคราะห์ที่หมายเลขใด",
    "mitochondrial protein": "โปรตีนส่วนใหญ่ในไมโทคอนเดรีย มียีนอยู่ในนิวเคลียสของเซลล์ โปรตีนเหล่านี้ถูกสังเคราะห์ที่หมายเลขใด",
    "breaks proteins down": "โปรตีนที่เซลล์นำเข้ามาโดย endocytosis ส่วนใหญ่ถูกย่อยที่หมายเลขใด",
}


@question_type("biology.posn2569_q11", display_name={"th": "เส้นทางของโปรตีนที่สร้างใหม่"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์โปรตีน")
class ProteinRoute(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ROUTE_PLATES), rng.choice(tuple(ROUTE_STEMS))
        return _numbered(
            11, ROUTE_STEMS[case], spec, q11.solve(case=case, parts=spec.parts),
            "โปรตีนที่ส่งออกหรืออยู่บนเยื่อหุ้มเดินทางผ่านถุงของเยื่อหุ้ม ส่วนโปรตีนของไมโทคอนเดรียไม่ผ่านทางนี้",
            "การสังเคราะห์โปรตีน", "ภาพเซลล์ มีเส้นทางของโปรตีนและโครงสร้างหมายเลข 1 ถึง 4")


CROSSING_STEMS = {
    "fastest water": "น้ำผ่านเยื่อหุ้มเซลล์ได้เร็วที่สุดทางหมายเลขใด",
    "water without protein": "น้ำผ่านเยื่อหุ้มเซลล์ด้วย simple diffusion โดยไม่ใช้โปรตีนทางหมายเลขใด",
    "carrier": "หมายเลขใดเป็น facilitated diffusion ที่โปรตีนจับกับสารแล้วเปลี่ยนรูปร่าง",
    "active": "หมายเลขใดลำเลียงสารจากที่ความเข้มข้นต่ำ ไปยังที่ความเข้มข้นสูง",
}


@question_type("biology.posn2569_q12", display_name={"th": "ทางผ่านเยื่อหุ้มเซลล์ของน้ำ"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงสารผ่านเซลล์")
class WaterCrossing(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CROSSING_PLATES), rng.choice(tuple(CROSSING_STEMS))
        return _numbered(
            12, CROSSING_STEMS[case], spec, q12.solve(case=case, parts=spec.parts),
            "ดูว่ามีโปรตีนช่วยหรือไม่ โปรตีนเป็นช่องหรือเป็นตัวพา และต้องใช้พลังงานหรือไม่",
            "การลำเลียงสารผ่านเซลล์", "ภาพเยื่อหุ้มเซลล์ มีทางลำเลียงสารสี่แบบ หมายเลข 1 ถึง 4")


BLOCK_STEMS = {
    "fastest": "เซลล์จำลองทุกภาพสร้างจากลูกบาศก์ขนาดเท่ากัน 8 ก้อน ภาพใดรับสารด้วย simple diffusion ได้เร็วที่สุดเมื่อเทียบต่อปริมาตร",
    "slowest": "เซลล์จำลองทุกภาพสร้างจากลูกบาศก์ขนาดเท่ากัน 8 ก้อน ภาพใดรับสารด้วย simple diffusion ได้ช้าที่สุดเมื่อเทียบต่อปริมาตร",
    3.5: "เซลล์จำลองทุกภาพสร้างจากลูกบาศก์ยาวด้านละ 1 µm จำนวน 8 ก้อน ภาพใดมีพื้นที่ผิวต่อปริมาตรเท่ากับ 3.5 ต่อ µm",
    4.25: "เซลล์จำลองทุกภาพสร้างจากลูกบาศก์ยาวด้านละ 1 µm จำนวน 8 ก้อน ภาพใดมีพื้นที่ผิวต่อปริมาตรเท่ากับ 4.25 ต่อ µm",
}


@question_type("biology.posn2569_q13", display_name={"th": "พื้นที่ผิวต่อปริมาตรกับการแพร่"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงสารผ่านเซลล์")
class BlockCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BLOCK_PANELS), rng.choice(tuple(BLOCK_STEMS))
        return _panel(
            13, BLOCK_STEMS[case], spec, q13.solve(case=case, parts=spec.parts),
            "ปริมาตรเท่ากันทุกภาพ จึงนับเฉพาะหน้าของลูกบาศก์ที่สัมผัสกับภายนอก",
            "การลำเลียงสารผ่านเซลล์", "ภาพเซลล์จำลองสี่แบบ A ถึง D แต่ละแบบมีลูกบาศก์ 8 ก้อน")


MASS_STEMS = {
    "both gain": "แช่ในสารละลายซูโครสเข้มข้นเท่าใด เนื้อเยื่อทั้งสองจึงมีมวลเพิ่มขึ้น",
    "opposite": "แช่ในสารละลายซูโครสเข้มข้นเท่าใด เนื้อเยื่อหนึ่งจึงมีมวลเพิ่มขึ้นแต่อีกเนื้อเยื่อหนึ่งมีมวลลดลง",
    "both lose": "แช่ในสารละลายซูโครสเข้มข้นเท่าใด เนื้อเยื่อทั้งสองจึงเสียน้ำและมีมวลลดลง",
    "unchanged": "แช่ในสารละลายซูโครสเข้มข้นเท่าใด เนื้อเยื่อหนึ่งจึงมีมวลคงเดิมแต่อีกเนื้อเยื่อหนึ่งมีมวลลดลง",
}


@question_type("biology.posn2569_q14", display_name={"th": "มวลของเนื้อเยื่อพืชในสารละลายซูโครส"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงสารผ่านเซลล์")
class TissueMass(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MASS_GRAPHS), rng.choice(tuple(MASS_STEMS))
        low, high = sorted(2 * line.index(0) for line in (spec.a, spec.b))
        options = {"both_gain": rng.randrange(0, low, 2), "opposite": rng.randrange(low + 2, high, 2),
                   "unchanged": high, "both_lose": rng.randrange(high + 2, 21, 2)}
        answer = q14.solve(case, spec.a, spec.b, tuple(options.values()))
        return _question(
            14, "กราฟแสดงการเปลี่ยนแปลงมวลของเนื้อเยื่อพืช A และ B หลังแช่ในสารละลายซูโครส 24 ชั่วโมง " + MASS_STEMS[case],
            f"{answer}%", [(f"picks_{name}", f"{value}%") for name, value in options.items() if value != answer],
            "ที่เส้น 0 น้ำเข้าและออกเท่ากัน เหนือเส้นนี้เนื้อเยื่อได้น้ำ ใต้เส้นนี้เสียน้ำ อ่านทั้งสองเส้นที่ความเข้มข้นเดียวกัน",
            "การลำเลียงสารผ่านเซลล์",
            (spec.asset_id, "กราฟการเปลี่ยนแปลงมวลร้อยละของเนื้อเยื่อ A และ B ที่ซูโครส 0 ถึง 20 เปอร์เซ็นต์"))


KREBS_STEMS = {
    "in the cycle": "ทรงกลมแทนอะตอมคาร์บอน สารหมายเลขใดอยู่ในวัฏจักรเครบส์และเป็นสารตั้งต้นของ oxidative decarboxylation",
    "before the cycle": "ทรงกลมแทนอะตอมคาร์บอน สารหมายเลขใดเกิด oxidative decarboxylation ก่อนเข้าวัฏจักรเครบส์",
    "takes acetyl CoA": "ทรงกลมแทนอะตอมคาร์บอน สารหมายเลขใดรวมกับ acetyl CoA แล้วได้กรดซิตริก",
    "gives FADH2": "ทรงกลมแทนอะตอมคาร์บอน สารหมายเลขใดถูกออกซิไดซ์แล้วส่งอิเล็กตรอนให้ FAD",
}


@question_type("biology.posn2569_q15", display_name={"th": "กรดในวัฏจักรเครบส์"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class KrebsAcids(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(KREBS_PLATES), rng.choice(tuple(KREBS_STEMS))
        return _numbered(
            15, KREBS_STEMS[case], spec, q15.solve(case=case, parts=spec.parts),
            "นับอะตอมคาร์บอนก่อนและหลังแต่ละขั้น ถ้าหายไปหนึ่งอะตอมแสดงว่าปล่อย CO₂",
            "การหายใจระดับเซลล์", "แผนภาพวัฏจักรเครบส์ แสดงจำนวนคาร์บอนของกรดแต่ละชนิด มีหมายเลข 1 ถึง 4")


TRACER_STEMS = {
    "18O in O2": "ให้เซลล์หายใจด้วย O₂ ที่ติดฉลาก ¹⁸O จะพบ ¹⁸O ในสารที่ตำแหน่งหมายเลขใดเป็นแห่งแรก",
    "14C breathed out": "ให้เซลล์ใช้กลูโคสที่ติดฉลาก ¹⁴C คาร์บอนนี้ออกจากไมโทคอนเดรีย ไปกับลมหายใจออกในรูปสารหมายเลขใด",
    "32P in phosphate": "เติมหมู่ฟอสเฟต (Pi) ที่ติดฉลาก ³²P ลงในไมโทคอนเดรีย จะพบ ³²P ในผลิตภัณฑ์หมายเลขใด",
    "14C in a fatty acid": "ให้เซลล์ใช้กรดไขมันที่ติดฉลาก ¹⁴C สารหมายเลขใดนำ ¹⁴C เข้าสู่วัฏจักรเครบส์",
}


@question_type("biology.posn2569_q16", display_name={"th": "การติดตามอะตอมในการหายใจ"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class TracerEnds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TRACER_PLATES), rng.choice(tuple(TRACER_STEMS))
        return _numbered(
            16, TRACER_STEMS[case], spec, q16.solve(case=case, parts=spec.parts),
            "ถามว่าอะตอมนั้นเข้าร่วมปฏิกิริยาที่จุดใด แล้วสารที่เกิดขึ้น ณ จุดนั้นคืออะไร",
            "การหายใจระดับเซลล์", "ภาพไมโทคอนเดรียแสดงวัฏจักรเครบส์และการถ่ายทอดอิเล็กตรอน มีหมายเลข 1 ถึง 4")


FERMENT_STEMS = {
    "kept going": "เมื่อไม่มีออกซิเจน การหมักช่วยให้กระบวนการหมายเลขใดสร้าง ATP ต่อไปได้",
    "remakes NAD": "ขั้นหมายเลขใดเปลี่ยน NADH กลับเป็น NAD⁺ โดยไม่ใช้ออกซิเจน",
    "stops first": "เมื่อขาดออกซิเจน กระบวนการหมายเลขใดหยุดเป็นลำดับแรก",
    "makes acetyl CoA": "ขั้นหมายเลขใดปล่อย CO₂ และได้สารที่นำหมู่ 2 คาร์บอนเข้าสู่วัฏจักรเครบส์",
}


@question_type("biology.posn2569_q17", display_name={"th": "บทบาทของการหมัก"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class FermentationMap(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FERMENT_PLATES), rng.choice(tuple(FERMENT_STEMS))
        return _numbered(
            17, FERMENT_STEMS[case], spec, q17.solve(case=case, parts=spec.parts),
            "ไล่ดูว่าขั้นใดใช้ NAD⁺ ขั้นใดสร้าง NAD⁺ และขั้นใดต้องมีออกซิเจน",
            "การหายใจระดับเซลล์", "แผนภาพจากกลูโคสถึงไพรูเวต การหมัก และไมโทคอนเดรีย มีหมายเลข 1 ถึง 4")


STAGE_STEMS = {
    "92 in all": "ภาพแสดงเซลล์สัตว์ที่มี 2n = 4 ถ้าเป็นเซลล์ของมนุษย์ ระยะในภาพใดจะมีโครโมโซมในเซลล์ 92 แท่ง",
    "one row of doubles": "ภาพแสดงเซลล์สัตว์ที่มี 2n = 4 ถ้าเป็นเซลล์ของมนุษย์ ระยะในภาพใดจะมีโครโมโซม 46 แท่งเรียงเป็นแถวเดียวกลางเซลล์ แต่ละแท่งมีสองโครมาทิด",
    "partners part": "ภาพแสดงเซลล์สัตว์ที่มี 2n = 4 ระยะในภาพใดที่ homologous chromosome แยกจากกัน โดยแต่ละแท่งยังมีสองโครมาทิด",
    "46 single": "ภาพแสดงเซลล์สัตว์ที่มี 2n = 4 ถ้าเป็นเซลล์ของมนุษย์ ระยะในภาพใดจะมีโครโมโซม 46 แท่ง แต่ละแท่งมีโครมาทิดเดียว",
}


@question_type("biology.posn2569_q18", display_name={"th": "จำนวนโครโมโซมในระยะแบ่งเซลล์"},
               level=LEVEL, subject=SUBJECT, topic="การแบ่งเซลล์")
class DivisionCounts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STAGE_PANELS), rng.choice(tuple(STAGE_STEMS))
        return _panel(
            18, STAGE_STEMS[case], spec, q18.solve(case=case, parts=spec.parts),
            "นับจำนวนเซนโทรเมียร์ทั้งเซลล์ และดูว่าแต่ละแท่งมีหนึ่งหรือสองโครมาทิด",
            "การแบ่งเซลล์", "ภาพเซลล์ที่กำลังแบ่งสี่ระยะ A ถึง D")


EXCHANGE_STEMS = {
    "crossing over": "ตัวเลขบอกคู่ของโครโมโซม ภาพใดแสดง crossing over ที่เกิดตามปกติใน prophase I",
    "nothing new": "ตัวเลขบอกคู่ของโครโมโซม ภาพใดมีการแลกเปลี่ยนชิ้นส่วน แต่ไม่ทำให้เกิดการรวมกันใหม่ของแอลลีล",
    "translocation": "ตัวเลขบอกคู่ของโครโมโซม ภาพใดแสดง translocation ซึ่งเป็นความผิดปกติของโครโมโซม",
    "before": "ตัวเลขบอกคู่ของโครโมโซม ภาพใดแสดง homologous chromosome ที่ยังไม่มีการแลกเปลี่ยนชิ้นส่วน",
}


@question_type("biology.posn2569_q19", display_name={"th": "การแลกเปลี่ยนชิ้นส่วนของโครโมโซม"},
               level=LEVEL, subject=SUBJECT, topic="การแบ่งเซลล์แบบไมโอซิส")
class CrossingOver(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EXCHANGE_PANELS), rng.choice(tuple(EXCHANGE_STEMS))
        return _panel(
            19, EXCHANGE_STEMS[case], spec, q19.solve(case=case, parts=spec.parts),
            "ดูว่าลูกศรเชื่อมโครมาทิดของแท่งเดียวกันหรือต่างแท่ง และสองแท่งนั้นเป็นคู่เดียวกันหรือไม่",
            "การแบ่งเซลล์แบบไมโอซิส", "ภาพโครโมโซมสี่แบบ A ถึง D ลูกศรแสดงแขนที่แลกเปลี่ยนกัน")


GAMETE_STEMS = {
    "XXY from the mother": "ภาพแสดงโครโมโซมเพศในเซลล์ไข่และอสุจิ การปฏิสนธิในภาพใดให้ลูกที่มีกลุ่มอาการ Klinefelter จากความผิดพลาดในการสร้างเซลล์ไข่ของแม่",
    "XXY from the father": "ภาพแสดงโครโมโซมเพศในเซลล์ไข่และอสุจิ การปฏิสนธิในภาพใดให้ลูกที่มีกลุ่มอาการ Klinefelter จากความผิดพลาดในการสร้างอสุจิของพ่อ",
    "XYY": "ภาพแสดงโครโมโซมเพศในเซลล์ไข่และอสุจิ การปฏิสนธิในภาพใดให้ลูกที่มีกลุ่มอาการ Jacob (47,XYY)",
    "X0": "ภาพแสดงโครโมโซมเพศในเซลล์ไข่และอสุจิ การปฏิสนธิในภาพใดให้ลูกที่มีกลุ่มอาการ Turner (45,X)",
}


@question_type("biology.posn2569_q20", display_name={"th": "การไม่แยกของโครโมโซมเพศ"},
               level=LEVEL, subject=SUBJECT, topic="ความผิดปกติของโครโมโซม")
class SexGametes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GAMETE_PANELS), rng.choice(tuple(GAMETE_STEMS))
        return _panel(
            20, GAMETE_STEMS[case], spec, q20.solve(case=case, parts=spec.parts),
            "รวมโครโมโซมเพศของไข่กับอสุจิในแต่ละภาพ แล้วดูว่าเซลล์สืบพันธุ์ของใครมีจำนวนผิดไป",
            "ความผิดปกติของโครโมโซม", "ภาพเซลล์ไข่และอสุจิสี่คู่ A ถึง D พร้อมโครโมโซมเพศ")


FAULT_STEMS = {
    "meiosis I": "ภาพแสดงแกมีตสี่เซลล์ จากการแบ่งเซลล์แบบไมโอซิสของสิ่งมีชีวิตที่มี 2n = 6 ภาพใดเกิดจาก nondisjunction ของโครโมโซมหนึ่งคู่ในไมโอซิส I",
    "meiosis II": "ภาพแสดงแกมีตสี่เซลล์ จากการแบ่งเซลล์แบบไมโอซิสของสิ่งมีชีวิตที่มี 2n = 6 ภาพใดเกิดจาก nondisjunction ของโครโมโซมหนึ่งแท่งในไมโอซิส II ของเซลล์เพียงเซลล์เดียว",
    "two pairs": "ภาพแสดงแกมีตสี่เซลล์ จากการแบ่งเซลล์แบบไมโอซิสของสิ่งมีชีวิตที่มี 2n = 6 ภาพใดเกิดจาก nondisjunction ของโครโมโซมสองคู่ในไมโอซิส I",
    "no fault": "ภาพแสดงแกมีตสี่เซลล์ จากการแบ่งเซลล์แบบไมโอซิสของสิ่งมีชีวิตที่มี 2n = 6 ภาพใดเกิดจากการแบ่งเซลล์ ที่โครโมโซมแยกจากกันตามปกติ",
}


@question_type("biology.posn2569_q21", display_name={"th": "แกมีตเมื่อโครโมโซมไม่แยกจากกัน"},
               level=LEVEL, subject=SUBJECT, topic="ความผิดปกติของโครโมโซม")
class MeiosisFaults(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MEIOSIS_PANELS), rng.choice(tuple(FAULT_STEMS))
        return _panel(
            21, FAULT_STEMS[case], spec, q21.solve(case=case, parts=spec.parts),
            "นับโครโมโซมในแต่ละแกมีต แล้วไล่ย้อนว่าความผิดพลาดเกิดก่อนหรือหลังเซลล์แบ่งเป็นสองเซลล์",
            "ความผิดปกติของโครโมโซม", "ภาพแผนผังไมโอซิสสี่แบบ A ถึง D แสดงโครโมโซมในแกมีตสี่เซลล์")


LINK_STEMS = {
    "independent": "พืชต้นหนึ่งมีจีโนไทป์ AaBb ตำแหน่งยีนบนโครโมโซมในภาพใด ทำให้แอลลีลของยีนทั้งสองรวมกลุ่มอย่างอิสระ เพราะอยู่บนโครโมโซมต่างคู่กัน",
    "mostly AB and ab": "พืชต้นหนึ่งมีจีโนไทป์ AaBb ตำแหน่งยีนบนโครโมโซมในภาพใดทำให้ได้แกมีต AB และ ab เกือบทั้งหมด",
    "mostly Ab and aB": "พืชต้นหนึ่งมีจีโนไทป์ AaBb ตำแหน่งยีนบนโครโมโซมในภาพใดทำให้ได้แกมีต Ab และ aB เกือบทั้งหมด",
    "linked, most crossing over": "พืชต้นหนึ่งมีจีโนไทป์ AaBb ตำแหน่งยีนบนโครโมโซมในภาพใด มียีนทั้งสองอยู่บนโครโมโซมคู่เดียวกัน และเกิด crossing over ระหว่างยีนได้บ่อยที่สุด",
}


@question_type("biology.posn2569_q22", display_name={"th": "ตำแหน่งยีนกับชนิดของแกมีต"},
               level=LEVEL, subject=SUBJECT, topic="ลิงเกจและการรวมกลุ่มอย่างอิสระ")
class LinkedGenes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PLACE_PANELS), rng.choice(tuple(LINK_STEMS))
        return _panel(
            22, LINK_STEMS[case], spec, q22.solve(case=case, parts=spec.parts),
            "ดูว่ายีนอยู่บนโครโมโซมคู่เดียวกันหรือไม่ แอลลีลใดอยู่แท่งเดียวกัน และอยู่ห่างกันเท่าใด",
            "ลิงเกจและการรวมกลุ่มอย่างอิสระ", "ภาพโครโมโซมสี่แบบ A ถึง D แสดงตำแหน่งแอลลีล A a B b")


ANAPHASE_STEMS = {
    "lost centromere": "ภาพแสดงแอนาเฟสของไมโทซิส เซลล์ใดเกิดขึ้นเมื่อโครโมโซมสีแดงสูญเสียเซนโทรเมียร์",
    "two centromeres": "ภาพแสดงแอนาเฟสของไมโทซิส เซลล์ใดเกิดขึ้นเมื่อโครมาทิด สีแดงแต่ละเส้นมีเซนโทรเมียร์สองแห่ง และถูกดึงไปคนละขั้ว",
    "sisters did not part": "ภาพแสดงแอนาเฟสของไมโทซิส เซลล์ใดจะให้เซลล์ลูกที่มีโครโมโซมเกินมาหนึ่งแท่ง และขาดไปหนึ่งแท่ง",
    "as usual": "ภาพแสดงแอนาเฟสของไมโทซิส เซลล์ใดจะให้เซลล์ลูกสองเซลล์ ที่มีโครโมโซมครบเหมือนกัน",
}


@question_type("biology.posn2569_q23", display_name={"th": "เซนโทรเมียร์กับแอนาเฟส"},
               level=LEVEL, subject=SUBJECT, topic="การแบ่งเซลล์")
class AnaphaseFaults(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ANAPHASE_PANELS), rng.choice(tuple(ANAPHASE_STEMS))
        return _panel(
            23, ANAPHASE_STEMS[case], spec, q23.solve(case=case, parts=spec.parts),
            "เส้นใยสปินเดิลจับโครโมโซมที่เซนโทรเมียร์ ดูว่าเซนโทรเมียร์ของแท่งสีแดงไปอยู่ที่ใด",
            "การแบ่งเซลล์", "ภาพเซลล์ในแอนาเฟสสี่เซลล์ A ถึง D โครโมโซมสีแดงต่างกัน")


GENE_STEMS = {
    "no mRNA": "ยีนของแบคทีเรียมีจำนวน codon เท่าเดิม แต่ไม่พบทั้ง mRNA และโปรตีน นิวคลีโอไทด์น่าจะขาดหายไปที่หมายเลขใด",
    "mRNA, wrong start": "การแทนที่เบสที่หมายเลขใดทำให้ยังมี mRNA แต่ไรโบโซมเริ่มแปลรหัสที่ตำแหน่งเดิมไม่ได้",
    "reading frame shifts": "การเพิ่มนิวคลีโอไทด์ 1 ตัวที่หมายเลขใดทำให้กรดอะมิโนที่อยู่ถัดไป เปลี่ยนไปเกือบทั้งหมด",
    "protein too long": "การแทนที่เบสที่หมายเลขใด ทำให้ได้สายพอลิเพปไทด์ยาวกว่าปกติ",
}


@question_type("biology.posn2569_q24", display_name={"th": "ตำแหน่งมิวเทชันกับการแสดงออกของยีน"},
               level=LEVEL, subject=SUBJECT, topic="มิวเทชัน")
class GeneMap(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GENE_PLATES), rng.choice(tuple(GENE_STEMS))
        return _numbered(
            24, GENE_STEMS[case], spec, q24.solve(case=case, parts=spec.parts),
            "ไล่ทีละขั้นว่าความผิดปกติเกิดที่การถอดรหัส การเริ่มแปลรหัส หรือการหยุดแปลรหัส",
            "มิวเทชัน", "แผนภาพยีน mRNA และโปรตีน มีส่วนของยีนหมายเลข 1 ถึง 4")


DNA_FACTORS = {0.5: "half", 1: "same", 2: "double", 4: "four_times", 8: "eight_times"}


@question_type("biology.posn2569_q25", display_name={"th": "ปริมาณดีเอ็นเอในการสร้างอสุจิ"},
               level=LEVEL, subject=SUBJECT, topic="การแบ่งเซลล์แบบไมโอซิส")
class DnaAmounts(_Base):
    def build(self, rng, **params):
        spec, sperm = rng.choice(DNA_PLATES), rng.choice((4, 6, 8, 10, 12))
        # 4, 2 and 1 times the sperm's DNA are asked equally often.
        stage = rng.choice(("dividing", "primary", "secondary", "secondary", "sperm", "sperm"))
        answer = q25.solve(stage, sperm)
        factors = rng.choice(((0.5, 1, 2, 4), (1, 2, 4, 8)))
        return _question(
            25, "ภาพแสดงเซลล์ในการสร้างอสุจิของสัตว์ที่มี 2n = 4 ถ้าอสุจิมี DNA ในนิวเคลียส "
            f"{sperm} พิโกกรัม เซลล์หมายเลข {spec.parts.index(stage) + 1} มี DNA ในนิวเคลียสกี่พิโกกรัม",
            f"{answer} พิโกกรัม",
            [(f"picks_{DNA_FACTORS[k]}", f"{int(k * sperm)} พิโกกรัม") for k in factors if k * sperm != answer],
            "นับโครมาทิดทั้งหมดในเซลล์นั้น แล้วเทียบกับจำนวนโครมาทิดในอสุจิ",
            "การแบ่งเซลล์แบบไมโอซิส", (spec.asset_id, "ภาพเซลล์สี่ระยะในการสร้างอสุจิ หมายเลข 1 ถึง 4 แสดงโครโมโซม"))


STALL_STEMS = {
    "ligase": "ภาพแสดงการจำลอง DNA สีน้ำเงินคือสายแม่แบบ สีแดงคือสายใหม่ ภาพใดเกิดขึ้นเมื่อเซลล์ขาด DNA ligase",
    "primase": "ภาพแสดงการจำลอง DNA สีน้ำเงินคือสายแม่แบบ สีแดงคือสายใหม่ ภาพใดเกิดขึ้นเมื่อเซลล์ขาด primase ตั้งแต่เริ่มต้น",
    "helicase": "ภาพแสดงการจำลอง DNA สีน้ำเงินคือสายแม่แบบ สีแดงคือสายใหม่ ภาพใดเกิดขึ้นเมื่อเซลล์ขาด helicase ตั้งแต่เริ่มต้น",
    "all work": "ภาพแสดงการจำลอง DNA สีน้ำเงินคือสายแม่แบบ สีแดงคือสายใหม่ ภาพใดเกิดขึ้นเมื่อเอนไซม์ทุกชนิดทำงานได้ตามปกติ",
}


@question_type("biology.posn2569_q26", display_name={"th": "การจำลองดีเอ็นเอเมื่อขาดเอนไซม์"},
               level=LEVEL, subject=SUBJECT, topic="การจำลองดีเอ็นเอ")
class ForkFaults(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FORK_PANELS), rng.choice(tuple(STALL_STEMS))
        return _panel(
            26, STALL_STEMS[case], spec, q26.solve(case=case, parts=spec.parts),
            "ไล่ลำดับงาน คือแยกสายแม่แบบ สร้าง primer ต่อสายใหม่ แล้วเชื่อมชิ้นส่วนเข้าด้วยกัน",
            "การจำลองดีเอ็นเอ", "ภาพ replication fork สี่แบบ A ถึง D")


#: The genotype of the round red parent, asked by the offspring of its test cross.
FRUIT_STEMS = {genotype: "มะเขือเทศผลกลม (A) ข่มผลยาว (a) และผลสีแดง (B) ข่มผลสีเหลือง (b) "
               f"ผสมต้น {genotype} กับต้นผลยาวสีเหลือง ภาพใดแสดงสัดส่วนของรุ่นลูก"
               for genotype in ("AABB", "AaBB", "AABb", "AaBb")}


@question_type("biology.posn2569_q27", display_name={"th": "การผสมทดสอบสองลักษณะ"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class FruitTestCross(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FRUIT_PANELS), rng.choice(tuple(FRUIT_STEMS))
        return _panel(
            27, FRUIT_STEMS[case], spec, q27.solve(case=case, parts=spec.parts),
            "หาชนิดแกมีตของต้นที่นำมาทดสอบก่อน เพราะต้นผลยาวสีเหลืองให้แกมีต ab เท่านั้น",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ภาพผลมะเขือเทศรุ่นลูกสี่กลุ่ม A ถึง D กลุ่มละ 8 ผล")


GRID_STEMS = {
    "either is enough": "ผสม AaBb × AaBb ได้ลูก 16 ต้นตามสัดส่วนที่คาดไว้ ภาพใดถูกต้อง ถ้ามีแอลลีลเด่นของยีนใดยีนหนึ่งอย่างน้อยหนึ่งแอลลีล ก็ได้ดอกสีม่วง",
    "both are needed": "ผสม AaBb × AaBb ได้ลูก 16 ต้นตามสัดส่วนที่คาดไว้ ภาพใดถูกต้อง ถ้าต้องมีแอลลีลเด่นของยีนทั้งสองจึงได้ดอกสีม่วง นอกนั้นเป็นสีขาว",
    "aa is white": "ผสม AaBb × AaBb ได้ลูก 16 ต้นตามสัดส่วนที่คาดไว้ ภาพใดถูกต้อง ถ้า aa ได้ดอกสีขาวเสมอ ส่วน A_B_ ได้สีม่วง และ A_bb ได้สีชมพู",
    "A is purple": "ผสม AaBb × AaBb ได้ลูก 16 ต้นตามสัดส่วนที่คาดไว้ ภาพใดถูกต้อง ถ้า A_ ได้ดอกสีม่วงเสมอ ส่วน aaB_ ได้สีชมพู และ aabb ได้สีขาว",
}


@question_type("biology.posn2569_q28", display_name={"th": "ยีนสองคู่ควบคุมสีดอก"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class TwoGeneFlowers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GRID_PANELS), rng.choice(tuple(GRID_STEMS))
        return _panel(
            28, GRID_STEMS[case], spec, q28.solve(case=case, parts=spec.parts),
            "เริ่มจาก 9 A_B_ : 3 A_bb : 3 aaB_ : 1 aabb แล้วรวมกลุ่มที่มีสีเดียวกัน",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ภาพดอกไม้รุ่นลูกสี่กลุ่ม A ถึง D กลุ่มละ 16 ดอก")


RATIO_STEMS = {
    "incomplete, Aa x Aa": "แอลลีล A ให้ดอกสีแดง แอลลีล a ให้ดอกสีขาว ภาพใดแสดงสัดส่วนลูกของ Aa × Aa ในกรณีที่อัตราส่วนฟีโนไทป์เหมือนกับอัตราส่วนจีโนไทป์",
    "complete, Aa x Aa": "แอลลีล A ให้ดอกสีแดง แอลลีล a ให้ดอกสีขาว ภาพใดแสดงสัดส่วนลูกของ Aa × Aa เมื่อ A ข่ม a อย่างสมบูรณ์",
    "complete, Aa x aa": "แอลลีล A ให้ดอกสีแดง แอลลีล a ให้ดอกสีขาว ภาพใดแสดงสัดส่วนลูกของ Aa × aa เมื่อ A ข่ม a อย่างสมบูรณ์",
    "incomplete, Aa x AA": "แอลลีล A ให้ดอกสีแดง แอลลีล a ให้ดอกสีขาว ภาพใดแสดงสัดส่วนลูกของ Aa × AA เมื่อ A ข่ม a ไม่สมบูรณ์",
}


@question_type("biology.posn2569_q29", display_name={"th": "อัตราส่วนจีโนไทป์และฟีโนไทป์"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class FlowerRatios(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(RATIO_PANELS), rng.choice(tuple(RATIO_STEMS))
        return _panel(
            29, RATIO_STEMS[case], spec, q29.solve(case=case, parts=spec.parts),
            "เขียนจีโนไทป์ของลูกทั้งสี่แบบก่อน แล้วดูว่า Aa มีสีเหมือน AA หรือไม่",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ภาพดอกไม้รุ่นลูกสี่กลุ่ม A ถึง D กลุ่มละ 4 ดอก")


FLY_STEMS = {
    "curly x curly": "ในแมลงหวี่ แอลลีล Cy ทำให้ปีกโค้งและเป็นแอลลีลเด่น ตัวที่เป็น CyCy ตายตั้งแต่ระยะตัวอ่อน ภาพใดแสดงสัดส่วนลูกตัวเต็มวัยของพ่อและแม่ปีกโค้ง",
    "if CyCy lived": "ในแมลงหวี่ แอลลีล Cy ทำให้ปีกโค้งและเป็นแอลลีลเด่น ถ้าสมมติว่าตัวที่เป็น CyCy มีชีวิตรอดและมีปีกโค้ง ภาพใดแสดงสัดส่วนลูกตัวเต็มวัย ของพ่อและแม่ที่เป็นเฮเทอโรไซกัสทั้งคู่",
    "curly x straight": "ในแมลงหวี่ แอลลีล Cy ทำให้ปีกโค้งและเป็นแอลลีลเด่น ตัวที่เป็น CyCy ตายตั้งแต่ระยะตัวอ่อน ภาพใดแสดงสัดส่วนลูกตัวเต็มวัย ของพ่อปีกโค้งกับแม่ปีกปกติ",
    "straight x straight": "ในแมลงหวี่ แอลลีล Cy ทำให้ปีกโค้งและเป็นแอลลีลเด่น ตัวที่เป็น CyCy ตายตั้งแต่ระยะตัวอ่อน ภาพใดแสดงสัดส่วนลูกตัวเต็มวัยของพ่อและแม่ปีกปกติ",
}


@question_type("biology.posn2569_q30", display_name={"th": "แอลลีลที่ทำให้ตายเมื่อเป็นฮอมอไซกัส"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class CurlyFlies(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FLY_PANELS), rng.choice(tuple(FLY_STEMS))
        return _panel(
            30, FLY_STEMS[case], spec, q30.solve(case=case, parts=spec.parts),
            "แมลงหวี่ปีกโค้งตัวเต็มวัยต้องเป็นเฮเทอโรไซกัส เขียนลูกทั้งสี่แบบแล้วตัดแบบที่ตายออก",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ภาพแมลงหวี่ตัวเต็มวัยสี่กลุ่ม A ถึง D กลุ่มละ 12 ตัว มีทั้งปีกโค้งและปีกปกติ")


COUPLE_STEMS = {
    "carrier mother": "แอลลีล B′ ทำให้ศีรษะล้าน ชายล้านเมื่อมี B′ อย่างน้อยหนึ่งแอลลีล หญิงล้านเมื่อเป็น B′B′ พ่อแม่คู่ใดเมื่อมีลูกสาวศีรษะล้าน จึงบอกได้ว่าแม่เป็นเฮเทอโรไซกัส",
    "all sons, no daughter": "แอลลีล B′ ทำให้ศีรษะล้าน ชายล้านเมื่อมี B′ อย่างน้อยหนึ่งแอลลีล หญิงล้านเมื่อเป็น B′B′ พ่อแม่คู่ใดมีลูกชายศีรษะล้านทุกคน แต่ไม่มีลูกสาวศีรษะล้านเลย",
    "all sons, maybe daughters": "แอลลีล B′ ทำให้ศีรษะล้าน ชายล้านเมื่อมี B′ อย่างน้อยหนึ่งแอลลีล หญิงล้านเมื่อเป็น B′B′ พ่อแม่คู่ใดมีลูกชายศีรษะล้านทุกคน และมีลูกสาวศีรษะล้านได้",
    "sons may keep hair": "แอลลีล B′ ทำให้ศีรษะล้าน ชายล้านเมื่อมี B′ อย่างน้อยหนึ่งแอลลีล หญิงล้านเมื่อเป็น B′B′ พ่อแม่คู่ใดไม่มีลูกสาวศีรษะล้านเลย และมีลูกชายศีรษะไม่ล้านได้",
}


@question_type("biology.posn2569_q31", display_name={"th": "ศีรษะล้านกับจีโนไทป์ของพ่อแม่"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class BaldCouples(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(COUPLE_PANELS), rng.choice(tuple(COUPLE_STEMS))
        return _panel(
            31, COUPLE_STEMS[case], spec, q31.solve(case=case, parts=spec.parts),
            "เขียนจีโนไทป์ที่เป็นไปได้ของพ่อและแม่ก่อน แล้วดูว่าลูกได้ B′ จากใครบ้าง",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ภาพพ่อแม่สี่คู่ A ถึง D มีทั้งศีรษะล้านและไม่ล้าน")


@question_type("biology.posn2569_q32", display_name={"th": "ความยาวของผลิตภัณฑ์ PCR"},
               level=LEVEL, subject=SUBJECT, topic="เทคโนโลยีทางดีเอ็นเอ")
class PcrProduct(_Base):
    def build(self, rng, **params):
        spec = rng.choice(PCR_CARDS)
        answer = q32.solve(spec.sequence, spec.forward, spec.reverse)
        size = len(spec.reverse)
        # Where the strand reads like the reverse primer it cannot pair with it.
        trap = spec.sequence.index(spec.reverse) + size - spec.sequence.index(spec.forward)
        ends = rng.choice((("without_primers", answer - 2 * size), ("primers_twice", answer + 2 * size)))
        return _question(
            32, "ภาพแสดง DNA สายหนึ่งจากปลาย 5′ ไป 3′ ตัวเลขคือลำดับเบสตัวแรกของแถว ถ้าทำ PCR ด้วย forward primer "
            f"5′-{spec.forward}-3′ และ reverse primer 3′-{spec.reverse}-5′ จะได้ผลิตภัณฑ์ยาวกี่คู่เบส",
            f"{answer} bp", [("picks_same_letters", f"{trap} bp"), ("picks_one_short", f"{answer - 1} bp"),
                             (f"picks_{ends[0]}", f"{ends[1]} bp")],
            "reverse primer จับกับสายในภาพด้วยเบสคู่สม จึงต้องหาตำแหน่งที่มีเบสคู่สมกับ primer ไม่ใช่ตำแหน่งที่มีเบสเหมือนกัน",
            "เทคโนโลยีทางดีเอ็นเอ", (spec.asset_id, "ลำดับเบส 150 เบสของ DNA หนึ่งสาย แบ่งเป็นแถวละ 30 เบส"))


GEL_STEMS = {
    "largest share": "ตรวจ GMO ในตัวอย่างพืชด้วย PCR ยีน A พบในพืชทุกต้นและใช้บอกปริมาณ DNA ในตัวอย่าง ตัวอย่างหมายเลขใดมีสัดส่วน GMO มากที่สุด",
    "none": "ตรวจ GMO ในตัวอย่างพืชด้วย PCR ยีน A พบในพืชทุกต้นและใช้บอกปริมาณ DNA ในตัวอย่าง ตัวอย่างหมายเลขใดไม่พบ GMO",
    "most DNA": "ตรวจ GMO ในตัวอย่างพืชด้วย PCR ยีน A พบในพืชทุกต้นและใช้บอกปริมาณ DNA ในตัวอย่าง ตัวอย่างหมายเลขใดใส่ DNA ลงไปมากที่สุด",
    "smallest share": "ตรวจ GMO ในตัวอย่างพืชด้วย PCR ยีน A พบในพืชทุกต้นและใช้บอกปริมาณ DNA ในตัวอย่าง ตัวอย่างหมายเลขใดพบ GMO แต่มีสัดส่วนน้อยที่สุด",
}


@question_type("biology.posn2569_q33", display_name={"th": "การอ่านเจลตรวจ GMO"},
               level=LEVEL, subject=SUBJECT, topic="เทคโนโลยีทางดีเอ็นเอ")
class GmoGel(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GEL_PLATES), rng.choice(tuple(GEL_STEMS))
        return _numbered(
            33, GEL_STEMS[case], spec, q33.solve(case=case, parts=spec.parts),
            "เทียบแถบ GMO กับแถบยีน A ในช่องเดียวกัน อย่าดูเฉพาะความหนาของแถบ GMO",
            "เทคโนโลยีทางดีเอ็นเอ", "ภาพเจลอิเล็กโทรโฟรีซิส มีตัวอย่างหมายเลข 1 ถึง 4 และตัวควบคุม")


PLASMID_STEMS = {
    "no resistance": "แทรกยีน D ลงในพลาสมิดแล้วถ่ายเข้า E. coli ที่ไม่ดื้อยา แทรกที่หมายเลขใดแล้วเซลล์ไม่เติบโตบนอาหารที่มี ampicillin แม้พลาสมิดยังจำลองตัวเองได้",
    "white": "แทรกยีน D ลงในพลาสมิดแล้วถ่ายเข้า E. coli ที่ไม่ดื้อยา แทรกที่หมายเลขใดแล้วเซลล์เติบโตบนอาหารที่มี ampicillin และ X-gal ได้โคโลนีสีขาว",
    "no copies": "แทรกยีน D ลงในพลาสมิดแล้วถ่ายเข้า E. coli ที่ไม่ดื้อยา แทรกที่หมายเลขใด แล้วพลาสมิดจำลองตัวเองในเซลล์ไม่ได้",
    "still blue": "แทรกยีน D ลงในพลาสมิดแล้วถ่ายเข้า E. coli ที่ไม่ดื้อยา แทรกที่หมายเลขใดแล้วเซลล์ยังเติบโตบนอาหารที่มี ampicillin และ X-gal ได้โคโลนีสีน้ำเงิน",
}


@question_type("biology.posn2569_q34", display_name={"th": "ตำแหน่งแทรกยีนในพลาสมิด"},
               level=LEVEL, subject=SUBJECT, topic="เทคโนโลยีทางดีเอ็นเอ")
class PlasmidSites(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PLASMID_PLATES), rng.choice(tuple(PLASMID_STEMS))
        return _numbered(
            34, PLASMID_STEMS[case], spec, q34.solve(case=case, parts=spec.parts),
            "ดูว่ายีนใดบนพลาสมิดถูกตัดขาด แล้วยีนนั้นมีหน้าที่อะไร",
            "เทคโนโลยีทางดีเอ็นเอ", "แผนที่พลาสมิดวงกลม มียีน ampR lacZ และ ori กับตำแหน่งตัดหมายเลข 1 ถึง 4")


PET_STEMS = {
    "Darwin": "แบคทีเรียสีเขียวย่อยพลาสติก PET ได้ สีน้ำตาลย่อยไม่ได้ กากบาทคือเซลล์ที่ตาย ภาพใดแสดงการเกิดแบคทีเรียที่ย่อย PET ตามแนวคิดของดาร์วิน",
    "Lamarck": "แบคทีเรียสีเขียวย่อยพลาสติก PET ได้ สีน้ำตาลย่อยไม่ได้ กากบาทคือเซลล์ที่ตาย ภาพใดแสดงการเกิดแบคทีเรียที่ย่อย PET ตามแนวคิดของลามาร์ก",
    "nothing to select": "แบคทีเรียสีเขียวย่อยพลาสติก PET ได้ สีน้ำตาลย่อยไม่ได้ กากบาทคือเซลล์ที่ตาย ภาพใดแสดงประชากรที่สูญหายไป เพราะไม่มีความแปรผันของลักษณะนี้มาก่อน",
    "no selection": "แบคทีเรียสีเขียวย่อยพลาสติก PET ได้ สีน้ำตาลย่อยไม่ได้ กากบาทคือเซลล์ที่ตาย ภาพใดแสดงประชากรที่ไม่มีการคัดเลือกโดยธรรมชาติ ต่อลักษณะนี้",
}


@question_type("biology.posn2569_q35", display_name={"th": "ลามาร์กและดาร์วินกับแบคทีเรียย่อยพลาสติก"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการ")
class PetBacteria(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PET_PANELS), rng.choice(tuple(PET_STEMS))
        return _panel(
            35, PET_STEMS[case], spec, q35.solve(case=case, parts=spec.parts),
            "ดูว่าเซลล์ที่ย่อย PET ได้มีอยู่ก่อนหรือเกิดขึ้นหลังพบพลาสติก และมีเซลล์ใดตายบ้าง",
            "วิวัฒนาการ", "ภาพประชากรแบคทีเรียสี่แบบ A ถึง D แต่ละแบบมีสามช่วงเวลา")


def _map_stem(part):
    alone, both = ([f"{size:,}" for size in sizes] for sizes in q36.results(part))
    return (f"พลาสมิดวงกลมขนาด 3,000 bp ตัดด้วย EcoRI ได้ชิ้นส่วนขนาด {alone[0]} และ {alone[1]} bp "
            f"ตัดด้วย HindIII ร่วมกับ NotI ได้ขนาด {both[0]} bp, {both[1]} bp และ {both[2]} bp "
            "ภาพใดเป็นแผนที่ของพลาสมิดนี้")


MAP_STEMS = {part: _map_stem(part) for part in q36.RESTRICTION_MAPS}


@question_type("biology.posn2569_q36", display_name={"th": "แผนที่ตำแหน่งตัดบนพลาสมิด"},
               level=LEVEL, subject=SUBJECT, topic="เทคโนโลยีทางดีเอ็นเอ")
class RestrictionMaps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MAP_PANELS), rng.choice(tuple(MAP_STEMS))
        return _panel(
            36, MAP_STEMS[case], spec, q36.solve(case=case, parts=spec.parts),
            "วัดระยะระหว่างตำแหน่งตัดที่อยู่ติดกันรอบวง แล้วเทียบกับขนาดชิ้นส่วนทีละชุดเอนไซม์",
            "เทคโนโลยีทางดีเอ็นเอ", "แผนที่พลาสมิดสี่แบบ A ถึง D แสดงตำแหน่งตัดของ NotI HindIII และ EcoRI")


LIMB_STEMS = {
    "neither": "อวัยวะคู่ใดมีโครงสร้างกำเนิดต่างกันและทำหน้าที่ต่างกัน",
    "homologous": "อวัยวะคู่ใดมีโครงสร้างกำเนิดเดียวกันแต่ทำหน้าที่ต่างกัน",
    "analogous": "อวัยวะคู่ใดมีโครงสร้างกำเนิดต่างกันแต่ทำหน้าที่เหมือนกัน",
    "both": "อวัยวะคู่ใดมีโครงสร้างกำเนิดเดียวกัน และใช้หยิบจับเหมือนกัน",
}


@question_type("biology.posn2569_q37", display_name={"th": "โครงสร้างกำเนิดและหน้าที่ของรยางค์"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการ")
class LimbPairs(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LIMB_PANELS), rng.choice(tuple(LIMB_STEMS))
        return _panel(
            37, LIMB_STEMS[case], spec, q37.solve(case=case, parts=spec.parts),
            "ดูว่าทั้งสองมีกระดูกชุดเดียวกันหรือไม่ แล้วจึงเทียบหน้าที่",
            "วิวัฒนาการ", "ภาพรยางค์สี่คู่ A ถึง D ของมนุษย์ ชิมแปนซี ค้างคาว นก และผีเสื้อ")


@question_type("biology.posn2569_q38", display_name={"th": "จำนวนแกะตามสมดุลฮาร์ดี-ไวน์เบิร์ก"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ประชากร")
class SheepFlock(_Base):
    def build(self, rng, **params):
        spec, scale = rng.choice(FLOCKS), rng.choice((10, 20, 30, 50))
        wanted = rng.choice(("WW", "Ww"))
        black, total = spec.black * scale, 100 * scale
        counts = {"pure_white": q38.solve(black, total, "WW"), "mixed_white": q38.solve(black, total, "Ww"),
                  "all_white": total - black, "black": black}
        answer = counts["pure_white" if wanted == "WW" else "mixed_white"]
        name = "ขนสีขาวพันธุ์แท้" if wanted == "WW" else "ขนสีขาวที่เป็นเฮเทอโรไซกัส"
        return _question(
            38, "แอลลีล W ให้ขนสีขาวและข่มแอลลีล w ที่ให้ขนสีดำ ประชากรแกะ "
            f"{total:,} ตัวอยู่ในสมดุลฮาร์ดี-ไวน์เบิร์ก และมีสัดส่วนแกะขาวต่อแกะดำเหมือนแกะ 100 ตัวในภาพ "
            f"ประชากรนี้มีแกะ{name}กี่ตัว",
            f"{answer:,} ตัว", [(f"picks_{key}", f"{value:,} ตัว") for key, value in counts.items() if value != answer],
            "แกะดำเป็น ww จึงหา q² จากภาพก่อน แล้วหา q และ p", "พันธุศาสตร์ประชากร",
            (spec.asset_id, "ภาพแกะ 100 ตัว 5 แถว แถวละ 20 ตัว มีทั้งขนสีขาวและสีดำ"))


BARRIER_STEMS = {
    "pollen arrives, no fertilisation": "พืชสองชนิดเติบโตในป่าเดียวกัน แต่ไม่เกิดลูกผสมที่สืบพันธุ์ต่อได้ ภาพใดเป็นการแยกก่อนระยะไซโกต แม้เรณูตกบนยอดเกสรเพศเมียแล้ว",
    "pollen never exchanged": "พืชสองชนิดเติบโตในป่าเดียวกัน แต่ไม่เกิดลูกผสมที่สืบพันธุ์ต่อได้ ภาพใดเป็นการแยกก่อนระยะไซโกต เพราะไม่มีโอกาสถ่ายเรณูระหว่างกัน",
    "hybrid dies early": "พืชสองชนิดเติบโตในป่าเดียวกัน แต่ไม่เกิดลูกผสมที่สืบพันธุ์ต่อได้ ภาพใดเป็นการแยกหลังระยะไซโกต เพราะลูกผสมตายตั้งแต่ยังเป็นเอ็มบริโอ",
    "hybrid cannot breed": "พืชสองชนิดเติบโตในป่าเดียวกัน แต่ไม่เกิดลูกผสมที่สืบพันธุ์ต่อได้ ภาพใดเป็นการแยกหลังระยะไซโกต เพราะลูกผสมโตได้แต่เป็นหมัน",
}


@question_type("biology.posn2569_q39", display_name={"th": "กลไกการแยกเหตุการสืบพันธุ์"},
               level=LEVEL, subject=SUBJECT, topic="การเกิดสปีชีส์ใหม่")
class SpeciesBarriers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BARRIER_PANELS), rng.choice(tuple(BARRIER_STEMS))
        return _panel(
            39, BARRIER_STEMS[case], spec, q39.solve(case=case, parts=spec.parts),
            "ถามว่าเกิดไซโกตหรือยัง ถ้าเกิดแล้วลูกผสมไปได้ไกลเพียงใด",
            "การเกิดสปีชีส์ใหม่", "ภาพกลไกการแยกเหตุการสืบพันธุ์ของพืชสี่แบบ A ถึง D")


GENOTYPE_STEMS = {
    "64 % toxic": "แอลลีล T ทำให้พืชสร้างสารพิษป้องกันแมลงและข่ม t แผนภูมิแสดงร้อยละของแต่ละจีโนไทป์ ประชากรใดอยู่ในสมดุลฮาร์ดี-ไวน์เบิร์ก และมีพืชที่สร้างสารพิษร้อยละ 64",
    "84 % toxic": "แอลลีล T ทำให้พืชสร้างสารพิษป้องกันแมลงและข่ม t แผนภูมิแสดงร้อยละของแต่ละจีโนไทป์ ประชากรใดอยู่ในสมดุลฮาร์ดี-ไวน์เบิร์ก และมีพืชที่สร้างสารพิษร้อยละ 84",
    "p is 0.2": "แอลลีล T ทำให้พืชสร้างสารพิษป้องกันแมลงและข่ม t แผนภูมิแสดงร้อยละของแต่ละจีโนไทป์ ประชากรใดอยู่ในสมดุลฮาร์ดี-ไวน์เบิร์ก และมีความถี่ของแอลลีล T เท่ากับ 0.2",
    "out of balance": "แอลลีล T ทำให้พืชสร้างสารพิษป้องกันแมลงและข่ม t แผนภูมิแสดงร้อยละของแต่ละจีโนไทป์ ประชากรใดไม่อยู่ในสมดุลฮาร์ดี-ไวน์เบิร์ก",
}


@question_type("biology.posn2569_q40", display_name={"th": "ความถี่จีโนไทป์ในสมดุลฮาร์ดี-ไวน์เบิร์ก"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ประชากร")
class GenotypeBars(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GENOTYPE_PANELS), rng.choice(tuple(GENOTYPE_STEMS))
        return _panel(
            40, GENOTYPE_STEMS[case], spec, q40.solve(case=case, parts=spec.parts),
            "หา q จากร้อยละของ tt แล้วตรวจว่า Tt เท่ากับ 2pq หรือไม่",
            "พันธุศาสตร์ประชากร", "แผนภูมิแท่งจีโนไทป์ TT Tt และ tt ของประชากรสี่กลุ่ม A ถึง D")


SAC_STAGE_STEMS = {
    "mature": "ภาพแสดงการเจริญของถุงเอ็มบริโอในออวุล ภาพใดเป็นถุงเอ็มบริโอที่เจริญเต็มที่ มี 7 เซลล์ 8 นิวเคลียส",
    "two mitoses": "ภาพแสดงการเจริญของถุงเอ็มบริโอในออวุล ภาพใดเกิดหลังนิวเคลียสของเมกะสปอร์ แบ่งแบบไมโทซิสครบ 2 ครั้ง",
    "three mitoses, no walls": "ภาพแสดงการเจริญของถุงเอ็มบริโอในออวุล ภาพใดเกิดหลังนิวเคลียสแบ่งแบบไมโทซิสครบ 3 ครั้ง แต่ยังไม่แบ่งเป็นเซลล์ย่อย",
    "after meiosis": "ภาพแสดงการเจริญของถุงเอ็มบริโอในออวุล ภาพใดเกิดหลังไมโอซิสสิ้นสุด โดยเหลือเมกะสปอร์ที่ทำหน้าที่ได้เพียงเซลล์เดียว",
}


@question_type("biology.posn2569_q41", display_name={"th": "การเจริญของถุงเอ็มบริโอ"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class SacStages(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SAC_PANELS), rng.choice(tuple(SAC_STAGE_STEMS))
        return _panel(
            41, SAC_STAGE_STEMS[case], spec, q41.solve(case=case, parts=spec.parts),
            "นับนิวเคลียสก่อน แล้วดูว่ามีเยื่อแบ่งเป็นเซลล์แล้วหรือยัง",
            "การสืบพันธุ์ของพืชดอก", "ภาพออวุลสี่ระยะ A ถึง D แสดงจำนวนนิวเคลียสในถุงเอ็มบริโอ")


ORIGIN_STEMS = {
    "multiple": "ภาพแสดงดอกและผลที่เกิดขึ้น ภาพใดเป็นผลรวม (multiple fruit)",
    "aggregate": "ภาพแสดงดอกและผลที่เกิดขึ้น ภาพใดเป็นผลกลุ่ม (aggregate fruit)",
    "simple": "ภาพแสดงดอกและผลที่เกิดขึ้น ภาพใดเป็นผลเดี่ยวที่เกิดจากดอกเดี่ยว",
    "many simple": "ภาพแสดงดอกและผลที่เกิดขึ้น ภาพใดเกิดจากช่อดอก แต่แต่ละดอกให้ผลเดี่ยวแยกจากกัน",
}


@question_type("biology.posn2569_q42", display_name={"th": "จากดอกสู่ผลแบบต่าง ๆ"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class FruitOrigins(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ORIGIN_PANELS), rng.choice(tuple(ORIGIN_STEMS))
        return _panel(
            42, ORIGIN_STEMS[case], spec, q42.solve(case=case, parts=spec.parts),
            "นับจำนวนดอก แล้วนับเกสรเพศเมียในแต่ละดอก และดูว่าผลย่อยเชื่อมกันหรือไม่",
            "การสืบพันธุ์ของพืชดอก", "ภาพดอกกับผลสี่แบบ A ถึง D")


POLLEN_STEMS = {
    "two cells of pollen": "ขั้นตอนหมายเลขใดเป็นไมโทซิสที่ให้ generative cell และ tube cell",
    "halves": "ขั้นตอนหมายเลขใดลดจำนวนชุดโครโมโซมลงครึ่งหนึ่ง",
    "two sperm": "ขั้นตอนหมายเลขใดเป็นไมโทซิสที่ให้สเปิร์ม 2 เซลล์",
    "no division": "ขั้นตอนหมายเลขใดเกิดหลังการถ่ายเรณู โดยไม่มีการแบ่งนิวเคลียส",
}


@question_type("biology.posn2569_q43", display_name={"th": "การเกิดเรณูและสเปิร์มของพืชดอก"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class PollenSteps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(POLLEN_PLATES), rng.choice(tuple(POLLEN_STEMS))
        return _numbered(
            43, POLLEN_STEMS[case], spec, q43.solve(case=case, parts=spec.parts),
            "นับนิวเคลียสก่อนและหลังลูกศรแต่ละเส้น แล้วดูจำนวนชุดโครโมโซม",
            "การสืบพันธุ์ของพืชดอก", "แผนภาพการเกิดเรณู การงอกหลอดเรณู และสเปิร์ม ลูกศรหมายเลข 1 ถึง 4")


MERISTEM_STEMS = {
    "only in the grass": "เนื้อเยื่อเจริญหมายเลขใดพบในหญ้า แต่ไม่พบในไม้ต้นใบเลี้ยงคู่",
    "only in the tree": "เนื้อเยื่อเจริญหมายเลขใดพบในไม้ต้นใบเลี้ยงคู่ แต่ไม่พบในหญ้า",
    "new leaves": "เนื้อเยื่อเจริญหมายเลขใดสร้างใบใหม่และตาข้าง",
    "longer roots": "เนื้อเยื่อเจริญหมายเลขใดทำให้รากยาวลงไปในดิน",
}


@question_type("biology.posn2569_q44", display_name={"th": "ตำแหน่งของเนื้อเยื่อเจริญ"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อและโครงสร้างของพืช")
class MeristemPlaces(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MERISTEM_PLATES), rng.choice(tuple(MERISTEM_STEMS))
        return _numbered(
            44, MERISTEM_STEMS[case], spec, q44.solve(case=case, parts=spec.parts),
            "ถามว่าเนื้อเยื่อเจริญนั้นทำให้พืชยาวขึ้นหรืออ้วนขึ้น และพืชชนิดใดมีการเติบโตทุติยภูมิ",
            "เนื้อเยื่อและโครงสร้างของพืช", "ภาพหญ้าและไม้ต้น ส่วนสีส้มคือเนื้อเยื่อเจริญ มีหมายเลข 1 ถึง 4")


SIDE_ROOT_STEMS = {
    "side root": "ภาพแสดงรากตัดตามขวางขณะสร้างรากแขนง เนื้อเยื่อหมายเลขใดแบ่งเซลล์ แล้วพัฒนาเป็นเนื้อเยื่อเจริญปลายรากของรากแขนง",
    "suberin band": "ภาพแสดงรากตัดตามขวางขณะสร้างรากแขนง เนื้อเยื่อหมายเลขใดมีแถบแคสพาเรียน กั้นการลำเลียงน้ำทางผนังเซลล์",
    "root hairs": "ภาพแสดงรากตัดตามขวางขณะสร้างรากแขนง เนื้อเยื่อหมายเลขใดมีเซลล์ที่ยื่นออกเป็นขนราก",
    "stores food": "ภาพแสดงรากตัดตามขวางขณะสร้างรากแขนง เนื้อเยื่อหมายเลขใดเป็นพาเรงคิมาหลายชั้นที่สะสมอาหาร",
}


@question_type("biology.posn2569_q45", display_name={"th": "จุดกำเนิดของรากแขนง"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อและโครงสร้างของพืช")
class SideRoot(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SIDE_ROOT_PLATES), rng.choice(tuple(SIDE_ROOT_STEMS))
        return _numbered(
            45, SIDE_ROOT_STEMS[case], spec, q45.solve(case=case, parts=spec.parts),
            "ไล่ชั้นจากนอกเข้าใน แล้วดูว่ารากแขนงเริ่มงอกจากชั้นใด",
            "เนื้อเยื่อและโครงสร้างของพืช", "ภาพตัดขวางของรากที่มีรากแขนงแทงออก มีหมายเลข 1 ถึง 4")


SECONDARY_STEMS = {
    "living, from cork cambium": "ภาพแสดงลำต้นที่มีการเติบโตทุติยภูมิ หมายเลขใดเป็นพาเรงคิมาที่มีชีวิตและเกิดจาก cork cambium (phellogen)",
    "dead, from cork cambium": "ภาพแสดงลำต้นที่มีการเติบโตทุติยภูมิ หมายเลขใดเป็นเซลล์ที่ตายเมื่อเจริญเต็มที่และเกิดจาก cork cambium (phellogen)",
    "carries sugar": "ภาพแสดงลำต้นที่มีการเติบโตทุติยภูมิ หมายเลขใดเกิดจาก vascular cambium และลำเลียงน้ำตาล",
    "carries water": "ภาพแสดงลำต้นที่มีการเติบโตทุติยภูมิ หมายเลขใดเกิดจาก vascular cambium และลำเลียงน้ำ",
}


@question_type("biology.posn2569_q46", display_name={"th": "เนื้อเยื่อจากการเติบโตทุติยภูมิ"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อและโครงสร้างของพืช")
class SecondaryTissues(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SECONDARY_PLATES), rng.choice(tuple(SECONDARY_STEMS))
        return _numbered(
            46, SECONDARY_STEMS[case], spec, q46.solve(case=case, parts=spec.parts),
            "แคมเบียมแต่ละวงสร้างเซลล์ออกด้านนอกและเข้าด้านใน ดูว่าหมายเลขนั้นอยู่ด้านใดของวงใด",
            "เนื้อเยื่อและโครงสร้างของพืช", "ภาพตัดขวางของเปลือกและเนื้อไม้ มีเนื้อเยื่อหมายเลข 1 ถึง 4")


LEAF_CELL_STEMS = {
    "not epidermis": "เซลล์หมายเลขใดไม่ได้อยู่ในเนื้อเยื่อเอพิเดอร์มิส",
    "opens the pore": "เซลล์หมายเลขใดเปลี่ยนความเต่ง แล้วทำให้ปากใบเปิดหรือปิด",
    "sticks out": "เซลล์หมายเลขใดยื่นจากผิวใบ ช่วยลดการสูญเสียน้ำและป้องกันแมลง",
    "beside the guard cells": "เซลล์หมายเลขใดคือ subsidiary cell",
}


@question_type("biology.posn2569_q47", display_name={"th": "เซลล์ชนิดต่าง ๆ ในใบ"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อและโครงสร้างของพืช")
class LeafCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LEAF_CELL_PLATES), rng.choice(tuple(LEAF_CELL_STEMS))
        return _numbered(
            47, LEAF_CELL_STEMS[case], spec, q47.solve(case=case, parts=spec.parts),
            "ดูว่าเซลล์นั้นอยู่ที่ผิวใบหรืออยู่ภายในใบ",
            "เนื้อเยื่อและโครงสร้างของพืช", "ภาพตัดขวางของใบ มีเซลล์หมายเลข 1 ถึง 4")


STEM_STEMS = {
    "scattered": "ภาพตัดขวางของลำต้น สีแดงคือไซเล็ม สีน้ำเงินคือโฟลเอ็ม ภาพใดเป็นลำต้นพืชใบเลี้ยงเดี่ยว ที่มีมัดท่อลำเลียงกระจายทั่วเนื้อเยื่อพื้น",
    "ring": "ภาพตัดขวางของลำต้น สีแดงคือไซเล็ม สีน้ำเงินคือโฟลเอ็ม ภาพใดเป็นลำต้นพืชใบเลี้ยงคู่ที่ยังไม่มีการเติบโตทุติยภูมิ",
    "thickened": "ภาพตัดขวางของลำต้น สีแดงคือไซเล็ม สีน้ำเงินคือโฟลเอ็ม ภาพใดเป็นลำต้นที่ vascular cambium สร้างไซเล็มทุติยภูมิแล้วหลายปี",
    "hollow": "ภาพตัดขวางของลำต้น สีแดงคือไซเล็ม สีน้ำเงินคือโฟลเอ็ม ภาพใดเป็นลำต้นพืชใบเลี้ยงเดี่ยวที่กลางลำต้นกลวง เช่น ไผ่",
}


@question_type("biology.posn2569_q48", display_name={"th": "ลำต้นพืชใบเลี้ยงเดี่ยวและใบเลี้ยงคู่"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อและโครงสร้างของพืช")
class StemKinds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STEM_PANELS), rng.choice(tuple(STEM_STEMS))
        return _panel(
            48, STEM_STEMS[case], spec, q48.solve(case=case, parts=spec.parts),
            "ดูการเรียงของมัดท่อลำเลียง และดูว่ามีวงเนื้อไม้หรือช่องว่างกลางลำต้นหรือไม่",
            "เนื้อเยื่อและโครงสร้างของพืช", "ภาพตัดขวางของลำต้นสี่แบบ A ถึง D")


RING_STEMS = {
    "dry season": "ภาพเนื้อไม้จากกล้องจุลทรรศน์ ต้นไม้นี้โตมากหรือน้อยตามปริมาณน้ำ หมายเลขใดชี้เซลล์ที่ vascular cambium สร้างในฤดูแล้ง",
    "wet season": "ภาพเนื้อไม้จากกล้องจุลทรรศน์ ต้นไม้นี้โตมากหรือน้อยตามปริมาณน้ำ หมายเลขใดชี้เซลล์ที่ vascular cambium สร้างในฤดูฝน",
    "driest year": "ภาพเนื้อไม้จากกล้องจุลทรรศน์ ต้นไม้นี้โตมากหรือน้อยตามปริมาณน้ำ วงปีหมายเลขใดเกิดในปีที่แล้งที่สุด",
    "wettest year": "ภาพเนื้อไม้จากกล้องจุลทรรศน์ ต้นไม้นี้โตมากหรือน้อยตามปริมาณน้ำ วงปีหมายเลขใดเกิดในปีที่มีฝนมากที่สุด",
}


@question_type("biology.posn2569_q49", display_name={"th": "การอ่านวงปี"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อและโครงสร้างของพืช")
class YearRings(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(RING_PLATES), rng.choice(tuple(RING_STEMS))
        return _numbered(
            49, RING_STEMS[case], spec, q49.solve(case=case, parts=spec.parts),
            "น้ำมากทำให้เซลล์ไซเล็มใหญ่และวงปีกว้าง น้ำน้อยให้ผลตรงข้าม",
            "เนื้อเยื่อและโครงสร้างของพืช", "ภาพเนื้อไม้หกวงปีเรียงจากไส้ไม้ถึงเปลือก มีหมายเลข 1 ถึง 4")


CONDUCTING_STEMS = {
    "open ends": "ภาพใดเป็นเซลล์ที่ลำเลียงน้ำ ไม่มีชีวิตเมื่อเจริญเต็มที่ และมีผนังด้านปลายเปิดถึงกัน",
    "through pits": "ภาพใดเป็นเซลล์ลำเลียงน้ำที่ปลายแหลม และน้ำผ่านระหว่างเซลล์ทางรูพรุนเท่านั้น",
    "stores food": "ภาพใดเป็นเซลล์ในไซเล็มที่ยังมีชีวิตและสะสมแป้ง",
    "carries sugar": "ภาพใดเป็นเซลล์ที่ลำเลียงน้ำตาลโดยมีเซลล์ข้างเคียงช่วย",
}


@question_type("biology.posn2569_q50", display_name={"th": "เซลล์ในเนื้อเยื่อลำเลียง"},
               level=LEVEL, subject=SUBJECT, topic="เนื้อเยื่อและโครงสร้างของพืช")
class ConductingCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CELL_PANELS), rng.choice(tuple(CONDUCTING_STEMS))
        return _panel(
            50, CONDUCTING_STEMS[case], spec, q50.solve(case=case, parts=spec.parts),
            "ดูว่าเซลล์มีนิวเคลียสหรือไซโทพลาซึมหรือไม่ และปลายเซลล์เปิดหรือปิด",
            "เนื้อเยื่อและโครงสร้างของพืช", "ภาพเซลล์พืชสี่แบบ A ถึง D")


ROOT_PATH_STEMS = {
    "suberin": "โครงสร้างหมายเลขใดมีซูเบอริน และขวางการลำเลียงน้ำทางผนังเซลล์",
    "through walls": "หมายเลขใดคือการลำเลียงแบบ apoplast",
    "through cytoplasm": "หมายเลขใดคือการลำเลียงแบบ symplast",
    "up the plant": "หมายเลขใดคือส่วนที่ลำเลียงน้ำขึ้นสู่ลำต้น",
}


@question_type("biology.posn2569_q51", display_name={"th": "เส้นทางของน้ำเข้าสู่ราก"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงในพืช")
class RootPaths(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ROOT_PATH_PLATES), rng.choice(tuple(ROOT_PATH_STEMS))
        return _numbered(
            51, ROOT_PATH_STEMS[case], spec, q51.solve(case=case, parts=spec.parts),
            "เส้นประอยู่ในผนังเซลล์ ส่วนเส้นทึบผ่านไซโทพลาซึม ดูว่าเส้นใดถูกกั้นและถูกกั้นที่ใด",
            "การลำเลียงในพืช", "ภาพเส้นทางน้ำจากดินผ่านเซลล์รากเข้าสู่เวสเซล มีหมายเลข 1 ถึง 4")


FLOW_MODEL_STEMS = {
    "source": "ภาพแสดงแบบจำลองการลำเลียงอาหาร ส่วนหมายเลขใดแทนแหล่งสร้างที่น้ำออสโมซิสเข้า และความดันสูงขึ้น",
    "sink": "ภาพแสดงแบบจำลองการลำเลียงอาหาร ส่วนหมายเลขใดแทนแหล่งรับที่มีซูโครสน้อย และความดันต่ำกว่า",
    "phloem": "ภาพแสดงแบบจำลองการลำเลียงอาหาร ส่วนหมายเลขใดแทนโฟลเอ็ม",
    "xylem": "ภาพแสดงแบบจำลองการลำเลียงอาหาร ส่วนหมายเลขใดแทนไซเล็ม",
}


@question_type("biology.posn2569_q52", display_name={"th": "แบบจำลองการลำเลียงในโฟลเอ็ม"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงในพืช")
class FlowModel(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FLOW_MODEL_PLATES), rng.choice(tuple(FLOW_MODEL_STEMS))
        return _numbered(
            52, FLOW_MODEL_STEMS[case], spec, q52.solve(case=case, parts=spec.parts),
            "ดูว่าน้ำเข้าหรือออกจากกระเปาะใด แล้วตามลูกศรของสารละลายซูโครสไป",
            "การลำเลียงในพืช", "แบบจำลองกระเปาะสองใบในอ่างน้ำ ต่อกันด้วยท่อบนและท่อล่าง มีหมายเลข 1 ถึง 4")


NADPH_STEMS = {
    "no co2": "คลอโรพลาสต์ในสารละลายที่มี NADP⁺, ADP และ Pi เริ่มได้รับแสงที่นาทีที่ 1 กราฟหมายเลขใดเป็นหลอดที่ไม่มี CO₂",
    "co2": "คลอโรพลาสต์ในสารละลายที่มี NADP⁺, ADP และ Pi เริ่มได้รับแสงที่นาทีที่ 1 กราฟหมายเลขใดเป็นหลอดที่มี CO₂ และได้รับแสงตลอด",
    "dark": "คลอโรพลาสต์สี่หลอดอยู่ในสารละลายที่มี NADP⁺, ADP และ Pi กราฟหมายเลขใดเป็นหลอดที่ไม่ได้รับแสงเลย",
    "light off": "คลอโรพลาสต์สี่หลอดอยู่ในสารละลายที่มี NADP⁺, ADP และ Pi กราฟหมายเลขใดเป็นหลอดที่ปิดแสงในนาทีที่ 4 แต่วัฏจักรคัลวินยังใช้ NADPH ต่อ",
}


@question_type("biology.posn2569_q53", display_name={"th": "NADPH ในคลอโรพลาสต์เมื่อได้รับแสง"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class NadphCurves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(NADPH_GRAPHS), rng.choice(tuple(NADPH_STEMS))
        return _numbered(
            53, NADPH_STEMS[case], spec, q53.solve(case=case, parts=spec.parts),
            "แสงทำให้เกิด NADPH ส่วนวัฏจักรคัลวินใช้ NADPH เมื่อมี CO₂",
            "การสังเคราะห์ด้วยแสง", "กราฟร้อยละของ NADPH ตามเวลาในคลอโรพลาสต์สี่หลอด เส้นหมายเลข 1 ถึง 4")


LEAF_PLATE_STEMS = {
    "first product PGA": "ภาพตัดขวางของใบพืช X และ Y เซลล์หมายเลขใดตรึง CO₂ จากอากาศแล้วได้ PGA เป็นสารเสถียรชนิดแรก",
    "pep": "ภาพตัดขวางของใบพืช X และ Y เซลล์หมายเลขใดตรึง CO₂ ด้วยเอนไซม์ PEP carboxylase",
    "calvin in c4": "ภาพตัดขวางของใบพืช X และ Y เซลล์หมายเลขใดเป็นที่เกิดวัฏจักรคัลวินของพืช C₄",
    "no fixing": "ภาพตัดขวางของใบพืช X และ Y เซลล์หมายเลขใดไม่มีคลอโรพลาสต์และไม่ตรึง CO₂",
}


@question_type("biology.posn2569_q54", display_name={"th": "ใบพืช C₃ และ C₄"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class LeafPlates(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LEAF_PLATES), rng.choice(tuple(LEAF_PLATE_STEMS))
        return _numbered(
            54, LEAF_PLATE_STEMS[case], spec, q54.solve(case=case, parts=spec.parts),
            "พืช C₄ มีเซลล์สีเขียวเรียงเป็นสองวงรอบมัดท่อลำเลียง",
            "การสังเคราะห์ด้วยแสง", "ภาพตัดขวางของใบพืช X และใบพืช Y มีเซลล์หมายเลข 1 ถึง 4")


MEMBRANE_STEMS = {
    "paraquat": "พาราควอตแย่งอิเล็กตรอนที่จะส่งไปยัง ferredoxin (Fd) อิเล็กตรอนที่ถูกแย่งมาจากโครงสร้างหมายเลขใดโดยตรง",
    "water": "โครงสร้างหมายเลขใดได้รับอิเล็กตรอนทดแทน จากการแยกโมเลกุลของน้ำ",
    "pump": "โครงสร้างหมายเลขใดรับอิเล็กตรอนจาก PQ และปั๊ม H⁺ เข้าสู่ลูเมน",
    "atp": "โครงสร้างหมายเลขใดใช้การแพร่ของ H⁺ ออกจากลูเมนเพื่อสร้าง ATP",
}


@question_type("biology.posn2569_q55", display_name={"th": "การถ่ายทอดอิเล็กตรอนบนเยื่อไทลาคอยด์"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class ThylakoidMembrane(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MEMBRANE_PLATES), rng.choice(tuple(MEMBRANE_STEMS))
        return _numbered(
            55, MEMBRANE_STEMS[case], spec, q55.solve(case=case, parts=spec.parts),
            "ไล่ตามลูกศรสีเหลืองซึ่งเป็นทางเดินของอิเล็กตรอนจากน้ำไปยัง NADP⁺",
            "การสังเคราะห์ด้วยแสง", "ภาพเยื่อไทลาคอยด์ที่มีโปรตีนเชิงซ้อนหมายเลข 1 ถึง 4 และทางเดินของอิเล็กตรอน")


MUTANT_STEMS = {
    "no reductase": "กราฟแสดง ATP และ NADPH ที่คลอโรพลาสต์สร้างทันทีเมื่อเริ่มทดลอง ภาพใดเป็นคลอโรพลาสต์ในแสงที่เอนไซม์ ferredoxin-NADP⁺ reductase (FNR) เสียหน้าที่",
    "healthy": "กราฟแสดง ATP และ NADPH ที่คลอโรพลาสต์สร้างทันทีเมื่อเริ่มทดลอง ภาพใดเป็นคลอโรพลาสต์ปกติที่ได้รับแสง",
    "no synthase": "กราฟแสดง ATP และ NADPH ที่คลอโรพลาสต์สร้างทันทีเมื่อเริ่มทดลอง ภาพใดเป็นคลอโรพลาสต์ในแสงที่ ATP synthase เสียหน้าที่",
    "dark": "กราฟแสดง ATP และ NADPH ที่คลอโรพลาสต์สร้างทันทีเมื่อเริ่มทดลอง ภาพใดเป็นคลอโรพลาสต์ปกติที่อยู่ในที่มืด",
}


@question_type("biology.posn2569_q56", display_name={"th": "คลอโรพลาสต์ที่ขาดเอนไซม์"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class ChloroplastMutants(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MUTANT_PANELS), rng.choice(tuple(MUTANT_STEMS))
        return _panel(
            56, MUTANT_STEMS[case], spec, q56.solve(case=case, parts=spec.parts),
            "ถามทีละอย่างว่าส่วนที่เสียไปใช้สร้าง ATP หรือ NADPH และยังมีการถ่ายทอดอิเล็กตรอนแบบเป็นวัฏจักรหรือไม่",
            "การสังเคราะห์ด้วยแสง", "กราฟแท่งของ ATP และ NADPH สี่ภาพ A ถึง D")


CALVIN_STEMS = {
    "takes nadph": "แผนภาพวัฏจักรคัลวิน ขั้นหมายเลขใดใช้ทั้ง ATP และ NADPH จากปฏิกิริยาแสง",
    "takes co2": "แผนภาพวัฏจักรคัลวิน ขั้นหมายเลขใดเร่งโดยเอนไซม์ rubisco",
    "makes rubp": "แผนภาพวัฏจักรคัลวิน ขั้นหมายเลขใดสร้างสารตั้งต้นที่รับ CO₂ ขึ้นมาใหม่",
    "sugar": "แผนภาพวัฏจักรคัลวิน ลูกศรหมายเลขใดคือผลิตภัณฑ์ ที่นำไปสร้างกลูโคสและซูโครส",
}


@question_type("biology.posn2569_q57", display_name={"th": "ขั้นตอนของวัฏจักรคัลวิน"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class CalvinSteps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CALVIN_PLATES), rng.choice(tuple(CALVIN_STEMS))
        return _numbered(
            57, CALVIN_STEMS[case], spec, q57.solve(case=case, parts=spec.parts),
            "นับคาร์บอนที่เข้าและออกจากแต่ละขั้น แล้วดูว่าขั้นใดมีพลังงานเข้ามา",
            "การสังเคราะห์ด้วยแสง", "แผนภาพวัฏจักรคัลวินที่มี RuBP, PGA และ G3P ขั้นตอนหมายเลข 1 ถึง 4")


CULTURE_STEMS = {
    "auxin like": "เลี้ยงเนื้อเยื่อพืชในอาหารสี่สูตร ภาพใดได้รับออกซินมากกว่าไซโทไคนินมาก",
    "cytokinin": "เลี้ยงเนื้อเยื่อพืชในอาหารสี่สูตร ภาพใดได้รับไซโทไคนินมากกว่าออกซินมาก",
    "both": "เลี้ยงเนื้อเยื่อพืชในอาหารสี่สูตร ภาพใดได้รับออกซินและไซโทไคนินในปริมาณใกล้เคียงกัน",
    "neither": "เลี้ยงเนื้อเยื่อพืชในอาหารสี่สูตร ภาพใดไม่ได้รับทั้งออกซินและไซโทไคนิน",
}


@question_type("biology.posn2569_q58", display_name={"th": "ออกซินและไซโทไคนินในการเพาะเลี้ยงเนื้อเยื่อ"},
               level=LEVEL, subject=SUBJECT, topic="การตอบสนองของพืช")
class TissueCultures(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CULTURE_PANELS), rng.choice(tuple(CULTURE_STEMS))
        return _panel(
            58, CULTURE_STEMS[case], spec, q58.solve(case=case, parts=spec.parts),
            "ออกซินมากชักนำให้เกิดราก ไซโทไคนินมากชักนำให้เกิดยอด",
            "การตอบสนองของพืช", "ภาพขวดเพาะเลี้ยงเนื้อเยื่อสี่ขวด A ถึง D")


HORMONE_TEST_STEMS = {
    "ripens": "ภาพแสดงก่อนและหลังการทดลอง ภาพใดแสดงผลของเอทิลีน",
    "tall": "ภาพแสดงก่อนและหลังการทดลอง ภาพใดแสดงผลของจิบเบอเรลลินต่อต้นพืชแคระ",
    "tip cut": "ภาพแสดงก่อนและหลังการทดลอง ภาพใดแสดงผลของการลดออกซินจากปลายยอด",
    "stays green": "ภาพแสดงก่อนและหลังการทดลอง ภาพใดแสดงผลของการทาไซโทไคนิน บนใบที่เด็ดมาเพียงจุดเดียว",
}


@question_type("biology.posn2569_q59", display_name={"th": "ผลของฮอร์โมนพืช"},
               level=LEVEL, subject=SUBJECT, topic="การตอบสนองของพืช")
class HormoneTests(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(HORMONE_TEST_PANELS), rng.choice(tuple(HORMONE_TEST_STEMS))
        return _panel(
            59, HORMONE_TEST_STEMS[case], spec, q59.solve(case=case, parts=spec.parts),
            "ดูว่าสิ่งที่เปลี่ยนคือความสูง ตาข้าง การสุก หรือการเสื่อมตามอายุ",
            "การตอบสนองของพืช", "ภาพการทดลองฮอร์โมนพืชสี่แบบ A ถึง D แต่ละภาพมีก่อนและหลัง")


DROUGHT_STEMS = {
    "most aba": "กราฟแสดงกรดแอบไซซิก (ABA) ในใบ หมายเลขใดเป็นเวลาที่ปากใบมีแรงกระตุ้นให้ปิดมากที่สุด",
    "rising": "กราฟแสดงกรดแอบไซซิก (ABA) ในใบ หมายเลขใดเป็นช่วงที่ใบกำลังสะสม ABA เพิ่มขึ้นเพราะเริ่มขาดน้ำ",
    "falling": "กราฟแสดงกรดแอบไซซิก (ABA) ในใบ หมายเลขใดเป็นช่วงที่ปากใบเริ่มกลับมาเปิด หลังได้รับน้ำอีกครั้ง",
    "low": "กราฟแสดงกรดแอบไซซิก (ABA) ในใบ หมายเลขใดเป็นช่วงที่พืชยังไม่เคยขาดน้ำ",
}


@question_type("biology.posn2569_q60", display_name={"th": "กรดแอบไซซิกเมื่อพืชขาดน้ำ"},
               level=LEVEL, subject=SUBJECT, topic="การตอบสนองของพืช")
class DroughtAba(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DROUGHT_GRAPHS), rng.choice(tuple(DROUGHT_STEMS))
        return _numbered(
            60, DROUGHT_STEMS[case], spec, q60.solve(case=case, parts=spec.parts),
            "ใบสร้างกรดแอบไซซิกมากเมื่อขาดน้ำ และลดลงเมื่อได้รับน้ำ",
            "การตอบสนองของพืช", "กราฟกรดแอบไซซิกในใบ 10 วัน มีหมายเลข 1 ถึง 4 และภาพต้นไม้ใต้กราฟ")


GUT_STEMS = {
    "meat": "ภาพทางเดินอาหารของสัตว์เลี้ยงลูกด้วยน้ำนม ที่มีมวลใกล้เคียงกัน สีเขียวคือซีคัม ภาพใดน่าจะเป็นสัตว์กินเนื้อ",
    "both": "ภาพทางเดินอาหารของสัตว์เลี้ยงลูกด้วยน้ำนม ที่มีมวลใกล้เคียงกัน สีเขียวคือซีคัม ภาพใดน่าจะเป็นสัตว์ที่กินทั้งพืชและสัตว์",
    "caecum": "ภาพทางเดินอาหารของสัตว์เลี้ยงลูกด้วยน้ำนม ที่มีมวลใกล้เคียงกัน สีเขียวคือซีคัม ภาพใดน่าจะเป็นสัตว์กินพืชที่หมักเซลลูโลสในซีคัมเป็นหลัก",
    "rumen": "ภาพทางเดินอาหารของสัตว์เลี้ยงลูกด้วยน้ำนม ที่มีมวลใกล้เคียงกัน สีเขียวคือซีคัม ภาพใดน่าจะเป็นสัตว์กินพืชที่หมักเซลลูโลสในกระเพาะรูเมน",
}


@question_type("biology.posn2569_q61", display_name={"th": "ทางเดินอาหารกับชนิดของอาหาร"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class AnimalGuts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GUT_PANELS), rng.choice(tuple(GUT_STEMS))
        return _panel(
            61, GUT_STEMS[case], spec, q61.solve(case=case, parts=spec.parts),
            "พืชย่อยยากกว่าเนื้อ จึงต้องใช้ทางเดินอาหารที่ยาวและมีที่หมัก",
            "ระบบย่อยอาหาร", "ภาพทางเดินอาหารของสัตว์สี่ชนิด A ถึง D พร้อมอัตราส่วนความยาว")


INTESTINE_STEMS = {
    "bile salts": "ภาพทางเดินอาหารของมนุษย์ ถ้าตัดส่วนหมายเลขใดออก ร่างกายจะดูดเกลือน้ำดีกลับไม่ได้ และดูดซึมไขมันได้ไม่ดีในระยะยาว",
    "juices": "ภาพทางเดินอาหารของมนุษย์ ส่วนหมายเลขใดรับน้ำดีและน้ำย่อยจากตับอ่อน",
    "sugar": "ภาพทางเดินอาหารของมนุษย์ ส่วนหมายเลขใดดูดซึมกลูโคสและกรดแอมิโนมากที่สุด",
    "faeces": "ภาพทางเดินอาหารของมนุษย์ ส่วนหมายเลขใดดูดน้ำกลับจนกากอาหารเป็นก้อน",
}


@question_type("biology.posn2569_q62", display_name={"th": "การดูดซึมในลำไส้แต่ละส่วน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class IntestinePlaces(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(INTESTINE_PLATES), rng.choice(tuple(INTESTINE_STEMS))
        return _numbered(
            62, INTESTINE_STEMS[case], spec, q62.solve(case=case, parts=spec.parts),
            "ไล่ลำดับจากกระเพาะอาหารไปยังลำไส้ใหญ่ แล้วนึกว่าเกลือน้ำดีถูกใช้ซ้ำอย่างไร",
            "ระบบย่อยอาหาร", "ภาพลำไส้ของมนุษย์ มีหมายเลข 1 ถึง 4")


GASTRIN_STEMS = {
    "cells lost": "กราฟแสดงระดับ gastrin กรด และ pepsin ในกระเพาะอาหาร ภาพใดเป็นผู้ป่วยที่เซลล์สร้าง gastrin ถูกทำลาย",
    "healthy": "กราฟแสดงระดับ gastrin กรด และ pepsin ในกระเพาะอาหาร ภาพใดเป็นคนปกติ",
    "tumour": "กราฟแสดงระดับ gastrin กรด และ pepsin ในกระเพาะอาหาร ภาพใดเป็นผู้ป่วยที่มีเนื้องอกหลั่ง gastrin มากเกินไป",
    "drug": "กราฟแสดงระดับ gastrin กรด และ pepsin ในกระเพาะอาหาร ภาพใดเป็นผู้ที่ได้รับยายับยั้งการหลั่งกรด ทำให้ร่างกายหลั่ง gastrin เพิ่มเพื่อชดเชย",
}


@question_type("biology.posn2569_q63", display_name={"th": "แกสตรินและการหลั่งกรด"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class GastrinCases(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GASTRIN_PANELS), rng.choice(tuple(GASTRIN_STEMS))
        return _panel(
            63, GASTRIN_STEMS[case], spec, q63.solve(case=case, parts=spec.parts),
            "gastrin กระตุ้นการหลั่งกรด และกรดเปลี่ยน pepsinogen เป็น pepsin",
            "ระบบย่อยอาหาร", "กราฟแท่งของ gastrin กรด และ pepsin สี่ภาพ A ถึง D")


JUICE_STEMS = {
    "cck": "ภาพแสดงผลตรวจน้ำย่อยจากตับอ่อน หลังใส่สารลงในดูโอดีนัม ภาพใดเป็นผลของสารที่กระตุ้นการหลั่ง cholecystokinin (CCK) เพียงอย่างเดียว",
    "secretin": "ภาพแสดงผลตรวจน้ำย่อยจากตับอ่อน หลังใส่สารลงในดูโอดีนัม ภาพใดเป็นผลของสารที่กระตุ้นการหลั่ง secretin เพียงอย่างเดียว",
    "both": "ภาพแสดงผลตรวจน้ำย่อยจากตับอ่อน หลังใส่สารลงในดูโอดีนัม ภาพใดเป็นผลของอาหารที่ทั้งเป็นกรดและมีไขมันมาก",
    "neither": "ภาพแสดงผลตรวจน้ำย่อยจากตับอ่อน หลังใส่สารลงในดูโอดีนัม ภาพใดเป็นผลของน้ำเกลือที่ไม่กระตุ้นฮอร์โมนใดเลย",
}


@question_type("biology.posn2569_q64", display_name={"th": "ฮอร์โมนที่ควบคุมตับอ่อน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class PancreaticJuice(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(JUICE_PANELS), rng.choice(tuple(JUICE_STEMS))
        return _panel(
            64, JUICE_STEMS[case], spec, q64.solve(case=case, parts=spec.parts),
            "secretin ทำให้ตับอ่อนหลั่ง HCO₃⁻ ส่วน CCK ทำให้ตับอ่อนหลั่งเอนไซม์",
            "ระบบย่อยอาหาร", "ภาพดูโอดีนัม ตับอ่อน และหลอดทดลองสองหลอด สี่ภาพ A ถึง D")


PROTEASE_STEMS = {
    "missing": "ถ้าร่างกายขาดเอนไซม์หมายเลขใดแต่กำเนิด เอนไซม์อีกสามชนิดในภาพจะไม่ถูกกระตุ้น",
    "activator": "เอนไซม์หมายเลขใดคือ trypsin ซึ่งกระตุ้นเอนไซม์ย่อยโปรตีนชนิดอื่นต่อ",
    "inside": "เอนไซม์หมายเลขใดถูก trypsin กระตุ้น แล้วตัดพันธะเพปไทด์ภายในสายพอลิเพปไทด์",
    "end": "เอนไซม์หมายเลขใดตัดกรดแอมิโนออกจากปลาย สายพอลิเพปไทด์ทีละตัว",
}


@question_type("biology.posn2569_q65", display_name={"th": "การกระตุ้นเอนไซม์ย่อยโปรตีน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class ProteaseCascade(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PROTEASE_PLATES), rng.choice(tuple(PROTEASE_STEMS))
        return _numbered(
            65, PROTEASE_STEMS[case], spec, q65.solve(case=case, parts=spec.parts),
            "ลูกศรสีชี้ว่าเอนไซม์ใดกระตุ้นขั้นตอนใด ให้ไล่ย้อนไปจนถึงตัวแรก",
            "ระบบย่อยอาหาร", "แผนภาพการกระตุ้นเอนไซม์ย่อยโปรตีนในดูโอดีนัม มีเอนไซม์หมายเลข 1 ถึง 4")


GILL_STEMS = {
    "reversed": "กราฟแสดง PO₂ ของน้ำและเลือดตามแนวซี่เหงือก โดยอัตราการไหลของน้ำและเลือดเท่ากัน ภาพใดเป็นการทดลองที่กลับทิศน้ำ ให้ไหลไปทางเดียวกับเลือด",
    "normal": "กราฟแสดง PO₂ ของน้ำและเลือดตามแนวซี่เหงือก โดยอัตราการไหลของน้ำและเลือดเท่ากัน ภาพใดที่ปลาได้รับออกซิเจนมากที่สุด",
    "poor water": "กราฟแสดง PO₂ ของน้ำและเลือดตามแนวซี่เหงือก โดยอัตราการไหลของน้ำและเลือดเท่ากัน ภาพใดเป็นปลาปกติที่อยู่ในน้ำซึ่งมีออกซิเจนละลายน้อย",
    "thick": "กราฟแสดง PO₂ ของน้ำและเลือดตามแนวซี่เหงือก โดยอัตราการไหลของน้ำและเลือดเท่ากัน ภาพใดเป็นปลาที่เหงือกหนาขึ้น ออกซิเจนจึงแพร่ผ่านได้ช้า",
}


@question_type("biology.posn2569_q66", display_name={"th": "การไหลสวนทางในเหงือกปลา"},
               level=LEVEL, subject=SUBJECT, topic="การแลกเปลี่ยนแก๊ส")
class GillOxygen(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GILL_PANELS), rng.choice(tuple(GILL_STEMS))
        return _panel(
            66, GILL_STEMS[case], spec, q66.solve(case=case, parts=spec.parts),
            "ดูทิศลูกศรของน้ำและเลือด แล้วดูว่า PO₂ ของเลือดขาออกสูงเท่าใด",
            "การแลกเปลี่ยนแก๊ส", "กราฟ PO₂ ของน้ำและเลือดตามแนวซี่เหงือกสี่ภาพ A ถึง D")


PH_STEMS = {
    "hyper": "กราฟแสดง pH ของเลือดเมื่อเริ่มเปลี่ยนการหายใจในนาทีที่ 2 เส้นหมายเลขใดเป็นผู้ที่หายใจเร็วและลึกผิดปกติตลอดเวลา",
    "recovers": "กราฟแสดง pH ของเลือดเมื่อเริ่มเปลี่ยนการหายใจในนาทีที่ 2 เส้นหมายเลขใดเป็นผู้ที่หายใจเร็วและลึก 3 นาที แล้วกลับมาหายใจปกติ",
    "quiet": "กราฟแสดง pH ของเลือดเมื่อเริ่มเปลี่ยนการหายใจในนาทีที่ 2 เส้นหมายเลขใดเป็นผู้ที่หายใจตามปกติตลอดเวลา",
    "retains": "กราฟแสดง pH ของเลือดเมื่อเริ่มเปลี่ยนการหายใจในนาทีที่ 2 เส้นหมายเลขใดเป็นผู้ที่หายใจตื้นและช้าจนมี CO₂ สะสมในเลือด",
}


@question_type("biology.posn2569_q67", display_name={"th": "การหายใจกับ pH ของเลือด"},
               level=LEVEL, subject=SUBJECT, topic="การแลกเปลี่ยนแก๊ส")
class BloodPh(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PH_GRAPHS), rng.choice(tuple(PH_STEMS))
        return _numbered(
            67, PH_STEMS[case], spec, q67.solve(case=case, parts=spec.parts),
            "CO₂ ในเลือดทำให้เกิดกรดคาร์บอนิก ถ้าขับ CO₂ ออกมาก pH จะเปลี่ยนไปทางใด",
            "การแลกเปลี่ยนแก๊ส", "กราฟ pH ของเลือดตามเวลาสี่เส้น หมายเลข 1 ถึง 4")


BREATHING_STEMS = {
    "4200": "กราฟแสดงปริมาตรอากาศที่หายใจ แถบสีเทาคือ dead space 150 mL ภาพใดมีอากาศใหม่เข้าถึงถุงลม 4,200 mL ต่อนาที",
    "2400": "กราฟแสดงปริมาตรอากาศที่หายใจ แถบสีเทาคือ dead space 150 mL ภาพใดมีอากาศใหม่เข้าถึงถุงลม 2,400 mL ต่อนาที",
    "most": "กราฟแสดงปริมาตรอากาศที่หายใจ แถบสีเทาคือ dead space 150 mL ทุกภาพหายใจนาทีละ 6,000 mL ภาพใดมีอากาศใหม่เข้าถึงถุงลมมากที่สุด",
    "none": "กราฟแสดงปริมาตรอากาศที่หายใจ แถบสีเทาคือ dead space 150 mL ทุกภาพหายใจนาทีละ 6,000 mL ภาพใดแทบไม่มีอากาศใหม่เข้าถึงถุงลมเลย",
}


@question_type("biology.posn2569_q68", display_name={"th": "อากาศที่แลกเปลี่ยนแก๊สได้จริง"},
               level=LEVEL, subject=SUBJECT, topic="การแลกเปลี่ยนแก๊ส")
class BreathingPatterns(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BREATHING_PANELS), rng.choice(tuple(BREATHING_STEMS))
        return _panel(
            68, BREATHING_STEMS[case], spec, q68.solve(case=case, parts=spec.parts),
            "หักปริมาตร dead space ออกจากอากาศแต่ละครั้งก่อน แล้วจึงคูณจำนวนครั้งต่อนาที",
            "การแลกเปลี่ยนแก๊ส", "กราฟปริมาตรอากาศที่หายใจในครึ่งนาที สี่ภาพ A ถึง D")


BIRD_STEMS = {
    "exchange": "ภาพแสดงทางเดินอากาศของนก หมายเลขใดเป็นบริเวณที่แลกเปลี่ยนแก๊ส โดยอากาศไหลผ่านในทิศทางเดียว",
    "fresh store": "ภาพแสดงทางเดินอากาศของนก หมายเลขใดเก็บอากาศใหม่ไว้ก่อนส่งเข้าปอด",
    "used store": "ภาพแสดงทางเดินอากาศของนก หมายเลขใดรับอากาศ ที่ผ่านการแลกเปลี่ยนแก๊สแล้วจากปอด",
    "way in": "ภาพแสดงทางเดินอากาศของนก หมายเลขใดเป็นทางที่อากาศทั้งหมดต้องผ่าน เมื่อเข้าสู่ร่างกาย",
}


@question_type("biology.posn2569_q69", display_name={"th": "อากาศไหลทางเดียวในปอดนก"},
               level=LEVEL, subject=SUBJECT, topic="การแลกเปลี่ยนแก๊ส")
class BirdAirway(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BIRD_PLATES), rng.choice(tuple(BIRD_STEMS))
        return _numbered(
            69, BIRD_STEMS[case], spec, q69.solve(case=case, parts=spec.parts),
            "ไล่ตามลูกศรสีน้ำเงินจากปาก แล้วดูว่าสีลูกศรเปลี่ยนที่ใด",
            "การแลกเปลี่ยนแก๊ส", "ภาพนกตัดตามยาวแสดงหลอดลม ปอด และถุงลม มีหมายเลข 1 ถึง 4")


SYSTEM_STEMS = {
    "open": "ภาพแสดงระบบหมุนเวียนเลือดของสัตว์ ภาพใดมีหัวใจแต่ไม่มีหลอดเลือดฝอย",
    "two chambers": "ภาพแสดงระบบหมุนเวียนเลือดของสัตว์ ภาพใดมีหลอดเลือดฝอยสองชุดต่อกัน และหัวใจสองห้อง",
    "pairs": "ภาพแสดงระบบหมุนเวียนเลือดของสัตว์ ภาพใดเป็นระบบปิด ที่มีหลอดเลือดหดตัวได้หลายคู่ ทำหน้าที่เป็นหัวใจ",
    "none": "ภาพแสดงระบบหมุนเวียนเลือดของสัตว์ ภาพใดไม่มีระบบหมุนเวียนเลือด แต่ส่งสารอาหารผ่านทางเดินอาหารที่แตกแขนง",
}


@question_type("biology.posn2569_q70", display_name={"th": "ระบบหมุนเวียนเลือดแบบเปิดและแบบปิด"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class BloodSystems(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SYSTEM_PANELS), rng.choice(tuple(SYSTEM_STEMS))
        return _panel(
            70, SYSTEM_STEMS[case], spec, q70.solve(case=case, parts=spec.parts),
            "ดูว่าเลือดไหลออกจากหลอดเลือดสู่ช่องว่างลำตัว หรืออยู่ในหลอดเลือดตลอด",
            "ระบบหมุนเวียนเลือด", "ภาพสัตว์สี่ชนิด A ถึง D แสดงหัวใจและหลอดเลือด")


FLOW_STEMS = {
    "least": "ภาพแสดงการไหลของเลือดในหลอดเลือด ภาพใดเลือดไหลช้าที่สุด และมีโอกาสเกิด turbulent flow น้อยที่สุด",
    "fat": "ภาพแสดงการไหลของเลือดในหลอดเลือด ภาพใดเกิด turbulent flow เพราะไขมันสะสมที่ผนังหลอดเลือด",
    "valve": "ภาพแสดงการไหลของเลือดในหลอดเลือด ภาพใดเกิด turbulent flow เพราะลิ้นหัวใจตีบ",
    "layers": "ภาพแสดงการไหลของเลือดในหลอดเลือด ภาพใดเป็นหลอดเลือดแดงปกติที่เลือดไหลเรียบเป็นชั้น",
}


@question_type("biology.posn2569_q71", display_name={"th": "การไหลของเลือดในหลอดเลือด"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class BloodFlows(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FLOW_PANELS), rng.choice(tuple(FLOW_STEMS))
        return _panel(
            71, FLOW_STEMS[case], spec, q71.solve(case=case, parts=spec.parts),
            "ที่ที่ทางไหลแคบลง เลือดไหลเร็วขึ้น และเกิดกระแสวนหลังจุดนั้น",
            "ระบบหมุนเวียนเลือด", "ภาพหลอดเลือดสี่แบบ A ถึง D พร้อมลูกศรแสดงการไหล")


VOLUME_STEMS = {
    "most": "กราฟแสดงปริมาตรเลือดในเวนตริเคิลซ้าย cardiac output = stroke volume × อัตราการเต้นของหัวใจ ภาพใดมี cardiac output สูงที่สุด",
    "rest": "กราฟแสดงปริมาตรเลือดในเวนตริเคิลซ้าย cardiac output = stroke volume × อัตราการเต้นของหัวใจ ภาพใดมี cardiac output เท่ากับ 4,200 mL ต่อนาที",
    "failing": "กราฟแสดงปริมาตรเลือดในเวนตริเคิลซ้าย cardiac output = stroke volume × อัตราการเต้นของหัวใจ ภาพใดเป็นหัวใจล้มเหลวที่บีบตัวได้อ่อน จนมีเลือดค้างอยู่มากหลังบีบตัว",
    "blood loss": "กราฟแสดงปริมาตรเลือดในเวนตริเคิลซ้าย cardiac output = stroke volume × อัตราการเต้นของหัวใจ ภาพใดเป็นผู้ที่เสียเลือดมาก เลือดจึงไหลกลับเข้าหัวใจน้อย",
}


@question_type("biology.posn2569_q72", display_name={"th": "ปริมาตรเลือดที่หัวใจสูบฉีดต่อนาที"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class HeartVolumes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(VOLUME_PANELS), rng.choice(tuple(VOLUME_STEMS))
        return _panel(
            72, VOLUME_STEMS[case], spec, q72.solve(case=case, parts=spec.parts),
            "stroke volume คือปริมาตรสูงสุดลบด้วยปริมาตรต่ำสุดในการเต้นหนึ่งครั้ง",
            "ระบบหมุนเวียนเลือด", "กราฟปริมาตรเลือดในเวนตริเคิลซ้ายใน 3 วินาที สี่ภาพ A ถึง D")


CIRCUIT_STEMS = {
    "divided": "ภาพแสดงระบบหมุนเวียนเลือดของสัตว์มีกระดูกสันหลัง ภาพใดพบในสัตว์ปีกและสัตว์เลี้ยงลูกด้วยน้ำนม",
    "one loop": "ภาพแสดงระบบหมุนเวียนเลือดของสัตว์มีกระดูกสันหลัง ภาพใดเลือดผ่านหัวใจเพียงครั้งเดียว ต่อการไหลครบหนึ่งรอบ",
    "one ventricle": "ภาพแสดงระบบหมุนเวียนเลือดของสัตว์มีกระดูกสันหลัง ภาพใดหัวใจมีสองเอเทรียมและหนึ่งเวนตริเคิล",
    "part wall": "ภาพแสดงระบบหมุนเวียนเลือดของสัตว์มีกระดูกสันหลัง ภาพใดมีผนังกั้นเวนตริเคิลไม่สมบูรณ์ เลือดจึงปนกันได้บางส่วน",
}


@question_type("biology.posn2569_q73", display_name={"th": "ระบบหมุนเวียนเลือดของสัตว์มีกระดูกสันหลัง"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class VertebrateCircuits(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CIRCUIT_PANELS), rng.choice(tuple(CIRCUIT_STEMS))
        return _panel(
            73, CIRCUIT_STEMS[case], spec, q73.solve(case=case, parts=spec.parts),
            "นับเอเทรียมและเวนตริเคิล แล้วดูว่าผนังกั้นเวนตริเคิลปิดสนิทหรือไม่",
            "ระบบหมุนเวียนเลือด", "แผนภาพระบบหมุนเวียนเลือดสี่แบบ A ถึง D")


LYMPH_STEMS = {
    "takes up": "ภาพแสดงของเหลวที่ออกจากเลือดและกลับเข้าสู่เลือด หมายเลขใดรับของเหลวระหว่างเซลล์ และโปรตีนที่รั่วออกจากเลือดเป็นลำดับแรก",
    "node": "ภาพแสดงของเหลวที่ออกจากเลือดและกลับเข้าสู่เลือด หมายเลขใดมีเม็ดเลือดขาวคอยดักจับเชื้อโรคในน้ำเหลือง",
    "return": "ภาพแสดงของเหลวที่ออกจากเลือดและกลับเข้าสู่เลือด หมายเลขใดคือหลอดเลือดที่รับน้ำเหลืองก่อนเข้าสู่หัวใจ",
    "source": "ภาพแสดงของเหลวที่ออกจากเลือดและกลับเข้าสู่เลือด หมายเลขใดเป็นจุดที่ของเหลวถูกดันออกจากเลือดสู่เนื้อเยื่อ",
}


@question_type("biology.posn2569_q74", display_name={"th": "ทางเดินของน้ำเหลือง"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class LymphRoute(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LYMPH_PLATES), rng.choice(tuple(LYMPH_STEMS))
        return _numbered(
            74, LYMPH_STEMS[case], spec, q74.solve(case=case, parts=spec.parts),
            "ไล่ตามลูกศรสีส้มจากเลือด แล้วตามท่อสีเขียวขึ้นไป",
            "ระบบหมุนเวียนเลือด", "ภาพหลอดเลือดฝอย หลอดน้ำเหลือง ต่อมน้ำเหลือง และหลอดเลือดเวน มีหมายเลข 1 ถึง 4")


SKIN_STEMS = {
    "from blood": "ภาพแสดงการอักเสบเมื่อเสี้ยนตำผิวหนัง หมายเลขใดเป็นเม็ดเลือดขาว ที่ลอดผนังหลอดเลือดออกมายังบริเวณอักเสบ",
    "histamine": "ภาพแสดงการอักเสบเมื่อเสี้ยนตำผิวหนัง หมายเลขใดหลั่งฮิสตามีนทำให้หลอดเลือดขยายตัว",
    "swallows": "ภาพแสดงการอักเสบเมื่อเสี้ยนตำผิวหนัง หมายเลขใดเป็นเซลล์ขนาดใหญ่ ที่กลืนกินแบคทีเรียในเนื้อเยื่อ",
    "barrier": "ภาพแสดงการอักเสบเมื่อเสี้ยนตำผิวหนัง หมายเลขใดเป็นด่านแรกที่กั้นไม่ให้เชื้อโรคเข้าสู่ร่างกาย",
}


@question_type("biology.posn2569_q75", display_name={"th": "ภูมิคุ้มกันแบบไม่จำเพาะ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบภูมิคุ้มกัน")
class InflamedSkin(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SKIN_PLATES), rng.choice(tuple(SKIN_STEMS))
        return _numbered(
            75, SKIN_STEMS[case], spec, q75.solve(case=case, parts=spec.parts),
            "ดูว่าสิ่งนั้นอยู่ที่ผิว อยู่ในเนื้อเยื่อ หรือออกมาจากหลอดเลือด",
            "ระบบภูมิคุ้มกัน", "ภาพผิวหนังที่ถูกเสี้ยนตำ มีแบคทีเรียและเซลล์ต่าง ๆ หมายเลข 1 ถึง 4")


IMMUNE_STEMS = {
    "infected": "ภาพแสดงเซลล์ในระบบภูมิคุ้มกันขณะทำงาน ภาพใดเป็นวิธีที่ร่างกายกำจัดไวรัส ที่เข้าไปอยู่ในเซลล์บุผิวแล้ว",
    "antibody": "ภาพแสดงเซลล์ในระบบภูมิคุ้มกันขณะทำงาน ภาพใดเป็นเซลล์ที่หลั่งแอนติบอดีไปจับไวรัสนอกเซลล์",
    "signal": "ภาพแสดงเซลล์ในระบบภูมิคุ้มกันขณะทำงาน ภาพใดเป็น helper T cell ที่กระตุ้นเซลล์ภูมิคุ้มกันชนิดอื่น",
    "swallow": "ภาพแสดงเซลล์ในระบบภูมิคุ้มกันขณะทำงาน ภาพใดเป็นการกำจัดแบคทีเรียด้วยวิธีฟาโกไซโทซิส",
}


@question_type("biology.posn2569_q76", display_name={"th": "เซลล์ในระบบภูมิคุ้มกัน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบภูมิคุ้มกัน")
class ImmuneCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(IMMUNE_PANELS), rng.choice(tuple(IMMUNE_STEMS))
        return _panel(
            76, IMMUNE_STEMS[case], spec, q76.solve(case=case, parts=spec.parts),
            "ดูว่าเซลล์นั้นสัมผัสเซลล์ติดเชื้อ หลั่งสาร หรือกลืนกินเชื้อ",
            "ระบบภูมิคุ้มกัน", "ภาพเซลล์ในระบบภูมิคุ้มกันสี่ภาพ A ถึง D")


ANTIBODY_STEMS = {
    "serum": "กราฟแสดงระดับแอนติบอดีในเลือดของสัตว์ทดลองสี่ตัว เส้นหมายเลขใดเป็นสัตว์ที่ได้รับเซรุ่ม ซึ่งมีแอนติบอดีสำเร็จรูป",
    "booster": "กราฟแสดงระดับแอนติบอดีในเลือดของสัตว์ทดลองสี่ตัว เส้นหมายเลขใดเป็นสัตว์ที่ได้รับวัคซีนสองครั้ง และเซลล์ความจำตอบสนองอย่างรวดเร็ว",
    "one dose": "กราฟแสดงระดับแอนติบอดีในเลือดของสัตว์ทดลองสี่ตัว เส้นหมายเลขใดเป็นสัตว์ที่ได้รับวัคซีนเพียงครั้งเดียว",
    "control": "กราฟแสดงระดับแอนติบอดีในเลือดของสัตว์ทดลองสี่ตัว เส้นหมายเลขใดเป็นสัตว์ในกลุ่มควบคุมที่ได้รับน้ำเกลือ",
}


@question_type("biology.posn2569_q77", display_name={"th": "แอนติบอดีจากเซรุ่มและวัคซีน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบภูมิคุ้มกัน")
class AntibodyLevels(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ANTIBODY_GRAPHS), rng.choice(tuple(ANTIBODY_STEMS))
        return _numbered(
            77, ANTIBODY_STEMS[case], spec, q77.solve(case=case, parts=spec.parts),
            "เซรุ่มให้แอนติบอดีทันทีแต่อยู่ไม่นาน ส่วนวัคซีนต้องใช้เวลาให้ร่างกายสร้างเอง",
            "ระบบภูมิคุ้มกัน", "กราฟระดับแอนติบอดีใน 10 สัปดาห์ สี่เส้น หมายเลข 1 ถึง 4")


HANDLING_STEMS = {
    "drug": "ภาพแสดงการจัดการสารสี่แบบของหน่วยไต จุดสีน้ำเงินคือสาร ภาพใดเป็นกลูโคสเมื่อยายับยั้งตัวขนส่ง SGLT ทำให้ดูดกลับได้เพียงบางส่วน",
    "glucose": "ภาพแสดงการจัดการสารสี่แบบของหน่วยไต จุดสีน้ำเงินคือสาร ภาพใดเป็นกลูโคสในคนปกติ",
    "albumin": "ภาพแสดงการจัดการสารสี่แบบของหน่วยไต จุดสีน้ำเงินคือสาร ภาพใดเป็นอัลบูมินในคนปกติ",
    "creatinine": "ภาพแสดงการจัดการสารสี่แบบของหน่วยไต จุดสีน้ำเงินคือสาร ภาพใดใกล้เคียงกับครีเอทินีน ซึ่งถูกกรองแต่ไม่ถูกดูดกลับ",
}


@question_type("biology.posn2569_q78", display_name={"th": "การกรองและการดูดกลับของหน่วยไต"},
               level=LEVEL, subject=SUBJECT, topic="การรักษาดุลยภาพของร่างกาย")
class NephronHandling(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(HANDLING_PANELS), rng.choice(tuple(HANDLING_STEMS))
        return _panel(
            78, HANDLING_STEMS[case], spec, q78.solve(case=case, parts=spec.parts),
            "ดูว่าสารผ่านการกรองหรือไม่ แล้วดูลูกศรที่กลับเข้าสู่เลือด",
            "การรักษาดุลยภาพของร่างกาย", "ภาพหน่วยไตอย่างง่ายสี่ภาพ A ถึง D แสดงจำนวนสารในเลือดและปัสสาวะ")


DUCT_STEMS = {
    "water in": "ภาพแสดงผลของ ADH ต่อเซลล์ท่อรวมของไต หมายเลขใดคือช่องน้ำ (aquaporin) ที่ทำให้น้ำออกจากท่อรวมเข้าสู่เซลล์",
    "binds": "ภาพแสดงผลของ ADH ต่อเซลล์ท่อรวมของไต หมายเลขใดคือตัวรับที่จับกับ ADH",
    "stores": "ภาพแสดงผลของ ADH ต่อเซลล์ท่อรวมของไต หมายเลขใดเก็บช่องน้ำไว้ และเคลื่อนไปรวมกับเยื่อหุ้มเซลล์เมื่อมี ADH",
    "blood": "ภาพแสดงผลของ ADH ต่อเซลล์ท่อรวมของไต หมายเลขใดรับน้ำที่ดูดกลับ ทำให้ความเข้มข้นของเลือดลดลง",
}


@question_type("biology.posn2569_q79", display_name={"th": "ADH กับการดูดน้ำกลับ"},
               level=LEVEL, subject=SUBJECT, topic="การรักษาดุลยภาพของร่างกาย")
class CollectingDuct(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DUCT_PLATES), rng.choice(tuple(DUCT_STEMS))
        return _numbered(
            79, DUCT_STEMS[case], spec, q79.solve(case=case, parts=spec.parts),
            "ADH มาทางเลือด แต่น้ำมาจากด้านในท่อ ให้ไล่จาก ADH ไปจนถึงลูกศรของน้ำ",
            "การรักษาดุลยภาพของร่างกาย", "ภาพเซลล์ผนังท่อรวมระหว่างด้านในท่อกับเลือด มีหมายเลข 1 ถึง 4")


FLUID_STEMS = {
    "creatinine": "กราฟแสดงความเข้มข้นของสารเทียบกับในพลาสมา ภาพใดเป็นครีเอทินีน ให้สังเกตตัวเลขบนแกนตั้งด้วย",
    "protein": "กราฟแสดงความเข้มข้นของสารเทียบกับในพลาสมา ภาพใดเป็นโปรตีน",
    "glucose": "กราฟแสดงความเข้มข้นของสารเทียบกับในพลาสมา ภาพใดเป็นกลูโคสในคนปกติ",
    "sodium": "กราฟแสดงความเข้มข้นของสารเทียบกับในพลาสมา ภาพใดเป็นโซเดียมไอออน",
}


@question_type("biology.posn2569_q80", display_name={"th": "พลาสมา ของเหลวที่กรองได้ และปัสสาวะ"},
               level=LEVEL, subject=SUBJECT, topic="การรักษาดุลยภาพของร่างกาย")
class FluidLevels(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FLUID_PANELS), rng.choice(tuple(FLUID_STEMS))
        return _panel(
            80, FLUID_STEMS[case], spec, q80.solve(case=case, parts=spec.parts),
            "ถามว่าสารผ่านการกรองหรือไม่ และถูกดูดกลับมากกว่าหรือน้อยกว่าน้ำ",
            "การรักษาดุลยภาพของร่างกาย", "กราฟแท่งความเข้มข้นในพลาสมา ของเหลวที่กรองได้ และปัสสาวะ สี่ภาพ A ถึง D")


INSECT_STEMS = {
    "ganglion": "ภาพแสดงระบบประสาทของแมลง หมายเลขใดคือปมประสาทประจำปล้อง ที่ควบคุมการทำงานของปล้องนั้น",
    "cord": "ภาพแสดงระบบประสาทของแมลง หมายเลขใดคือเส้นประสาทใหญ่ด้านท้อง ซึ่งไม่พบในเอไคโนเดิร์ม",
    "brain": "ภาพแสดงระบบประสาทของแมลง หมายเลขใดคือสมอง ที่เกิดจากปมประสาทหลายปมรวมกัน",
    "leg": "ภาพแสดงระบบประสาทของแมลง หมายเลขใดเป็นส่วนของระบบประสาทรอบนอก",
}


@question_type("biology.posn2569_q81", display_name={"th": "ระบบประสาทของแมลง"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class InsectNerves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(INSECT_PLATES), rng.choice(tuple(INSECT_STEMS))
        return _numbered(
            81, INSECT_STEMS[case], spec, q81.solve(case=case, parts=spec.parts),
            "แมลงมีสมองที่หัว และมีเส้นประสาทใหญ่ทอดไปตามด้านท้องของลำตัว",
            "ระบบประสาท", "ภาพแมลงที่มองเห็นสมอง เส้นประสาทด้านท้อง และปมประสาท หมายเลข 1 ถึง 4")


RETINA_STEMS = {
    "dark and light": "ภาพแสดงชั้นเซลล์ในจอประสาทตา แสงเข้าจากด้านล่าง หมายเลขใดคือเซลล์ที่รับรู้ความมืดและความสว่าง และทำงานได้ดีเมื่อแสงน้อย",
    "colour": "ภาพแสดงชั้นเซลล์ในจอประสาทตา แสงเข้าจากด้านล่าง หมายเลขใดคือเซลล์ที่รับรู้สีเมื่อมีแสงมาก",
    "passes on": "ภาพแสดงชั้นเซลล์ในจอประสาทตา แสงเข้าจากด้านล่าง หมายเลขใดรับสัญญาณจากเซลล์รับแสง แล้วส่งต่อไปยังเซลล์ปมประสาท",
    "stray light": "ภาพแสดงชั้นเซลล์ในจอประสาทตา แสงเข้าจากด้านล่าง หมายเลขใดมีเม็ดสีดูดซับแสง ไม่ให้สะท้อนกลับ",
}


@question_type("biology.posn2569_q82", display_name={"th": "เซลล์ในจอประสาทตา"},
               level=LEVEL, subject=SUBJECT, topic="อวัยวะรับความรู้สึก")
class RetinaCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(RETINA_PLATES), rng.choice(tuple(RETINA_STEMS))
        return _numbered(
            82, RETINA_STEMS[case], spec, q82.solve(case=case, parts=spec.parts),
            "เซลล์รูปแท่งมีจำนวนมากและเรียวยาว เซลล์รูปกรวยปลายแหลมและมีจำนวนน้อยกว่า",
            "อวัยวะรับความรู้สึก", "ภาพชั้นเซลล์ในจอประสาทตา มีเซลล์หมายเลข 1 ถึง 4")


TREE_STEMS = {
    "crocodile": "แผนภาพวิวัฒนาการของสัตว์มีกระดูกสันหลัง ขีดสีส้มคือลักษณะที่เกิดขึ้นใหม่ หมายเลขใดน่าจะเป็นจระเข้",
    "shark": "แผนภาพวิวัฒนาการของสัตว์มีกระดูกสันหลัง ขีดสีส้มคือลักษณะที่เกิดขึ้นใหม่ หมายเลขใดน่าจะเป็นปลาฉลาม",
    "frog": "แผนภาพวิวัฒนาการของสัตว์มีกระดูกสันหลัง ขีดสีส้มคือลักษณะที่เกิดขึ้นใหม่ หมายเลขใดน่าจะเป็นกบ",
    "human": "แผนภาพวิวัฒนาการของสัตว์มีกระดูกสันหลัง ขีดสีส้มคือลักษณะที่เกิดขึ้นใหม่ หมายเลขใดน่าจะเป็นมนุษย์",
}


@question_type("biology.posn2569_q83", display_name={"th": "สายวิวัฒนาการของสัตว์มีกระดูกสันหลัง"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการของสิ่งมีชีวิต")
class VertebrateTree(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TREE_PLATES), rng.choice(tuple(TREE_STEMS))
        return _numbered(
            83, TREE_STEMS[case], spec, q83.solve(case=case, parts=spec.parts),
            "ไล่จากรากของแผนภาพไปยังปลายกิ่ง แล้วจดลักษณะที่ผ่านระหว่างทาง",
            "วิวัฒนาการของสิ่งมีชีวิต", "แผนภาพกิ่งก้านของสัตว์มีกระดูกสันหลังเจ็ดกลุ่ม สี่กลุ่มเป็นหมายเลข 1 ถึง 4")


REFLEX_STEMS = {
    "central": "ภาพแสดงรีเฟล็กซ์เมื่อนิ้วแตะของร้อน หมายเลขใดคือเซลล์ประสาท ที่อยู่ในระบบประสาทส่วนกลางทั้งเซลล์",
    "first": "ภาพแสดงรีเฟล็กซ์เมื่อนิ้วแตะของร้อน หมายเลขใดคือเซลล์ประสาทรับความรู้สึก",
    "out": "ภาพแสดงรีเฟล็กซ์เมื่อนิ้วแตะของร้อน หมายเลขใดคือเซลล์ประสาทสั่งการ",
    "acts": "ภาพแสดงรีเฟล็กซ์เมื่อนิ้วแตะของร้อน หมายเลขใดคือหน่วยปฏิบัติงานที่ทำให้มือกระตุกกลับ",
}


@question_type("biology.posn2569_q84", display_name={"th": "เส้นทางของรีเฟล็กซ์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class ReflexArc(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(REFLEX_PLATES), rng.choice(tuple(REFLEX_STEMS))
        return _numbered(
            84, REFLEX_STEMS[case], spec, q84.solve(case=case, parts=spec.parts),
            "ไล่ลูกศรจากนิ้วเข้าไปในไขสันหลัง แล้วกลับออกมา",
            "ระบบประสาท", "ภาพเส้นทางประสาทจากนิ้วผ่านไขสันหลังไปยังกล้ามเนื้อ หมายเลข 1 ถึง 4")


HEARING_STEMS = {
    "receptor": "ภาพแสดงโครงสร้างในท่อคอเคลียของหูส่วนใน หมายเลขใดคือเซลล์ขน ที่เปลี่ยนการสั่นเป็นสัญญาณประสาท",
    "shakes": "ภาพแสดงโครงสร้างในท่อคอเคลียของหูส่วนใน หมายเลขใดคือเยื่อฐานที่สั่นตามของเหลวในคอเคลีย",
    "lid": "ภาพแสดงโครงสร้างในท่อคอเคลียของหูส่วนใน หมายเลขใดคือเยื่อด้านบนที่แตะขนของเซลล์ แล้วทำให้ขนเอนไปมา",
    "to the brain": "ภาพแสดงโครงสร้างในท่อคอเคลียของหูส่วนใน หมายเลขใดนำสัญญาณไปยังสมอง",
}


@question_type("biology.posn2569_q85", display_name={"th": "เซลล์รับเสียงในคอเคลีย"},
               level=LEVEL, subject=SUBJECT, topic="อวัยวะรับความรู้สึก")
class HearingCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(HEARING_PLATES), rng.choice(tuple(HEARING_STEMS))
        return _numbered(
            85, HEARING_STEMS[case], spec, q85.solve(case=case, parts=spec.parts),
            "การสั่นเริ่มจากด้านล่าง ดันเซลล์ขึ้นไปชนเยื่อด้านบน",
            "อวัยวะรับความรู้สึก", "ภาพอวัยวะรับเสียงในคอเคลีย มีหมายเลข 1 ถึง 4")


SWIMMER_STEMS = {
    "inside membrane": "ภาพแสดงการเคลื่อนที่ของเซลล์ ภาพใดเคลื่อนที่ด้วยแฟลเจลลัม ที่มีไมโครทิวบูลอยู่ภายในเยื่อหุ้มเซลล์",
    "cilia": "ภาพแสดงการเคลื่อนที่ของเซลล์ ภาพใดเคลื่อนที่ด้วยซิเลียจำนวนมากที่โบกพัดเป็นจังหวะ",
    "turns": "ภาพแสดงการเคลื่อนที่ของเซลล์ ภาพใดเคลื่อนที่ด้วยแฟลเจลลัม ที่หมุนด้วยมอเตอร์ที่ผนังเซลล์",
    "flows": "ภาพแสดงการเคลื่อนที่ของเซลล์ ภาพใดเคลื่อนที่ด้วยเท้าเทียม ที่เกิดจากการต่อสายแอกติน",
}


@question_type("biology.posn2569_q86", display_name={"th": "การเคลื่อนที่ของเซลล์"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสิ่งมีชีวิต")
class CellSwimmers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SWIMMER_PANELS), rng.choice(tuple(SWIMMER_STEMS))
        return _panel(
            86, SWIMMER_STEMS[case], spec, q86.solve(case=case, parts=spec.parts),
            "ดูว่าสิ่งที่ใช้เคลื่อนที่มีกี่เส้น โบกพัดหรือหมุน และมีเยื่อหุ้มหรือไม่",
            "การเคลื่อนที่ของสิ่งมีชีวิต", "ภาพเซลล์ที่เคลื่อนที่ได้สี่ชนิด A ถึง D")


GUT_MOVE_STEMS = {
    "like a worm": "ภาพแสดงการเคลื่อนไหวของลำไส้เล็ก ภาพใดเป็นคลื่นการหดตัวที่ดันอาหารไปข้างหน้า คล้ายคลื่นการหดตัวของไส้เดือนดิน",
    "mixes": "ภาพแสดงการเคลื่อนไหวของลำไส้เล็ก ภาพใดบีบเป็นช่วง ๆ เพื่อคลุกเคล้าอาหารกับน้ำย่อย",
    "shortens": "ภาพแสดงการเคลื่อนไหวของลำไส้เล็ก ภาพใดกล้ามเนื้อตามยาวหดตัว ทำให้ลำไส้สั้นและกว้างขึ้น",
    "rest": "ภาพแสดงการเคลื่อนไหวของลำไส้เล็ก ภาพใดกล้ามเนื้อวงและกล้ามเนื้อตามยาวคลายตัวทั้งคู่",
}


@question_type("biology.posn2569_q87", display_name={"th": "การเคลื่อนไหวของลำไส้เล็ก"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสิ่งมีชีวิต")
class GutMovements(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GUT_MOVE_PANELS), rng.choice(tuple(GUT_MOVE_STEMS))
        return _panel(
            87, GUT_MOVE_STEMS[case], spec, q87.solve(case=case, parts=spec.parts),
            "กล้ามเนื้อวงทำให้ลำไส้แคบลง กล้ามเนื้อตามยาวทำให้ลำไส้สั้นลง",
            "การเคลื่อนที่ของสิ่งมีชีวิต", "ภาพลำไส้เล็กตัดตามยาวสี่ภาพ A ถึง D แสดงการหดตัวต่างกัน")


BRIDGE_STEMS = {
    "dead": "ภาพแสดงหัวไมโอซินกับสายแอกตินในกล้ามเนื้อ ภาพใดอธิบายการแข็งเกร็งของกล้ามเนื้อหลังเสียชีวิต",
    "lets go": "ภาพแสดงหัวไมโอซินกับสายแอกตินในกล้ามเนื้อ ภาพใดเป็นขณะที่ ATP ทำให้หัวไมโอซินหลุดจากแอกติน",
    "ready": "ภาพแสดงหัวไมโอซินกับสายแอกตินในกล้ามเนื้อ ภาพใดเป็นขณะที่ ATP ถูกสลายแล้ว และหัวไมโอซินพร้อมจับแอกติน",
    "pulls": "ภาพแสดงหัวไมโอซินกับสายแอกตินในกล้ามเนื้อ ภาพใดเป็นขณะที่หัวไมโอซินดึงสายแอกตินให้เคลื่อนที่",
}


@question_type("biology.posn2569_q88", display_name={"th": "วัฏจักรการหดตัวของกล้ามเนื้อ"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสิ่งมีชีวิต")
class CrossBridges(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BRIDGE_PANELS), rng.choice(tuple(BRIDGE_STEMS))
        return _panel(
            88, BRIDGE_STEMS[case], spec, q88.solve(case=case, parts=spec.parts),
            "ดูว่าหัวไมโอซินจับแอกตินหรือไม่ และมีสารใดเกาะอยู่",
            "การเคลื่อนที่ของสิ่งมีชีวิต", "ภาพหัวไมโอซินและสายแอกตินสี่ภาพ A ถึง D")


THYROID_STEMS = {
    "calcium": "ภาพแสดงเนื้อเยื่อต่อมไทรอยด์ หมายเลขใดคือเซลล์ที่สร้างแคลซิโทนิน ซึ่งช่วยลดแคลเซียมในเลือด",
    "thyroxine": "ภาพแสดงเนื้อเยื่อต่อมไทรอยด์ หมายเลขใดคือเซลล์ที่สร้างไทรอกซิน ซึ่งควบคุมอัตราเมแทบอลิซึม",
    "store": "ภาพแสดงเนื้อเยื่อต่อมไทรอยด์ หมายเลขใดเก็บสารตั้งต้นของไทรอกซินไว้นอกเซลล์",
    "carry": "ภาพแสดงเนื้อเยื่อต่อมไทรอยด์ หมายเลขใดรับฮอร์โมนไปส่งทั่วร่างกาย",
}


@question_type("biology.posn2569_q89", display_name={"th": "เซลล์ในต่อมไทรอยด์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class ThyroidTissue(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(THYROID_PLATES), rng.choice(tuple(THYROID_STEMS))
        return _numbered(
            89, THYROID_STEMS[case], spec, q89.solve(case=case, parts=spec.parts),
            "เซลล์ที่เรียงเป็นวงสร้างไทรอกซิน ส่วนเซลล์ระหว่างวงสร้างฮอร์โมนอีกชนิดหนึ่ง",
            "ระบบต่อมไร้ท่อ", "ภาพเนื้อเยื่อต่อมไทรอยด์จากกล้องจุลทรรศน์ มีหมายเลข 1 ถึง 4")


AXIS_STEMS = {
    "top": "กราฟแสดงระดับ TRH, TSH และไทรอกซิน (T₄) ในเลือด ภาพใดเป็นผู้ป่วยที่ไฮโพทาลามัสผิดปกติ",
    "middle": "กราฟแสดงระดับ TRH, TSH และไทรอกซิน (T₄) ในเลือด ภาพใดเป็นผู้ป่วยที่ต่อมใต้สมองส่วนหน้าผิดปกติ",
    "bottom": "กราฟแสดงระดับ TRH, TSH และไทรอกซิน (T₄) ในเลือด ภาพใดเป็นผู้ป่วยที่ต่อมไทรอยด์สร้างไทรอกซินได้น้อย",
    "too much": "กราฟแสดงระดับ TRH, TSH และไทรอกซิน (T₄) ในเลือด ภาพใดเป็นผู้ป่วยที่ต่อมไทรอยด์สร้างไทรอกซินมากเกินไป",
}


@question_type("biology.posn2569_q90", display_name={"th": "ความผิดปกติของแกนฮอร์โมนไทรอยด์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class HormoneAxis(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(AXIS_PANELS), rng.choice(tuple(AXIS_STEMS))
        return _panel(
            90, AXIS_STEMS[case], spec, q90.solve(case=case, parts=spec.parts),
            "หาฮอร์โมนตัวแรกที่ผิดปกติ แล้วดูการยับยั้งย้อนกลับจากไทรอกซิน",
            "ระบบต่อมไร้ท่อ", "กราฟแท่งแนวนอนของ TRH, TSH และ T₄ สี่ภาพ A ถึง D")


RECEPTOR_STEMS = {
    "steroid": "ภาพแสดงตัวรับสัญญาณของเซลล์ ภาพใดเป็นตัวรับของโพรเจสเทอโรน ซึ่งเป็นสเตอรอยด์",
    "adrenaline": "ภาพแสดงตัวรับสัญญาณของเซลล์ ภาพใดเป็นตัวรับของอะดรีนาลิน ซึ่งทำงานผ่าน G protein และ cAMP",
    "insulin": "ภาพแสดงตัวรับสัญญาณของเซลล์ ภาพใดเป็นตัวรับของอินซูลิน ซึ่งเติมหมู่ฟอสเฟตให้โปรตีน",
    "ions": "ภาพแสดงตัวรับสัญญาณของเซลล์ ภาพใดเป็นตัวรับที่เปิดช่องให้ไอออนไหลเข้าเซลล์",
}


@question_type("biology.posn2569_q91", display_name={"th": "ตำแหน่งของตัวรับฮอร์โมน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class ReceptorKinds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(RECEPTOR_PANELS), rng.choice(tuple(RECEPTOR_STEMS))
        return _panel(
            91, RECEPTOR_STEMS[case], spec, q91.solve(case=case, parts=spec.parts),
            "ฮอร์โมนสเตอรอยด์ละลายในไขมัน จึงผ่านเยื่อหุ้มเซลล์ได้",
            "ระบบต่อมไร้ท่อ", "ภาพตัวรับสัญญาณสี่แบบ A ถึง D บนเยื่อหุ้มเซลล์หรือภายในเซลล์")


CALCIUM_STEMS = {
    "from food": "ภาพแสดงการรักษาระดับแคลเซียมในเลือด หมายเลขใดดูดซึมแคลเซียมจากอาหารมากขึ้น โดยอาศัยวิตามินดี",
    "bone": "ภาพแสดงการรักษาระดับแคลเซียมในเลือด หมายเลขใดคือเซลล์ที่สลายกระดูก เพื่อปล่อยแคลเซียมสู่เลือด",
    "kidney": "ภาพแสดงการรักษาระดับแคลเซียมในเลือด หมายเลขใดดูดแคลเซียมกลับ จากของเหลวที่จะกลายเป็นปัสสาวะ",
    "gland": "ภาพแสดงการรักษาระดับแคลเซียมในเลือด หมายเลขใดหลั่งฮอร์โมน PTH เมื่อแคลเซียมในเลือดต่ำ",
}


@question_type("biology.posn2569_q92", display_name={"th": "การรักษาระดับแคลเซียมในเลือด"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class CalciumBalance(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CALCIUM_PLATES), rng.choice(tuple(CALCIUM_STEMS))
        return _numbered(
            92, CALCIUM_STEMS[case], spec, q92.solve(case=case, parts=spec.parts),
            "PTH ทำให้แคลเซียมในเลือดสูงขึ้น ไล่ดูลูกศรที่นำแคลเซียมเข้าสู่เลือด",
            "ระบบต่อมไร้ท่อ", "ภาพต่อม กระดูก ท่อหน่วยไต และลำไส้ที่ช่วยเพิ่มแคลเซียมในเลือด หมายเลข 1 ถึง 4")


EGG_LINE_STEMS = {
    "eighty": "สัตว์ชนิดหนึ่งมี 2n = 6 เซลล์ไข่แต่ละเซลล์มีดีเอ็นเอ 20 pg ภาพใดเป็นเซลล์ที่มีดีเอ็นเอ 80 pg",
    "forty, 2n": "สัตว์ชนิดหนึ่งมี 2n = 6 เซลล์ไข่แต่ละเซลล์มีดีเอ็นเอ 20 pg ภาพใดเป็นเซลล์ที่มีโครโมโซม 6 แท่ง และมีดีเอ็นเอ 40 pg",
    "forty, n": "สัตว์ชนิดหนึ่งมี 2n = 6 เซลล์ไข่แต่ละเซลล์มีดีเอ็นเอ 20 pg ภาพใดเป็นเซลล์ที่มีโครโมโซม 3 แท่ง และมีดีเอ็นเอ 40 pg",
    "twenty": "สัตว์ชนิดหนึ่งมี 2n = 6 เซลล์ไข่แต่ละเซลล์มีดีเอ็นเอ 20 pg ภาพใดเป็นเซลล์ไข่ที่แบ่งแบบไมโอซิสเสร็จแล้ว",
}


@question_type("biology.posn2569_q93", display_name={"th": "โครโมโซมและดีเอ็นเอในการสร้างไข่"},
               level=LEVEL, subject=SUBJECT, topic="การแบ่งเซลล์แบบไมโอซิส")
class EggLine(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EGG_LINE_PANELS), rng.choice(tuple(EGG_LINE_STEMS))
        return _panel(
            93, EGG_LINE_STEMS[case], spec, q93.solve(case=case, parts=spec.parts),
            "นับจำนวนโครมาทิด ปริมาณดีเอ็นเอแปรตามจำนวนโครมาทิด",
            "การแบ่งเซลล์แบบไมโอซิส", "ภาพเซลล์สี่ภาพ A ถึง D มีจำนวนโครโมโซมและโครมาทิดต่างกัน")


CYCLE_STEMS = {
    "feedback": "กราฟแสดงระดับฮอร์โมนในรอบประจำเดือน หมายเลขใดเพิ่มสูงก่อนวันตกไข่ แล้วกระตุ้นการหลั่ง LH แบบป้อนกลับทางบวก",
    "ovulation": "กราฟแสดงระดับฮอร์โมนในรอบประจำเดือน หมายเลขใดคือฮอร์โมนที่เหนี่ยวนำให้ไข่ตก",
    "luteum": "กราฟแสดงระดับฮอร์โมนในรอบประจำเดือน หมายเลขใดสร้างจากคอร์ปัสลูเทียมเป็นหลัก และทำให้เยื่อบุมดลูกพร้อมรับการฝังตัว",
    "early": "กราฟแสดงระดับฮอร์โมนในรอบประจำเดือน หมายเลขใดกระตุ้นให้ฟอลลิเคิลเจริญในช่วงต้นรอบ",
}


@question_type("biology.posn2569_q94", display_name={"th": "ฮอร์โมนในรอบประจำเดือน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบสืบพันธุ์ของมนุษย์")
class CycleHormones(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CYCLE_GRAPHS), rng.choice(tuple(CYCLE_STEMS))
        return _numbered(
            94, CYCLE_STEMS[case], spec, q94.solve(case=case, parts=spec.parts),
            "หาวันที่แต่ละเส้นสูงที่สุด ไข่ตกประมาณวันที่ 14",
            "ระบบสืบพันธุ์ของมนุษย์", "กราฟฮอร์โมนสี่ชนิดตลอด 28 วัน หมายเลข 1 ถึง 4 พร้อมความหนาของเยื่อบุมดลูก")


FERTILISING_STEMS = {
    "pouch": "ภาพแสดงบริเวณที่ไข่ของสัตว์ได้รับการผสม ภาพใดไข่ได้รับการผสมในถุงปิดของเพศผู้ จึงใช้อสุจิเพียงเล็กน้อย",
    "open": "ภาพแสดงบริเวณที่ไข่ของสัตว์ได้รับการผสม ภาพใดอสุจิเจือจางในน้ำมากที่สุด จึงต้องปล่อยอสุจิจำนวนมาก",
    "inside": "ภาพแสดงบริเวณที่ไข่ของสัตว์ได้รับการผสม ภาพใดเป็นการปฏิสนธิภายในร่างกายของเพศเมีย",
    "nest": "ภาพแสดงบริเวณที่ไข่ของสัตว์ได้รับการผสม ภาพใดเป็นการปฏิสนธิภายนอก โดยวางไข่รวมกันที่พื้นน้ำ",
}


@question_type("biology.posn2569_q95", display_name={"th": "บริเวณที่เกิดการปฏิสนธิในสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="พฤติกรรมของสัตว์")
class FertilisingPlaces(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FERTILISING_PANELS), rng.choice(tuple(FERTILISING_STEMS))
        return _panel(
            95, FERTILISING_STEMS[case], spec, q95.solve(case=case, parts=spec.parts),
            "ดูว่าไข่กับอสุจิอยู่ในที่ปิดหรือกระจายอยู่ในน้ำ",
            "พฤติกรรมของสัตว์", "ภาพม้าน้ำ ปลา และฉลาม A ถึง D แสดงบริเวณที่ไข่พบอสุจิ")


CUCKOO_STEMS = {
    "pushes": "ภาพแสดงการทดลองกับลูกนกคัคคูที่เพิ่งฟักและยังไม่ลืมตา ภาพใดลูกนกจะแสดงพฤติกรรมดันวัตถุออกจากรัง",
    "sight": "ภาพแสดงการทดลองกับลูกนกคัคคูที่เพิ่งฟักและยังไม่ลืมตา ภาพใดทดสอบว่าการมองเห็นวัตถุกลมเป็นสิ่งเร้าหรือไม่",
    "sound": "ภาพแสดงการทดลองกับลูกนกคัคคูที่เพิ่งฟักและยังไม่ลืมตา ภาพใดทดสอบว่าเสียงร้องของลูกนกตัวอื่นเป็นสิ่งเร้าหรือไม่",
    "hunger": "ภาพแสดงการทดลองกับลูกนกคัคคูที่เพิ่งฟักและยังไม่ลืมตา ภาพใดทดสอบว่าความหิวอย่างเดียวเป็นสิ่งเร้าหรือไม่",
}


@question_type("biology.posn2569_q96", display_name={"th": "สิ่งเร้าของลูกนกคัคคู"},
               level=LEVEL, subject=SUBJECT, topic="พฤติกรรมของสัตว์")
class CuckooTests(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CUCKOO_PANELS), rng.choice(tuple(CUCKOO_STEMS))
        return _panel(
            96, CUCKOO_STEMS[case], spec, q96.solve(case=case, parts=spec.parts),
            "ลูกนกยังไม่ลืมตาและใช้หลังดันไข่ สิ่งเร้าจึงควรสัมผัสกับบริเวณนั้น",
            "พฤติกรรมของสัตว์", "ภาพลูกนกในรังสี่ภาพ A ถึง D ได้รับสิ่งเร้าต่างกัน")


GASTRULA_STEMS = {
    "bird": "ภาพแสดงระยะแกสทรูลาของสัตว์ ภาพใดเป็นเอ็มบริโอของสัตว์ปีก ซึ่งเจริญเป็นแผ่นอยู่บนไข่แดงก้อนใหญ่",
    "urchin": "ภาพแสดงระยะแกสทรูลาของสัตว์ ภาพใดเป็นเม่นทะเล ซึ่งผนังชั้นเดียวบุ๋มเข้าไปเป็นท่อ",
    "frog": "ภาพแสดงระยะแกสทรูลาของสัตว์ ภาพใดเป็นกบ ซึ่งมีเซลล์สะสมไข่แดงอัดอยู่ด้านล่าง และโผล่ที่บลาสโทพอร์",
    "mammal": "ภาพแสดงระยะแกสทรูลาของสัตว์ ภาพใดเป็นสัตว์เลี้ยงลูกด้วยน้ำนม ซึ่งฝังตัวอยู่ในมดลูก",
}


@question_type("biology.posn2569_q97", display_name={"th": "ระยะแกสทรูลาของสัตว์ต่างชนิด"},
               level=LEVEL, subject=SUBJECT, topic="การเจริญของเอ็มบริโอ")
class GastrulaKinds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GASTRULA_PANELS), rng.choice(tuple(GASTRULA_STEMS))
        return _panel(
            97, GASTRULA_STEMS[case], spec, q97.solve(case=case, parts=spec.parts),
            "ดูปริมาณไข่แดง และดูว่าเซลล์เคลื่อนเข้าไปด้านในทางใด",
            "การเจริญของเอ็มบริโอ", "ภาพตัดขวางเอ็มบริโอระยะแกสทรูลาสี่ภาพ A ถึง D")


TESTIS_STEMS = {
    "sertoli": "ภาพแสดงหลอดสร้างอสุจิ และระดับฮอร์โมนของชายสี่คน (T คือเทสโทสเทอโรน Inh. คืออินฮิบิน) ภาพใดเป็นชายที่เซลล์เซอร์โทไลเสียหาย",
    "leydig": "ภาพแสดงหลอดสร้างอสุจิ และระดับฮอร์โมนของชายสี่คน (T คือเทสโทสเทอโรน Inh. คืออินฮิบิน) ภาพใดเป็นชายที่เซลล์เลย์ดิกเสียหาย",
    "pituitary": "ภาพแสดงหลอดสร้างอสุจิ และระดับฮอร์โมนของชายสี่คน (T คือเทสโทสเทอโรน Inh. คืออินฮิบิน) ภาพใดเป็นชายที่ต่อมใต้สมองส่วนหน้าหลั่งฮอร์โมนได้น้อย",
    "healthy": "ภาพแสดงหลอดสร้างอสุจิ และระดับฮอร์โมนของชายสี่คน (T คือเทสโทสเทอโรน Inh. คืออินฮิบิน) ภาพใดเป็นชายที่สร้างอสุจิได้ตามปกติ",
}


@question_type("biology.posn2569_q98", display_name={"th": "การควบคุมการสร้างอสุจิด้วยฮอร์โมน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบสืบพันธุ์ของมนุษย์")
class TestisCases(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TESTIS_PANELS), rng.choice(tuple(TESTIS_STEMS))
        return _panel(
            98, TESTIS_STEMS[case], spec, q98.solve(case=case, parts=spec.parts),
            "อินฮิบินยับยั้ง FSH ส่วนเทสโทสเทอโรนยับยั้ง LH",
            "ระบบสืบพันธุ์ของมนุษย์", "ภาพตัดขวางหลอดสร้างอสุจิและกราฟแท่งฮอร์โมนของชายสี่คน A ถึง D")


FLY_CELL_STEMS = {
    "male": "ภาพแสดงโครโมโซมในเซลล์ของแมลงหวี่ ภาพใดเป็นเซลล์ของตัวที่สร้างเซลล์สืบพันธุ์ได้ 2 แบบ คือ 3 + X และ 3 + Y",
    "female": "ภาพแสดงโครโมโซมในเซลล์ของแมลงหวี่ ภาพใดเป็นเซลล์ร่างกายของเพศเมีย",
    "egg": "ภาพแสดงโครโมโซมในเซลล์ของแมลงหวี่ ภาพใดเป็นเซลล์ไข่ปกติ",
    "son": "ภาพแสดงโครโมโซมในเซลล์ของแมลงหวี่ ภาพใดเป็นเซลล์สืบพันธุ์ ที่ผสมกับไข่ปกติแล้วได้ลูกเพศผู้",
}


@question_type("biology.posn2569_q99", display_name={"th": "โครโมโซมของแมลงหวี่"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะทางพันธุกรรม")
class FlyCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FLY_CELL_PANELS), rng.choice(tuple(FLY_CELL_STEMS))
        return _panel(
            99, FLY_CELL_STEMS[case], spec, q99.solve(case=case, parts=spec.parts),
            "แมลงหวี่มี 2n = 8 เพศผู้เป็น XY เพศเมียเป็น XX",
            "การถ่ายทอดลักษณะทางพันธุกรรม", "ภาพโครโมโซมของแมลงหวี่ในเซลล์สี่ภาพ A ถึง D")


CLAM_STEMS = {
    "best": "กราฟแสดงพลังงานที่นากทะเลได้จากหอยแต่ละขนาด และพลังงานที่ใช้ นากทะเลควรเลือกหอยหมายเลขใด ตามหลักการคัดเลือกโดยธรรมชาติ",
    "loses": "กราฟแสดงพลังงานที่นากทะเลได้จากหอยแต่ละขนาด และพลังงานที่ใช้ หอยหมายเลขใดกินแล้วเสียพลังงานมากกว่าที่ได้รับ",
    "eighteen": "กราฟแสดงพลังงานที่นากทะเลได้จากหอยแต่ละขนาด และพลังงานที่ใช้ หอยหมายเลขใดให้พลังงานสุทธิ 18 kJ",
    "four": "กราฟแสดงพลังงานที่นากทะเลได้จากหอยแต่ละขนาด และพลังงานที่ใช้ หอยหมายเลขใดให้พลังงานสุทธิ 4 kJ",
}


@question_type("biology.posn2569_q100", display_name={"th": "การเลือกอาหารให้ได้พลังงานสุทธิสูงสุด"},
               level=LEVEL, subject=SUBJECT, topic="พฤติกรรมของสัตว์")
class ClamEnergy(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CLAM_CHARTS), rng.choice(tuple(CLAM_STEMS))
        return _numbered(
            100, CLAM_STEMS[case], spec, q100.solve(case=case, parts=spec.parts),
            "พลังงานสุทธิ = พลังงานที่ได้จากเนื้อหอย − พลังงานที่ใช้",
            "พฤติกรรมของสัตว์", "กราฟแท่งพลังงานที่ได้และพลังงานที่ใช้ของหอยสี่ขนาด หมายเลข 1 ถึง 4")


PARTNER_STEMS = {
    "nodule": "ภาพแสดงแบคทีเรียสี่ชนิด ภาพใดตรึงไนโตรเจนอยู่ในปมรากของพืชตระกูลถั่ว",
    "azolla": "ภาพแสดงแบคทีเรียสี่ชนิด ภาพใดตรึงไนโตรเจนในเฮเทอโรซิสต์ และอาศัยอยู่ในใบแหนแดง",
    "spiral": "ภาพแสดงแบคทีเรียสี่ชนิด ภาพใดเป็นสไปโรคีต",
    "cluster": "ภาพแสดงแบคทีเรียสี่ชนิด ภาพใดเป็น Staphylococcus",
}


@question_type("biology.posn2569_q101", display_name={"th": "แบคทีเรียที่อยู่ร่วมกับพืช"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class NitrogenPartners(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PARTNER_PANELS), rng.choice(tuple(PARTNER_STEMS))
        return _panel(
            101, PARTNER_STEMS[case], spec, q101.solve(case=case, parts=spec.parts),
            "ดูรูปร่างของเซลล์ และดูว่าอยู่ในส่วนใดของพืชหรือไม่",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพแบคทีเรียสี่ชนิด A ถึง D บางชนิดอยู่ในพืช")


PROTIST_LIGHT_STEMS = {
    "euglena": "ภาพแสดงยูแคริโอตขนาดเล็กสี่ชนิด ภาพใดเป็นเซลล์เดียวที่สังเคราะห์ด้วยแสงได้ และว่ายน้ำด้วยแฟลเจลลัม",
    "cannot": "ภาพแสดงยูแคริโอตขนาดเล็กสี่ชนิด ภาพใดสังเคราะห์ด้วยแสงไม่ได้",
    "ribbon": "ภาพแสดงยูแคริโอตขนาดเล็กสี่ชนิด ภาพใดเป็นสายของเซลล์ที่มีคลอโรพลาสต์เป็นเกลียว",
    "colony": "ภาพแสดงยูแคริโอตขนาดเล็กสี่ชนิด ภาพใดเป็นกลุ่มเซลล์ทรงกลม ที่มีกลุ่มเซลล์รุ่นลูกอยู่ภายใน",
}


@question_type("biology.posn2569_q102", display_name={"th": "ยูแคริโอตที่สังเคราะห์ด้วยแสงได้"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class LightProtists(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PROTIST_LIGHT_PANELS), rng.choice(tuple(PROTIST_LIGHT_STEMS))
        return _panel(
            102, PROTIST_LIGHT_STEMS[case], spec, q102.solve(case=case, parts=spec.parts),
            "มองหาคลอโรพลาสต์สีเขียว แล้วดูว่าเซลล์อยู่เดี่ยวหรือรวมกัน",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพยูแคริโอตสี่ชนิด A ถึง D")


ROT_STEMS = {
    "white": "ภาพแสดงเนื้อไม้ และร้อยละของลิกนินกับเซลลูโลสที่เหลืออยู่ ภาพใดเกิดจากราไวต์รอต (white rot) ที่ย่อยลิกนินเป็นหลัก",
    "brown": "ภาพแสดงเนื้อไม้ และร้อยละของลิกนินกับเซลลูโลสที่เหลืออยู่ ภาพใดเกิดจากราที่ย่อยเซลลูโลสเป็นหลัก",
    "both": "ภาพแสดงเนื้อไม้ และร้อยละของลิกนินกับเซลลูโลสที่เหลืออยู่ ภาพใดทั้งลิกนินและเซลลูโลสถูกย่อยไปเกินครึ่ง",
    "sound": "ภาพแสดงเนื้อไม้ และร้อยละของลิกนินกับเซลลูโลสที่เหลืออยู่ ภาพใดเป็นเนื้อไม้ที่ยังไม่ถูกราย่อย",
}


@question_type("biology.posn2569_q103", display_name={"th": "การย่อยสลายเนื้อไม้ของรา"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class RottingWood(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ROT_PANELS), rng.choice(tuple(ROT_STEMS))
        return _panel(
            103, ROT_STEMS[case], spec, q103.solve(case=case, parts=spec.parts),
            "ลิกนินมีสีน้ำตาล เซลลูโลสมีสีขาว",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพเนื้อไม้สี่ก้อน A ถึง D พร้อมกราฟแท่งลิกนินและเซลลูโลสที่เหลือ")


ALGA_STEMS = {
    "red": "ภาพแสดงสาหร่ายสี่ชนิดและรงควัตถุ (Chl คือคลอโรฟิลล์) ภาพใดเป็นสาหร่ายสีแดง",
    "green": "ภาพแสดงสาหร่ายสี่ชนิดและรงควัตถุ (Chl คือคลอโรฟิลล์) ภาพใดเป็นสาหร่ายสีเขียว ซึ่งมีรงควัตถุเหมือนพืชบก",
    "diatom": "ภาพแสดงสาหร่ายสี่ชนิดและรงควัตถุ (Chl คือคลอโรฟิลล์) ภาพใดเป็นไดอะตอม ซึ่งมีผนังเซลล์เป็นซิลิกา",
    "kelp": "ภาพแสดงสาหร่ายสี่ชนิดและรงควัตถุ (Chl คือคลอโรฟิลล์) ภาพใดเป็นสาหร่ายสีน้ำตาลขนาดใหญ่ที่มีถุงลม",
}


@question_type("biology.posn2569_q104", display_name={"th": "รงควัตถุของสาหร่าย"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class AlgalPigments(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ALGA_PANELS), rng.choice(tuple(ALGA_STEMS))
        return _panel(
            104, ALGA_STEMS[case], spec, q104.solve(case=case, parts=spec.parts),
            "สาหร่ายทุกกลุ่มในภาพมีคลอโรฟิลล์ เอ และแคโรทีนอยด์ จึงต้องดูรงควัตถุที่เหลือ",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพสาหร่ายสี่ชนิด A ถึง D พร้อมชื่อรงควัตถุ")


LIVERWORT_STEMS = {
    "spore": "ภาพแสดงวัฏจักรชีวิตของลิเวอร์เวิร์ต หมายเลขใดเป็นเซลล์เดี่ยวที่ได้จากไมโอซิส และงอกเป็นแกมีโทไฟต์",
    "2n": "ภาพแสดงวัฏจักรชีวิตของลิเวอร์เวิร์ต หมายเลขใดเป็นระยะสปอโรไฟต์ (2n) เช่นเดียวกับต้นเฟิร์น",
    "main": "ภาพแสดงวัฏจักรชีวิตของลิเวอร์เวิร์ต หมายเลขใดเป็นแกมีโทไฟต์แผ่นแบน ที่เด่นที่สุดในวัฏจักรชีวิต",
    "stalk": "ภาพแสดงวัฏจักรชีวิตของลิเวอร์เวิร์ต หมายเลขใดเป็นส่วนที่ชูอาร์คีโกเนียมขึ้นเหนือทัลลัส",
}


@question_type("biology.posn2569_q105", display_name={"th": "วัฏจักรชีวิตของลิเวอร์เวิร์ต"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class LiverwortLife(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LIVERWORT_PLATES), rng.choice(tuple(LIVERWORT_STEMS))
        return _numbered(
            105, LIVERWORT_STEMS[case], spec, q105.solve(case=case, parts=spec.parts),
            "ในพืชกลุ่มนี้ ต้นที่เห็นเด่นชัดเป็นแกมีโทไฟต์ (n)",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพลิเวอร์เวิร์ตและภาพขยายอับสปอร์ มีหมายเลข 1 ถึง 4")


CYCAD_STEMS = {
    "embryo": "ภาพแสดงเมล็ดปรงตัดตามยาว ที่ติดอยู่บนแผ่นใบของโคน หมายเลขใดคือสปอโรไฟต์รุ่นใหม่ ที่เจริญอยู่บนแกมีโทไฟต์",
    "n": "ภาพแสดงเมล็ดปรงตัดตามยาว ที่ติดอยู่บนแผ่นใบของโคน หมายเลขใดคือเนื้อเยื่อแกมีโทไฟต์ (n) ที่สะสมอาหาร",
    "coat": "ภาพแสดงเมล็ดปรงตัดตามยาว ที่ติดอยู่บนแผ่นใบของโคน หมายเลขใดคือเนื้อเยื่อของต้นแม่ที่หุ้มเมล็ด",
    "scale": "ภาพแสดงเมล็ดปรงตัดตามยาว ที่ติดอยู่บนแผ่นใบของโคน หมายเลขใดคือแผ่นใบของต้นแม่ที่รองรับเมล็ด",
}


@question_type("biology.posn2569_q106", display_name={"th": "โครงสร้างเมล็ดปรง"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class CycadSeed(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CYCAD_PLATES), rng.choice(tuple(CYCAD_STEMS))
        return _numbered(
            106, CYCAD_STEMS[case], spec, q106.solve(case=case, parts=spec.parts),
            "เมล็ดปรงมีเนื้อเยื่อของสามรุ่น คือต้นแม่ แกมีโทไฟต์ และเอ็มบริโอ",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพเมล็ดปรงตัดตามยาว มีหมายเลข 1 ถึง 4")


SEED_STEMS = {
    "fruit": "ภาพแสดงโครงสร้างสืบพันธุ์ของพืช ภาพใดมีเมล็ดที่ถูกห่อหุ้มด้วยผล",
    "none": "ภาพแสดงโครงสร้างสืบพันธุ์ของพืช ภาพใดเป็นพืชที่ไม่สร้างเมล็ด",
    "cone": "ภาพแสดงโครงสร้างสืบพันธุ์ของพืช ภาพใดมีเมล็ดเปลือยติดอยู่บนแผ่นใบของโคน",
    "ginkgo": "ภาพแสดงโครงสร้างสืบพันธุ์ของพืช ภาพใดมีเมล็ดเปลือยอยู่ที่ปลายก้าน และมีใบรูปพัด",
}


@question_type("biology.posn2569_q107", display_name={"th": "เมล็ดที่มีผลห่อหุ้ม"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class SeedCovers(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SEED_PANELS), rng.choice(tuple(SEED_STEMS))
        return _panel(
            107, SEED_STEMS[case], spec, q107.solve(case=case, parts=spec.parts),
            "ผลเจริญมาจากรังไข่ ซึ่งพบเฉพาะในพืชดอก",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพพืชสี่ชนิด A ถึง D แสดงเมล็ดหรืออับสปอร์")


VERTEBRATE_STEMS = {
    "no jaws": "ภาพแสดงสัตว์มีกระดูกสันหลัง และห้องหัวใจ (A คือเอเทรียม V คือเวนทริเคิล) ภาพใดไม่มีขากรรไกรและไม่มีครีบคู่",
    "cartilage": "ภาพแสดงสัตว์มีกระดูกสันหลัง และห้องหัวใจ (A คือเอเทรียม V คือเวนทริเคิล) ภาพใดมีขากรรไกร และมีโครงร่างเป็นกระดูกอ่อน",
    "cover": "ภาพแสดงสัตว์มีกระดูกสันหลัง และห้องหัวใจ (A คือเอเทรียม V คือเวนทริเคิล) ภาพใดมีแผ่นปิดเหงือก",
    "three": "ภาพแสดงสัตว์มีกระดูกสันหลัง และห้องหัวใจ (A คือเอเทรียม V คือเวนทริเคิล) ภาพใดมีหัวใจ 3 ห้อง และมี metamorphosis ในวัฏจักรชีวิต",
}


@question_type("biology.posn2569_q108", display_name={"th": "ลักษณะของสัตว์มีกระดูกสันหลังสี่กลุ่ม"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class FourVertebrates(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(VERTEBRATE_PANELS), rng.choice(tuple(VERTEBRATE_STEMS))
        return _panel(
            108, VERTEBRATE_STEMS[case], spec, q108.solve(case=case, parts=spec.parts),
            "ดูปาก ครีบ ช่องเหงือก และจำนวนห้องหัวใจ",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพสัตว์มีกระดูกสันหลังสี่ชนิด A ถึง D พร้อมแผนภาพหัวใจ")


BIRTH_STEMS = {
    "no placenta": "ภาพแสดงการออกลูกของสัตว์ ภาพใดออกลูกเป็นตัวโดยไม่มีรก",
    "placenta": "ภาพแสดงการออกลูกของสัตว์ ภาพใดออกลูกเป็นตัวโดยมีรก",
    "sand": "ภาพแสดงการออกลูกของสัตว์ ภาพใดออกลูกเป็นไข่ที่มีเปลือกหุ้ม และฝังไว้บนบก",
    "water": "ภาพแสดงการออกลูกของสัตว์ ภาพใดออกลูกเป็นไข่ที่ไม่มีเปลือก มีวุ้นหุ้มอยู่ในน้ำ",
}


@question_type("biology.posn2569_q109", display_name={"th": "รูปแบบการออกลูกของสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class BirthWays(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BIRTH_PANELS), rng.choice(tuple(BIRTH_STEMS))
        return _panel(
            109, BIRTH_STEMS[case], spec, q109.solve(case=case, parts=spec.parts),
            "ดูว่าตัวอ่อนอยู่ในตัวแม่หรือไม่ และมีสายสะดือต่อกับแม่หรือไม่",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพวาฬ ปลาหางนกยูง เต่าทะเล และกบ A ถึง D กับลูกหรือไข่")


BODY_STEMS = {
    "ascaris": "ภาพแสดงลำตัวสัตว์ตัดตามขวาง และเนื้อเยื่อแต่ละชั้น ภาพใดเป็นหนอนตัวกลม เช่น พยาธิไส้เดือน",
    "earthworm": "ภาพแสดงลำตัวสัตว์ตัดตามขวาง และเนื้อเยื่อแต่ละชั้น ภาพใดเป็นสัตว์ที่มีช่องตัวแท้ เช่น ไส้เดือนดิน",
    "planarian": "ภาพแสดงลำตัวสัตว์ตัดตามขวาง และเนื้อเยื่อแต่ละชั้น ภาพใดเป็นสัตว์ที่ไม่มีช่องตัว เช่น พลานาเรีย",
    "jelly": "ภาพแสดงลำตัวสัตว์ตัดตามขวาง และเนื้อเยื่อแต่ละชั้น ภาพใดเป็นสัตว์ที่มีเนื้อเยื่อเพียงสองชั้น เช่น แมงกะพรุน",
}


@question_type("biology.posn2569_q110", display_name={"th": "ช่องลำตัวของสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class BodyCavities(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BODY_PANELS), rng.choice(tuple(BODY_STEMS))
        return _panel(
            110, BODY_STEMS[case], spec, q110.solve(case=case, parts=spec.parts),
            "ดูว่ามีชั้นมีโซเดิร์มหรือไม่ และชั้นนั้นหุ้มทางเดินอาหารด้วยหรือไม่",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพตัดขวางลำตัวสัตว์สี่แบบ A ถึง D แสดงเนื้อเยื่อสามสี")


FRAME_STEMS = {
    "plates": "ภาพแสดงโครงร่างของสัตว์สี่ชนิด ภาพใดมีโครงร่างแข็งภายในเป็นแผ่นเล็ก ๆ อยู่ใต้ผิวหนัง",
    "outside": "ภาพแสดงโครงร่างของสัตว์สี่ชนิด ภาพใดมีโครงร่างแข็งภายนอก ซึ่งต้องลอกคราบเมื่อโตขึ้น",
    "fluid": "ภาพแสดงโครงร่างของสัตว์สี่ชนิด ภาพใดใช้ของเหลวในลำตัวเป็นโครงร่าง",
    "bones": "ภาพแสดงโครงร่างของสัตว์สี่ชนิด ภาพใดมีกระดูกสันหลังเป็นแกนของร่างกาย",
}


@question_type("biology.posn2569_q111", display_name={"th": "โครงร่างของสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class SkeletonKinds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FRAME_PANELS), rng.choice(tuple(FRAME_STEMS))
        return _panel(
            111, FRAME_STEMS[case], spec, q111.solve(case=case, parts=spec.parts),
            "ดูว่าส่วนแข็งอยู่ใต้ผิวหนังหรือหุ้มอยู่ด้านนอก",
            "ความหลากหลายของสิ่งมีชีวิต", "ภาพดาวทะเล ปู ไส้เดือนดิน และปลา A ถึง D แสดงโครงร่าง")


SPACING_STEMS = {
    "even": "ภาพแสดงตำแหน่งของสิ่งมีชีวิตในพื้นที่ มองจากด้านบน ภาพใดเป็นการกระจายตัวแบบสม่ำเสมอ เพราะแต่ละคู่ปกป้องรังของตน",
    "random": "ภาพแสดงตำแหน่งของสิ่งมีชีวิตในพื้นที่ มองจากด้านบน ภาพใดเป็นการกระจายตัวแบบสุ่ม",
    "herd": "ภาพแสดงตำแหน่งของสิ่งมีชีวิตในพื้นที่ มองจากด้านบน ภาพใดเป็นการกระจายตัวแบบกลุ่ม ที่เกิดจากพฤติกรรมทางสังคม",
    "water": "ภาพแสดงตำแหน่งของสิ่งมีชีวิตในพื้นที่ มองจากด้านบน ภาพใดเป็นการกระจายตัวตามแหล่งน้ำ",
}


@question_type("biology.posn2569_q112", display_name={"th": "การกระจายตัวของประชากร"},
               level=LEVEL, subject=SUBJECT, topic="ประชากร")
class SpreadMaps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SPACING_PANELS), rng.choice(tuple(SPACING_STEMS))
        return _panel(
            112, SPACING_STEMS[case], spec, q112.solve(case=case, parts=spec.parts),
            "ดูระยะห่างระหว่างแต่ละตัวหรือแต่ละต้น",
            "ประชากร", "แผนที่สี่ภาพ A ถึง D แสดงตำแหน่งของเพนกวิน ช้าง ดอกไม้ และต้นไม้")


SURVIVAL_STEMS = {
    "early": "กราฟแสดงการอยู่รอดของสัตว์สี่ชนิดที่อายุต่างกัน หมายเลขใดเป็นสัตว์ที่ออกลูกครั้งละมาก แต่ตายมากตั้งแต่อายุน้อย",
    "care": "กราฟแสดงการอยู่รอดของสัตว์สี่ชนิดที่อายุต่างกัน หมายเลขใดเป็นสัตว์ที่ดูแลลูกขณะลูกอายุน้อย",
    "steady": "กราฟแสดงการอยู่รอดของสัตว์สี่ชนิดที่อายุต่างกัน หมายเลขใดมีอัตราการตายคงที่ตลอดอายุขัย",
    "steps": "กราฟแสดงการอยู่รอดของสัตว์สี่ชนิดที่อายุต่างกัน หมายเลขใดตายมากเป็นช่วง ๆ เช่น ขณะลอกคราบ",
}


@question_type("biology.posn2569_q113", display_name={"th": "กราฟการอยู่รอดของประชากร"},
               level=LEVEL, subject=SUBJECT, topic="ประชากร")
class SurvivalCurves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SURVIVAL_GRAPHS), rng.choice(tuple(SURVIVAL_STEMS))
        return _numbered(
            113, SURVIVAL_STEMS[case], spec, q113.solve(case=case, parts=spec.parts),
            "เส้นที่ลดลงเร็วหมายถึงตายมากในช่วงอายุนั้น แกนตั้งเป็นมาตราส่วนลอการิทึม",
            "ประชากร", "กราฟการอยู่รอดสี่เส้น หมายเลข 1 ถึง 4")


YEAST_STEMS = {
    "few": "กราฟแสดงการเติบโตของประชากรยีสต์ในขวดเพาะ หมายเลขใดประชากรเพิ่มช้า เพราะมีจำนวนเริ่มต้นน้อย",
    "fastest": "กราฟแสดงการเติบโตของประชากรยีสต์ในขวดเพาะ หมายเลขใดมีค่า dN/dt สูงที่สุด",
    "slowing": "กราฟแสดงการเติบโตของประชากรยีสต์ในขวดเพาะ หมายเลขใดประชากรเพิ่มช้าลง เพราะใกล้ถึงขีดจำกัดของขวด",
    "level": "กราฟแสดงการเติบโตของประชากรยีสต์ในขวดเพาะ หมายเลขใดมีค่า dN/dt ใกล้ศูนย์ เพราะอัตราการเกิดใกล้เคียงกับอัตราการตาย",
}


@question_type("biology.posn2569_q114", display_name={"th": "การเติบโตของประชากรยีสต์"},
               level=LEVEL, subject=SUBJECT, topic="ประชากร")
class YeastGrowth(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(YEAST_GRAPHS), rng.choice(tuple(YEAST_STEMS))
        return _numbered(
            114, YEAST_STEMS[case], spec, q114.solve(case=case, parts=spec.parts),
            "dN/dt คือความชันของกราฟ",
            "ประชากร", "กราฟจำนวนยีสต์รูปตัวเอส มีหมายเลข 1 ถึง 4 และภาพขวดเพาะ")


WETLAND_STEMS = {
    "top": "ภาพแสดงสายใยอาหารในพื้นที่ชุ่มน้ำ จุดแดงคือสาร X ที่สลายตัวยากและละลายในไขมัน หมายเลขใดมีความเข้มข้นของสาร X สูงที่สุด",
    "maker": "ภาพแสดงสายใยอาหารในพื้นที่ชุ่มน้ำ จุดแดงคือสาร X ที่สลายตัวยากและละลายในไขมัน หมายเลขใดเป็นผู้ผลิต ซึ่งมีสาร X น้อยที่สุด",
    "grazer": "ภาพแสดงสายใยอาหารในพื้นที่ชุ่มน้ำ จุดแดงคือสาร X ที่สลายตัวยากและละลายในไขมัน หมายเลขใดเป็นผู้บริโภคลำดับที่หนึ่ง",
    "second": "ภาพแสดงสายใยอาหารในพื้นที่ชุ่มน้ำ จุดแดงคือสาร X ที่สลายตัวยากและละลายในไขมัน หมายเลขใดได้รับสาร X จากผู้บริโภคลำดับที่หนึ่ง และถูกผู้ล่าอื่นกินต่อ",
}


@question_type("biology.posn2569_q115", display_name={"th": "การสะสมสารพิษในสายใยอาหาร"},
               level=LEVEL, subject=SUBJECT, topic="ทรัพยากรและสิ่งแวดล้อม")
class FoodLadder(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WETLAND_PLATES), rng.choice(tuple(WETLAND_STEMS))
        return _numbered(
            115, WETLAND_STEMS[case], spec, q115.solve(case=case, parts=spec.parts),
            "สาร X ถูกส่งต่อตามลูกศรและไม่ถูกขับออก จึงเข้มข้นขึ้นทุกลำดับขั้น",
            "ทรัพยากรและสิ่งแวดล้อม", "ภาพพื้นที่ชุ่มน้ำมีสาหร่าย หอย ปลา และนกปากห่าง หมายเลข 1 ถึง 4")


ORCHARD_STEMS = {
    "hawk": "กราฟแสดงจำนวนสัตว์ในสวนมะม่วงหลังเริ่มอนุรักษ์เหยี่ยว หมายเลขใดคือเหยี่ยว ซึ่งควบคุมสัตว์อื่นจากบนลงล่าง (top-down)",
    "lizard": "กราฟแสดงจำนวนสัตว์ในสวนมะม่วงหลังเริ่มอนุรักษ์เหยี่ยว หมายเลขใดคือกิ้งก่า ซึ่งถูกเหยี่ยวล่าโดยตรง",
    "ladybird": "กราฟแสดงจำนวนสัตว์ในสวนมะม่วงหลังเริ่มอนุรักษ์เหยี่ยว หมายเลขใดคือด้วงเต่าลาย ซึ่งมีผู้ล่าน้อยลง",
    "mealybug": "กราฟแสดงจำนวนสัตว์ในสวนมะม่วงหลังเริ่มอนุรักษ์เหยี่ยว หมายเลขใดคือเพลี้ยแป้ง ซึ่งเปลี่ยนแปลงช้าที่สุด",
}


@question_type("biology.posn2569_q116", display_name={"th": "การควบคุมจากผู้ล่าในห่วงโซ่อาหาร"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class OrchardCascade(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ORCHARD_GRAPHS), rng.choice(tuple(ORCHARD_STEMS))
        return _numbered(
            116, ORCHARD_STEMS[case], spec, q116.solve(case=case, parts=spec.parts),
            "เมื่อผู้ล่าเพิ่ม เหยื่อจะลด แล้วเหยื่อของเหยื่อจะเพิ่ม",
            "ระบบนิเวศ", "ห่วงโซ่อาหารในสวนมะม่วงและกราฟจำนวนสัตว์สี่เส้น หมายเลข 1 ถึง 4")


FIRE_STEMS = {
    "secondary": "ภาพแสดงพื้นที่สี่แห่ง ภาพใดจะเกิดการเปลี่ยนแปลงแทนที่แบบทุติยภูมิ (secondary succession)",
    "primary": "ภาพแสดงพื้นที่สี่แห่ง ภาพใดจะเกิดการเปลี่ยนแปลงแทนที่แบบปฐมภูมิ (primary succession)",
    "fuel": "ภาพแสดงพื้นที่สี่แห่ง ภาพใดเสี่ยงต่อไฟป่ารุนแรงที่สุด เพราะมีเชื้อเพลิงสะสมมาก",
    "light": "ภาพแสดงพื้นที่สี่แห่ง ภาพใดเป็นป่าเต็งรังที่มีไฟอ่อน ๆ เป็นประจำ พื้นป่าจึงโล่ง",
}


@question_type("biology.posn2569_q117", display_name={"th": "ไฟป่าและการเปลี่ยนแปลงแทนที่"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class ForestFires(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FIRE_PANELS), rng.choice(tuple(FIRE_STEMS))
        return _panel(
            117, FIRE_STEMS[case], spec, q117.solve(case=case, parts=spec.parts),
            "ดูว่ายังมีดิน เมล็ด และรากเหลืออยู่หรือไม่ และดูปริมาณเชื้อเพลิง",
            "ระบบนิเวศ", "ภาพพื้นที่สี่แห่ง A ถึง D หลังไฟป่า หลังภูเขาไฟระเบิด และป่าสองแบบ")


PARTNERSHIP_STEMS = {
    "odd": "ภาพแสดงสิ่งมีชีวิตที่อยู่ร่วมกัน ภาพใดฝ่ายหนึ่งได้ประโยชน์ ส่วนอีกฝ่ายไม่ได้และไม่เสียประโยชน์",
    "lichen": "ภาพแสดงสิ่งมีชีวิตที่อยู่ร่วมกัน ภาพใดฝ่ายหนึ่งสังเคราะห์ด้วยแสงให้ อีกฝ่ายให้ที่อยู่และความชื้น",
    "ants": "ภาพแสดงสิ่งมีชีวิตที่อยู่ร่วมกัน ภาพใดฝ่ายหนึ่งให้น้ำหวาน อีกฝ่ายช่วยป้องกันแมลงกินใบ",
    "termite": "ภาพแสดงสิ่งมีชีวิตที่อยู่ร่วมกัน ภาพใดฝ่ายหนึ่งช่วยย่อยเซลลูโลสให้อีกฝ่าย",
}


@question_type("biology.posn2569_q118", display_name={"th": "ความสัมพันธ์ระหว่างสิ่งมีชีวิต"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class ClosePartners(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PARTNERSHIP_PANELS), rng.choice(tuple(PARTNERSHIP_STEMS))
        return _panel(
            118, PARTNERSHIP_STEMS[case], spec, q118.solve(case=case, parts=spec.parts),
            "ถามทีละฝ่ายว่าได้ประโยชน์ เสียประโยชน์ หรือไม่มีผล",
            "ระบบนิเวศ", "ภาพนกยางกับควาย ไลเคน มดกับต้นไม้ และปลวก A ถึง D")


FOREST_STEMS = {
    "even": "ภาพแสดงต้นไม้ 4 ชนิดในป่าสี่แห่ง ภาพใดมีความหลากหลายสูงที่สุด เพราะมีครบทุกชนิดในจำนวนเท่ากัน",
    "three": "ภาพแสดงต้นไม้ 4 ชนิดในป่าสี่แห่ง ภาพใดมีจำนวนชนิดน้อยที่สุด แม้มีจำนวนต้นมากที่สุด",
    "ruled": "ภาพแสดงต้นไม้ 4 ชนิดในป่าสี่แห่ง ภาพใดมีครบ 4 ชนิด แต่ชนิดเดียวมีมากกว่าครึ่งของทั้งหมด",
    "forty": "ภาพแสดงต้นไม้ 4 ชนิดในป่าสี่แห่ง ภาพใดมีชนิดที่พบมากที่สุดเป็นร้อยละ 40 ของทั้งหมด",
}


@question_type("biology.posn2569_q119", display_name={"th": "ความหลากหลายของต้นไม้ในป่า"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class ForestPlots(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FOREST_PANELS), rng.choice(tuple(FOREST_STEMS))
        return _panel(
            119, FOREST_STEMS[case], spec, q119.solve(case=case, parts=spec.parts),
            "นับทั้งจำนวนชนิดและสัดส่วนของแต่ละชนิด",
            "ระบบนิเวศ", "ภาพต้นไม้สี่ชนิดสี่สีในป่าสี่แห่ง A ถึง D")


BIOME_STEMS = {
    "rain": "ภาพแสดงไบโอมบนบก พร้อมอุณหภูมิเฉลี่ยและปริมาณน้ำฝนต่อปี ภาพใดเป็นป่าดิบชื้น ซึ่งมีไม้ต้นเขียวตลอดปีหลายชั้น",
    "savanna": "ภาพแสดงไบโอมบนบก พร้อมอุณหภูมิเฉลี่ยและปริมาณน้ำฝนต่อปี ภาพใดเป็นสะวันนา ซึ่งเป็นทุ่งหญ้าเขตร้อนที่มีต้นไม้กระจายอยู่",
    "leaves": "ภาพแสดงไบโอมบนบก พร้อมอุณหภูมิเฉลี่ยและปริมาณน้ำฝนต่อปี ภาพใดเป็นป่าผลัดใบเขตอบอุ่น",
    "grass": "ภาพแสดงไบโอมบนบก พร้อมอุณหภูมิเฉลี่ยและปริมาณน้ำฝนต่อปี ภาพใดเป็นทุ่งหญ้าเขตอบอุ่น",
}


@question_type("biology.posn2569_q120", display_name={"th": "ไบโอมบนบก"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class BiomeViews(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BIOME_PANELS), rng.choice(tuple(BIOME_STEMS))
        return _panel(
            120, BIOME_STEMS[case], spec, q120.solve(case=case, parts=spec.parts),
            "แยกเขตร้อนกับเขตอบอุ่นด้วยอุณหภูมิ แล้วดูปริมาณน้ำฝน",
            "ระบบนิเวศ", "ภาพไบโอมสี่แบบ A ถึง D พร้อมอุณหภูมิและน้ำฝน")
