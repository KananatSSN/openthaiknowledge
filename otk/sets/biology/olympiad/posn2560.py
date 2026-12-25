"""Generators for reviewed POSN camp-selection biology questions (2560)."""

from fractions import Fraction

from otk.core.content import image, text
from otk.core.distractors import fixed
from otk.core.mistakes import named
from otk.core.question import GeneratedQuestion
from otk.core.registry import QuestionType, question_type
from otk.sets._support.hormone_diagrams import (
    CORTISOL_PANELS, GLAND_PLATES, HEIGHT_GRAPHS, REMOVAL_PANELS, ROUTE_PANELS, TARGET_PLATES,
)
from otk.sets._support.movement_diagrams import (
    CILIUM_PLATES, MOVER_PANELS, MUSCLE_PLATES, SCENT_PANELS,
)
from otk.sets._support.evolution_diagrams import (
    BILL_PANELS, CHROMOSOME_PANELS, DRIFT_PANELS, EVIDENCE_PANELS, ROCK_PANELS,
)
from otk.sets._support.inheritance_diagrams import (
    ALLELE_PANELS, BLOOD_PANELS, DOMINANCE_PANELS, GENE_PLACE_PLATES, POLLEN_PANELS,
)
from otk.sets._support.environment_diagrams import (
    BEHAVIOUR_PANELS, CLIMATE_PANELS, HAEMOGLOBIN_PANELS, POND_PANELS, SHIVER_PLATES,
)
from otk.sets._support.mendel_diagrams import (
    CROSS_PLATES, PEN_PANELS, POLLINATION_PANELS, SQUARE_PANELS, TRAY_PANELS,
)
from otk.sets._support.ecology_diagrams import (
    AGE_PANELS, GROWTH_GRAPHS, PYRAMID_PANELS, SPECIES_PANELS, WATER_CYCLES,
)
from otk.sets._support.embryo_diagrams import (
    BLASTULA_PANELS, EGG_PLATES, LAYER_PLATES, PLACENTA_PLATES, STAGE_PANELS,
)
from otk.sets._support.cell_diagrams import (
    ANIMAL_CELLS, ATP_ORGANELLES, COMPARTMENTS, LINKAGE_PAIRS, MEIOSIS_PANELS, OSMOSIS_GRAPHS,
    PLANT_CELLS,
)
from otk.sets._support.diversity_diagrams import (
    ANIMAL_TREES, ARTHROPOD_PANELS, CELL_PANELS, FUNGUS_PANELS, PROTIST_PANELS, ROCK_LAYERS,
    SPORE_PLANT_PANELS, TRAIT_TREES,
)
from otk.sets._support.gene_diagrams import (
    CLONING_PLATES, DNA_LADDERS, FORKS, TEMPLATES, TRANSLATION_PANELS,
)
from otk.sets._support.homeostasis_diagrams import (
    BLOOD_GRAPHS, BUFFER_MAPS, COLD_MAPS, NEPHRONS, URINE_PLATES,
)
from otk.sets._support.nerve_diagrams import (
    BRAIN_PANELS, BRAIN_SECTIONS, BRAIN_SHARES, COCHLEAS, EARS, EYES, NERVOUS_PANELS, NEURAL_TUBES,
    RETINA, SPIKES, SPIN_GRAPHS, SYNAPSES,
)
from otk.sets._support.photosynthesis_diagrams import (
    CHLOROPLASTS, LEAF_PAIRS, LIGHT_GRAPHS, SPECTRUM_GRAPHS, SUGAR_ROUTES,
)
from otk.sets._support.physiology_diagrams import (
    CIRCULATION_MAP, CLOTTING_PLATES, CO2_PLATES, FLOW_CURVES, FLOW_QUANTITIES, GASTRIC_GLANDS,
    GLUCOSE_CURVES, HEART_VALVES, SPUN_BLOOD,
)
from otk.sets._support.plant_diagrams import (
    EMBRYO_SACS, FRUIT_SECTIONS, HORMONE_MAPS, LIFE_CYCLES, MOVEMENT_PANELS, SECTION_PANELS,
    STOMA_CHANGES, WOOD_SECTIONS,
)
from otk.sets._support.process_diagrams import (
    CELL_JUNCTIONS, INHERITANCE_CROSSES, MODES, POLYGENE_BARS, POLYMER_PANELS, RESPIRATION_MAPS,
    STEROID_PANELS, TRANSPORT_PANELS,
)
from otk.sets._support.reproduction_diagrams import (
    GONAD_PLATES, HORMONE_GRAPHS, OVARY_PLATES, SPERM_CELL_PANELS, TUBULE_PLATES,
)
from otk.sets._support.tissue_diagrams import (
    ORGAN_PANELS, PHLOEM_PLATES, ROOT_PLATES, STEM_SECTORS, WALL_PANELS,
)
from otk.sets._support.transport_diagrams import (
    NUTRIENT_PANELS, ONION_PANELS, POTATO_PANELS, SAP_PLATES, WATER_LOSS_GRAPHS,
)
from otk.sheets.posn2560_biology import (
    q01, q02, q03, q04, q05, q06, q07, q08, q09, q10, q11, q12, q13, q14, q15, q16, q17, q18, q19,
    q20, q21, q22, q23, q24, q25, q26, q27, q28, q29, q30, q31, q32, q33, q34, q35, q36,
    q37, q38, q39, q40, q41, q42, q43, q44, q45, q46, q47, q48, q49, q50,
    q51, q52, q53, q54, q55, q56, q57, q58, q59, q60,
    q61, q62, q63, q64, q65, q66, q67, q68, q69, q70,
    q71, q72, q73, q74, q75, q76, q77, q78, q79, q80,
    q81, q82, q83, q84, q85, q86, q87, q88, q89, q90,
    q91, q92, q93, q94, q95, q96, q97, q98, q99, q100,
    q101, q102, q103, q104, q105, q106, q107, q108, q109, q110,
    q111, q112, q113, q114, q115, q116, q117, q118, q119, q120,
    q121, q122, q123, q124, q125, q126, q127, q128, q129, q130,
)

LEVEL = {"th": "โอลิมปิก (สอวน.)"}
SUBJECT = "ชีวะ"
SHEET_ID = "posn2560_biology"
SHEET = "สอวน. ค่าย 1 ชีววิทยา (2560)"
SUBSCRIPT = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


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
            [text(named(f"biology.posn2560_q{number:02d}_{mistake}", choice))]
            for mistake, choice in wrongs)),
        topic=topic, hint=[text(hint)],
    )


@question_type("biology.posn2560_q01", display_name={"th": "โครงสร้างที่ไม่มีเยื่อหุ้ม"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของเซลล์")
class NoMembrane(_Base):
    def build(self, rng, **params):
        spec = rng.choice(ANIMAL_CELLS)
        parts = spec.parts()
        answer = q01.solve(parts=parts)
        return _question(
            1, "จากภาพเซลล์สัตว์ โครงสร้างหมายเลขใดไม่ถูกล้อมรอบด้วย lipid bilayer",
            f"หมายเลข {answer}",
            [(f"thinks_{part}_is_bare", f"หมายเลข {i + 1}")
             for i, part in enumerate(parts) if i + 1 != answer],
            "ระบุชื่อโครงสร้างทุกหมายเลขก่อน แล้วแยกโครงสร้างที่ประกอบด้วย RNA โปรตีน "
            "หรือไมโครทิวบูลล้วน ๆ ออกจากโครงสร้างที่มีเยื่อหุ้ม",
            "โครงสร้างของเซลล์",
            (spec.asset_id, "ภาพตัดเซลล์สัตว์ มีเส้นชี้โครงสร้างสี่แห่ง หมายเลข 1 ถึง 4"))


@question_type("biology.posn2560_q02", display_name={"th": "โครงสร้างที่พบเฉพาะในเซลล์พืช"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของเซลล์")
class PlantOnly(_Base):
    def build(self, rng, **params):
        spec = rng.choice(PLANT_CELLS)
        parts = spec.parts()
        answer = q02.solve(parts=parts)
        return _question(
            2, "จากภาพเซลล์พืช โครงสร้างหมายเลขใดพบในเซลล์พืชแต่ไม่พบในเซลล์สัตว์",
            f"หมายเลข {answer}",
            [(f"thinks_{part}_is_plant_only", f"หมายเลข {i + 1}")
             for i, part in enumerate(parts) if i + 1 != answer],
            "โครงสร้างที่ใช้สร้างโปรตีน หายใจระดับเซลล์ เก็บสารพันธุกรรม และลำเลียงสาร "
            "พบได้ทั้งในเซลล์พืชและเซลล์สัตว์",
            "โครงสร้างของเซลล์",
            (spec.asset_id, "ภาพตัดเซลล์พืช มีเส้นชี้โครงสร้างสี่แห่ง หมายเลข 1 ถึง 4"))


@question_type("biology.posn2560_q04", display_name={"th": "ลำดับการแบ่งเซลล์แบบไมโอซิส"},
               level=LEVEL, subject=SUBJECT, topic="การแบ่งเซลล์แบบไมโอซิส")
class MeiosisOrder(_Base):
    def build(self, rng, **params):
        spec = rng.choice(MEIOSIS_PANELS)
        order = q04.solve(stages=spec.stages)
        first, last = order[1] + order[0], order[3] + order[2]
        return _question(
            4, "ภาพ A–D แสดงบางระยะของการแบ่งเซลล์แบบไมโอซิสของเซลล์ที่มี 2n = 4 "
               "ข้อใดเรียงลำดับก่อนหลังได้ถูกต้อง",
            " → ".join(order),
            [("swaps_early_stages", " → ".join(first + order[2:])),
             ("swaps_late_stages", " → ".join(order[:2] + last)),
             ("swaps_both_pairs", " → ".join(first + last))],
            "ไมโอซิส I แยกฮอมอโลกัสโครโมโซมออกจากกันก่อน แล้วไมโอซิส II จึงแยกซิสเตอร์โครมาทิด "
            "สังเกตจำนวนเซลล์และการจับคู่ของโครโมโซม",
            "การแบ่งเซลล์แบบไมโอซิส",
            (spec.asset_id, "ภาพเซลล์สี่ภาพ A ถึง D แต่ละภาพเป็นระยะหนึ่งของไมโอซิส "
                            "ฮอมอโลกัสโครโมโซมต่างสีกัน"))


@question_type("biology.posn2560_q05", display_name={"th": "จำนวนเซลล์แม่สปอร์กับจำนวนเมล็ด"},
               level=LEVEL, subject=SUBJECT, topic="การสร้างเซลล์สืบพันธุ์ของพืชดอก")
class SeedsFromMotherCells(_Base):
    def build(self, rng, **params):
        seeds = 40 * rng.randint(2, 25)
        mega, micro = q05.solve(seeds=seeds)

        def pair(a, b):
            return f"{a:,} และ {b:,} เซลล์"
        return _question(
            5, f"ถ้าต้องการเมล็ดมะเขือเทศ {seeds:,} เมล็ด ต้องใช้ megaspore mother cell และ "
               "microspore mother cell อย่างน้อยกี่เซลล์ตามลำดับ "
               "กำหนดให้ทุกเซลล์แบ่งตัวและทุกละอองเรณูปฏิสนธิได้สำเร็จ",
            pair(mega, micro),
            [("four_eggs_per_megaspore_mother", pair(micro, micro)),
             ("one_pollen_per_microspore_mother", pair(mega, mega)),
             ("swaps_the_two_mother_cells", pair(micro, mega))],
            "megaspore 4 เซลล์จากไมโอซิสหนึ่งครั้งเหลือเจริญต่อเพียง 1 เซลล์ "
            "แต่ microspore ทั้ง 4 เซลล์เจริญเป็นละอองเรณูได้",
            "การสร้างเซลล์สืบพันธุ์ของพืชดอก")


@question_type("biology.posn2560_q07", display_name={"th": "ทิศทางของโปรตอนผ่าน ATP synthase"},
               level=LEVEL, subject=SUBJECT, topic="การสร้าง ATP")
class ProtonFlow(_Base):
    def build(self, rng, **params):
        spec = rng.choice(ATP_ORGANELLES)
        letters = dict(spec.labels)
        mito, chloro = q07.solve(letters=tuple(letters[c] for c in COMPARTMENTS))

        def flow(a, b):
            return f"{a[0]} → {a[1]} และ {b[0]} → {b[1]}"
        return _question(
            7, "จากภาพ mitochondrion และ chloroplast ขณะสร้าง ATP โปรตอน (H⁺) "
               "เคลื่อนผ่าน ATP synthase จากบริเวณใดไปบริเวณใด "
               "(ตอบ mitochondrion ก่อน แล้วตามด้วย chloroplast)",
            flow(mito, chloro),
            [("protons_gather_in_matrix", flow(mito[::-1], chloro)),
             ("protons_gather_in_stroma", flow(mito, chloro[::-1])),
             ("reverses_both_gradients", flow(mito[::-1], chloro[::-1]))],
            "หาก่อนว่าการถ่ายทอดอิเล็กตรอนปั๊มโปรตอนไปสะสมไว้ด้านใดของเยื่อ "
            "โปรตอนจะไหลกลับผ่าน ATP synthase ตามความต่างของความเข้มข้น",
            "การสร้าง ATP",
            (spec.asset_id, "ภาพตัด mitochondrion และ chloroplast มีเส้นชี้บริเวณภายในสี่แห่ง "
                            "อักษร A ถึง D"))


def _formula(c, h, o):
    return f"C{c}H{h}O{o}".translate(SUBSCRIPT)


@question_type("biology.posn2560_q12", display_name={"th": "สูตรเคมีของโอลิโกแซ็กคาไรด์"},
               level=LEVEL, subject=SUBJECT, topic="คาร์โบไฮเดรต")
class OligosaccharideFormula(_Base):
    def build(self, rng, **params):
        units = rng.randint(3, 9)
        chain = " – ".join(rng.choice(("Glu", "Gal")) for _ in range(units))
        c, h, o = q12.solve(units=units)
        return _question(
            12, f"โอลิโกแซ็กคาไรด์สายตรงประกอบด้วยน้ำตาลเรียงต่อกันดังนี้ {chain} "
                "มีสูตรเคมีตามข้อใด (Glu = กลูโคส, Gal = กาแลกโทส สูตร C₆H₁₂O₆ ทั้งคู่)",
            _formula(c, h, o),
            [("removes_no_water", _formula(c, 12 * units, 6 * units)),
             ("removes_one_water_too_many", _formula(c, h - 2, o - 1)),
             ("removes_only_hydrogen", _formula(c, h, 6 * units))],
            "การสร้างพันธะไกลโคซิดิกหนึ่งพันธะเสียน้ำหนึ่งโมเลกุล "
            "นับจำนวนพันธะในสายก่อน",
            "คาร์โบไฮเดรต")


@question_type("biology.posn2560_q15", display_name={"th": "ออสโมซิสของถุงเซลโลเฟน"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงสารผ่านเยื่อ")
class OsmosisBag(_Base):
    def build(self, rng, **params):
        spec = rng.choice(OSMOSIS_GRAPHS)
        inside, step = rng.randint(4, 7), rng.randint(1, 3)
        low, high = (inside - step) / 10, (inside + step) / 10
        outside, _ = q15.solve(trend=spec.trend, inside=inside / 10, options=(low, high))
        other = high if outside == low else low
        way = "เข้าสู่ถุง" if spec.trend == "gain" else "ออกจากถุง"

        def claim(conc, what):
            return f"{conc:.1f} M โดย{what}{way}"
        water, sugar = "น้ำออสโมซิส", "ซูโครสแพร่"
        return _question(
            15, f"ถุงเซลโลเฟนที่ยอมให้น้ำและน้ำตาลโมเลกุลเดี่ยวผ่านได้ บรรจุสารละลายซูโครส "
                f"{inside / 10:.1f} M แช่ในบีกเกอร์ที่มีสารละลายซูโครส (ไม่ได้วาดซูโครสนอกถุง) "
                "กราฟแสดงมวลของถุง (m) เมื่อเวลา (t) ผ่านไป "
                "สารละลายในบีกเกอร์มีความเข้มข้นเท่าใด และมวลเปลี่ยนเพราะเหตุใด",
            claim(outside, water),
            [("reverses_tonicity", claim(other, water)),
             ("lets_sucrose_cross", claim(outside, sugar)),
             ("follows_sucrose_gradient", claim(other, sugar))],
            "ซูโครสเป็นน้ำตาลโมเลกุลคู่จึงผ่านถุงไม่ได้ น้ำเคลื่อนสุทธิไปยังด้านที่มีซูโครสเข้มข้นกว่า",
            "การลำเลียงสารผ่านเยื่อ",
            (spec.asset_id, "ภาพถุงบรรจุซูโครสแช่ในบีกเกอร์ และกราฟมวลของถุงเทียบกับเวลา ซึ่ง"
             + ("เพิ่มขึ้นแล้วเริ่มคงที่" if spec.trend == "gain" else "ลดลงแล้วเริ่มคงที่")))


SEX = {"male": "ตัวผู้", "female": "ตัวเมีย"}
FEATHER = {"short": "ขนหางสั้น", "long": "ขนหางยาว"}


@question_type("biology.posn2560_q16", display_name={"th": "ลักษณะขนหางไก่ที่จำกัดเพศ"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่ขึ้นกับเพศ")
class HenFeathering(_Base):
    def build(self, rng, **params):
        # Each phenotype equally often: only an hh male is long-feathered, so drawing
        # sex and genotype evenly would make "short and short" the usual answer.
        short = (("male", "HH"), ("male", "Hh"), ("female", "HH"), ("female", "Hh"),
                 ("female", "hh"), ("female", "hh"))
        birds = [("male", "hh") if rng.random() < 0.5 else rng.choice(short) for _ in "AB"]
        a, b = q16.solve(birds=tuple(birds))
        flip = {"short": "long", "long": "short"}

        def pair(x, y):
            return f"A {FEATHER[x]} และ B {FEATHER[y]}"
        shown = " และ ".join(f"{letter} เป็นไก่{SEX[sex]}จีโนไทป์ {genes}"
                             for letter, (sex, genes) in zip("AB", birds))
        return _question(
            16, "ในไก่ แอลลีล H ควบคุมขนหางสั้นและเป็นลักษณะเด่น แอลลีล h ควบคุมขนหางยาว "
                f"แต่ขนหางยาวแสดงออกเฉพาะในตัวผู้ ถ้า {shown} ไก่ทั้งสองมีฟีโนไทป์ตามข้อใด",
            pair(a, b),
            [("misreads_bird_a", pair(flip[a], b)),
             ("misreads_bird_b", pair(a, flip[b])),
             ("misreads_both_birds", pair(flip[a], flip[b]))],
            "ดูเพศก่อนดูจีโนไทป์ ขนหางยาวต้องเป็นตัวผู้และไม่มีแอลลีล H",
            "ลักษณะที่ขึ้นกับเพศ")


@question_type("biology.posn2560_q17", display_name={"th": "ยีนลิงค์และระยะทางบนโครโมโซม"},
               level=LEVEL, subject=SUBJECT, topic="ยีนบนโครโมโซมเดียวกัน")
class LinkedGenes(_Base):
    def build(self, rng, **params):
        spec = rng.choice(LINKAGE_PAIRS)
        phase, percent = rng.choice(("coupling", "repulsion")), rng.choice(range(6, 31, 2))
        total = rng.choice((200, 400, 600))
        crossed = total * percent // 100
        kept = total - crossed
        a = kept // 2 + rng.randint(-4, 4)
        x = crossed // 2 + rng.randint(-2, 2)
        counts = ((a, x, crossed - x, kept - a) if phase == "coupling"
                  else (x, a, kept - a, crossed - x))
        found, distance = q17.solve(counts=counts)
        right = spec.phases.index(found) + 1

        def claim(number, cm):
            return f"แบบ {number} ห่างกัน {cm} cM"
        good, half = int(distance), int(distance) // 2
        return _question(
            17, "ในปลาชนิดหนึ่ง ครีบยาว (T) เด่นต่อครีบสั้น (t) และสีแดง (R) เด่นต่อสีเหลือง (r) "
                "ผสมปลา TtRr กับ ttrr ได้ลูก "
                f"ครีบยาวสีแดง {counts[0]} ตัว ครีบสั้นสีแดง {counts[1]} ตัว "
                f"ครีบยาวสีเหลือง {counts[2]} ตัว ครีบสั้นสีเหลือง {counts[3]} ตัว "
                "ยีนของปลา TtRr เรียงบนโครโมโซมแบบใดในภาพ และยีนทั้งสองห่างกันเท่าใด",
            claim(right, good),
            [("swaps_parental_and_recombinant", claim(3 - right, good)),
             ("counts_one_recombinant_class", claim(right, half)),
             ("swaps_classes_and_counts_one", claim(3 - right, half))],
            "ลูกสองกลุ่มที่มีจำนวนมากได้รับโครโมโซมแบบเดิมของพ่อหรือแม่ "
            "ระยะทาง (cM) = ลูกที่เกิดจากการแลกเปลี่ยนทั้งหมด ÷ ลูกทั้งหมด × 100",
            "ยีนบนโครโมโซมเดียวกัน",
            (spec.asset_id, "ภาพคู่โครโมโซมสองแบบ หมายเลข 1 และ 2 แสดงตำแหน่งแอลลีล T t R r"))


def _family_mistakes(p, case):
    """What each slip, and the two together, gives for the same family."""
    alone = Fraction(case["mother"].count("b"), 2) * Fraction(case["father"].count("b"), 2)
    both = Fraction(case["mother"].count("B"), 2) * Fraction(case["father"].count("B"), 2)
    bald = both if case["sex"] == "son" else 1 - alone
    ill = Fraction(1, 2) if case["sex"] == "son" else Fraction(1)
    swapped = Fraction(1, 2) * (bald if case["bald"] else 1 - bald) * ill
    return (("forgets_chance_of_sex", 2 * p), ("uses_other_sex_dominance", swapped),
            ("makes_both_slips", 2 * swapped))


def _family_pool():
    """Families whose slips give three different wrong chances."""
    pool = []
    for mother in ("BB", "Bb", "bb"):
        for father in ("BB", "Bb", "bb"):
            for sex, haemophilia in (("son", True), ("son", False), ("daughter", False)):
                for bald in (True, False):
                    case = dict(mother=mother, father=father, sex=sex, bald=bald,
                                haemophilia=haemophilia)
                    p = q20.solve(**case)
                    values = [p, *(v for _, v in _family_mistakes(p, case))]
                    if len(set(values)) == 4 and all(0 < v < 1 for v in values):
                        pool.append(case)
    return tuple(pool)


FAMILIES = _family_pool()


@question_type("biology.posn2560_q20", display_name={"th": "โอกาสเกิดหัวล้านร่วมกับฮีโมฟีเลีย"},
               level=LEVEL, subject=SUBJECT, topic="ลักษณะที่ขึ้นกับเพศ")
class BaldnessAndHaemophilia(_Base):
    def build(self, rng, **params):
        case = rng.choice(FAMILIES)
        p = q20.solve(**case)
        child = "ลูกชาย" if case["sex"] == "son" else "ลูกสาว"
        trait = "หัวล้าน" if case["bald"] else "หัวไม่ล้าน"
        ill = "และเป็นฮีโมฟีเลีย" if case["haemophilia"] else "และไม่เป็นฮีโมฟีเลีย"
        return _question(
            20, "ให้แอลลีล B ควบคุมลักษณะหัวล้านบนออโตโซม โดยเป็นลักษณะเด่นในเพศชาย "
                "แต่เป็นลักษณะด้อยในเพศหญิง ส่วนฮีโมฟีเลียเป็นลักษณะด้อยบนโครโมโซม X "
                f"แม่มีจีโนไทป์ {case['mother']} และเป็นพาหะของฮีโมฟีเลีย "
                f"พ่อมีจีโนไทป์ {case['father']} และไม่เป็นฮีโมฟีเลีย "
                f"โอกาสที่ลูกคนหนึ่งจะเป็น{child}ที่{trait}{ill}เท่ากับเท่าใด",
            str(p), [(name, str(v)) for name, v in _family_mistakes(p, case)],
            "คูณโอกาสสามส่วน คือ เพศของลูก ลักษณะหัวล้านตามกฎของเพศนั้น "
            "และแอลลีลบนโครโมโซม X ที่ได้จากแม่",
            "ลักษณะที่ขึ้นกับเพศ")


# ---- wave 2 -----------------------------------------------------------------

JUNCTION_JOBS = {
    "share ions": "ให้ไอออนและโมเลกุลเล็กผ่านระหว่างเซลล์ได้โดยตรง ทำให้เซลล์กล้ามเนื้อหัวใจหดตัวพร้อมกันเป็นจังหวะ",
    "seal": "ปิดช่องว่างระหว่างเซลล์เยื่อบุ ไม่ให้สารในโพรงลำไส้เล็กรั่วผ่านระหว่างเซลล์",
    "bind cells": "ยึดเซลล์ข้างเคียงไว้ด้วยกันโดยเชื่อมกับเส้นใยในเซลล์ทั้งสอง ทำให้ผิวหนังทนแรงดึง",
    "bind to matrix": "ยึดเซลล์เยื่อบุผิวไว้กับ basement membrane",
}


@question_type("biology.posn2560_q03", display_name={"th": "รอยต่อระหว่างเซลล์กับหน้าที่"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างของเซลล์")
class CellJunctions(_Base):
    def build(self, rng, **params):
        spec, job = rng.choice(CELL_JUNCTIONS), rng.choice(tuple(JUNCTION_JOBS))
        answer = q03.solve(job=job, parts=spec.parts)
        return _question(
            3, f"จากภาพเซลล์สัตว์สองเซลล์ที่อยู่ติดกัน รอยต่อหมายเลขใดทำหน้าที่{JUNCTION_JOBS[job]}",
            f"หมายเลข {answer}",
            [(f"picks_{part}", f"หมายเลข {i + 1}")
             for i, part in enumerate(spec.parts) if i + 1 != answer],
            "ดูว่ารอยต่อใดเป็นช่องเปิดถึงกัน รอยต่อใดปิดช่องว่างจนสนิท "
            "และรอยต่อใดมีเส้นใยยึดอยู่ด้านในเซลล์",
            "โครงสร้างของเซลล์",
            (spec.asset_id, "ภาพเซลล์สัตว์สองเซลล์บน basement membrane มีเส้นชี้รอยต่อสี่แบบ "
                            "หมายเลข 1 ถึง 4"))


CARRIER_STEMS = {
    "g3p_oxidation": "สารใดรับอิเล็กตรอนจากการออกซิไดซ์ G3P ในไกลโคลิซิส",
    "pyruvate_oxidation": "สารใดรับอิเล็กตรอนเมื่อ pyruvate ถูกออกซิไดซ์เป็น acetyl CoA",
    "isocitrate_oxidation": "สารใดรับอิเล็กตรอนเมื่อ isocitrate ถูกออกซิไดซ์ในวัฏจักรเครบส์",
    "complex_i": "สารใดให้อิเล็กตรอนแก่ complex I ของ electron transport system ในไมโทคอนเดรีย",
    "lactate_fermentation": "สารใดให้อิเล็กตรอนแก่ pyruvate ในการหมักกรดแลกติก",
    "photosystem_i": "สารใดรับอิเล็กตรอนเป็นตัวสุดท้ายในการถ่ายทอดอิเล็กตรอนแบบไม่เป็นวัฏจักรของปฏิกิริยาแสง",
    "calvin_reduction": "สารใดให้อิเล็กตรอนในขั้นรีดักชันของวัฏจักรคัลวินเพื่อสร้าง G3P",
}


@question_type("biology.posn2560_q06", display_name={"th": "ตัวรับและตัวให้อิเล็กตรอน"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class ElectronCarriers(_Base):
    def build(self, rng, **params):
        # Each of the four forms equally often, then a reaction that uses it.
        form = rng.choice(("NAD⁺", "NADH", "NADP⁺", "NADPH"))
        reaction = rng.choice([r for r in CARRIER_STEMS if q06.solve(reaction=r) == form])
        flip = {"NAD⁺": "NADH", "NADH": "NAD⁺", "NADP⁺": "NADPH", "NADPH": "NADP⁺"}
        other = {"NAD⁺": "NADP⁺", "NADP⁺": "NAD⁺", "NADH": "NADPH", "NADPH": "NADH"}
        return _question(
            6, CARRIER_STEMS[reaction], form,
            [("swaps_oxidised_and_reduced", flip[form]),
             ("swaps_nad_and_nadp", other[form]),
             ("swaps_both", flip[other[form]])],
            "NAD ใช้ในการสลายสารอาหาร ส่วน NADP ใช้ในการสังเคราะห์ด้วยแสง "
            "รูปที่มีประจุบวกยังรับอิเล็กตรอนได้ รูปที่มี H คือรูปที่รับอิเล็กตรอนแล้ว",
            "การหายใจระดับเซลล์")


FOODS = {
    "fatty acid": "ผลิตภัณฑ์จากการสลายกรดไขมันด้วย beta oxidation",
    "glycerol": "กลีเซอรอลที่ได้จากการย่อยไขมัน หลังเติมหมู่ฟอสเฟตและถูกออกซิไดซ์แล้ว",
    "alanine": "กรดคีโตที่ได้จาก alanine หลังย้ายหมู่อะมิโนออก",
    "serine": "กรดคีโตที่ได้จาก serine หลังตัดหมู่อะมิโนออก",
    "glutamate": "กรดคีโตที่ได้จาก glutamate หลังย้ายหมู่อะมิโนออก",
    "aspartate": "กรดคีโตที่ได้จาก aspartate หลังย้ายหมู่อะมิโนออก",
}


@question_type("biology.posn2560_q08", display_name={"th": "จุดที่สารอาหารเข้าสู่การหายใจระดับเซลล์"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class FoodEntryPoints(_Base):
    def build(self, rng, **params):
        spec, food = rng.choice(RESPIRATION_MAPS), rng.choice(tuple(FOODS))
        answer = q08.solve(food=food, parts=spec.parts)
        return _question(
            8, f"จากแผนภาพการหายใจระดับเซลล์ {FOODS[food]} เข้าสู่กระบวนการที่ลูกศรหมายเลขใด",
            f"หมายเลข {answer}",
            [(f"joins_at_{part}", f"หมายเลข {i + 1}")
             for i, part in enumerate(spec.parts) if i + 1 != answer],
            "นับจำนวนคาร์บอนของสารที่ได้ แล้วเทียบกับสารในแผนภาพ "
            "หมู่ acetyl มี 2 คาร์บอน G3P และ pyruvate มี 3 คาร์บอน กรดในวัฏจักรเครบส์มี 4 ถึง 6 คาร์บอน",
            "การหายใจระดับเซลล์",
            (spec.asset_id, "แผนภาพการหายใจระดับเซลล์จาก glucose ผ่าน G3P, pyruvate, acetyl CoA "
                            "และ Krebs cycle ไปยัง ETC มีลูกศรทางเข้าสี่แห่ง หมายเลข 1 ถึง 4"))


@question_type("biology.posn2560_q09", display_name={"th": "ผลิตภัณฑ์จากการเปลี่ยน pyruvate เป็น acetyl CoA"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class PyruvateOxidation(_Base):
    def build(self, rng, **params):
        number, from_glucose = 2 * rng.randint(1, 12), rng.random() < 0.5
        pyruvates = 2 * number if from_glucose else number
        # Miscounting halves the products of glucose, or doubles those of pyruvate.
        wrong = number if from_glucose else 2 * number
        nadh, fadh2, gas = q09.solve(pyruvates=pyruvates)

        def made(a, b, c):
            return f"NADH {a}, FADH₂ {b}, CO₂ {c}"
        start = "glucose" if from_glucose else "pyruvate"
        return _question(
            9, f"เมื่อเริ่มจาก {start} {number} โมเลกุล เฉพาะขั้น oxidative decarboxylation "
               "ที่เปลี่ยน pyruvate ทั้งหมดเป็น acetyl CoA ให้ NADH, FADH₂ และ CO₂ อย่างละกี่โมเลกุล",
            made(nadh, fadh2, gas),
            [("makes_fadh2_instead", made(fadh2, nadh, gas)),
             ("miscounts_pyruvate", made(wrong, 0, wrong)),
             ("miscounts_and_makes_fadh2", made(0, wrong, wrong))],
            "glucose หนึ่งโมเลกุลให้ pyruvate สองโมเลกุล และตัวรับอิเล็กตรอนของ pyruvate dehydrogenase คือ NAD⁺",
            "การหายใจระดับเซลล์")


@question_type("biology.posn2560_q10", display_name={"th": "การสลายกรดไขมันด้วย beta oxidation"},
               level=LEVEL, subject=SUBJECT, topic="การหายใจระดับเซลล์")
class BetaOxidation(_Base):
    def build(self, rng, **params):
        carbons = 2 * rng.randint(4, 13)
        acetyl, rounds = q10.solve(carbons=carbons)
        if rng.random() < 0.5:
            stem = (f"กรดไขมันอิ่มตัวที่มีคาร์บอน {carbons} อะตอม ถูกสลายด้วย beta oxidation จนหมด "
                    "ได้ acetyl CoA กี่โมเลกุล และต้องตัดสายกี่รอบ")
            right, slipped, unit, slipped_rounds = acetyl, carbons, "acetyl CoA {} โมเลกุล", carbons - 1
        else:
            stem = (f"กรดไขมันอิ่มตัวชนิดหนึ่งถูกสลายด้วย beta oxidation จนหมดได้ acetyl CoA {acetyl} โมเลกุล "
                    "กรดไขมันนี้มีคาร์บอนกี่อะตอม และต้องตัดสายกี่รอบ")
            right, slipped, unit, slipped_rounds = carbons, acetyl, "คาร์บอน {} อะตอม", rounds

        def claim(count, cuts):
            return f"{unit.format(count)} ตัด {cuts} รอบ"
        return _question(
            10, stem, claim(right, rounds),
            [("cuts_one_carbon_at_a_time", claim(slipped, slipped_rounds)),
             ("counts_a_round_for_the_last_piece", claim(right, rounds + 1)),
             ("makes_both_slips", claim(slipped, slipped_rounds + 1))],
            "แต่ละรอบตัดคาร์บอนออก 2 อะตอมเป็น acetyl CoA และรอบสุดท้ายได้ acetyl CoA พร้อมกันสองโมเลกุล",
            "การหายใจระดับเซลล์")


POLYMER_TH = {"cellulose": "เซลลูโลส", "chitin": "ไคทิน"}
WALLS = {"algal wall": "ผนังเซลล์ของสาหร่ายสีเขียว", "fungal wall": "ผนังเซลล์ของรา"}


@question_type("biology.posn2560_q11", display_name={"th": "โครงสร้างของเซลลูโลสและไคทิน"},
               level=LEVEL, subject=SUBJECT, topic="คาร์โบไฮเดรต")
class CelluloseAndChitin(_Base):
    def build(self, rng, **params):
        spec, name = rng.choice(POLYMER_PANELS), rng.choice(tuple(POLYMER_TH))
        letter, wall = q11.solve(name=name, parts=spec.parts)
        # The other straight chain is the usual slip, so it is offered most often.
        twin = "chitin" if name == "cellulose" else "cellulose"
        other = rng.choice((twin, twin, "amylose", "glycogen"))
        wrong_letter = "ABCD"[spec.parts.index(other)]
        wrong_wall = next(w for w in WALLS if w != wall)

        def claim(panel, where):
            return f"ภาพ {panel} พบใน{WALLS[where]}"
        return _question(
            11, "ภาพ A–D แสดงโครงสร้างอย่างง่ายของพอลิแซ็กคาไรด์สี่ชนิด "
                f"ภาพใดคือ{POLYMER_TH[name]} และพบสารนี้ที่ใด",
            claim(letter, wall),
            [(f"picks_{other}", claim(wrong_letter, wall)),
             ("swaps_the_walls", claim(letter, wrong_wall)),
             ("wrong_chain_and_wall", claim(wrong_letter, wrong_wall))],
            "เซลลูโลสและไคทินเป็นสายตรงไม่แตกแขนง แต่หน่วยย่อยของไคทินมีหมู่ที่มีไนโตรเจน",
            "คาร์โบไฮเดรต",
            (spec.asset_id, "ภาพพอลิแซ็กคาไรด์สี่แบบ A ถึง D มีสายตรงที่มีหมู่ OH "
                            "สายตรงที่มีหมู่ NHCOCH₃ สายขดเป็นเกลียว และสายแตกแขนง"))


@question_type("biology.posn2560_q13", display_name={"th": "โครงสร้างของฮอร์โมนเพศ"},
               level=LEVEL, subject=SUBJECT, topic="ลิพิด")
class SexSteroids(_Base):
    def build(self, rng, **params):
        spec, name = rng.choice(STEROID_PANELS), rng.choice(("testosterone", "estradiol"))
        letter = q13.solve(name=name, parts=spec.parts)
        shown = "testosterone" if name == "testosterone" else "estradiol ซึ่งเป็น estrogen ชนิดหนึ่ง"
        return _question(
            13, "ฮอร์โมนเพศ estrogen และ testosterone มีวงแหวนคาร์บอนสี่วงเหมือนกัน "
                f"แต่ต่างกันที่หมู่ฟังก์ชัน จากภาพสเตอรอยด์สี่ชนิด ภาพใดคือ {shown}",
            f"ภาพ {letter}",
            [(f"picks_{part}", f"ภาพ {x}") for x, part in zip("ABCD", spec.parts) if x != letter],
            "ดูวงแหวนแรกว่าเป็นวงอะโรมาติกที่มีหมู่ OH หรือเป็นวงที่มีหมู่คีโตน แล้วดูหมู่ที่วงห้าเหลี่ยม",
            "ลิพิด",
            (spec.asset_id, "ภาพสูตรโครงสร้างสเตอรอยด์สี่ชนิด A ถึง D "
                            "มีวงแหวนสี่วงเหมือนกันแต่หมู่ฟังก์ชันต่างกัน"))


EVENTS = {
    "pectin": "การลำเลียงและปล่อย pectin ขณะสร้าง cell plate ของเซลล์พืช",
    "insulin": "การหลั่ง insulin จากเซลล์ตับอ่อน",
    "neurotransmitter": "การปล่อยสารสื่อประสาทที่ปลายแอกซอน",
    "droplets": "การนำของเหลวและสารที่ละลายอยู่เข้าสู่เซลล์ไข่",
    "bacterium": "การกำจัดแบคทีเรียของ neutrophil",
    "amoeba": "การกินพารามีเซียมของอะมีบา",
    "sodium": "การขับ Na⁺ ออกจากเซลล์ประสาทไปยังบริเวณที่มี Na⁺ เข้มข้นกว่า",
}


@question_type("biology.posn2560_q14", display_name={"th": "การลำเลียงสารแบบต่าง ๆ ผ่านเยื่อหุ้มเซลล์"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงสารผ่านเยื่อ")
class MembraneTransport(_Base):
    def build(self, rng, **params):
        spec, event = rng.choice(TRANSPORT_PANELS), rng.choice(tuple(EVENTS))
        letter = q14.solve(event=event, parts=spec.parts)
        return _question(
            14, "ภาพ A–D แสดงการลำเลียงสารผ่านเยื่อหุ้มเซลล์สี่แบบ (ด้านบนของภาพคือนอกเซลล์) "
                f"{EVENTS[event]}คล้ายกับการลำเลียงในภาพใด",
            f"ภาพ {letter}",
            [(f"picks_{part}", f"ภาพ {x}") for x, part in zip("ABCD", spec.parts) if x != letter],
            "ดูทิศทางว่าสารเข้าหรือออกจากเซลล์ แล้วดูว่าใช้เวสิเคิลหรือโปรตีนในเยื่อ "
            "และสารที่เข้าเป็นของเหลวหรือเป็นชิ้นขนาดใหญ่",
            "การลำเลียงสารผ่านเยื่อ",
            (spec.asset_id, "ภาพการลำเลียงสารผ่านเยื่อหุ้มเซลล์สี่แบบ A ถึง D มีลูกศรบอกทิศทาง"))


MODE_NAMES = {"AD": "autosomal dominant", "AR": "autosomal recessive",
              "XD": "X-linked dominant", "XR": "X-linked recessive"}


@question_type("biology.posn2560_q18", display_name={"th": "แบบแผนการถ่ายทอดลักษณะผิดปกติ"},
               level=LEVEL, subject=SUBJECT, topic="การถ่ายทอดลักษณะบนโครโมโซมเพศ")
class InheritancePattern(_Base):
    def build(self, rng, **params):
        wanted = rng.choice(MODES)
        spec = rng.choice([s for s in INHERITANCE_CROSSES if s.mode == wanted])
        by_parent = {parent: shares for parent, *shares in spec.crosses}
        mode = q18.solve(shares=(*by_parent["father"], *by_parent["mother"]))
        place = {"A": "X", "X": "A"}[mode[0]]
        kind = {"D": "R", "R": "D"}[mode[1]]
        return _question(
            18, "แผนภาพรวมข้อมูลจากหลายครอบครัวที่พ่อหรือแม่เพียงคนเดียวมีความผิดปกติทางพันธุกรรมชนิดเดียวกัน "
                "(สี่เหลี่ยม = ชาย วงกลม = หญิง สีทึบ = ผิดปกติ) ตัวเลขคือร้อยละของลูกชายและลูกสาวที่ผิดปกติ "
                "ถ้าพ่อแม่ที่ปกติทุกคนไม่มีแอลลีลผิดปกตินี้ ความผิดปกตินี้ถ่ายทอดแบบใด",
            MODE_NAMES[mode],
            [("mistakes_the_chromosome", MODE_NAMES[place + mode[1]]),
             ("mistakes_the_dominance", MODE_NAMES[mode[0] + kind]),
             ("mistakes_both", MODE_NAMES[place + kind])],
            "พ่อให้โครโมโซม X แก่ลูกสาวเท่านั้น ถ้าผลของลูกชายกับลูกสาวต่างกันแสดงว่ายีนอยู่บนโครโมโซม X "
            "ถ้าลูกได้แอลลีลผิดปกติเพียงแอลลีลเดียวแล้วแสดงอาการ แอลลีลนั้นเป็นแอลลีลเด่น",
            "การถ่ายทอดลักษณะบนโครโมโซมเพศ",
            (spec.asset_id, "พันธุประวัติรวมสองแบบ "
             + " ".join(f"แบบ {k + 1} {'พ่อ' if parent == 'father' else 'แม่'}ผิดปกติ "
                        f"ลูกชายผิดปกติร้อยละ {int(sons * 100)} ลูกสาวผิดปกติร้อยละ {int(daughters * 100)}"
                        for k, (parent, sons, daughters) in enumerate(spec.crosses))))


POLYGENIC = (("สีเมล็ดข้าวสาลี", "เมล็ดสีขาว", "ต้น"), ("สีเปลือกเมล็ดของพืชชนิดหนึ่ง", "สีอ่อนที่สุด", "ต้น"),
             ("สีลำตัวของแมลงชนิดหนึ่ง", "สีเข้มที่สุด", "ตัว"))


@question_type("biology.posn2560_q19", display_name={"th": "การถ่ายทอดลักษณะแบบพอลิยีน"},
               level=LEVEL, subject=SUBJECT, topic="พอลิยีน")
class PolygenicTrait(_Base):
    def build(self, rng, **params):
        spec, total = rng.choice(POLYGENE_BARS), 1024 * rng.randint(1, 6)
        trait, extreme, unit = rng.choice(POLYGENIC)
        pairs, count = q19.solve(classes=2 * spec.pairs + 1, total=total)
        # Reading one class too few or too many shifts the count of gene pairs.
        wrong = pairs + 1 if pairs == 2 or (pairs == 3 and rng.random() < 0.5) else pairs - 1

        def claim(genes, number):
            return f"{genes} คู่ และ {number:,} {unit}"
        return _question(
            19, f"{trait}ควบคุมด้วยยีนหลายคู่ที่อยู่ต่างโครโมโซมกันและมีผลเท่ากันแบบสะสม "
                "ผสมพันธุ์แท้ที่มีลักษณะสุดขั้วสองแบบ แล้วผสม F1 กันเองได้ F2 "
                f"ที่มีจำนวน (N) ในแต่ละฟีโนไทป์ดังกราฟ ถ้ามี F2 ทั้งหมด {total:,} {unit} "
                f"ลักษณะนี้ควบคุมด้วยยีนกี่คู่ และคาดว่าจะพบ F2 ที่มี{extreme}เท่าใด",
            claim(pairs, count),
            [("counts_one_parent_only", claim(pairs, total // 2 ** pairs)),
             ("misreads_the_gene_pairs", claim(wrong, total // 4 ** wrong)),
             ("misreads_and_counts_one_parent", claim(wrong, total // 2 ** wrong))],
            "ยีน n คู่ให้ฟีโนไทป์ได้ 2n + 1 แบบ และลักษณะสุดขั้วแบบหนึ่งต้องได้แอลลีลแบบเดียวกันครบทุกตำแหน่งจากทั้งพ่อและแม่",
            "พอลิยีน",
            (spec.asset_id, f"กราฟแท่งจำนวน F2 ของฟีโนไทป์ {2 * spec.pairs + 1} แบบ สูงสุดตรงกลางและลดลงสมมาตรสองข้าง"))


# ---- wave 3 -----------------------------------------------------------------

def _numbered(number, stem, spec, answer, prefix, hint, topic, alt):
    """A question whose choices are the four numbers on a plate."""
    return _question(
        number, stem, f"หมายเลข {answer}",
        [(f"{prefix}_{part}".lower(), f"หมายเลข {i + 1}")
         for i, part in enumerate(spec.parts) if i + 1 != answer],
        hint, topic, (spec.asset_id, alt))


GASTRIC_STEMS = {
    "steroid": "ยากลุ่มสเตอรอยด์ลดการหลั่งสารจากเซลล์หมายเลขใด จนผนังกระเพาะอาหารขาดชั้นป้องกันและเกิดแผล",
    "proton pump inhibitor": "ยาที่ยับยั้ง proton pump เพื่อลดกรดในกระเพาะอาหารออกฤทธิ์ที่เซลล์หมายเลขใด",
    "b12 anaemia": "ผู้ป่วยที่ขาด intrinsic factor จนดูดซึมวิตามิน B₁₂ ไม่ได้ มีความผิดปกติที่เซลล์หมายเลขใด",
    "pepsinogen": "เซลล์หมายเลขใดหลั่งเอนไซม์ย่อยโปรตีนในรูปที่ยังไม่ทำงาน",
    "gastrin": "เซลล์หมายเลขใดหลั่งฮอร์โมนเข้าสู่หลอดเลือดเพื่อกระตุ้นการหลั่งกรด",
}


@question_type("biology.posn2560_q21", display_name={"th": "เซลล์ในต่อมของกระเพาะอาหาร"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class GastricGland(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GASTRIC_GLANDS), rng.choice(tuple(GASTRIC_STEMS))
        return _numbered(
            21, f"จากภาพต่อมในผนังกระเพาะอาหาร {GASTRIC_STEMS[case]}", spec,
            q21.solve(case=case, parts=spec.parts), "picks",
            "เซลล์ที่ผิวและปากต่อมสร้างเมือก เซลล์รูปโค้งนูนที่มีร่องลึกสร้างกรด "
            "เซลล์ที่มีแกรนูลจำนวนมากด้านโพรงต่อมสร้างเอนไซม์ และเซลล์ที่มีแกรนูลด้านหลอดเลือดสร้างฮอร์โมน",
            "ระบบย่อยอาหาร",
            "ภาพตัดผนังกระเพาะอาหารแสดงชั้นเมือก เซลล์ผิว และต่อมที่มีเซลล์หลายชนิด มีเส้นชี้หมายเลข 1 ถึง 4")


DIGESTION_EVENTS = {
    "neutrophil": "การทำลายแบคทีเรียของ neutrophil",
    "amoeba": "การย่อยเหยื่อที่อะมีบาโอบล้อมไว้",
    "paramecium": "การย่อยแบคทีเรียที่พารามีเซียมกิน",
    "sponge": "การย่อยอาหารของฟองน้ำ",
    "autophagy": "การย่อยออร์แกเนลล์ที่เสื่อมสภาพ",
    "fat": "การย่อยไขมันที่ลำไส้เล็กของคน",
    "t_cell": "การทำลายเซลล์ติดไวรัสของ cytotoxic T cell",
    "brush_border": "การย่อยมอลโทสที่ผิวเซลล์ลำไส้เล็ก",
    "pepsin": "การย่อยโปรตีนด้วยเพปซินของคน",
    "bread_mould": "การย่อยแป้งขนมปังของราดำ",
    "spider": "การย่อยเหยื่อของแมงมุม",
}


@question_type("biology.posn2560_q22", display_name={"th": "การย่อยภายในเซลล์และภายนอกเซลล์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบย่อยอาหาร")
class IntracellularDigestion(_Base):
    def build(self, rng, **params):
        inside = rng.random() < 0.6
        same = [e for e in DIGESTION_EVENTS if q22.INSIDE[e] == inside]
        rest = [e for e in DIGESTION_EVENTS if q22.INSIDE[e] != inside]
        events = [rng.choice(same), *rng.sample(rest, 3)]
        answer = events[q22.solve(events=tuple(events), inside=inside) - 1]
        kind = "ภายในเซลล์ (intracellular digestion)" if inside else "ภายนอกเซลล์ (extracellular digestion)"
        return _question(
            22, f"เหตุการณ์ใดเป็นการย่อย{kind}", DIGESTION_EVENTS[answer],
            [(f"misplaces_{e}", DIGESTION_EVENTS[e]) for e in events if e != answer],
            "ถามว่าเอนไซม์พบกับสิ่งที่ถูกย่อยที่ใด ถ้าอยู่ในเวสิเคิลที่รวมกับไลโซโซมเป็นการย่อยภายในเซลล์ "
            "ถ้าเอนไซม์ถูกปล่อยออกหรืออยู่ที่ผิวด้านนอกของเซลล์เป็นการย่อยภายนอกเซลล์",
            "ระบบย่อยอาหาร")


FLOW_TH = {"pressure": "ความดันเลือด", "velocity": "ความเร็วของเลือด",
           "area": "พื้นที่หน้าตัดรวมของหลอดเลือด"}


@question_type("biology.posn2560_q23", display_name={"th": "ความดันและความเร็วของเลือดในหลอดเลือด"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class VesselFlow(_Base):
    def build(self, rng, **params):
        spec = rng.choice(FLOW_CURVES)
        ask = tuple(rng.sample(FLOW_QUANTITIES, 2))
        first, second = q23.solve(ask=ask, parts=spec.parts)
        third = next(x for x in "ABC" if x not in (first, second))

        def claim(a, b):
            return f"{FLOW_TH[ask[0]]}คือ {a} และ{FLOW_TH[ask[1]]}คือ {b}"
        return _question(
            23, "กราฟแสดงความดันเลือด ความเร็วของเลือด และพื้นที่หน้าตัดรวมของหลอดเลือด "
                "ในหลอดเลือดห้าชนิดที่ต่อกัน เส้น A–C เส้นใดตรงกับปริมาณในข้อใด",
            claim(first, second),
            [("swaps_the_two_curves", claim(second, first)),
             ("takes_the_third_curve_for_the_second", claim(second, third)),
             ("takes_the_third_curve_for_the_first", claim(third, first))],
            "ความดันลดลงตลอดทาง ส่วนความเร็วแปรผกผันกับพื้นที่หน้าตัดรวม "
            "เลือดจึงไหลช้าที่สุดในบริเวณที่หลอดเลือดแตกแขนงมากที่สุด",
            "ระบบหมุนเวียนเลือด",
            (spec.asset_id, "กราฟสามเส้น A ถึง C ตาม artery, arteriole, capillary, venule และ vein "
                            "เส้นหนึ่งลดลงตลอด เส้นหนึ่งต่ำสุดตรงกลาง และเส้นหนึ่งสูงสุดตรงกลาง"))


ANIMALS = {"sea_bass": "ปลากะพง", "frog": "กบนา", "earthworm": "ไส้เดือนดิน", "snake": "งูเห่า",
           "sea_crab": "ปูทะเล", "prawn": "กุ้งกุลาดำ", "squid": "หมึกกล้วย",
           "honeybee": "ผึ้งหลวง", "grasshopper": "ตั๊กแตน", "butterfly": "ผีเสื้อ"}
PIGMENT_STEMS = {"none": "สัตว์ในข้อใดไม่มี respiratory pigment ในเลือด",
                 "haemoglobin": "สัตว์ในข้อใดใช้ hemoglobin ลำเลียงออกซิเจนในเลือด",
                 "haemocyanin": "สัตว์ในข้อใดใช้ hemocyanin ลำเลียงออกซิเจนในเลือด"}


@question_type("biology.posn2560_q24", display_name={"th": "สารสีที่ใช้ลำเลียงออกซิเจนในเลือดสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class RespiratoryPigments(_Base):
    def build(self, rng, **params):
        pigment = rng.choice(tuple(PIGMENT_STEMS))
        has = [a for a in ANIMALS if q24.PIGMENT[a] == pigment]
        groups = [[a for a in ANIMALS if q24.PIGMENT[a] == p] for p in PIGMENT_STEMS if p != pigment]
        rng.shuffle(groups)
        # Two animals from one other group and one from the other, so no choice stands alone.
        animals = [rng.choice(has), *rng.sample(groups[0], 2), rng.choice(groups[1])]
        answer = animals[q24.solve(animals=tuple(animals), pigment=pigment) - 1]
        return _question(
            24, PIGMENT_STEMS[pigment], ANIMALS[answer],
            [(f"misjudges_{a}", ANIMALS[a]) for a in animals if a != answer],
            "แมลงส่งออกซิเจนถึงเซลล์ด้วยท่อลม ครัสเตเชียนและหมึกใช้สารสีที่มีทองแดง "
            "สัตว์มีกระดูกสันหลังและไส้เดือนดินใช้สารสีที่มีเหล็ก",
            "ระบบหมุนเวียนเลือด")


CO2_STEMS = {
    "most": "เลือดลำเลียงแก๊สคาร์บอนไดออกไซด์ส่วนใหญ่ประมาณร้อยละ 70 ในรูปหมายเลขใด",
    "least": "เลือดลำเลียงแก๊สคาร์บอนไดออกไซด์น้อยที่สุดประมาณร้อยละ 7 ในรูปหมายเลขใด",
    "protein": "การลำเลียงแก๊สคาร์บอนไดออกไซด์โดยจับกับโปรตีนในเม็ดเลือดแดงคือหมายเลขใด",
    "enzyme": "ขั้นที่ต้องใช้เอนไซม์ carbonic anhydrase คือหมายเลขใด",
}


@question_type("biology.posn2560_q25", display_name={"th": "การลำเลียงคาร์บอนไดออกไซด์ในเลือด"},
               level=LEVEL, subject=SUBJECT, topic="การแลกเปลี่ยนแก๊ส")
class CarbonDioxideTransport(_Base):
    def build(self, rng, **params):
        spec, fact = rng.choice(CO2_PLATES), rng.choice(tuple(CO2_STEMS))
        return _numbered(
            25, f"จากภาพการลำเลียงคาร์บอนไดออกไซด์จากเนื้อเยื่อเข้าสู่หลอดเลือดฝอย {CO2_STEMS[fact]}",
            spec, q25.solve(fact=fact, parts=spec.parts), "picks",
            "CO₂ ส่วนน้อยละลายในพลาสมา บางส่วนจับกับ hemoglobin และส่วนใหญ่ถูกเปลี่ยนเป็น HCO₃⁻ "
            "ในเม็ดเลือดแดงก่อนออกสู่พลาสมา",
            "การแลกเปลี่ยนแก๊ส",
            "ภาพเซลล์เนื้อเยื่อเหนือหลอดเลือดฝอยที่มีเม็ดเลือดแดงหนึ่งเซลล์ "
            "แสดง CO₂ ในพลาสมา Hb–CO₂ ปฏิกิริยาของ CO₂ กับน้ำ และ HCO₃⁻ มีหมายเลข 1 ถึง 4")


LEAK_STEMS = {
    "systolic falls": "เลือดไหลย้อนขณะหัวใจห้องล่างบีบตัว ทำให้เลือดออกสู่ aorta น้อยลงและ systolic pressure ลดลง",
    "diastolic falls": "เลือดไหลย้อนจาก aorta ขณะหัวใจห้องล่างคลายตัว ทำให้ diastolic pressure ลดลง",
    "neck veins pulse": "เลือดไหลย้อนขณะหัวใจห้องล่างบีบตัว ทำให้หลอดเลือดดำที่คอโป่งและเต้นตามจังหวะหัวใจ",
    "right ventricle refills": "เลือดที่กำลังไปปอดไหลย้อนขณะหัวใจห้องล่างคลายตัว ทำให้หัวใจห้องล่างขวามีเลือดค้างมากขึ้น",
}


@question_type("biology.posn2560_q26", display_name={"th": "ผลของลิ้นหัวใจรั่ว"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class LeakingValves(_Base):
    def build(self, rng, **params):
        spec, effect = rng.choice(HEART_VALVES), rng.choice(tuple(LEAK_STEMS))
        return _numbered(
            26, f"จากภาพหัวใจ ถ้าลิ้นหมายเลขใดรั่ว {LEAK_STEMS[effect]}", spec,
            q26.solve(effect=effect, parts=spec.parts), "picks",
            "ลิ้นระหว่างห้องบนกับห้องล่างต้องปิดขณะห้องล่างบีบตัว "
            "ส่วนลิ้นที่โคนหลอดเลือดแดงใหญ่ต้องปิดขณะห้องล่างคลายตัว แล้วดูว่าผลเกิดที่หัวใจซีกใด",
            "ระบบหมุนเวียนเลือด",
            "ภาพหัวใจสี่ห้องมองจากด้านหน้า มีเส้นชี้ลิ้นหัวใจสี่ลิ้น หมายเลข 1 ถึง 4")


@question_type("biology.posn2560_q27", display_name={"th": "ปริมาตรพลาสมาในร่างกาย"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class PlasmaVolume(_Base):
    def build(self, rng, **params):
        spec, mass = rng.choice(SPUN_BLOOD), 5 * rng.randint(8, 18)
        part = rng.choice(("plasma", "plasma", "cells"))
        volume = q27.solve(mass=mass, cells=spec.cells, part=part)
        other = q27.solve(mass=mass, cells=spec.cells, part="cells" if part == "plasma" else "plasma")
        name = "พลาสมา" if part == "plasma" else "เม็ดเลือดแดง"

        def litres(v):
            return f"{float(v):.2f} ลิตร"
        return _question(
            27, f"ภาพแสดงเลือดของคนคนหนึ่งก่อนและหลังปั่นแยก คนนี้มีมวล {mass} กิโลกรัม "
                "และมีเลือดร้อยละ 8 ของมวลร่างกาย "
                f"ร่างกายมี{name}ประมาณเท่าใด (ให้เลือด 1 กิโลกรัมมีปริมาตร 1 ลิตร)",
            litres(volume),
            [("reads_the_other_layer", litres(other)),
             ("takes_half_of_the_blood", litres((volume + other) / 2)),
             ("gives_all_the_blood", litres(volume + other))],
            "หาปริมาตรเลือดทั้งหมดก่อน แล้วอ่านสัดส่วนของแต่ละชั้นจากสเกล "
            "ชั้นล่างคือเม็ดเลือดแดงซึ่งหนักกว่า ชั้นบนคือพลาสมา",
            "ระบบหมุนเวียนเลือด",
            (spec.asset_id, "ภาพหลอดเลือดก่อนปั่นและหลังปั่น หลอดหลังปั่นมีสเกล 0 ถึง 100% "
                            f"ชั้นล่างสีแดงสูงถึง {spec.cells}% ชั้นบนสีเหลืองถึง 100%"))


CLOTTING_STEMS = {
    "makes fibrin": "เอนไซม์ที่เปลี่ยน fibrinogen เป็น fibrin คือหมายเลขใด",
    "needs vitamin k": "โปรตีนที่ตับต้องใช้วิตามิน K ในการสร้างและเป็นสารตั้งต้นของ thrombin คือหมายเลขใด",
    "soluble in plasma, becomes threads": "โปรตีนที่ละลายอยู่ในพลาสมาและถูก thrombin เปลี่ยนเป็นเส้นใยคือหมายเลขใด",
    "net": "เส้นใยที่สานเป็นร่างแหดักเม็ดเลือดแดงไว้คือหมายเลขใด",
}


@question_type("biology.posn2560_q28", display_name={"th": "กลไกการแข็งตัวของเลือด"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class BloodClotting(_Base):
    def build(self, rng, **params):
        spec, role = rng.choice(CLOTTING_PLATES), rng.choice(tuple(CLOTTING_STEMS))
        return _numbered(
            28, f"จากแผนภาพการแข็งตัวของเลือด (ลูกศรสีเขียว = กระตุ้นปฏิกิริยา) {CLOTTING_STEMS[role]}",
            spec, q28.solve(role=role, parts=spec.parts), "picks",
            "ไล่ย้อนจากก้อนเลือด ร่างแหเกิดจากโปรตีนที่ละลายน้ำ และเอนไซม์ที่เปลี่ยนโปรตีนนั้นก็ต้องถูกกระตุ้นมาก่อน",
            "ระบบหมุนเวียนเลือด",
            "แผนภาพการแข็งตัวของเลือดจากแผลและเกล็ดเลือดผ่าน thromboplastin และ Ca²⁺ "
            "ไปสู่ปฏิกิริยาสองขั้นและร่างแหที่ดักเม็ดเลือดแดง สารสี่ชนิดแทนด้วยหมายเลข 1 ถึง 4")


LIVER_TH = {"stores": "กลูโคสเป็นไกลโคเจน", "releases": "ไกลโคเจนเป็นกลูโคส"}


@question_type("biology.posn2560_q29", display_name={"th": "ตับกับการรักษาระดับน้ำตาลในเลือด"},
               level=LEVEL, subject=SUBJECT, topic="การรักษาดุลยภาพ")
class LiverAndGlucose(_Base):
    def build(self, rng, **params):
        spec, letter = rng.choice(GLUCOSE_CURVES), rng.choice("AB")
        hormone, work = q29.solve(level=spec.level_at(letter))
        rival = "glucagon" if hormone == "insulin" else "insulin"
        reverse = "releases" if work == "stores" else "stores"

        def claim(h, w):
            return f"ตับอ่อนหลั่ง {h} ตับเปลี่ยน{LIVER_TH[w]}"
        return _question(
            29, "กราฟแสดงระดับน้ำตาลในเลือดของคนปกติ แถบสีเขียวคือช่วงปกติ "
                f"ที่จุด {letter} ร่างกายปรับระดับน้ำตาลให้กลับสู่ช่วงปกติอย่างไร",
            claim(hormone, work),
            [("swaps_the_hormones", claim(rival, work)),
             ("reverses_the_liver_reaction", claim(hormone, reverse)),
             ("swaps_both", claim(rival, reverse))],
            "ดูก่อนว่าต้องเพิ่มหรือลดน้ำตาลในเลือด ตับเก็บน้ำตาลไว้ในรูปไกลโคเจนและสลายกลับเมื่อน้ำตาลต่ำ",
            "การรักษาดุลยภาพ",
            (spec.asset_id, f"กราฟระดับน้ำตาลในเลือดตามเวลา จุด {spec.letters[0]} อยู่"
             + ("สูงกว่า" if spec.states[0] == "high" else "ต่ำกว่า")
             + f"ช่วงปกติ และจุด {spec.letters[1]} อยู่"
             + ("สูงกว่า" if spec.states[1] == "high" else "ต่ำกว่า") + "ช่วงปกติ"))


ORGAN_TH = {"liver": "ตับ", "heart": "หัวใจ", "lungs": "ปอด", "brain": "สมอง", "kidneys": "ไต",
            "arm": "กล้ามเนื้อแขน", "intestine": "ลำไส้เล็ก"}
GIVEN_BY = {"intestine": "กินยาซึ่งดูดซึมที่ลำไส้เล็ก", "arm": "ฉีดยาเข้าหลอดเลือดดำที่แขน",
            "lungs": "สูดยาซึ่งดูดซึมที่ปอด"}
FULL = ("liver", "heart", "lungs", "heart")
#: The four routes, and the journeys that take each.
ROUTES = {
    FULL: (("intestine", "brain"), ("intestine", "kidneys"), ("intestine", "arm")),
    FULL[1:]: (("arm", "brain"), ("arm", "kidneys"), ("arm", "liver"), ("arm", "intestine")),
    FULL[:2]: (("intestine", "lungs"),),
    ("heart",): (("arm", "lungs"), ("lungs", "brain"), ("lungs", "kidneys"), ("lungs", "liver")),
}


@question_type("biology.posn2560_q30", display_name={"th": "เส้นทางของยาในระบบหมุนเวียนเลือด"},
               level=LEVEL, subject=SUBJECT, topic="ระบบหมุนเวียนเลือด")
class DrugRoute(_Base):
    def build(self, rng, **params):
        source, target = rng.choice(ROUTES[rng.choice(tuple(ROUTES))])
        route = q30.solve(source=source, target=target)

        def shown(path):
            return " → ".join(ORGAN_TH[stop] for stop in path)

        def liver_slip(path):
            return path[1:] if path[0] == "liver" else ("liver", *path)

        def lung_slip(path):
            return path[:-2] if "lungs" in path else (*path, "lungs", "heart")
        return _question(
            30, f"ผู้ป่วย{GIVEN_BY[source]} เส้นทางที่สั้นที่สุดที่เลือดพายาไปยัง{ORGAN_TH[target]}"
                "ต้องผ่านอวัยวะใดตามลำดับ (ไม่นับอวัยวะที่ดูดซึมยาและอวัยวะปลายทาง)",
            shown(route),
            [("mistakes_the_liver_step", shown(liver_slip(route))),
             ("mistakes_the_lung_circuit", shown(lung_slip(route))),
             ("mistakes_both", shown(liver_slip(lung_slip(route))))],
            "เลือดจากลำไส้เล็กผ่านตับก่อนเข้าหัวใจ และเลือดดำทุกสายต้องผ่านปอดก่อนออกไปเลี้ยงร่างกาย",
            "ระบบหมุนเวียนเลือด",
            (CIRCULATION_MAP[0].asset_id, "แผนภาพการไหลเวียนเลือดระหว่างสมอง ปอด หัวใจ ตับ ลำไส้เล็ก ไต และแขน "
                                          "สีแดงคือเลือดที่มีออกซิเจนมาก สีน้ำเงินคือเลือดที่มีออกซิเจนน้อย"))


# ---- wave 4 -----------------------------------------------------------------

def _panel(number, stem, spec, answer, hint, topic, alt):
    """A question whose choices are the four panels of a plate."""
    return _question(
        number, stem, f"ภาพ {answer}",
        [(f"picks_{part}", f"ภาพ {letter}")
         for letter, part in zip("ABCD", spec.parts) if letter != answer],
        hint, topic, (spec.asset_id, alt))


MOVEMENT_STEMS = {
    "nastic": "ภาพใดเป็นการตอบสนองที่มีทิศทางไม่ขึ้นกับทิศทางของสิ่งเร้า",
    "turgor": "ภาพใดเกิดจากการเปลี่ยนแรงดันเต่งของเซลล์ที่พัลไวนัส จึงเกิดเร็วและกลับคืนได้",
    "touch growth": "ภาพใดเป็นการเจริญเติบโตที่ตอบสนองต่อการสัมผัสอย่างมีทิศทาง",
    "towards light": "ภาพใดเป็นการตอบสนองแบบ positive phototropism",
    "with gravity": "ภาพใดเป็นการตอบสนองแบบ positive gravitropism",
}


@question_type("biology.posn2560_q31", display_name={"th": "การเคลื่อนไหวของพืชต่อสิ่งเร้า"},
               level=LEVEL, subject=SUBJECT, topic="การตอบสนองของพืช")
class PlantMovements(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MOVEMENT_PANELS), rng.choice(tuple(MOVEMENT_STEMS))
        return _panel(
            31, f"ภาพ A–D แสดงการเคลื่อนไหวของพืช {MOVEMENT_STEMS[case]}", spec,
            q31.solve(case=case, parts=spec.parts),
            "ดูว่าสิ่งเร้าคืออะไร การเคลื่อนไหวเกิดจากการเจริญหรือจากแรงดันเต่ง "
            "และถ้าสิ่งเร้ามาจากอีกด้านหนึ่ง พืชจะเปลี่ยนทิศทางหรือไม่",
            "การตอบสนองของพืช",
            "ภาพสี่ช่อง A ถึง D ของต้นอ่อนโค้งหาดวงอาทิตย์ รากโค้งลงในดิน มือเกาะพันหลัก และไมยราบก่อนกับหลังถูกแตะ")


HORMONE_TH = {"auxin": "auxin (IAA)", "cytokinin": "cytokinin (zeatin)", "ethylene": "ethylene",
              "abscisic_acid": "abscisic acid", "gibberellin": "gibberellin"}


@question_type("biology.posn2560_q32", display_name={"th": "แหล่งสร้างและการลำเลียงฮอร์โมนพืช"},
               level=LEVEL, subject=SUBJECT, topic="การตอบสนองของพืช")
class HormoneRoutes(_Base):
    def build(self, rng, **params):
        spec = rng.choice(HORMONE_MAPS)
        hormone = rng.choice(tuple(q32.PATH))
        return _numbered(
            32, "ภาพแสดงแหล่งสร้างและทิศทางของฮอร์โมนพืชสี่ชนิด ใบสีเหลืองคือใบที่ขาดน้ำ "
                f"หมายเลขใดแทน {HORMONE_TH[hormone]}", spec,
            q32.solve(hormone=hormone, parts=spec.parts), "picks",
            "นึกว่าฮอร์โมนนั้นสร้างที่ปลายยอด ปลายราก ผลสุก หรือใบที่ขาดน้ำ แล้วส่งผลที่ส่วนใด",
            "การตอบสนองของพืช",
            "ภาพต้นไม้ทั้งต้นมีลูกศรหมายเลข 1 ถึง 4 จากปลายยอดลงล่าง จากปลายรากขึ้นบน "
            "จากผลสุกไปผลดิบ และภาพขยายปากใบที่ปิดของใบขาดน้ำ")


DIRECTION_TH = {"in": "เข้าสู่", "out": "ออกจาก"}


@question_type("biology.posn2560_q33", display_name={"th": "กลไกการเปิดปิดปากใบ"},
               level=LEVEL, subject=SUBJECT, topic="การคายน้ำของพืช")
class StomaMechanism(_Base):
    def build(self, rng, **params):
        spec = rng.choice(STOMA_CHANGES)
        before, after = spec.widths()
        ions, water = q33.solve(before=before, after=after)
        other = {"in": "out", "out": "in"}

        def claim(k, w):
            return f"K⁺ {DIRECTION_TH[k]}เซลล์คุม และน้ำ{DIRECTION_TH[w]}เซลล์คุม"
        return _question(
            33, "ภาพแสดงปากใบก่อนและหลังการเปลี่ยนแปลง ข้อใดอธิบายการเคลื่อนที่สุทธิของ K⁺ และน้ำได้ถูกต้อง",
            claim(ions, water),
            [("reverses_the_ions", claim(other[ions], water)),
             ("reverses_the_water", claim(ions, other[water])),
             ("reverses_both", claim(other[ions], other[water]))],
            "ปากใบกว้างขึ้นเมื่อเซลล์คุมเต่ง และน้ำออสโมซิสไปยังด้านที่มีตัวละลายมากกว่า",
            "การคายน้ำของพืช",
            (spec.asset_id, "ภาพผิวใบสองภาพต่อกันด้วยลูกศร เซลล์คุมคู่หนึ่ง"
             + ("จากปากใบปิดเป็นปากใบเปิด" if spec.change == "opens" else "จากปากใบเปิดเป็นปากใบปิด")))


HORMONE_STEMS = {
    "dormancy": "ฮอร์โมนพืชชนิดใดยับยั้งการงอกและทำให้เมล็ดพักตัว",
    "dry_leaf": "ฮอร์โมนพืชชนิดใดเพิ่มขึ้นเมื่อพืชขาดน้ำและทำให้ปากใบปิด",
    "ripening": "ฮอร์โมนพืชชนิดใดทำให้กล้วยดิบที่บ่มรวมกับกล้วยสุกสุกเร็วขึ้น",
    "leaf_fall": "ฮอร์โมนพืชชนิดใดมีสถานะแก๊สและกระตุ้นการหลุดร่วงของใบ",
    "side_buds": "ฮอร์โมนพืชชนิดใดกระตุ้นการเจริญของตาข้าง",
    "green_leaves": "ฮอร์โมนพืชชนิดใดกระตุ้นการแบ่งเซลล์และชะลอการแก่ของใบ",
    "dwarf_plant": "ฮอร์โมนพืชชนิดใดทำให้ถั่วพันธุ์เตี้ยมีลำต้นยืดยาวจนสูงเท่าพันธุ์สูง",
    "starch_grain": "ฮอร์โมนพืชชนิดใดกระตุ้นการสร้างอะไมเลสในเมล็ดข้าวบาร์เลย์ที่กำลังงอก",
    "cuttings": "ฮอร์โมนพืชชนิดใดใช้จุ่มโคนกิ่งปักชำเพื่อกระตุ้นการออกราก",
    "apical_dominance": "ฮอร์โมนพืชชนิดใดจากปลายยอดยับยั้งการเจริญของตาข้าง",
}


@question_type("biology.posn2560_q34", display_name={"th": "หน้าที่ของฮอร์โมนพืช"},
               level=LEVEL, subject=SUBJECT, topic="การตอบสนองของพืช")
class HormoneEffects(_Base):
    def build(self, rng, **params):
        case = rng.choice(tuple(HORMONE_STEMS))
        answer = q34.solve(case=case)
        others = rng.sample([h for h in HORMONE_TH if h != answer], 3)
        return _question(
            34, HORMONE_STEMS[case], HORMONE_TH[answer].split(" (")[0],
            [(f"picks_{h}", HORMONE_TH[h].split(" (")[0]) for h in others],
            "แยกให้ได้ว่าผลที่เห็นเป็นการกระตุ้นหรือการยับยั้ง แล้วนึกถึงการทดลองที่ใช้ฮอร์โมนแต่ละชนิด",
            "การตอบสนองของพืช")


CYCLE_STEMS = {
    "meiosis": "ขั้นหมายเลขใดเป็นการแบ่งเซลล์แบบ meiosis",
    "spore divides": "ขั้นหมายเลขใดเป็น mitosis ที่สร้างต้นแกมีโทไฟต์จากเซลล์เดียว",
    "gametes by mitosis": "ขั้นหมายเลขใดเป็น mitosis ที่ทำให้ได้เซลล์สืบพันธุ์",
    "doubles": "ขั้นหมายเลขใดทำให้จำนวนชุดโครโมโซมเพิ่มจาก n เป็น 2n",
}


@question_type("biology.posn2560_q35", display_name={"th": "วัฏจักรชีวิตของพืชดอก"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class FloweringLifeCycle(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LIFE_CYCLES), rng.choice(tuple(CYCLE_STEMS))
        return _numbered(
            35, f"จากแผนภาพวัฏจักรชีวิตของพืชดอก {CYCLE_STEMS[case]}", spec,
            q35.solve(case=case, parts=spec.parts), "picks",
            "เขียนจำนวนชุดโครโมโซมกำกับทุกระยะ พืชต่างจากสัตว์ตรงที่ meiosis ให้สปอร์ ไม่ได้ให้เซลล์สืบพันธุ์โดยตรง",
            "การสืบพันธุ์ของพืชดอก",
            "แผนภาพวงกลมของ sporophyte, spores, gametophyte, gametes และ zygote "
            "ลูกศรสี่ขั้นแรกมีหมายเลข 1 ถึง 4 กำกับ")


WOOD_STEMS = {
    "carries water": "ชั้นหมายเลขใดเป็นเนื้อไม้ที่ยังลำเลียงน้ำอยู่",
    "no longer carries water": "ชั้นหมายเลขใดเป็นไซเลมเก่าที่มีสารสะสมจนไม่ลำเลียงน้ำแล้ว",
    "makes wood and phloem": "ชั้นหมายเลขใดแบ่งเซลล์ให้ทั้งไซเลมและโฟลเอ็มทุติยภูมิ",
    "carries sugar": "ชั้นหมายเลขใดเป็นส่วนของเปลือกไม้ที่ลำเลียงน้ำตาล",
}


@question_type("biology.posn2560_q36", display_name={"th": "เนื้อไม้และเปลือกไม้"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างและการเจริญเติบโตของพืช")
class WoodAndBark(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WOOD_SECTIONS), rng.choice(tuple(WOOD_STEMS))
        return _numbered(
            36, f"จากภาพท่อนไม้ที่ถูกตัดขวาง {WOOD_STEMS[case]}", spec,
            q36.solve(case=case, parts=spec.parts), "picks",
            "เริ่มจากชั้นเนื้อเยื่อเจริญบาง ๆ ด้านนอกของชั้นนี้คือเปลือกไม้ ด้านในคือเนื้อไม้ "
            "และเนื้อไม้ที่เก่าที่สุดอยู่ใกล้ใจกลาง",
            "โครงสร้างและการเจริญเติบโตของพืช",
            "ภาพหน้าตัดท่อนไม้ มีเส้นชี้หมายเลข 1 ถึง 4 ที่ชั้นใต้เปลือกนอก ชั้นบางสีเขียว เนื้อไม้สีอ่อน และเนื้อไม้สีเข้ม")


SECTION_TH = {"dicot_root": "รากของพืชใบเลี้ยงคู่", "monocot_root": "รากของพืชใบเลี้ยงเดี่ยว",
              "dicot_stem": "ลำต้นของพืชใบเลี้ยงคู่", "monocot_stem": "ลำต้นของพืชใบเลี้ยงเดี่ยว"}


@question_type("biology.posn2560_q37", display_name={"th": "ภาพตัดขวางรากและลำต้น"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างและการเจริญเติบโตของพืช")
class RootAndStemSections(_Base):
    def build(self, rng, **params):
        spec, section = rng.choice(SECTION_PANELS), rng.choice(tuple(SECTION_TH))
        return _panel(
            37, "ภาพตัดขวางของรากและลำต้นในระยะการเจริญขั้นแรก (สีแดง = ไซเลม สีน้ำเงิน = โฟลเอ็ม) "
                f"ภาพใดคือ{SECTION_TH[section]}", spec,
            q37.solve(section=section, parts=spec.parts),
            "ในรากไซเลมกับโฟลเอ็มเรียงสลับกัน ในลำต้นอยู่รวมเป็นกลุ่มเดียวกัน จากนั้นดูจำนวนแฉกหรือการเรียงของกลุ่มท่อลำเลียง",
            "โครงสร้างและการเจริญเติบโตของพืช",
            "ภาพตัดขวางสี่ช่อง A ถึง D แสดงการเรียงตัวของไซเลมสีแดงและโฟลเอ็มสีน้ำเงินที่ต่างกัน")


SAC_STEMS = {
    "makes embryo": "โครงสร้างหมายเลขใดรวมกับสเปิร์มแล้วเจริญเป็นเอ็มบริโอ",
    "makes endosperm": "โครงสร้างหมายเลขใดรวมกับสเปิร์มแล้วเจริญเป็นเอนโดสเปิร์ม",
    "guides tube": "โครงสร้างหมายเลขใดช่วยนำทางหลอดเรณูแต่ไม่ได้รวมกับสเปิร์ม",
    "far end": "โครงสร้างหมายเลขใดคือ antipodal cells",
}


@question_type("biology.posn2560_q38", display_name={"th": "ส่วนประกอบของถุงเอ็มบริโอ"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class EmbryoSac(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EMBRYO_SACS), rng.choice(tuple(SAC_STEMS))
        return _numbered(
            38, f"จากภาพออวุลขณะหลอดเรณูกำลังมาถึง {SAC_STEMS[case]}", spec,
            q38.solve(case=case, parts=spec.parts), "picks",
            "ถุงเอ็มบริโอมี 8 นิวเคลียส ด้านไมโครไพล์มี 3 เซลล์ ตรงกลางมี 2 นิวเคลียส และด้านตรงข้ามมี 3 เซลล์",
            "การสืบพันธุ์ของพืชดอก",
            "ภาพตัดออวุลตามยาว หลอดเรณูเข้ามาทางซ้าย ถุงเอ็มบริโอมีเซลล์ทางซ้ายสามเซลล์ "
            "นิวเคลียสตรงกลางสองนิวเคลียส และเซลล์ทางขวาสามเซลล์ มีหมายเลข 1 ถึง 4")


FRUIT_STEMS = {"ovary wall": "ผนังรังไข่ (ovary wall)", "integument": "ผนังออวุล (integument)",
               "polar nuclei": "polar nuclei ที่รวมกับสเปิร์ม", "zygote": "ไซโกต"}


@question_type("biology.posn2560_q39", display_name={"th": "การเปลี่ยนแปลงหลังการปฏิสนธิ"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class FromFlowerToFruit(_Base):
    def build(self, rng, **params):
        spec, origin = rng.choice(FRUIT_SECTIONS), rng.choice(tuple(FRUIT_STEMS))
        return _numbered(
            39, f"จากภาพผลผ่าตามยาวหลังการปฏิสนธิ ส่วนหมายเลขใดเจริญมาจาก{FRUIT_STEMS[origin]}", spec,
            q39.solve(origin=origin, parts=spec.parts), "picks",
            "รังไข่เจริญเป็นผล ออวุลเจริญเป็นเมล็ด แต่ละชั้นจึงยังเรียงจากนอกเข้าในเหมือนเดิม",
            "การสืบพันธุ์ของพืชดอก",
            "ภาพผลเนื้อนุ่มผ่าตามยาวเห็นเมล็ดหนึ่งเมล็ด มีเส้นชี้หมายเลข 1 ถึง 4 ที่เนื้อผล เปลือกเมล็ด "
            "เนื้อสีขาวในเมล็ด และต้นอ่อน")


PLANTS_TH = {
    "durian": "ทุเรียน", "longan": "ลำไย", "mango": "มะม่วง", "lotus": "บัวหลวง",
    "custard_apple": "น้อยหน่า", "strawberry": "สตรอว์เบอร์รี", "jackfruit": "ขนุน",
    "pineapple": "สับปะรด", "mulberry": "หม่อน", "soybean": "ถั่วเหลือง", "mung_bean": "ถั่วเขียว",
    "peanut": "ถั่วลิสง", "tamarind": "มะขาม", "rice": "ข้าว", "maize": "ข้าวโพด",
    "castor": "ละหุ่ง", "coconut": "มะพร้าว"}
STORE_STEMS = {"simple": "พืชในข้อใดมีผลเป็นผลเดี่ยว", "aggregate": "พืชในข้อใดมีผลเป็นผลกลุ่ม",
               "multiple": "พืชในข้อใดมีผลเป็นผลรวม",
               "cotyledon": "เมล็ดของพืชในข้อใดสะสมอาหารส่วนใหญ่ไว้ในใบเลี้ยง",
               "endosperm": "เมล็ดของพืชในข้อใดสะสมอาหารส่วนใหญ่ไว้ในเอนโดสเปิร์ม"}


@question_type("biology.posn2560_q40", display_name={"th": "ชนิดของผลและแหล่งสะสมอาหารในเมล็ด"},
               level=LEVEL, subject=SUBJECT, topic="การสืบพันธุ์ของพืชดอก")
class FruitsAndSeeds(_Base):
    def build(self, rng, **params):
        def of(kind):
            return [item for item, k in q40.KIND.items() if k == kind]
        kind = rng.choice(tuple(STORE_STEMS))
        if kind in ("cotyledon", "endosperm"):
            rest = rng.sample(of("endosperm" if kind == "cotyledon" else "cotyledon"), 3)
            hint = "เมล็ดพืชวงศ์ถั่วมีใบเลี้ยงหนาสองใบ ส่วนเมล็ดธัญพืช ละหุ่ง และมะพร้าวยังมีเอนโดสเปิร์มเหลืออยู่มาก"
        else:
            first, second = rng.sample([k for k in ("simple", "aggregate", "multiple") if k != kind], 2)
            rest = [*rng.sample(of(first), 2), rng.choice(of(second))]
            hint = "ผลเดี่ยวและผลกลุ่มเกิดจากดอกเดียว ต่างกันที่จำนวนรังไข่ ส่วนผลรวมเกิดจากหลายดอกที่เชื่อมกัน"
        items = [rng.choice(of(kind)), *rest]
        answer = items[q40.solve(items=tuple(items), kind=kind) - 1]
        return _question(
            40, STORE_STEMS[kind], PLANTS_TH[answer],
            [(f"misjudges_{item}", PLANTS_TH[item]) for item in rest], hint, "การสืบพันธุ์ของพืชดอก")


# ---- wave 5 -----------------------------------------------------------------

SPIKE_STEMS = {
    "resting": "จุดหมายเลขใดที่ voltage-gated Na⁺ channel และ K⁺ channel ยังปิดอยู่ทั้งคู่และเซลล์ยังไม่ถูกกระตุ้น",
    "sodium enters": "จุดหมายเลขใดที่ Na⁺ channel ส่วนใหญ่เปิดและ Na⁺ ไหลเข้าสู่เซลล์",
    "potassium leaves": "จุดหมายเลขใดที่ Na⁺ channel ปิดแล้ว และ K⁺ ที่ไหลออกกำลังทำให้ภายในเซลล์กลับมาเป็นลบ",
    "potassium lingers": "จุดหมายเลขใดที่ K⁺ channel ยังปิดไม่หมด ทำให้ความต่างศักย์ต่ำกว่าระยะพัก",
}


@question_type("biology.posn2560_q41", display_name={"th": "ช่องไอออนขณะเกิดแอกชันโพเทนเชียล"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class ActionPotential(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SPIKES), rng.choice(tuple(SPIKE_STEMS))
        return _numbered(
            41, f"กราฟแสดงความต่างศักย์ที่เยื่อหุ้มเซลล์ประสาทขณะเกิด action potential {SPIKE_STEMS[case]}",
            spec, q41.solve(case=case, parts=spec.parts), "picks",
            "Na⁺ ไหลเข้าทำให้ภายในเป็นบวกขึ้น K⁺ ไหลออกทำให้ภายในเป็นลบลง ดูว่าเส้นกราฟกำลังขึ้น ลง หรืออยู่ต่ำกว่าระยะพัก",
            "ระบบประสาท",
            "กราฟความต่างศักย์กับเวลา เริ่มที่ −70 mV พุ่งขึ้นถึง +40 mV แล้วลดลงต่ำกว่า −70 mV ก่อนกลับสู่ค่าเดิม มีจุดหมายเลข 1 ถึง 4")


CHANGE_TH = {"less": "ภายในเซลล์เป็นลบน้อยลง", "more": "ภายในเซลล์เป็นลบมากขึ้น"}


@question_type("biology.posn2560_q42", display_name={"th": "ผลของสารสื่อประสาทต่อเซลล์หลังไซแนปส์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class SynapsePotential(_Base):
    def build(self, rng, **params):
        spec = rng.choice(SYNAPSES)
        name, change = q42.solve(ion=spec.ion)
        other = {"less": "more", "more": "less", "depolarization": "hyperpolarization",
                 "hyperpolarization": "depolarization"}

        def claim(n, c):
            return f"{CHANGE_TH[c]} เกิด {n}"
        return _question(
            42, "ภาพแสดงการเคลื่อนที่ของไอออนเมื่อสารสื่อประสาทจับกับโปรตีนตัวรับของเซลล์หลังไซแนปส์ "
                "ความต่างศักย์ที่เยื่อหุ้มเซลล์นี้เปลี่ยนแปลงอย่างไร",
            claim(name, change),
            [("swaps_the_names", claim(other[name], change)),
             ("misjudges_the_charge", claim(name, other[change])),
             ("reverses_the_effect", claim(other[name], other[change]))],
            "คิดจากประจุของไอออนและทิศทางการเคลื่อนที่ว่าภายในเซลล์ได้หรือเสียประจุบวก แล้วเทียบกับ −70 mV",
            "ระบบประสาท",
            (spec.asset_id, "ภาพไซแนปส์ สารสื่อประสาทจับกับโปรตีนตัวรับที่เป็นช่องไอออน และ "
             + spec.ion + (" เคลื่อนเข้าสู่เซลล์" if spec.way == "in" else " เคลื่อนออกจากเซลล์")))


ADULT_TH = {"cerebrum": "cerebrum", "thalamus": "thalamus", "hypothalamus": "hypothalamus",
            "optic lobe": "optic lobe", "cerebellum": "cerebellum", "pons": "pons",
            "medulla": "medulla oblongata"}


@question_type("biology.posn2560_q43", display_name={"th": "การเจริญของสมองในเอ็มบริโอ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class EmbryoBrain(_Base):
    def build(self, rng, **params):
        spec, adult = rng.choice(NEURAL_TUBES), rng.choice(tuple(ADULT_TH))
        return _numbered(
            43, "ภาพแสดงหลอดประสาทของเอ็มบริโอสัตว์มีกระดูกสันหลัง ด้านหัวอยู่ทางซ้าย "
                f"ถ้าส่วนหมายเลขใดผิดปกติ จะมีผลโดยตรงต่อการเจริญของ {ADULT_TH[adult]}", spec,
            q43.solve(adult=adult, parts=spec.parts), "picks",
            "หลอดประสาทส่วนหัวพองเป็นสมองส่วนหน้า ส่วนกลาง และส่วนหลังเรียงจากหน้าไปหลัง "
            "นึกว่าโครงสร้างที่ถามอยู่ใกล้ปลายด้านหน้าหรือใกล้ไขสันหลัง",
            "ระบบประสาท",
            "ภาพเอ็มบริโอด้านข้าง หลอดประสาทพองเป็นสามส่วนต่อด้วยส่วนที่เรียวยาวไปทางหาง มีเส้นชี้หมายเลข 1 ถึง 4")


SYSTEM_STEMS = {
    "no centre": "ภาพใดเป็นร่างแหประสาทที่ไม่มีศูนย์กลาง กระแสประสาทจึงแผ่ไปได้ทุกทิศทาง",
    "ring": "ภาพใดมีวงแหวนประสาทและเส้นประสาทแยกออกตามแนวรัศมี",
    "ladder": "ภาพใดมีเส้นประสาทใหญ่สองเส้นเชื่อมกันแบบขั้นบันได",
    "large ganglia": "ภาพใดมีระบบประสาทส่วนกลางและปมประสาทขนาดใหญ่ ทำให้เคลื่อนที่ตอบสนองได้รวดเร็วที่สุด",
}


@question_type("biology.posn2560_q44", display_name={"th": "ระบบประสาทของสัตว์ไม่มีกระดูกสันหลัง"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class InvertebrateNerves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(NERVOUS_PANELS), rng.choice(tuple(SYSTEM_STEMS))
        return _panel(
            44, f"ภาพแสดงระบบประสาท (สีส้มทอง) ของสัตว์สี่ชนิด {SYSTEM_STEMS[case]}", spec,
            q44.solve(case=case, parts=spec.parts),
            "ดูว่ามีปมประสาทรวมกันที่ส่วนหัวหรือไม่ และเส้นประสาทเรียงเป็นร่างแห วงแหวน หรือแนวยาว",
            "ระบบประสาท",
            "ภาพสี่ช่อง A ถึง D ของไฮดรา ดาวทะเล พลานาเรีย และหมึก แสดงแนวเส้นประสาทและปมประสาท")


BRAIN_STEMS = {
    "coordinates movement": "ประสานการทำงานของกล้ามเนื้อให้เคลื่อนไหวราบรื่นและทรงตัวได้",
    "starts voluntary movement": "เริ่มสั่งการเคลื่อนไหวที่อยู่ใต้อำนาจจิตใจ รวมถึงการคิดและความจำ",
    "breathing and heartbeat": "ควบคุมการหายใจและการเต้นของหัวใจ",
    "temperature and hunger": "ควบคุมอุณหภูมิร่างกาย ความหิว และความกระหาย",
}


@question_type("biology.posn2560_q45", display_name={"th": "หน้าที่ของสมองส่วนต่าง ๆ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class BrainParts(_Base):
    def build(self, rng, **params):
        spec, job = rng.choice(BRAIN_SECTIONS), rng.choice(tuple(BRAIN_STEMS))
        return _numbered(
            45, f"จากภาพสมองคนผ่าตามแนวกลาง ส่วนหมายเลขใด{BRAIN_STEMS[job]}", spec,
            q45.solve(job=job, parts=spec.parts), "picks",
            "ระบุชื่อส่วนก่อน สมองส่วนที่มีรอยหยักมากอยู่ด้านบน ส่วนที่มีลายกิ่งไม้อยู่ด้านหลัง และก้านสมองต่อกับไขสันหลัง",
            "ระบบประสาท",
            "ภาพสมองคนผ่าตามแนวกลาง ด้านหน้าอยู่ทางซ้าย มีเส้นชี้หมายเลข 1 ถึง 4")


@question_type("biology.posn2560_q46", display_name={"th": "แนวโน้มวิวัฒนาการของสมอง"},
               level=LEVEL, subject=SUBJECT, topic="ระบบประสาท")
class BrainTrend(_Base):
    def build(self, rng, **params):
        spec = rng.choice([s for s in BRAIN_PANELS if q46.solve(parts=s.parts) != "ABCD"])
        order = q46.solve(parts=spec.parts)

        def by(region):
            return "".join(sorted("ABCD", key=lambda k: BRAIN_SHARES[spec.parts["ABCD".index(k)]][region]))

        def shown(letters):
            return " → ".join(letters)
        return _question(
            46, "ภาพสมองของสัตว์มีกระดูกสันหลังสี่กลุ่มมองจากด้านบน (ชมพู = cerebrum ฟ้า = optic lobe เขียว = cerebellum) "
                "ข้อใดเรียงตามสัดส่วนของ cerebrum จากน้อยไปมาก",
            shown(order),
            [("reverses_the_order", shown(order[::-1])),
             ("sorts_by_cerebellum", shown(by(2))),
             ("swaps_the_middle_pair", shown(order[0] + order[2] + order[1] + order[3]))],
            "เทียบพื้นที่สีชมพูกับสมองทั้งหมดในแต่ละภาพ ไม่ใช่เทียบขนาดของสมองระหว่างภาพ",
            "ระบบประสาท",
            (spec.asset_id, "ภาพสมองสี่ช่อง A ถึง D สัดส่วน cerebrum เป็นร้อยละ "
             + ", ".join(f"{k} {BRAIN_SHARES[part][0]}" for k, part in zip("ABCD", spec.parts))))


SPIN_STEMS = {
    "fluid still moving": "จุดใดที่ศีรษะหยุดแล้วแต่ของเหลวในท่อยังไหลอยู่ จึงยังรู้สึกหมุนและเซ",
    "fluid lags": "จุดใดที่ของเหลวในท่อเคลื่อนที่ช้ากว่าผนังท่อ จึงดันเซลล์ขนให้เอนสวนทางกับการหมุน",
    "moving together": "จุดใดที่ศีรษะหมุนอยู่ แต่ของเหลวเคลื่อนที่เร็วเท่าผนังท่อ จึงแทบไม่รู้สึกว่าหมุน",
    "both at rest": "จุดใดที่ทั้งผนังท่อและของเหลวในท่อหยุดนิ่ง",
}


@question_type("biology.posn2560_q47", display_name={"th": "การรับรู้การหมุนในหูชั้นใน"},
               level=LEVEL, subject=SUBJECT, topic="อวัยวะรับความรู้สึก")
class SpinningHead(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SPIN_GRAPHS), rng.choice(tuple(SPIN_STEMS))
        answer = q47.solve(case=case, parts=spec.parts)
        return _question(
            47, "ภาพแสดง semicircular canal และกราฟอัตราเร็วการหมุนของศีรษะนักเรียนที่หมุนตัวนาน ๆ แล้วหยุด "
                f"{SPIN_STEMS[case]}", f"จุด {answer}",
            [(f"picks_{part}", f"จุด {letter}") for letter, part in zip("ABCD", spec.parts)
             if letter != answer],
            "ของเหลวมีความเฉื่อย จึงเริ่มเคลื่อนที่ช้ากว่าและหยุดช้ากว่าผนังท่อ",
            "อวัยวะรับความรู้สึก",
            (spec.asset_id, "ภาพท่อครึ่งวงกลมที่มีเซลล์ขน กับกราฟอัตราเร็วของศีรษะที่เป็นศูนย์ เพิ่มขึ้น คงที่นาน แล้วลดเป็นศูนย์ "
                            "มีจุด A ถึง D บนกราฟ"))


@question_type("biology.posn2560_q48", display_name={"th": "ตำแหน่งรับเสียงสูงต่ำใน cochlea"},
               level=LEVEL, subject=SUBJECT, topic="อวัยวะรับความรู้สึก")
class CochleaMap(_Base):
    def build(self, rng, **params):
        spec, tone = rng.choice(COCHLEAS), rng.choice(q48.TONES)
        return _numbered(
            48, "ภาพแสดง cochlea ของคนและกระดูกโกลนที่ส่งแรงสั่นเข้ามา เสียงความถี่ 200, 1,000, 4,000 และ 12,000 Hz "
                "ทำให้เยื่อสีแดงสั่นแรงที่สุดคนละตำแหน่ง ตรงกับหมายเลข 1–4 "
                f"เสียง {tone:,} Hz ตรงกับหมายเลขใด", spec,
            q48.solve(tone=tone, parts=spec.parts), "picks",
            "เยื่อใกล้กระดูกโกลนแคบและตึง ส่วนปลายกว้างและหย่อนกว่า เหมือนสายกีตาร์ที่ตึงให้เสียงสูง",
            "อวัยวะรับความรู้สึก",
            "ภาพท่อขดก้นหอยเริ่มจากกระดูกโกลนด้านนอกวนเข้าสู่ปลายตรงกลาง มีหมายเลข 1 ถึง 4 ตามความยาวท่อ")


LENS_TH = {"concave": "เลนส์เว้า", "convex": "เลนส์นูน"}
MOVES_TH = {"back": "เลื่อนจุดโฟกัสไปด้านหลัง", "forward": "เลื่อนจุดโฟกัสมาด้านหน้า"}


@question_type("biology.posn2560_q49", display_name={"th": "การแก้สายตาด้วยคอนแทกต์เลนส์"},
               level=LEVEL, subject=SUBJECT, topic="อวัยวะรับความรู้สึก")
class ContactLens(_Base):
    def build(self, rng, **params):
        spec = rng.choice(EYES)
        lens, way = q49.solve(focus=spec.focus, retina=RETINA)
        other = {"concave": "convex", "convex": "concave", "back": "forward", "forward": "back"}

        def claim(k, w):
            return f"{LENS_TH[k]} {MOVES_TH[w]}"
        return _question(
            49, "ภาพแสดงแสงจากวัตถุไกลเข้าสู่ตาข้างหนึ่ง จุดสีแดงคือจุดโฟกัส ควรใส่คอนแทกต์เลนส์ชนิดใด "
                "และเลนส์มีผลอย่างไรให้แสงตกบนเรตินาพอดี",
            claim(lens, way),
            [("picks_the_wrong_lens", claim(other[lens], way)),
             ("reverses_the_shift", claim(lens, other[way])),
             ("mistakes_the_defect", claim(other[lens], other[way]))],
            "ดูว่าจุดโฟกัสอยู่ก่อนถึงหรือเลยเรตินา แล้วเลือกเลนส์ที่กระจายหรือรวมแสงเพื่อเลื่อนจุดนั้น",
            "อวัยวะรับความรู้สึก",
            (spec.asset_id, "ภาพตัดลูกตา แสงขนานรวมกันที่จุดสีแดงซึ่งอยู่"
             + ("หน้าเรตินา" if spec.focus < RETINA else "หลังเรตินา")))


EAR_STEMS = {
    "strengthens": "ส่วนหมายเลขใดเพิ่มแรงสั่นสะเทือนก่อนส่งเข้าสู่หูชั้นใน",
    "first to vibrate": "ส่วนหมายเลขใดสั่นเป็นส่วนแรกเมื่อคลื่นเสียงในอากาศมาถึง",
    "senses turning": "ส่วนหมายเลขใดรับรู้การหมุนของศีรษะ",
    "makes nerve signals": "ส่วนหมายเลขใดเปลี่ยนการสั่นของเสียงเป็นกระแสประสาท",
}


@question_type("biology.posn2560_q50", display_name={"th": "ส่วนประกอบของหูและหน้าที่"},
               level=LEVEL, subject=SUBJECT, topic="อวัยวะรับความรู้สึก")
class EarParts(_Base):
    def build(self, rng, **params):
        spec, job = rng.choice(EARS), rng.choice(tuple(EAR_STEMS))
        return _numbered(
            50, f"จากภาพตัดหูของคน {EAR_STEMS[job]}", spec,
            q50.solve(job=job, parts=spec.parts), "picks",
            "ไล่ตามเส้นทางของเสียงจากช่องหู ผ่านหูชั้นกลาง เข้าสู่หูชั้นใน แล้วแยกส่วนที่เกี่ยวกับการทรงตัวออก",
            "อวัยวะรับความรู้สึก",
            "ภาพตัดหูตั้งแต่ใบหู ช่องหู หูชั้นกลาง ถึงหูชั้นใน มีเส้นชี้หมายเลข 1 ถึง 4")


# ---- wave 6 -----------------------------------------------------------------

FOSSILS_TH = {"trilobites": "ไทรโลไบต์", "jawless_fishes": "ปลาไม่มีขากรรไกร",
              "tetrapods": "สัตว์มีกระดูกสันหลังที่มีสี่ขา", "forests": "ป่าไม้ที่มีต้นไม้ใหญ่",
              "mammals": "สัตว์เลี้ยงลูกด้วยนม", "dinosaurs": "ไดโนเสาร์", "flowering_plants": "พืชดอก"}


@question_type("biology.posn2560_q51", display_name={"th": "ลำดับการเกิดสิ่งมีชีวิตในชั้นหิน"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการของสิ่งมีชีวิต")
class RockPeriods(_Base):
    def build(self, rng, **params):
        spec, group = rng.choice(ROCK_LAYERS), rng.choice(tuple(FOSSILS_TH))
        return _numbered(
            51, f"ภาพแสดงชั้นหินตามยุคทางธรณีวิทยา ซากดึกดำบรรพ์ของ{FOSSILS_TH[group]}ที่เก่าแก่ที่สุดซึ่งเป็นที่ยอมรับ "
                "ควรพบในชั้นหินหมายเลขใด", spec,
            q51.solve(group=group, parts=spec.parts), "picks",
            "ชั้นล่างเก่ากว่าชั้นบน นึกถึงลำดับใหญ่ ๆ ว่าสัตว์ทะเลมาก่อนสัตว์บก และพืชดอกมาทีหลังพืชมีท่อลำเลียงอื่น",
            "วิวัฒนาการของสิ่งมีชีวิต",
            "ภาพชั้นหินสิบชั้นจาก Cambrian ด้านล่างถึง Cenozoic ด้านบน พร้อมอายุเป็นล้านปี มีหมายเลข 1 ถึง 4 ที่สี่ชั้น")


CELL_STEMS = {
    (True, False): "ภาพใดมีคลอโรฟิลล์แต่ไม่มีเยื่อหุ้มนิวเคลียส",
    (False, False): "ภาพใดไม่มีทั้งคลอโรฟิลล์และเยื่อหุ้มนิวเคลียส",
    (True, True): "ภาพใดมีทั้งคลอโรฟิลล์และเยื่อหุ้มนิวเคลียส",
    (False, True): "ภาพใดมีเยื่อหุ้มนิวเคลียสแต่ไม่มีคลอโรฟิลล์",
}


@question_type("biology.posn2560_q52", display_name={"th": "ลักษณะสำคัญของไซยาโนแบคทีเรีย"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class FourCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CELL_PANELS), rng.choice(tuple(CELL_STEMS))
        return _panel(
            52, f"ภาพสิ่งมีชีวิตขนาดเล็กสี่ชนิด (สีม่วง = สารพันธุกรรม) {CELL_STEMS[case]}", spec,
            q52.solve(chlorophyll=case[0], nucleus=case[1], parts=spec.parts),
            "ดูว่าสารพันธุกรรมอยู่ในถุงที่มีขอบเขตชัดหรือกระจายอยู่ในเซลล์ แล้วดูว่ามีเยื่อหรือออร์แกเนลล์สีเขียวหรือไม่",
            "ความหลากหลายของสิ่งมีชีวิต",
            "ภาพสี่ช่อง A ถึง D ของเซลล์ทรงกลมสีเขียวต่อกันเป็นสาย เซลล์รูปแท่งมีแฟลเจลลา เซลล์รูปไข่มีคลอโรพลาสต์ และเซลล์ที่กำลังแตกหน่อ")


RIBOSOME_TH = {"mitochondria": "ไมโทคอนเดรีย", "chloroplast": "คลอโรพลาสต์",
               "cyanobacteria": "ไซยาโนแบคทีเรีย", "e_coli": "E. coli",
               "bread_mould": "ไซโทพลาซึมของราขนมปัง", "yeast": "ไซโทพลาซึมของยีสต์",
               "paramecium": "ไซโทพลาซึมของพารามีเซียม", "liver": "ไซโทพลาซึมของเซลล์ตับ"}


@question_type("biology.posn2560_q53", display_name={"th": "ขนาดของไรโบโซม"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class RibosomeSizes(_Base):
    def build(self, rng, **params):
        places = tuple(rng.sample(tuple(RIBOSOME_TH), 2))
        first, second = q53.solve(places=places)

        def claim(a, b):
            return f"{RIBOSOME_TH[places[0]]} {a}S, {RIBOSOME_TH[places[1]]} {b}S"
        return _question(
            53, "ข้อใดจับคู่ตำแหน่งที่พบกับขนาดของไรโบโซมได้ถูกต้องทั้งสองคู่", claim(first, second),
            [("first_size_wrong", claim(150 - first, second)),
             ("second_size_wrong", claim(first, 150 - second)),
             ("both_sizes_wrong", claim(150 - first, 150 - second))],
            "ไรโบโซมในไมโทคอนเดรียและคลอโรพลาสต์มีขนาดเท่ากับของแบคทีเรีย ตามทฤษฎีเอนโดซิมไบโอซิส",
            "ความหลากหลายของสิ่งมีชีวิต")


WAY_STEMS = {
    "exchanges genes": "ภาพใดเป็นการสืบพันธุ์แบบอาศัยเพศที่มีการแลกเปลี่ยนสารพันธุกรรมระหว่างสองเซลล์",
    "two equal halves": "ภาพใดเป็นการแบ่งเซลล์เดียวออกเป็นสองเซลล์ขนาดเท่ากัน",
    "small outgrowth": "ภาพใดเป็นการสร้างเซลล์ลูกขนาดเล็กกว่ายื่นออกจากเซลล์แม่",
    "many at once": "ภาพใดเป็นการแบ่งนิวเคลียสหลายครั้งแล้วได้เซลล์ลูกจำนวนมากพร้อมกัน",
}


@question_type("biology.posn2560_q54", display_name={"th": "การสืบพันธุ์ของโพรโทซัว"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class ProtistReproduction(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PROTIST_PANELS), rng.choice(tuple(WAY_STEMS))
        return _panel(
            54, f"ภาพแสดงการสืบพันธุ์ของโพรโทซัว {WAY_STEMS[case]}", spec,
            q54.solve(case=case, parts=spec.parts),
            "นับจำนวนเซลล์เริ่มต้นและเซลล์ลูก แล้วดูว่ามีนิวเคลียสย้ายข้ามเซลล์หรือไม่",
            "ความหลากหลายของสิ่งมีชีวิต",
            "ภาพสี่ช่อง A ถึง D ของสองเซลล์แนบกัน เซลล์ที่คอดตรงกลาง เซลล์มีก้านที่มีตุ่มด้านข้าง และเซลล์ที่มีเซลล์เล็กจำนวนมากอยู่ภายใน")


FUNGUS_STEMS = {
    "swims": "ภาพใดเป็นราที่สร้างเซลล์สืบพันธุ์ซึ่งว่ายน้ำได้",
    "inside a sac": "ภาพใดสร้างสปอร์แปดสปอร์เรียงอยู่ภายในถุง",
    "outside a club": "ภาพใดสร้างสปอร์ไว้ภายนอกที่ปลายของโครงสร้างรูปกระบอง",
    "two hyphae fuse": "ภาพใดเป็นสปอร์ผนังหนาที่เกิดจากการรวมกันของเส้นใยสองสาย",
}


@question_type("biology.posn2560_q55", display_name={"th": "โครงสร้างสืบพันธุ์ของฟังไจ"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class FungalSpores(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FUNGUS_PANELS), rng.choice(tuple(FUNGUS_STEMS))
        return _panel(
            55, f"ภาพแสดงโครงสร้างสืบพันธุ์ของฟังไจสี่กลุ่ม {FUNGUS_STEMS[case]}", spec,
            q55.solve(case=case, parts=spec.parts),
            "ดูว่าสปอร์อยู่ในถุง อยู่ภายนอก มีหาง หรือมีผนังหนาอยู่ระหว่างเส้นใย",
            "ความหลากหลายของสิ่งมีชีวิต",
            "ภาพสี่ช่อง A ถึง D ของฟังไจ มีถุงกลมที่ปล่อยเซลล์มีหาง สปอร์ผนังหนาระหว่างเส้นใย ถุงยาวบรรจุสปอร์ และโครงสร้างรูปกระบองที่มีสปอร์ที่ปลาย")


SPORE_PLANT_STEMS = {
    "sporangia on leaves": "ภาพใดเป็นพืชที่ใบขนาดเล็กเรียงคลุมลำต้น และมีอับสปอร์ติดอยู่กับใบที่รวมกันเป็นโคน",
    "no vessels": "ภาพใดเป็นพืชที่ไม่มีท่อลำเลียงแท้จริง",
    "jointed stem": "ภาพใดเป็นพืชที่ลำต้นเป็นข้อปล้องชัดเจนและใบลดรูปเรียงรอบข้อ",
    "sori under leaves": "ภาพใดเป็นพืชที่สร้างกลุ่มอับสปอร์ไว้ใต้ใบ",
}


@question_type("biology.posn2560_q56", display_name={"th": "กลุ่มของพืชสร้างสปอร์"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class SporePlants(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SPORE_PLANT_PANELS), rng.choice(tuple(SPORE_PLANT_STEMS))
        return _panel(
            56, f"ภาพแสดงพืชที่สืบพันธุ์ด้วยสปอร์สี่กลุ่ม {SPORE_PLANT_STEMS[case]}", spec,
            q56.solve(case=case, parts=spec.parts),
            "ดูตำแหน่งของอับสปอร์ ขนาดของใบ และลักษณะของลำต้น",
            "ความหลากหลายของสิ่งมีชีวิต",
            "ภาพพืชสี่ช่อง A ถึง D มีพืชเตี้ยที่มีก้านชูอับสปอร์ พืชใบเล็กเรียงแน่นมีโคนที่ปลาย พืชลำต้นเป็นข้อ และพืชใบใหญ่มีภาพขยายใต้ใบ")


SPORING_TH = {"psilotum": "หวายทะนอย", "horsetail": "หญ้าถอดปล้อง", "birds_nest_fern": "เฟิร์นข้าหลวงหลังลาย",
              "maidenhair": "เฟิร์นก้านดำ", "clubmoss": "ช้องนางคลี่", "selaginella": "ตีนตุ๊กแก (Selaginella)",
              "quillwort": "กระเทียมน้ำ", "salvinia": "จอกหูหนู", "water_clover": "ผักแว่น",
              "cycad": "ปรงเม็กซิกัน", "pine": "สนสามใบ", "lotus": "บัวหลวง"}


@question_type("biology.posn2560_q57", display_name={"th": "จำนวนชนิดของสปอร์ในพืช"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class SporeKinds(_Base):
    def build(self, rng, **params):
        def of(kinds):
            return [p for p, k in q57.KINDS.items() if k == kinds]
        right = rng.sample(of(rng.choice((1, 2))), 3)
        odd_kinds = [1, 2, rng.choice((1, 2))]
        odds = []
        for kinds in odd_kinds:
            odds.append(rng.choice([p for p in of(kinds) if p not in odds]))
        trios = []
        for odd, kinds in zip(odds, odd_kinds):
            trio = [odd, *rng.sample(of(3 - kinds), 2)]
            rng.shuffle(trio)
            trios.append(trio)
        sets = (tuple(right), *map(tuple, trios))
        answer = sets[q57.solve(sets=sets) - 1]

        def shown(trio):
            return ", ".join(SPORING_TH[p] for p in trio)
        return _question(
            57, "พืชทั้งสามชนิดในข้อใดมีจำนวนชนิดของสปอร์เท่ากัน", shown(answer),
            [(f"misjudges_{odd}", shown(trio)) for odd, trio in zip(odds, trios)],
            "พืชมีเมล็ดทุกชนิด เฟิร์นน้ำ และไลโคไฟต์บางสกุลสร้างสปอร์สองชนิด พืชสร้างสปอร์กลุ่มอื่นส่วนใหญ่สร้างชนิดเดียว",
            "ความหลากหลายของสิ่งมีชีวิต")


KIN_TH = {"sea_cucumber": "ปลิงทะเล", "starfish": "ดาวทะเล", "sea_squirt": "เพรียงหัวหอม",
          "seahorse": "ม้าน้ำ", "leech": "ทากดูดเลือด", "ragworm": "แม่เพรียง", "razor_clam": "หอยหลอด",
          "squid": "หมึกกล้วย", "barnacle": "เพรียงหิน", "shrimp": "กุ้ง", "jellyfish": "แมงกะพรุน",
          "sponge": "ฟองน้ำ"}


@question_type("biology.posn2560_q58", display_name={"th": "ความสัมพันธ์เชิงวิวัฒนาการของสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class ClosestRelative(_Base):
    def build(self, rng, **params):
        spec = ANIMAL_TREES[0]
        while True:
            animal, *others = rng.sample(tuple(KIN_TH), 5)
            nearest = q58.solve(animal=animal, others=tuple(others))
            if nearest:
                break
        answer = others[nearest - 1]
        return _question(
            58, f"จากแผนภาพสายวิวัฒนาการของไฟลัมสัตว์ {KIN_TH[animal]}มีความสัมพันธ์เชิงวิวัฒนาการใกล้ชิดกับสัตว์ในข้อใดมากที่สุด",
            KIN_TH[answer], [(f"misplaces_{o}", KIN_TH[o]) for o in others if o != answer],
            "จัดสัตว์แต่ละชนิดเข้าไฟลัมก่อน อย่าดูจากชื่อหรือรูปร่าง แล้วหาจุดแยกร่วมที่อยู่ใกล้ปลายกิ่งที่สุด",
            "ความหลากหลายของสิ่งมีชีวิต",
            (spec.asset_id, "แผนภาพต้นไม้ของไฟลัม Porifera, Cnidaria, Annelida, Mollusca, Arthropoda, Echinodermata และ "
                            "Chordata โดย Annelida คู่กับ Mollusca และ Echinodermata คู่กับ Chordata"))


ARTHROPOD_STEMS = {
    "one pair a segment": "ภาพใดอยู่กลุ่มเดียวกับตะขาบน้ำตกซึ่งว่ายน้ำล่าเหยื่อได้ คือมีขาหนึ่งคู่ต่อปล้องลำตัว",
    "two pairs a segment": "ภาพใดเป็นสัตว์ที่ปล้องลำตัวส่วนใหญ่มีขาปล้องละสองคู่",
    "three pairs in all": "ภาพใดเป็นสัตว์ที่มีขารวมสามคู่และลำตัวแบ่งเป็นสามส่วน",
    "four pairs in all": "ภาพใดเป็นสัตว์ที่มีขาเดินรวมสี่คู่และไม่มีหนวด",
}


@question_type("biology.posn2560_q59", display_name={"th": "กลุ่มของสัตว์ขาปล้อง"},
               level=LEVEL, subject=SUBJECT, topic="ความหลากหลายของสิ่งมีชีวิต")
class ArthropodGroups(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ARTHROPOD_PANELS), rng.choice(tuple(ARTHROPOD_STEMS))
        return _panel(
            59, f"ภาพสัตว์ขาปล้องสี่กลุ่มมองจากด้านบน {ARTHROPOD_STEMS[case]}", spec,
            q59.solve(case=case, parts=spec.parts),
            "นับขาต่อหนึ่งปล้องในสัตว์ที่ลำตัวยาว และนับขาทั้งหมดในสัตว์ที่ลำตัวสั้น",
            "ความหลากหลายของสิ่งมีชีวิต",
            "ภาพสี่ช่อง A ถึง D ของสัตว์ขาปล้องลำตัวยาวสองชนิด และลำตัวสั้นสองชนิดที่มีจำนวนขาต่างกัน")


TRAIT_TH = {"jaws": "ขากรรไกร", "limbs": "รยางค์สี่ข้าง", "amnion": "ถุงน้ำคร่ำที่หุ้มเอ็มบริโอ", "feathers": "ขนแบบนก"}


@question_type("biology.posn2560_q60", display_name={"th": "ลักษณะที่เกิดใหม่ในสายวิวัฒนาการ"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการของสิ่งมีชีวิต")
class VertebrateTraits(_Base):
    def build(self, rng, **params):
        spec, trait = rng.choice(TRAIT_TREES), rng.choice(tuple(TRAIT_TH))
        return _numbered(
            60, "จากแผนภาพสายวิวัฒนาการของสัตว์มีกระดูกสันหลัง ขีดหมายเลข 1–4 คือช่วงที่ลักษณะใหม่เกิดขึ้น "
                f"ลักษณะ “{TRAIT_TH[trait]}” ตรงกับหมายเลขใด", spec,
            q60.solve(trait=trait, parts=spec.parts), "picks",
            "ลักษณะที่เกิดบนกิ่งใดจะพบในลูกหลานของกิ่งนั้น แม้บางกลุ่มจะสูญเสียลักษณะไปภายหลัง เช่น งูไม่มีขา",
            "วิวัฒนาการของสิ่งมีชีวิต",
            "แผนภาพต้นไม้ของ Lamprey, Eel, Frog, Baboon, Snake, Crocodile และ Bird แยกออกตามลำดับ มีขีดหมายเลขบนกิ่งสี่แห่ง")

# ---- wave 7 -----------------------------------------------------------------

URINE_STEMS = {
    "leaves the knot": "ลูกศรหมายเลขใดคือขั้นที่แรงดันเลือดดันน้ำและสารโมเลกุลเล็กออกจากโกลเมอรูลัส",
    "glucose returns": "ลูกศรหมายเลขใดคือขั้นที่กลูโคสและน้ำส่วนใหญ่กลับเข้าสู่ร่างกาย",
    "hydrogen ions added": "ลูกศรหมายเลขใดคือขั้นที่เซลล์ท่อหน่วยไตนำ H⁺ และยาบางชนิดที่ยังอยู่ในเลือดมาเติมลงในของเหลว",
    "leaves the body": "ลูกศรหมายเลขใดคือผลสุดท้ายหลังปรับปริมาณและส่วนประกอบเสร็จแล้ว",
}


@question_type("biology.posn2560_q61", display_name={"th": "ขั้นตอนการสร้างปัสสาวะ"},
               level=LEVEL, subject=SUBJECT, topic="การรักษาดุลยภาพของร่างกาย")
class UrineSteps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(URINE_PLATES), rng.choice(tuple(URINE_STEMS))
        return _numbered(
            61, f"ภาพแสดงหน่วยไตที่ยืดตรงกับหลอดเลือดที่อยู่ข้างกัน {URINE_STEMS[case]}", spec,
            q61.solve(case=case, parts=spec.parts), "picks",
            "ดูว่าลูกศรเริ่มจากเลือดหรือจากท่อ และเกิดที่โกลเมอรูลัสหรือที่ผนังท่อ",
            "การรักษาดุลยภาพของร่างกาย",
            "ภาพโกลเมอรูลัสในโบว์แมนส์แคปซูลต่อกับท่อหน่วยไตและหลอดเลือด มีลูกศรสี่อันหมายเลข 1 ถึง 4")


NEPHRON_STEMS = {
    "aldosterone": "ส่วนหมายเลขใดปรับการดูดกลับโซเดียมได้ตามฮอร์โมน aldosterone เมื่อปริมาตรเลือดเปลี่ยน",
    "filters": "ส่วนหมายเลขใดกรองน้ำและสารโมเลกุลเล็กออกจากเลือด",
    "most sodium": "ส่วนหมายเลขใดดูดโซเดียมที่กรองได้กลับมากที่สุด รวมทั้งกลูโคสเกือบทั้งหมด",
    "salty medulla": "ส่วนหมายเลขใดทำให้ของเหลวใน medulla เข้มข้น จึงช่วยให้สร้างปัสสาวะเข้มข้นได้",
}


@question_type("biology.posn2560_q62", display_name={"th": "หน้าที่ของหน่วยไตแต่ละส่วน"},
               level=LEVEL, subject=SUBJECT, topic="การรักษาดุลยภาพของร่างกาย")
class NephronParts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(NEPHRONS), rng.choice(tuple(NEPHRON_STEMS))
        return _numbered(
            62, f"จากภาพหน่วยไต {NEPHRON_STEMS[case]}", spec,
            q62.solve(case=case, parts=spec.parts), "picks",
            "ไล่ตามทางเดินของของเหลวจากโกลเมอรูลัส ส่วนต้นดูดกลับมากแต่ปรับไม่ได้ ส่วนท้ายดูดกลับน้อยแต่ปรับได้",
            "การรักษาดุลยภาพของร่างกาย",
            "ภาพหน่วยไตในชั้น cortex และ medulla ตั้งแต่โกลเมอรูลัสถึงท่อรวม มีเส้นชี้หมายเลข 1 ถึง 4")


BUFFER_STEMS = {
    "lungs": "ขั้นใดปรับได้เร็วที่สุดเมื่อเลือดเป็นกรด โดยเพิ่มอัตราการหายใจ",
    "carbonic anhydrase": "ขั้นใดเร่งโดยเอนไซม์ carbonic anhydrase ในเม็ดเลือดแดง",
    "acid to urine": "ขั้นใดกำจัดไฮโดรเจนไอออนออกทางปัสสาวะ",
    "base to blood": "ขั้นใดเติมเบสกลับคืนให้เลือด",
}


@question_type("biology.posn2560_q63", display_name={"th": "ปอดและไตกับสมดุลกรดเบส"},
               level=LEVEL, subject=SUBJECT, topic="การรักษาดุลยภาพของร่างกาย")
class BufferSteps(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BUFFER_MAPS), rng.choice(tuple(BUFFER_STEMS))
        return _numbered(
            63, f"แผนภาพแสดงการรักษาสมดุลกรด-เบสของเลือด {BUFFER_STEMS[case]}", spec,
            q63.solve(case=case, parts=spec.parts), "picks",
            "ดูว่าสารใดเคลื่อนที่และไปทางใด คาร์บอนไดออกไซด์ออกทางปอด ส่วนไตจัดการ H⁺ และ HCO₃⁻",
            "การรักษาดุลยภาพของร่างกาย",
            "ภาพสมดุลของ CO₂ H₂CO₃ H⁺ และ HCO₃⁻ ในหลอดเลือด มีปอดอยู่ด้านบนและไตอยู่ด้านล่าง มีหมายเลข 1 ถึง 4")


COLD_STEMS = {
    "thyroxine": "หมายเลขใดหลั่งฮอร์โมนที่มีไอโอดีน ซึ่งเพิ่มเมแทบอลิซึมของเซลล์เกือบทั่วร่างกาย",
    "TSH": "หมายเลขใดหลั่งฮอร์โมนไปกระตุ้นต่อมไร้ท่ออีกต่อมหนึ่งที่คอ",
    "epinephrine": "หมายเลขใดหลั่ง epinephrine เข้าสู่กระแสเลือดเมื่อถูกกระตุ้นด้วยเส้นประสาท",
    "norepinephrine at fat": "หมายเลขใดปล่อย norepinephrine ที่เซลล์ไขมันสีน้ำตาลโดยตรง ไม่ผ่านกระแสเลือด",
}


@question_type("biology.posn2560_q64", display_name={"th": "ฮอร์โมนกับการผลิตความร้อน"},
               level=LEVEL, subject=SUBJECT, topic="การรักษาดุลยภาพของร่างกาย")
class ColdResponse(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(COLD_MAPS), rng.choice(tuple(COLD_STEMS))
        return _numbered(
            64, f"ภาพแสดงแหล่งของสารที่กระตุ้นการผลิตความร้อนเมื่ออากาศหนาว {COLD_STEMS[case]}", spec,
            q64.solve(case=case, parts=spec.parts), "picks",
            "แยกต่อมที่หลั่งสารเข้าเลือดออกจากปลายประสาทที่ปล่อยสารถึงเซลล์เป้าหมายโดยตรง",
            "การรักษาดุลยภาพของร่างกาย",
            "ภาพสมองกับต่อมใต้สมอง ต่อมไทรอยด์หน้าหลอดลม ต่อมหมวกไต และเส้นประสาทที่ไปยังเซลล์ไขมันสีน้ำตาล มีหมายเลข 1 ถึง 4")


ILLNESS_STEMS = {
    "vomiting": "อาเจียนอย่างรุนแรงจนเสียกรดจากกระเพาะอาหาร",
    "diarrhoea": "ท้องร่วงอย่างรุนแรงจนเสีย HCO₃⁻ ไปกับอุจจาระ",
    "slow breathing": "หายใจช้าและตื้นมากจน CO₂ คั่งในเลือด",
    "fast breathing": "หายใจเร็วและลึกเกินความต้องการจน CO₂ ในเลือดลดลง",
}


@question_type("biology.posn2560_q65", display_name={"th": "ภาวะกรดเบสของเลือดผิดปกติ"},
               level=LEVEL, subject=SUBJECT, topic="การรักษาดุลยภาพของร่างกาย")
class BloodAcidBase(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BLOOD_GRAPHS), rng.choice(tuple(ILLNESS_STEMS))
        return _numbered(
            65, f"กราฟแสดง pH และ HCO₃⁻ ของเลือด เส้นสีคือความดัน CO₂ เท่ากัน ถ้าร่างกายยังไม่ทันปรับชดเชย จุดหมายเลขใดเป็นเลือดของผู้ที่ {ILLNESS_STEMS[case]}", spec,
            q65.solve(case=case, parts=spec.parts), "picks",
            "ดูก่อนว่าความผิดปกติเริ่มที่ CO₂ หรือที่กรดและเบสอื่น ถ้า CO₂ ไม่เปลี่ยน จุดจะยังอยู่บนเส้น 40 mmHg",
            "การรักษาดุลยภาพของร่างกาย",
            "กราฟ HCO₃⁻ กับ pH มีเส้น CO₂ 20, 40 และ 80 mmHg จุดปกติที่ pH 7.4 และจุดหมายเลข 1 ถึง 4")


DNA_STEMS = {
    "holds phosphorus": "ส่วนหมายเลขใดมีธาตุฟอสฟอรัสและทำให้สายมีประจุลบ",
    "differs from RNA": "ส่วนหมายเลขใดคือน้ำตาลที่มีออกซิเจนน้อยกว่าน้ำตาลใน RNA หนึ่งอะตอม",
    "carries the code": "ส่วนหมายเลขใดต่างกันได้ในแต่ละนิวคลีโอไทด์ จึงใช้เก็บข้อมูลทางพันธุกรรม",
    "melts apart": "ส่วนหมายเลขใดถูกทำลายเมื่อให้ความร้อนจนดีเอ็นเอสองสายแยกจากกัน",
}


@question_type("biology.posn2560_q66", display_name={"th": "ส่วนประกอบของดีเอ็นเอ"},
               level=LEVEL, subject=SUBJECT, topic="สารพันธุกรรมและเทคโนโลยีทางดีเอ็นเอ")
class DnaParts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DNA_LADDERS), rng.choice(tuple(DNA_STEMS))
        return _numbered(
            66, f"จากภาพโครงสร้างดีเอ็นเอที่คลี่ออก {DNA_STEMS[case]}", spec,
            q66.solve(case=case, parts=spec.parts), "picks",
            "นิวคลีโอไทด์ประกอบด้วยหมู่ฟอสเฟต น้ำตาล และเบส ส่วนสองสายยึดกันด้วยแรงที่อ่อนกว่าพันธะโคเวเลนต์",
            "สารพันธุกรรมและเทคโนโลยีทางดีเอ็นเอ",
            "ภาพดีเอ็นเอสองสายเรียงสวนทางกัน มีเบสสี่คู่ มีเส้นชี้หมายเลข 1 ถึง 4")


FORK_STEMS = {
    "unwinds": "เอนไซม์หมายเลขใดทำลายพันธะไฮโดรเจนเพื่อแยกสายแม่แบบ",
    "adds nucleotides": "เอนไซม์หมายเลขใดเติมนิวคลีโอไทด์ต่อที่ปลาย 3′ ของสายใหม่",
    "lays RNA": "เอนไซม์หมายเลขใดสร้าง RNA สายสั้นเพื่อเป็นจุดเริ่มต้น",
    "seals": "เอนไซม์หมายเลขใดเชื่อมชิ้น Okazaki เข้าด้วยกัน",
}


@question_type("biology.posn2560_q67", display_name={"th": "เอนไซม์ในการจำลองดีเอ็นเอ"},
               level=LEVEL, subject=SUBJECT, topic="สารพันธุกรรมและเทคโนโลยีทางดีเอ็นเอ")
class ReplicationFork(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(FORKS), rng.choice(tuple(FORK_STEMS))
        return _numbered(
            67, f"จากภาพการจำลองดีเอ็นเอ (สีน้ำเงิน = สายแม่แบบ สีแดง = สายใหม่ สีเขียว = RNA primer) {FORK_STEMS[case]}", spec,
            q67.solve(case=case, parts=spec.parts), "picks",
            "ดูว่าเอนไซม์อยู่ที่จุดแยก ที่ปลายสายที่กำลังยาวขึ้น ที่ primer หรือที่รอยต่อ",
            "สารพันธุกรรมและเทคโนโลยีทางดีเอ็นเอ",
            "ภาพ replication fork มีสายแม่แบบสองสาย สายใหม่ต่อเนื่องด้านบนและเป็นชิ้นด้านล่าง มีเอนไซม์หมายเลข 1 ถึง 4")


STRAND_TH = {2: "ดีเอ็นเอสายที่ 2", 3: "RNA สายที่ 3"}


@question_type("biology.posn2560_q68", display_name={"th": "ลำดับเบสจากการถอดรหัส"},
               level=LEVEL, subject=SUBJECT, topic="สารพันธุกรรมและเทคโนโลยีทางดีเอ็นเอ")
class Transcription(_Base):
    def build(self, rng, **params):
        spec, strand = rng.choice(TEMPLATES), rng.choice((2, 3))
        partner, rna = (q68.solve(template=spec.bases, strand=n) for n in (2, 3))
        choices = {"copies_template": spec.bases, "template_with_u": spec.bases.replace("T", "U"),
                   "partner_dna": partner, "gives_rna": rna}
        answer = q68.solve(template=spec.bases, strand=strand)
        return _question(
            68, f"จากแผนภาพ สายที่ 1 เป็นดีเอ็นเอแม่แบบ จงบอกลำดับเบสของ {STRAND_TH[strand]} จากปลาย 5′ ไป 3′", answer,
            [(mistake, bases) for mistake, bases in choices.items() if bases != answer],
            "จับคู่เบสกับสายแม่แบบทีละตำแหน่ง A คู่กับ T, G คู่กับ C และ RNA ใช้ U แทน T",
            "สารพันธุกรรมและเทคโนโลยีทางดีเอ็นเอ",
            (spec.asset_id, f"ดีเอ็นเอสายที่ 1 อ่านจาก 3′ ไป 5′ ว่า {spec.bases} สายที่ 2 และ RNA สายที่ 3 เว้นว่างไว้"))


TURN_STEMS = {
    1: "ภาพใดเกิดขึ้นเป็นลำดับแรก",
    2: "ภาพใดเกิดขึ้นเป็นลำดับที่สอง",
    3: "ภาพใดเกิดขึ้นเป็นลำดับที่สาม",
    4: "ภาพใดเกิดขึ้นเป็นลำดับสุดท้าย",
}


@question_type("biology.posn2560_q69", display_name={"th": "ลำดับขั้นของการแปลรหัส"},
               level=LEVEL, subject=SUBJECT, topic="สารพันธุกรรมและเทคโนโลยีทางดีเอ็นเอ")
class TranslationSteps(_Base):
    def build(self, rng, **params):
        spec, turn = rng.choice(TRANSLATION_PANELS), rng.choice(tuple(TURN_STEMS))
        return _panel(
            69, f"ภาพ A–D แสดงการแปลรหัสสี่ช่วงโดยไม่เรียงลำดับ {TURN_STEMS[turn]}", spec,
            q69.solve(turn=turn, parts=spec.parts),
            "ดูว่าไรโบโซมประกอบครบสองหน่วยย่อยหรือยัง และสายกรดอะมิโนยาวเท่าใด",
            "สารพันธุกรรมและเทคโนโลยีทางดีเอ็นเอ",
            "ภาพสี่ช่อง A ถึง D ของ mRNA กับหน่วยย่อยของไรโบโซม tRNA และสายกรดอะมิโนที่ยาวต่างกัน")


CLONING_STEMS = {
    "joined molecule": "ขั้นหมายเลขใดได้โมเลกุลดีเอ็นเอลูกผสม (recombinant DNA) ขึ้นเป็นครั้งแรก",
    "restriction enzyme": "ขั้นหมายเลขใดใช้เอนไซม์ตัดจำเพาะ",
    "transformation": "ขั้นหมายเลขใดนำดีเอ็นเอเข้าสู่เซลล์เจ้าบ้าน",
    "many copies": "ขั้นหมายเลขใดเพิ่มจำนวนชุดของยีนโดยอาศัยการแบ่งเซลล์",
}


@question_type("biology.posn2560_q70", display_name={"th": "ขั้นตอนการสร้างดีเอ็นเอลูกผสม"},
               level=LEVEL, subject=SUBJECT, topic="สารพันธุกรรมและเทคโนโลยีทางดีเอ็นเอ")
class GeneCloning(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CLONING_PLATES), rng.choice(tuple(CLONING_STEMS))
        return _numbered(
            70, f"จากแผนภาพการโคลนยีน {CLONING_STEMS[case]}", spec,
            q70.solve(case=case, parts=spec.parts), "picks",
            "ดีเอ็นเอลูกผสมคือโมเลกุลเดียวที่มีดีเอ็นเอจากสองแหล่งต่อกัน ไม่ใช่เพียงอยู่ในเซลล์เดียวกัน",
            "สารพันธุกรรมและเทคโนโลยีทางดีเอ็นเอ",
            "ภาพพลาสมิดและยีนถูกตัด ต่อเป็นวงเดียวกัน เข้าสู่แบคทีเรีย และแบคทีเรียเพิ่มจำนวน มีหมายเลข 1 ถึง 4")

# ---- wave 8 -----------------------------------------------------------------

ROOT_STEMS = {
    "lengthens": "หมายเลขใดแบ่งเซลล์แล้วทำให้รากยาวขึ้น แต่ไม่ทำให้เส้นรอบวงเพิ่มในการเจริญทุติยภูมิ",
    "makes wood": "หมายเลขใดแบ่งเซลล์ให้ xylem และ phloem ทุติยภูมิ",
    "makes cork": "หมายเลขใดแบ่งเซลล์ให้คอร์กแทนที่ epidermis เดิม",
    "protects the tip": "หมายเลขใดไม่ใช่เนื้อเยื่อเจริญ แต่ป้องกันปลายรากขณะชอนไชดิน",
}


@question_type("biology.posn2560_q71", display_name={"th": "เนื้อเยื่อเจริญของราก"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างและการเจริญเติบโตของพืช")
class RootGrowth(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ROOT_PLATES), rng.choice(tuple(ROOT_STEMS))
        return _numbered(
            71, f"ภาพซ้ายคือปลายรากตัดตามยาว ภาพขวาคือรากที่แก่กว่าตัดตามขวาง {ROOT_STEMS[case]}", spec,
            q71.solve(case=case, parts=spec.parts), "picks",
            "เนื้อเยื่อเจริญส่วนปลายเพิ่มความยาว ส่วนแคมเบียมที่เรียงเป็นวงเพิ่มความกว้าง",
            "โครงสร้างและการเจริญเติบโตของพืช",
            "ภาพปลายรากตัดตามยาวและรากแก่ตัดตามขวางที่มีเนื้อเยื่อเป็นวงซ้อนกัน มีเส้นชี้หมายเลข 1 ถึง 4")


WALL_STEMS = {
    "thick, no lignin": "ภาพใดมีผนังหนาตามมุมเซลล์แต่ไม่มีลิกนิน จึงไม่ติดสี safranin",
    "almost no hollow": "ภาพใดมีผนังทุติยภูมิหนามากจนช่องกลางเซลล์แคบ และติดสี safranin",
    "carries water": "ภาพใดมีเซลล์ช่องกว้างผนังมีลิกนินที่ใช้ลำเลียงน้ำ",
    "thin, living": "ภาพใดเป็นเซลล์มีชีวิตที่ผนังบางสม่ำเสมอทุกด้าน",
}


@question_type("biology.posn2560_q72", display_name={"th": "ผนังเซลล์พืชกับการติดสี"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างและการเจริญเติบโตของพืช")
class CellWalls(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WALL_PANELS), rng.choice(tuple(WALL_STEMS))
        return _panel(
            72, f"ภาพตัดขวางเนื้อเยื่อพืชก่อนย้อมสี {WALL_STEMS[case]}", spec,
            q72.solve(case=case, parts=spec.parts),
            "safranin ติดลิกนินในผนังทุติยภูมิ ดูว่าผนังหนาสม่ำเสมอหรือหนาเฉพาะมุม และช่องกลางเซลล์กว้างเพียงใด",
            "โครงสร้างและการเจริญเติบโตของพืช",
            "ภาพตัดขวางเนื้อเยื่อสี่ช่อง A ถึง D มีผนังหนาตามมุม ผนังหนามากช่องแคบ ท่อช่องกว้าง และผนังบาง")


STRENGTH_STEMS = {
    "least strength": "หมายเลขใดให้ความแข็งแรงแก่ลำต้นน้อยที่สุด",
    "stretches with growth": "หมายเลขใดพยุงส่วนที่กำลังยืดยาวได้ เพราะผนังหนาแต่ไม่มีลิกนิน",
    "rigid cap": "หมายเลขใดเป็นเซลล์ผนังหนามากมีลิกนิน ทำหน้าที่พยุงอย่างเดียว",
    "water and support": "หมายเลขใดลำเลียงน้ำพร้อมกับช่วยพยุงลำต้น",
}


@question_type("biology.posn2560_q73", display_name={"th": "เซลล์ที่ให้ความแข็งแรงแก่ลำต้น"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างและการเจริญเติบโตของพืช")
class StemStrength(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STEM_SECTORS), rng.choice(tuple(STRENGTH_STEMS))
        return _numbered(
            73, f"ภาพตัดขวางส่วนหนึ่งของลำต้นพืชใบเลี้ยงคู่ {STRENGTH_STEMS[case]}", spec,
            q73.solve(case=case, parts=spec.parts), "picks",
            "ดูความหนาของผนังเซลล์ ผนังบางให้ความแข็งแรงน้อย ผนังที่มีลิกนินแข็งแต่ยืดไม่ได้",
            "โครงสร้างและการเจริญเติบโตของพืช",
            "ภาพตัดขวางลำต้นตั้งแต่ epidermis ผ่านมัดท่อลำเลียงถึงใจกลาง มีเส้นชี้หมายเลข 1 ถึง 4")


ORGAN_STEMS = {
    "cortex": "ภาพใดมี cortex อยู่ระหว่าง epidermis กับมัดท่อลำเลียง",
    "mesophyll": "ภาพใดมีเนื้อเยื่อพื้นที่เรียกว่า mesophyll",
    "pericarp": "ภาพใดมีผนังที่เจริญมาจากผนังรังไข่",
    "cotyledons": "ภาพใดมีใบเลี้ยงที่สะสมอาหารและมีเปลือกที่เจริญมาจาก integument",
}


@question_type("biology.posn2560_q74", display_name={"th": "เนื้อเยื่อในอวัยวะของพืช"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างและการเจริญเติบโตของพืช")
class OrganSections(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ORGAN_PANELS), rng.choice(tuple(ORGAN_STEMS))
        return _panel(
            74, f"ภาพตัดของอวัยวะพืชสี่ชนิด {ORGAN_STEMS[case]}", spec,
            q74.solve(case=case, parts=spec.parts),
            "ระบุก่อนว่าแต่ละภาพคืออวัยวะใด แล้วนึกถึงชั้นเนื้อเยื่อจากนอกเข้าใน",
            "โครงสร้างและการเจริญเติบโตของพืช",
            "ภาพตัดสี่ช่อง A ถึง D ของแผ่นกลมที่มีมัดท่อลำเลียงเรียงเป็นวง แผ่นบางที่มีเซลล์สีเขียว ผลเนื้อนุ่มมีเมล็ด และเมล็ดผ่าซีก")


PHLOEM_STEMS = {
    "not in phloem": "เซลล์หมายเลขใดไม่พบใน phloem",
    "carries sugar": "เซลล์หมายเลขใดมีชีวิตแต่ไม่มีนิวเคลียสเมื่อเจริญเต็มที่ และเรียงต่อกันเป็นท่อลำเลียงซูโครส",
    "loads sugar": "เซลล์หมายเลขใดมีไมโทคอนเดรียมากและช่วยนำซูโครสเข้าสู่ท่อข้างเคียง",
    "stores starch": "เซลล์หมายเลขใดสะสมเม็ดแป้ง",
}


@question_type("biology.posn2560_q75", display_name={"th": "เซลล์ในเนื้อเยื่อลำเลียงอาหาร"},
               level=LEVEL, subject=SUBJECT, topic="โครงสร้างและการเจริญเติบโตของพืช")
class PhloemCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PHLOEM_PLATES), rng.choice(tuple(PHLOEM_STEMS))
        return _numbered(
            75, f"ภาพตัดตามยาวของมัดท่อลำเลียงในพืชดอก {PHLOEM_STEMS[case]}", spec,
            q75.solve(case=case, parts=spec.parts), "picks",
            "ดูผนังที่หนาเป็นวง รูที่ผนังกั้นปลายเซลล์ นิวเคลียส และสิ่งที่อยู่ภายในเซลล์",
            "โครงสร้างและการเจริญเติบโตของพืช",
            "ภาพตัดตามยาวของมัดท่อลำเลียง มีท่อผนังหนาเป็นวง เซลล์มีเม็ดสีขาว ท่อที่มีแผ่นกั้นเป็นรู และเซลล์แคบมีนิวเคลียส มีหมายเลข 1 ถึง 4")


CHLOROPLAST_STEMS = {
    "powers fixation": "หมายเลขใดคือ ATP และ NADPH จากปฏิกิริยาแสงที่นำไปใช้ตรึงคาร์บอน",
    "leaves as gas": "หมายเลขใดคือผลิตภัณฑ์ของปฏิกิริยาแสงที่ออกจากคลอโรพลาสต์เป็นแก๊ส",
    "gives electrons": "หมายเลขใดคือสารที่ถูกใช้เป็นแหล่งอิเล็กตรอน ไม่ใช่ผลิตภัณฑ์",
    "made from CO2": "หมายเลขใดคือผลิตภัณฑ์ของการตรึงคาร์บอน ไม่ใช่ของปฏิกิริยาแสง",
}


@question_type("biology.posn2560_q76", display_name={"th": "ผลิตภัณฑ์ของปฏิกิริยาแสง"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class ChloroplastFlows(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHLOROPLASTS), rng.choice(tuple(CHLOROPLAST_STEMS))
        return _numbered(
            76, f"แผนภาพแสดงสารที่เข้าและออกจากคลอโรพลาสต์ {CHLOROPLAST_STEMS[case]}", spec,
            q76.solve(case=case, parts=spec.parts), "picks",
            "ปฏิกิริยาแสงเกิดที่ไทลาคอยด์ การตรึงคาร์บอนเกิดใน stroma ดูว่าลูกศรเริ่มและจบที่ใด",
            "การสังเคราะห์ด้วยแสง",
            "ภาพคลอโรพลาสต์มีกรานาด้านซ้ายและวัฏจักรคัลวินด้านขวา มีลูกศรหมายเลข 1 ถึง 4")


LIGHT_STEMS = {
    "C4 in full sun": "อ้อยซึ่งเป็นพืช C₄ กลางไร่ที่ได้น้ำพอ",
    "C3 well watered": "ข้าวซึ่งเป็นพืช C₃ ในนาที่ได้น้ำพอ",
    "C3 short of water": "ข้าวต้นเดิมเมื่อขาดน้ำจนปากใบเปิดแคบ",
    "shade plant": "เฟิร์นที่ขึ้นใต้ร่มไม้ ซึ่งอิ่มตัวด้วยแสงที่ความเข้มแสงต่ำที่สุด",
}


@question_type("biology.posn2560_q77", display_name={"th": "อัตราการสังเคราะห์ด้วยแสงของพืชต่างชนิด"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class LightCurves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LIGHT_GRAPHS), rng.choice(tuple(LIGHT_STEMS))
        return _numbered(
            77, f"กราฟแสดงอัตราการตรึง CO₂ สุทธิของพืชที่ความเข้มแสงต่าง ๆ เส้นหมายเลขใดเป็นของ {LIGHT_STEMS[case]}", spec,
            q77.solve(case=case, parts=spec.parts), "picks",
            "พืช C₄ ไม่อิ่มตัวง่ายในแดดจัด พืชในร่มหายใจน้อยและอิ่มตัวเร็ว ส่วนปากใบที่แคบทำให้เพดานต่ำลง",
            "การสังเคราะห์ด้วยแสง",
            "กราฟอัตราการตรึง CO₂ กับความเข้มแสง 0 ถึง 2,000 มีเส้นโค้งสี่เส้นหมายเลข 1 ถึง 4")


SPECTRUM_STEMS = {
    "peaks at 430 and 662": "เส้นหมายเลขใดคือคลอโรฟิลล์ a ซึ่งดูดกลืนแสงสีแดงที่ความยาวคลื่นยาวกว่าคลอโรฟิลล์ b",
    "peaks at 453 and 642": "เส้นหมายเลขใดคือคลอโรฟิลล์ b ซึ่งมียอดสองยอดอยู่ชิดกันมากกว่าของคลอโรฟิลล์ a",
    "nothing in red": "เส้นหมายเลขใดคือแคโรทีนอยด์ ซึ่งไม่ดูดกลืนแสงสีแดง",
    "never zero": "เส้นหมายเลขใดคืออัตราการสังเคราะห์ด้วยแสง ซึ่งเกิดได้ตลอดช่วงแสงที่ตามองเห็น",
}


@question_type("biology.posn2560_q78", display_name={"th": "รงควัตถุกับความยาวคลื่นแสง"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class PigmentSpectra(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SPECTRUM_GRAPHS), rng.choice(tuple(SPECTRUM_STEMS))
        return _numbered(
            78, f"กราฟแสดงการดูดกลืนแสงของรงควัตถุสามชนิดและอัตราการสังเคราะห์ด้วยแสงของใบ {SPECTRUM_STEMS[case]}", spec,
            q78.solve(case=case, parts=spec.parts), "picks",
            "เทียบตำแหน่งยอดของแต่ละเส้นกับแถบสีด้านล่าง แล้วดูว่าเส้นใดลดลงถึงศูนย์",
            "การสังเคราะห์ด้วยแสง",
            "กราฟความยาวคลื่น 400 ถึง 700 nm มีเส้นโค้งสี่เส้นหมายเลข 1 ถึง 4 และแถบสีของแสงด้านล่าง")


SUGAR_STEMS = {
    "day store": "หมายเลขใดคือแป้งที่สะสมไว้ชั่วคราวในคลอโรพลาสต์",
    "first acid": "หมายเลขใดคือสารคาร์บอนสามอะตอมชนิดแรกที่ได้หลังตรึง CO₂",
    "leaves the cycle": "หมายเลขใดคือน้ำตาลคาร์บอนสามอะตอมที่ออกจากวัฏจักรคัลวินโดยตรง",
    "travels": "หมายเลขใดคือน้ำตาลที่ลำเลียงไปยังส่วนอื่นของพืช",
}


@question_type("biology.posn2560_q79", display_name={"th": "น้ำตาลและแป้งจากการสังเคราะห์ด้วยแสง"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class SugarRoute(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SUGAR_ROUTES), rng.choice(tuple(SUGAR_STEMS))
        return _numbered(
            79, f"แผนภาพแสดงเส้นทางของคาร์บอนในเซลล์ใบ {SUGAR_STEMS[case]}", spec,
            q79.solve(case=case, parts=spec.parts), "picks",
            "ไล่จาก CO₂ รวมกับ RuBP ไปตามลูกศร แล้วดูว่าสารอยู่ในคลอโรพลาสต์หรือไซโทซอล",
            "การสังเคราะห์ด้วยแสง",
            "ภาพเซลล์ใบมีวัฏจักรคัลวินในคลอโรพลาสต์ มีลูกศรไปยังไซโทซอลและโฟลเอ็ม มีสารหมายเลข 1 ถึง 4")


LEAF_TH = {"thickness": "ความหนาของใบ", "carotenoid": "แคโรทีนอยด์ต่อพื้นที่ใบ", "blade": "ขนาดของแผ่นใบ",
           "b_to_a": "อัตราส่วนคลอโรฟิลล์ b ต่อ a "}
COMPARED_TH = {"more": "มากกว่า", "less": "น้อยกว่า"}


@question_type("biology.posn2560_q80", display_name={"th": "ใบที่ได้แสงจัดกับใบในร่ม"},
               level=LEVEL, subject=SUBJECT, topic="การสังเคราะห์ด้วยแสง")
class SunAndShadeLeaf(_Base):
    def build(self, rng, **params):
        spec, quality = rng.choice(LEAF_PAIRS), rng.choice(tuple(LEAF_TH))
        leaf, change = q80.solve(quality=quality, parts=spec.parts)
        other = {"A": "B", "B": "A", "more": "less", "less": "more"}

        def claim(panel, way):
            return f"ภาพ {panel} และมี{LEAF_TH[quality]}{COMPARED_TH[way]}อีกใบ"
        return _question(
            80, "ภาพตัดขวางใบโกสนพันธุ์เดียวกันสองใบ ใบหนึ่งโตกลางแจ้ง อีกใบโตในร่ม ใบที่โตกลางแจ้งคือภาพใด "
                "และต่างจากอีกใบอย่างไร", claim(leaf, change),
            [("wrong_leaf", claim(other[leaf], change)), ("wrong_change", claim(leaf, other[change])),
             ("both_wrong", claim(other[leaf], other[change]))],
            "ใบกลางแจ้งได้แสงเกินพอ จึงมี palisade หลายชั้นและมีสารป้องกันแสง ส่วนใบในร่มปรับตัวให้รับแสงได้มากขึ้น",
            "การสังเคราะห์ด้วยแสง",
            (spec.asset_id, "ภาพตัดขวางใบสองใบ A และ B มาตราส่วนเดียวกัน ใบหนึ่งหนามี palisade สองชั้น อีกใบบางมีชั้นเดียว"))

# ---- wave 9 -----------------------------------------------------------------

SAP_STEMS = {
    "pushed by pressure": "หมายเลขใดเกิดจากความแตกต่างของแรงดันระหว่างแหล่งสร้างกับแหล่งรับ",
    "uses energy at the source": "หมายเลขใดคือการนำซูโครสเข้าสู่ phloem ที่แหล่งสร้าง",
    "osmosis from xylem": "หมายเลขใดคือการออสโมซิสที่ทำให้แรงดันใน phloem ด้านแหล่งสร้างสูงขึ้น",
    "sugar to the sink": "หมายเลขใดคือการนำซูโครสออกไปใช้หรือสะสมที่แหล่งรับ",
}


@question_type("biology.posn2560_q81", display_name={"th": "การลำเลียงใน phloem"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงในพืช")
class SapFlow(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SAP_PLATES), rng.choice(tuple(SAP_STEMS))
        return _numbered(
            81, f"แผนภาพแสดงการลำเลียงจากเซลล์ใบไปยังเซลล์ราก {SAP_STEMS[case]}", spec,
            q81.solve(case=case, parts=spec.parts), "picks",
            "น้ำตาลที่เข้ามาทำให้น้ำออสโมซิสตาม แรงดันด้านแหล่งสร้างจึงสูงกว่าด้านแหล่งรับ",
            "การลำเลียงในพืช",
            "ภาพท่อ xylem และ phloem ตั้งคู่กัน มีเซลล์ใบด้านบนและเซลล์รากด้านล่าง มีลูกศรหมายเลข 1 ถึง 4")


NUTRIENT_STEMS = {
    "young leaves first": "ภาพใดคือพืชที่ขาดกำมะถัน ซึ่งเคลื่อนย้ายออกจากใบแก่ได้น้อย",
    "old leaves, all over": "ภาพใดคือพืชที่ขาดไนโตรเจน ซึ่งเคลื่อนย้ายจากใบแก่ไปเลี้ยงใบอ่อนได้ดี",
    "old leaves, between veins": "ภาพใดคือพืชที่ขาดแมกนีเซียม ทำให้ใบเหลืองเฉพาะระหว่างเส้นใบ",
    "purple and stunted": "ภาพใดคือพืชที่ขาดฟอสฟอรัส ทำให้ต้นแคระแกร็นและสะสมแอนโทไซยานิน",
}


@question_type("biology.posn2560_q82", display_name={"th": "อาการขาดธาตุอาหารของพืช"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงในพืช")
class NutrientShortage(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(NUTRIENT_PANELS), rng.choice(tuple(NUTRIENT_STEMS))
        return _panel(
            82, f"พืชชนิดเดียวกันสี่ต้นขาดธาตุอาหารต่างกัน {NUTRIENT_STEMS[case]}", spec,
            q82.solve(case=case, parts=spec.parts),
            "ธาตุที่เคลื่อนย้ายได้ดีแสดงอาการที่ใบแก่ก่อน ธาตุที่เคลื่อนย้ายได้น้อยแสดงอาการที่ใบอ่อนก่อน",
            "การลำเลียงในพืช",
            "ภาพต้นพืชสี่ช่อง A ถึง D ต่างกันที่สีของใบล่าง ใบบน เส้นใบ และขนาดของต้น")


WATER_LOSS_STEMS = {
    "windy and sunny": "ไม้ยืนต้นที่ได้น้ำพอ ในวันแดดจัดและมีลมพัด",
    "damp and cloudy": "ไม้ยืนต้นที่ได้น้ำพอ ในวันครึ้มที่อากาศชื้นและลมสงบ",
    "short of water": "ไม้ยืนต้นที่ได้น้ำไม่พอ จนปากใบปิดบางส่วนในช่วงเที่ยง",
    "opens at night": "กล้วยไม้ที่สังเคราะห์ด้วยแสงแบบ CAM",
}


@question_type("biology.posn2560_q83", display_name={"th": "อัตราการคายน้ำในรอบวัน"},
               level=LEVEL, subject=SUBJECT, topic="การลำเลียงในพืช")
class WaterLossDay(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WATER_LOSS_GRAPHS), rng.choice(tuple(WATER_LOSS_STEMS))
        return _numbered(
            83, f"กราฟแสดงอัตราการคายน้ำของพืชในรอบวัน เส้นหมายเลขใดเป็นของ {WATER_LOSS_STEMS[case]}", spec,
            q83.solve(case=case, parts=spec.parts), "picks",
            "แสง ลม และอากาศแห้งเพิ่มการคายน้ำ ส่วนการปิดปากใบลดการคายน้ำ พืช CAM เปิดปากใบคนละเวลากับพืชทั่วไป",
            "การลำเลียงในพืช",
            "กราฟอัตราการคายน้ำตั้งแต่ 0:00 ถึง 24:00 มีเส้นโค้งสี่เส้นหมายเลข 1 ถึง 4 พื้นหลังแยกกลางวันกับกลางคืน")


ONION_STEMS = {
    "0.1% glucose": "ภาพใดอยู่ในสารละลายกลูโคส 0.1% ซึ่งเห็นเหมือนอยู่ในน้ำกลั่น เพราะเป็น hypotonic ต่อเซลล์",
    "equal to the sap": "ภาพใดอยู่ในสารละลาย isotonic จนโพรโทพลาสต์เพิ่งเริ่มแยกจากมุมของผนังเซลล์",
    "0.5 M": "ภาพใดอยู่ในสารละลาย hypertonic ที่ทำให้โพรโทพลาสต์เหลือปริมาตรราว 60%",
    "1.0 M": "ภาพใดอยู่ในสารละลาย hypertonic ที่ทำให้โพรโทพลาสต์เหลือปริมาตรราว 30%",
}


@question_type("biology.posn2560_q84", display_name={"th": "เซลล์หอมแดงในสารละลาย"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสารผ่านเซลล์")
class OnionCells(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ONION_PANELS), rng.choice(tuple(ONION_STEMS))
        return _panel(
            84, f"เนื้อเยื่อผิวหอมแดงถูกแช่ในสารละลายสี่ชนิดจนน้ำหยุดเคลื่อนที่สุทธิ {ONION_STEMS[case]}", spec,
            q84.solve(case=case, parts=spec.parts),
            "ผนังเซลล์คงรูปเดิม ให้ดูว่าส่วนสีม่วงดันผนังอยู่เต็มเซลล์หรือหดออกจากผนังมากเพียงใด",
            "การเคลื่อนที่ของสารผ่านเซลล์",
            "ภาพจากกล้องจุลทรรศน์สี่ช่อง A ถึง D แสดงเซลล์ผิวหอมแดงที่ส่วนสีม่วงเต็มเซลล์หรือหดตัวต่างกัน")


POTATO_STEMS = {
    "distilled": "ภาพใดคือชิ้นที่แช่ในน้ำกลั่น",
    "0.2 M": "ภาพใดคือชิ้นที่แช่ในซูโครส 0.2 mol/L ซึ่งเจือจางกว่าในเซลล์เล็กน้อย",
    "0.4 M": "ภาพใดคือชิ้นที่แช่ในซูโครส 0.4 mol/L ซึ่งเข้มข้นกว่าในเซลล์เล็กน้อย",
    "0.6 M": "ภาพใดคือชิ้นที่แช่ในซูโครส 0.6 mol/L ซึ่งเข้มข้นกว่าในเซลล์มาก",
}


@question_type("biology.posn2560_q85", display_name={"th": "มวลของมันฝรั่งในสารละลาย"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสารผ่านเซลล์")
class PotatoStrips(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(POTATO_PANELS), rng.choice(tuple(POTATO_STEMS))
        return _panel(
            85, f"มันฝรั่งสี่ชิ้นหนักชิ้นละ 5.00 g แช่ในน้ำกลั่นหรือสารละลายซูโครส 0.2, 0.4 หรือ 0.6 mol/L นาน 2 ชั่วโมงแล้วชั่ง {POTATO_STEMS[case]}", spec,
            q85.solve(case=case, parts=spec.parts),
            "น้ำเคลื่อนที่สุทธิไปทางที่มีตัวละลายเข้มข้นกว่า เทียบมวลที่ชั่งได้กับ 5.00 g",
            "การเคลื่อนที่ของสารผ่านเซลล์",
            "ภาพสี่ช่อง A ถึง D แสดงชิ้นมันฝรั่งในบีกเกอร์และค่าที่อ่านได้จากเครื่องชั่งหลังแช่")


OVARY_STEMS = {
    "kept in pregnancy": "หมายเลขใดสร้างโพรเจสเทอโรนหลังการตกไข่ และคงอยู่ต่อเมื่อตั้งครรภ์",
    "old scar": "หมายเลขใดคือแผลเป็นที่เหลือจาก corpus luteum ของรอบก่อน",
    "leaves the ovary": "หมายเลขใดไม่พบขณะตั้งครรภ์ 5 เดือน เพราะการตกไข่หยุดลง",
    "grows with FSH": "หมายเลขใดคือฟอลลิเคิลที่กำลังเจริญและยังไม่มีการตกไข่",
}


@question_type("biology.posn2560_q86", display_name={"th": "โครงสร้างในรังไข่"},
               level=LEVEL, subject=SUBJECT, topic="ระบบสืบพันธุ์ของมนุษย์")
class OvaryParts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(OVARY_PLATES), rng.choice(tuple(OVARY_STEMS))
        return _numbered(
            86, f"ภาพตัดรังไข่รวมโครงสร้างที่พบในระยะต่าง ๆ {OVARY_STEMS[case]}", spec,
            q86.solve(case=case, parts=spec.parts), "picks",
            "ไล่ลำดับจากฟอลลิเคิลที่กำลังเจริญ การตกไข่ corpus luteum แล้วจึงเป็นแผลเป็น",
            "ระบบสืบพันธุ์ของมนุษย์",
            "ภาพตัดรังไข่มีฟอลลิเคิลหลายขนาด เซลล์ไข่ที่หลุดออกมา ก้อนสีเหลือง และก้อนสีขาว มีเส้นชี้หมายเลข 1 ถึง 4")


PREGNANCY_STEMS = {
    "early progesterone": "โพรเจสเทอโรนจาก corpus luteum ซึ่งรักษาผนังมดลูกในช่วงแรกของการตั้งครรภ์",
    "progesterone at month 5": "โพรเจสเทอโรนจากรก ซึ่งรักษาผนังมดลูกในเดือนที่ 5",
    "from the embryo": "hCG ซึ่งกระตุ้นให้ corpus luteum ทำงานต่อในช่วงแรก",
    "held down": "FSH ซึ่งถูกยับยั้งตลอดการตั้งครรภ์",
}


@question_type("biology.posn2560_q87", display_name={"th": "ฮอร์โมนระหว่างตั้งครรภ์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบสืบพันธุ์ของมนุษย์")
class PregnancyHormones(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(HORMONE_GRAPHS), rng.choice(tuple(PREGNANCY_STEMS))
        return _numbered(
            87, f"กราฟแสดงระดับฮอร์โมนโดยประมาณนับจากประจำเดือนครั้งสุดท้าย เส้นหมายเลขใดคือ {PREGNANCY_STEMS[case]}", spec,
            q87.solve(case=case, parts=spec.parts), "picks",
            "corpus luteum เกิดทันทีหลังตกไข่ ส่วนรกต้องใช้เวลาเจริญก่อนจึงรับหน้าที่ต่อ",
            "ระบบสืบพันธุ์ของมนุษย์",
            "กราฟระดับฮอร์โมนตั้งแต่สัปดาห์ 0 ถึง 40 มีเส้นโค้งสี่เส้นหมายเลข 1 ถึง 4 และแถบแสดงเดือนที่ 5")


SPERM_STEMS = {
    "mitosis": "เซลล์หมายเลขใดแบ่งแล้วได้เซลล์ที่มีโครโมโซมชุดเดิม เทียบได้กับการแบ่งตัวของพารามีเซียม",
    "meiosis I": "เซลล์หมายเลขใดแบ่งแบบไมโอซิส I แยกฮอมอโลกัสโครโมโซมออกจากกัน",
    "meiosis II": "เซลล์หมายเลขใดแบ่งแบบไมโอซิส II แยกซิสเตอร์โครมาทิดออกจากกัน",
    "no division": "เซลล์หมายเลขใดไม่แบ่งเซลล์อีก แต่เปลี่ยนรูปร่างเป็นอสุจิ",
}


@question_type("biology.posn2560_q88", display_name={"th": "การแบ่งเซลล์ในหลอดสร้างอสุจิ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบสืบพันธุ์ของมนุษย์")
class SpermLine(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TUBULE_PLATES), rng.choice(tuple(SPERM_STEMS))
        return _numbered(
            88, f"ภาพตัดผนังหลอดสร้างอสุจิ ด้านล่างคือขอบนอกของหลอด {SPERM_STEMS[case]}", spec,
            q88.solve(case=case, parts=spec.parts), "picks",
            "เซลล์เริ่มต้นอยู่ชิดขอบนอก แล้วเลื่อนเข้าหาช่องกลางหลอดเมื่อแบ่งตัวไปทีละขั้น",
            "ระบบสืบพันธุ์ของมนุษย์",
            "ภาพตัดผนังหลอดสร้างอสุจิมีเซลล์เรียงเป็นชั้นจากขอบนอกถึงช่องกลางที่มีอสุจิ มีเส้นชี้หมายเลข 1 ถึง 4")


GONAD_STEMS = {
    "testosterone": "หมายเลขใดเป็นแหล่งสร้างฮอร์โมนเพศชาย",
    "estrogen": "หมายเลขใดเป็นแหล่งสร้างเอสโทรเจน",
    "makes sperm": "หมายเลขใดอยู่ในสายการสร้างอสุจิ ไม่ใช่แหล่งสร้างเทสโทสเตอโรน",
    "female gamete": "หมายเลขใดคือเซลล์สืบพันธุ์เพศหญิง ไม่ใช่แหล่งสร้างฮอร์โมนเพศ",
}


@question_type("biology.posn2560_q89", display_name={"th": "แหล่งสร้างฮอร์โมนเพศ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบสืบพันธุ์ของมนุษย์")
class SexHormoneSources(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GONAD_PLATES), rng.choice(tuple(GONAD_STEMS))
        return _numbered(
            89, f"ภาพซ้ายคือเนื้อเยื่ออัณฑะ ภาพขวาคือ Graafian follicle ในรังไข่ {GONAD_STEMS[case]}", spec,
            q89.solve(case=case, parts=spec.parts), "picks",
            "แยกเซลล์ในสายการสร้างเซลล์สืบพันธุ์ออกจากเซลล์ที่อยู่ล้อมรอบหรือแทรกอยู่ระหว่างหลอด",
            "ระบบสืบพันธุ์ของมนุษย์",
            "ภาพเนื้อเยื่ออัณฑะมีหลอดสี่หลอดและกลุ่มเซลล์แทรกตรงกลาง ข้างภาพฟอลลิเคิลขนาดใหญ่ มีเส้นชี้หมายเลข 1 ถึง 4")


CHROMOSOME_STEMS = {
    "secondary, no Y": "ภาพใดคือ secondary spermatocyte ที่ไม่มีโครโมโซม Y",
    "spermatid, no Y": "ภาพใดคือ spermatid ที่ไม่มีโครโมโซม Y",
    "spermatid with Y": "ภาพใดคือ spermatid ที่จะเจริญเป็นอสุจิซึ่งให้ลูกเพศชาย",
    "before meiosis I": "ภาพใดคือ primary spermatocyte ซึ่งต้องมีโครโมโซม Y เสมอ",
}


@question_type("biology.posn2560_q90", display_name={"th": "โครโมโซมเพศในการสร้างอสุจิ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบสืบพันธุ์ของมนุษย์")
class SpermChromosomes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SPERM_CELL_PANELS), rng.choice(tuple(CHROMOSOME_STEMS))
        return _panel(
            90, f"ภาพแสดงโครโมโซมเพศและออโทโซมเพียงหนึ่งคู่ของเซลล์ในอัณฑะ {CHROMOSOME_STEMS[case]}", spec,
            q90.solve(case=case, parts=spec.parts),
            "ไมโอซิส I แยก X กับ Y ออกจากกัน ส่วนไมโอซิส II แยกโครมาทิด ให้นับทั้งโครโมโซมและโครมาทิด",
            "ระบบสืบพันธุ์ของมนุษย์",
            "ภาพเซลล์สี่ช่อง A ถึง D มีจำนวนโครโมโซมและโครมาทิดต่างกัน มีตัวอักษร X และ Y กำกับโครโมโซมเพศ")

# ---- wave 10 ----------------------------------------------------------------

BLASTULA_STEMS = {
    "inner cell mass": "ภาพใดเป็นเอ็มบริโอของหนูบ้าน",
    "one even layer": "ภาพใดเป็นเอ็มบริโอของเม่นทะเล ซึ่งไข่มีไข่แดงน้อย",
    "yolky lower cells": "ภาพใดเป็นเอ็มบริโอของกบ ซึ่งไข่มีไข่แดงปานกลางรวมอยู่ครึ่งล่าง",
    "flat disc on yolk": "ภาพใดเป็นเอ็มบริโอของนก ซึ่งไข่มีไข่แดงมาก",
}


@question_type("biology.posn2560_q91", display_name={"th": "บลาสทูลาของสัตว์ต่างกลุ่ม"},
               level=LEVEL, subject=SUBJECT, topic="การเจริญของเอ็มบริโอ")
class BlastulaKinds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BLASTULA_PANELS), rng.choice(tuple(BLASTULA_STEMS))
        return _panel(
            91, f"ภาพตัดเอ็มบริโอระยะบลาสทูลาหรือเทียบเท่าของสัตว์สี่ชนิด ไม่ได้ใช้มาตราส่วนเดียวกัน {BLASTULA_STEMS[case]}", spec,
            q91.solve(case=case, parts=spec.parts),
            "ปริมาณไข่แดงกำหนดรูปแบบการแบ่งเซลล์ ส่วนสัตว์เลี้ยงลูกด้วยนมมีกลุ่มเซลล์ด้านในแยกจากเซลล์ชั้นนอก",
            "การเจริญของเอ็มบริโอ",
            "ภาพตัดเอ็มบริโอสี่ช่อง A ถึง D เป็นทรงกลมกลวง ทรงกลมที่มีเซลล์ใหญ่ด้านล่าง แผ่นเซลล์บนไข่แดง และทรงกลมที่มีกลุ่มเซลล์ด้านใน")


EGG_STEMS = {
    "gas and uric acid": "หมายเลขใดแลกเปลี่ยนแก๊สและเก็บสะสมกรดยูริก",
    "food": "หมายเลขใดเก็บอาหารสะสมของเอ็มบริโอ",
    "cushion": "หมายเลขใดมีของเหลวล้อมรอบเอ็มบริโอเพื่อป้องกันการกระทบกระเทือน",
    "outermost": "หมายเลขใดเป็นเยื่อชั้นนอกสุดที่ล้อมเอ็มบริโอและเยื่ออื่นไว้",
}


@question_type("biology.posn2560_q92", display_name={"th": "เยื่อหุ้มเอ็มบริโอไก่"},
               level=LEVEL, subject=SUBJECT, topic="การเจริญของเอ็มบริโอ")
class EggMembranes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EGG_PLATES), rng.choice(tuple(EGG_STEMS))
        return _numbered(
            92, f"ภาพตัดไข่ไก่ที่มีเอ็มบริโอกำลังเจริญ {EGG_STEMS[case]}", spec,
            q92.solve(case=case, parts=spec.parts), "picks",
            "ดูว่าถุงใดล้อมตัวเอ็มบริโอโดยตรง ถุงใดมีไข่แดง และถุงใดยื่นจากส่วนท้ายของทางเดินอาหาร",
            "การเจริญของเอ็มบริโอ",
            "ภาพตัดไข่ไก่มีเอ็มบริโออยู่ในถุงใส มีถุงสีเหลืองและถุงสีฟ้าที่มีหลอดเลือด และมีเยื่อสีเขียวล้อมรอบ มีเส้นชี้หมายเลข 1 ถึง 4")


LAYER_STEMS = {
    "same layer as kidney": "หมายเลขใดคือโนโทคอร์ด ซึ่งมาจากเนื้อเยื่อชั้นเดียวกับไต",
    "becomes kidney": "หมายเลขใดเจริญต่อไปเป็นไต",
    "becomes brain": "หมายเลขใดเจริญต่อไปเป็นสมองและไขสันหลัง",
    "lines lungs and pancreas": "หมายเลขใดเป็นต้นกำเนิดของเยื่อบุปอดและเซลล์ตับอ่อน",
}


@question_type("biology.posn2560_q93", display_name={"th": "อวัยวะที่เจริญจากเนื้อเยื่อเอ็มบริโอแต่ละชั้น"},
               level=LEVEL, subject=SUBJECT, topic="การเจริญของเอ็มบริโอ")
class GermLayerFates(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(LAYER_PLATES), rng.choice(tuple(LAYER_STEMS))
        return _numbered(
            93, f"ภาพตัดขวางเอ็มบริโอของสัตว์มีกระดูกสันหลัง สีเดียวกันมาจากเนื้อเยื่อชั้นเดียวกันโดยประมาณ {LAYER_STEMS[case]}", spec,
            q93.solve(case=case, parts=spec.parts), "picks",
            "ectoderm อยู่ด้านนอกและให้ระบบประสาท endoderm บุทางเดินอาหาร ส่วน mesoderm อยู่ระหว่างสองชั้นนี้",
            "การเจริญของเอ็มบริโอ",
            "ภาพตัดขวางเอ็มบริโอทรงกลม มีท่อสีน้ำเงินด้านบน แท่งกลมสีแดงตรงกลาง ก้อนสีแดงสองข้าง และท่อสีเหลืองด้านล่าง มีเส้นชี้หมายเลข 1 ถึง 4")


PLACENTA_STEMS = {
    "brings food and oxygen": "หมายเลขใดนำออกซิเจนและสารอาหารจากรกไปยังเอ็มบริโอ",
    "takes waste away": "หมายเลขใดนำคาร์บอนไดออกไซด์และยูเรียจากเอ็มบริโอมายังรก",
    "exchange surface": "หมายเลขใดเป็นเนื้อเยื่อที่กั้นเลือดแม่กับเลือดเอ็มบริโอ และเป็นที่แลกเปลี่ยนสาร",
    "mother's blood": "หมายเลขใดคือเลือดของแม่",
}


@question_type("biology.posn2560_q94", display_name={"th": "การแลกเปลี่ยนสารที่รก"},
               level=LEVEL, subject=SUBJECT, topic="การเจริญของเอ็มบริโอ")
class PlacentaParts(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PLACENTA_PLATES), rng.choice(tuple(PLACENTA_STEMS))
        return _numbered(
            94, f"ภาพตัดรกของสัตว์เลี้ยงลูกด้วยนม ลูกศรสีขาวแสดงทิศการไหลของเลือดในสายสะดือ {PLACENTA_STEMS[case]}", spec,
            q94.solve(case=case, parts=spec.parts), "picks",
            "เลือดแม่กับเลือดเอ็มบริโอไม่ผสมกัน ดูทิศการไหลว่าเข้าหาหรือออกจากเอ็มบริโอ",
            "การเจริญของเอ็มบริโอ",
            "ภาพตัดรกมีแอ่งเลือดด้านบน มีแขนงเนื้อเยื่อที่มีหลอดเลือดยื่นเข้าไป และสายสะดือด้านล่าง มีเส้นชี้หมายเลข 1 ถึง 4")


STAGE_STEMS = {
    "germ layers": "ภาพใดเป็นระยะที่สร้างเนื้อเยื่อเอ็มบริโอ (embryonic germ layer)",
    "solid ball": "ภาพใดเป็นระยะมอรูลา",
    "hollow ball": "ภาพใดเป็นระยะบลาสทูลา",
    "one cell": "ภาพใดเป็นระยะไซโกต",
}


@question_type("biology.posn2560_q95", display_name={"th": "ระยะการเจริญของเอ็มบริโอ"},
               level=LEVEL, subject=SUBJECT, topic="การเจริญของเอ็มบริโอ")
class EmbryoStages(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(STAGE_PANELS), rng.choice(tuple(STAGE_STEMS))
        return _panel(
            95, f"ภาพตัดเอ็มบริโอสี่ระยะ {STAGE_STEMS[case]}", spec,
            q95.solve(case=case, parts=spec.parts),
            "ลำดับคือเซลล์เดียว ก้อนเซลล์ตัน ทรงกลมกลวง แล้วเซลล์จึงเคลื่อนเข้าด้านในจนเกิดเป็นชั้น",
            "การเจริญของเอ็มบริโอ",
            "ภาพตัดเอ็มบริโอสี่ช่อง A ถึง D เป็นเซลล์เดียว ก้อนเซลล์ตัน ทรงกลมกลวง และทรงกลมที่มีเซลล์สามสีเรียงเป็นชั้น")


PAIR_STEMS = {
    "mutualism": "ภาพใดมีความสัมพันธ์แบบ mutualism",
    "commensalism": "ภาพใดมีความสัมพันธ์แบบ commensalism",
    "parasitism": "ภาพใดมีความสัมพันธ์แบบ parasitism",
    "competition": "ภาพใดมีความสัมพันธ์แบบ competition",
}


@question_type("biology.posn2560_q96", display_name={"th": "ความสัมพันธ์ระหว่างสิ่งมีชีวิตสองชนิด"},
               level=LEVEL, subject=SUBJECT, topic="ความสัมพันธ์ระหว่างสิ่งมีชีวิต")
class SpeciesPairs(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SPECIES_PANELS), rng.choice(tuple(PAIR_STEMS))
        return _panel(
            96, f"ภาพแสดงปมรากถั่วที่มี Rhizobium กล้วยไม้บนต้นไม้ใหญ่ ฝอยทองบนต้นไม้อื่น และพืชสองต้นที่ขึ้นเบียดกัน {PAIR_STEMS[case]}", spec,
            q96.solve(case=case, parts=spec.parts),
            "พิจารณาทีละฝ่ายว่าได้ประโยชน์ เสียประโยชน์ หรือไม่ได้รับผล",
            "ความสัมพันธ์ระหว่างสิ่งมีชีวิต",
            "ภาพสี่ช่อง A ถึง D เป็นรากที่มีปม กล้วยไม้เกาะลำต้น เถาสีส้มพันต้นไม้ และพืชสองต้นที่รากซ้อนกัน")


AGE_STEMS = {
    "grows fast": "ภาพใดมีแนวโน้มเพิ่มจำนวนเร็วที่สุด",
    "holds steady": "ภาพใดมีแนวโน้มคงจำนวนใกล้เคียงเดิม",
    "will shrink": "ภาพใดมีแนวโน้มลดจำนวนลง เพราะวัยเด็กน้อยกว่าวัยผู้ใหญ่",
    "many incoming workers": "ภาพใดมีแรงงานชายย้ายเข้ามามาก",
}


@question_type("biology.posn2560_q97", display_name={"th": "โครงสร้างอายุของประชากร"},
               level=LEVEL, subject=SUBJECT, topic="ประชากร")
class AgeStructure(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(AGE_PANELS), rng.choice(tuple(AGE_STEMS))
        return _panel(
            97, f"โครงสร้างอายุของประชากรมนุษย์สี่แห่ง แกนนอนคือร้อยละของประชากรทั้งหมด {AGE_STEMS[case]}", spec,
            q97.solve(case=case, parts=spec.parts),
            "เทียบสัดส่วนวัยก่อนเจริญพันธุ์กับวัยที่สูงกว่า และเทียบเพศชายกับเพศหญิงในช่วงอายุเดียวกัน",
            "ประชากร",
            "กราฟแท่งโครงสร้างอายุสี่ช่อง A ถึง D แยกเพศชายสีน้ำเงินทางซ้ายและเพศหญิงสีแดงทางขวา")


GROWTH_STEMS = {
    "nearing K": "จุดหมายเลขใดประชากรยังเพิ่มอยู่ แต่อัตราการเพิ่มช้าลงเพราะเข้าใกล้ K",
    "steepest": "จุดหมายเลขใดมีอัตราการเพิ่มประชากรสูงที่สุด",
    "few parents": "จุดหมายเลขใดเพิ่มช้าเพราะยังมีสมาชิกน้อย",
    "at K": "จุดหมายเลขใดมีอัตราการเกิดเท่ากับอัตราการตายโดยประมาณ",
}


@question_type("biology.posn2560_q98", display_name={"th": "การเพิ่มประชากรแบบลอจิสติก"},
               level=LEVEL, subject=SUBJECT, topic="ประชากร")
class LogisticGrowth(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GROWTH_GRAPHS), rng.choice(tuple(GROWTH_STEMS))
        return _numbered(
            98, f"กราฟการเพิ่มประชากรแบบลอจิสติก เส้นประ K คือ carrying capacity {GROWTH_STEMS[case]}", spec,
            q98.solve(case=case, parts=spec.parts), "picks",
            "ความชันของกราฟคืออัตราการเพิ่ม เทียบความชันของแต่ละจุดแล้วดูว่าอยู่ห่างจาก K เพียงใด",
            "ประชากร",
            "กราฟรูปตัว S ของจำนวนสมาชิกกับเวลา มีเส้นประ K ด้านบน และมีจุดหมายเลข 1 ถึง 4 บนเส้นกราฟ")


WATER_STEMS = {
    "by living things": "หมายเลขใดเป็นกระบวนการที่เกิดจากสิ่งมีชีวิต",
    "from open water": "หมายเลขใดคือ evaporation",
    "vapour to drops": "หมายเลขใดคือ condensation",
    "falls": "หมายเลขใดคือ precipitation",
}


@question_type("biology.posn2560_q99", display_name={"th": "สิ่งมีชีวิตในวัฏจักรน้ำ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class WaterCycleLife(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(WATER_CYCLES), rng.choice(tuple(WATER_STEMS))
        return _numbered(
            99, f"แผนภาพวัฏจักรน้ำ {WATER_STEMS[case]}", spec,
            q99.solve(case=case, parts=spec.parts), "picks",
            "ดูว่าลูกศรเริ่มจากที่ใด และน้ำเปลี่ยนสถานะหรือเพียงเคลื่อนที่",
            "ระบบนิเวศ",
            "ภาพทะเล ต้นไม้ ภูเขา และเมฆสองก้อนที่ก้อนหนึ่งมีฝนตก มีลูกศรและหมายเลข 1 ถึง 4")


PYRAMID_STEMS = {
    "mass in water": "ภาพใดเป็นพีระมิดมวลชีวภาพของแหล่งน้ำที่มีแพลงก์ตอนพืชเป็นผู้ผลิต",
    "one tree": "ภาพใดเป็นพีระมิดจำนวนที่มีไม้ใหญ่ต้นเดียวเป็นผู้ผลิต",
    "energy": "ภาพใดเป็นพีระมิดที่ไม่มีโอกาสหัวกลับ ไม่ว่าในระบบนิเวศใด",
    "rice field": "ภาพใดเป็นพีระมิดจำนวนของนาข้าว",
}


@question_type("biology.posn2560_q100", display_name={"th": "พีระมิดทางนิเวศวิทยา"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class InvertedPyramids(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PYRAMID_PANELS), rng.choice(tuple(PYRAMID_STEMS))
        return _panel(
            100, f"พีระมิดทางนิเวศวิทยาสี่แบบ ตัวเลขด้านขวาคือค่าของแต่ละลำดับขั้นการกิน และความกว้างของแท่งไม่ได้เป็นสัดส่วนตรงกับค่า {PYRAMID_STEMS[case]}", spec,
            q100.solve(case=case, parts=spec.parts),
            "ดูหน่วยก่อนว่าเป็นจำนวน มวล หรือพลังงาน แล้วเทียบผู้ผลิตกับผู้บริโภคลำดับแรก",
            "ระบบนิเวศ",
            "พีระมิดสี่ช่อง A ถึง D แต่ละช่องมีสี่ชั้น พร้อมตัวเลขและหน่วยทางด้านขวา")

# ---- wave 11 ----------------------------------------------------------------

CLIMATE_STEMS = {
    "always hot and wet": "ภาพใดเป็นภูมิอากาศของป่าดิบชื้น",
    "dry all year": "ภาพใดเป็นภูมิอากาศของทะเลทรายเขตร้อน",
    "frozen most of the year": "ภาพใดเป็นภูมิอากาศของทุนดรา",
    "cold winter, steady rain": "ภาพใดเป็นภูมิอากาศของป่าผลัดใบเขตอบอุ่น",
}


@question_type("biology.posn2560_q101", display_name={"th": "ภูมิอากาศกับไบโอมบนบก"},
               level=LEVEL, subject=SUBJECT, topic="ระบบนิเวศ")
class ClimateBiomes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CLIMATE_PANELS), rng.choice(tuple(CLIMATE_STEMS))
        return _panel(
            101, f"กราฟแสดงอุณหภูมิเฉลี่ย (เส้น) และปริมาณน้ำฝนเฉลี่ย (แท่ง) รายเดือนของไบโอมสี่แห่งในซีกโลกเหนือหรือใกล้เส้นศูนย์สูตร {CLIMATE_STEMS[case]}", spec,
            q101.solve(case=case, parts=spec.parts),
            "ดูอุณหภูมิของเดือนที่หนาวที่สุดและร้อนที่สุด แล้วรวมปริมาณฝนทั้งปีโดยประมาณ",
            "ระบบนิเวศ",
            "กราฟภูมิอากาศสี่ช่อง A ถึง D มีเส้นอุณหภูมิสีแดงและแท่งปริมาณฝนสีน้ำเงินของเดือนมกราคมถึงธันวาคม")


POND_STEMS = {
    "high BOD, low DO": "ภาพใดมีค่า BOD สูงและค่า DO ต่ำที่สุด",
    "light shut out": "ภาพใดมีสาหร่ายเพิ่มจำนวนมากจนบังแสงพืชใต้น้ำ",
    "nutrients arriving": "ภาพใดเพิ่งได้รับไนโตรเจนและฟอสฟอรัส แต่สาหร่ายยังไม่เพิ่มจำนวน",
    "few nutrients": "ภาพใดมีสารอาหารน้อยและยังไม่ได้รับปุ๋ยจากภายนอก",
}


@question_type("biology.posn2560_q102", display_name={"th": "ยูโทรฟิเคชัน"},
               level=LEVEL, subject=SUBJECT, topic="ทรัพยากรและสิ่งแวดล้อม")
class PondChanges(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(POND_PANELS), rng.choice(tuple(POND_STEMS))
        return _panel(
            102, f"ภาพตัดบ่อน้ำเดียวกันสี่ช่วงเวลาของการเกิดยูโทรฟิเคชัน {POND_STEMS[case]}", spec,
            q102.solve(case=case, parts=spec.parts),
            "ธาตุอาหารทำให้สาหร่ายเพิ่ม เมื่อสาหร่ายตาย ผู้ย่อยสลายใช้ออกซิเจนในน้ำไปมาก",
            "ทรัพยากรและสิ่งแวดล้อม",
            "ภาพตัดบ่อน้ำสี่ช่อง A ถึง D เป็นน้ำใสมีปลา น้ำที่มีปุ๋ยไหลลง น้ำที่มีสาหร่ายแน่น และน้ำสีน้ำตาลที่มีปลาตาย")


GAS_STEMS = {
    "blocks oxygen": "ภาพใดเกิดเมื่อสูดมลสารที่แย่งตำแหน่งของออกซิเจนบนธาตุเหล็ก",
    "leaving the lungs": "ภาพใดพบมากในเลือดที่เพิ่งออกจากปอดของคนปกติ",
    "carried on the protein": "ภาพใดแสดงการขนส่งแก๊สโดยจับกับส่วนโปรตีน ไม่ใช่ธาตุเหล็ก",
    "nothing bound": "ภาพใดไม่มีแก๊สจับอยู่ทั้งที่ธาตุเหล็กและส่วนโปรตีน",
}


@question_type("biology.posn2560_q103", display_name={"th": "แก๊สที่จับกับฮีโมโกลบิน"},
               level=LEVEL, subject=SUBJECT, topic="ทรัพยากรและสิ่งแวดล้อม")
class HaemoglobinGases(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(HAEMOGLOBIN_PANELS), rng.choice(tuple(GAS_STEMS))
        return _panel(
            103, f"แบบจำลองฮีโมโกลบินสี่สภาวะ Fe คือธาตุเหล็กของฮีม {GAS_STEMS[case]}", spec,
            q103.solve(case=case, parts=spec.parts),
            "อ่านอะตอมของโมเลกุลแก๊สก่อน แล้วดูว่าโมเลกุลนั้นอยู่ที่ธาตุเหล็กหรือที่ขอบโปรตีน",
            "ทรัพยากรและสิ่งแวดล้อม",
            "แบบจำลองฮีโมโกลบินสี่ช่อง A ถึง D มีสี่หน่วยย่อย ต่างกันที่โมเลกุลแก๊สที่จับและตำแหน่งที่จับ")


SHIVER_STEMS = {
    "first": "หมายเลขใดทำหน้าที่เป็นลำดับแรก",
    "carries the signal in": "หมายเลขใดนำกระแสประสาทเข้าสู่ระบบประสาทส่วนกลาง",
    "sets the response": "หมายเลขใดเป็นศูนย์ควบคุมอุณหภูมิของร่างกาย",
    "makes the heat": "หมายเลขใดเป็นหน่วยปฏิบัติงานที่สร้างความร้อนจากการหดตัวถี่ ๆ",
}


@question_type("biology.posn2560_q104", display_name={"th": "เส้นทางการตอบสนองต่อความหนาว"},
               level=LEVEL, subject=SUBJECT, topic="การรักษาดุลยภาพของร่างกาย")
class ShiverPath(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SHIVER_PLATES), rng.choice(tuple(SHIVER_STEMS))
        return _numbered(
            104, f"แผนภาพแสดงการเกิดอาการสั่นเมื่ออากาศหนาว {SHIVER_STEMS[case]}", spec,
            q104.solve(case=case, parts=spec.parts), "picks",
            "ไล่จากหน่วยรับความรู้สึก เซลล์ประสาทรับความรู้สึก ศูนย์ควบคุม ไปจนถึงหน่วยปฏิบัติงาน",
            "การรักษาดุลยภาพของร่างกาย",
            "ภาพผิวหนังที่มีเกล็ดหิมะด้านบน เส้นประสาทไปยังไขสันหลังและสมอง แล้วลงมายังกล้ามเนื้อ มีเส้นชี้หมายเลข 1 ถึง 4")


BEHAVIOUR_STEMS = {
    "imprinting": "ภาพใดเป็น imprinting",
    "habituation": "ภาพใดเป็น habituation",
    "learns from harm": "ภาพใดเป็นการเรียนรู้ที่จะเลี่ยงสิ่งที่เคยให้ผลเสีย",
    "inborn": "ภาพใดเป็นพฤติกรรมที่มีมาแต่กำเนิด",
}


@question_type("biology.posn2560_q105", display_name={"th": "พฤติกรรมของสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="พฤติกรรมของสัตว์")
class AnimalBehaviour(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BEHAVIOUR_PANELS), rng.choice(tuple(BEHAVIOUR_STEMS))
        return _panel(
            105, f"ภาพลูกเป็ดเดินตามลูกบอลที่เห็นเป็นสิ่งแรกหลังฟัก นกเกาะหุ่นไล่กาที่ตั้งไว้นาน คางคกไม่กินผึ้งหลังเคยถูกต่อย และแมงมุมชักใยได้เองตั้งแต่ครั้งแรก {BEHAVIOUR_STEMS[case]}", spec,
            q105.solve(case=case, parts=spec.parts),
            "ถามว่าต้องอาศัยประสบการณ์หรือไม่ ถ้าต้องอาศัย ให้ดูว่าเกิดเฉพาะช่วงต้นของชีวิต เลิกตอบสนอง หรือเลี่ยงสิ่งเร้า",
            "พฤติกรรมของสัตว์",
            "ภาพสี่ช่อง A ถึง D เป็นลูกเป็ดกับลูกบอลสีแดง นกกับหุ่นไล่กา คางคกกับผึ้ง และแมงมุมบนใย")


PEA_STEMS = {
    "the factor was hidden": "หมายเลขใดแสดงว่าหน่วยควบคุมลักษณะด้อยไม่ได้หายไปในรุ่น F1",
    "two unlike factors": "หมายเลขใดมีหน่วยควบคุมลักษณะสีดอกสองแบบต่างกันแน่นอน",
    "pure dominant": "หมายเลขใดเป็นพันธุ์แท้ลักษณะเด่น",
    "pure recessive parent": "หมายเลขใดเป็นรุ่นพ่อแม่ที่ให้เซลล์สืบพันธุ์ได้เฉพาะแบบด้อย",
}


@question_type("biology.posn2560_q106", display_name={"th": "แนวคิดของเมนเดลจากการผสมถั่วลันเตา"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class PeaCross(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CROSS_PLATES), rng.choice(tuple(PEA_STEMS))
        return _numbered(
            106, f"แผนภาพการผสมถั่วลันเตาพันธุ์แท้ดอกสีม่วงกับดอกสีขาว แล้วให้รุ่น F1 ผสมตัวเอง {PEA_STEMS[case]}", spec,
            q106.solve(case=case, parts=spec.parts), "picks",
            "แต่ละต้นมีหน่วยควบคุมลักษณะเป็นคู่ และส่งให้ลูกเพียงหน่วยเดียว ลักษณะด้อยปรากฏเมื่อได้แบบด้อยทั้งคู่",
            "พันธุศาสตร์ของเมนเดล",
            "แผนภาพดอกถั่วสามรุ่น รุ่น P ม่วงกับขาว รุ่น F1 ม่วง และรุ่น F2 ม่วงสามขาวหนึ่ง มีเส้นชี้หมายเลข 1 ถึง 4")


POLLINATION_STEMS = {
    "stops selfing": "ภาพใดเป็นขั้นตอนที่ป้องกันไม่ให้ดอกผสมตัวเอง",
    "brings the father's genes": "ภาพใดเป็นขั้นตอนที่นำเรณูจากต้นพ่อมายังต้นแม่",
    "keeps strays out": "ภาพใดเป็นขั้นตอนที่ป้องกันเรณูจากต้นอื่นหลังผสมแล้ว",
    "holds the F1": "ภาพใดมีเมล็ดซึ่งเป็นรุ่นลูกของการผสมนี้",
}


@question_type("biology.posn2560_q107", display_name={"th": "วิธีผสมพันธุ์ถั่วลันเตาของเมนเดล"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class HandPollination(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(POLLINATION_PANELS), rng.choice(tuple(POLLINATION_STEMS))
        return _panel(
            107, f"ภาพขั้นตอนการผสมข้ามต้นของถั่วลันเตา ซึ่งตามธรรมชาติผสมตัวเอง {POLLINATION_STEMS[case]}", spec,
            q107.solve(case=case, parts=spec.parts),
            "คิดว่าแต่ละขั้นตอนทำอะไรกับเรณู ตัดออก เติมเข้า หรือกันไว้",
            "พันธุศาสตร์ของเมนเดล",
            "ภาพสี่ช่อง A ถึง D เป็นกรรไกรตัดอับเรณู พู่กันแตะเรณูที่ยอดเกสรเพศเมีย ถุงคลุมดอก และฝักที่มีเมล็ด")


SQUARE_STEMS = {
    "law 1, F1 by F1": "ภาพใดเป็น monohybrid cross ระหว่าง F1 ด้วยกัน ซึ่งใช้แสดงกฎข้อที่ 1",
    "one-gene testcross": "ภาพใดเป็น testcross ของลักษณะเดียว",
    "law 2, F1 by F1": "ภาพใดเป็น dihybrid cross ระหว่าง F1 ด้วยกัน ซึ่งใช้แสดงกฎข้อที่ 2",
    "two-gene testcross": "ภาพใดเป็น testcross ของสองลักษณะ",
}


@question_type("biology.posn2560_q108", display_name={"th": "การผสมกับกฎของเมนเดล"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class PunnettSquares(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SQUARE_PANELS), rng.choice(tuple(SQUARE_STEMS))
        return _panel(
            108, f"ตารางพันเนตต์ของถั่วลันเตา A คือเมล็ดสีเหลือง a คือสีเขียว B คือเมล็ดกลม b คือเมล็ดย่น {SQUARE_STEMS[case]}", spec,
            q108.solve(case=case, parts=spec.parts),
            "นับจำนวนยีนในเซลล์สืบพันธุ์ แล้วดูว่ามีพ่อหรือแม่ที่ให้เซลล์สืบพันธุ์แบบด้อยเพียงแบบเดียวหรือไม่",
            "พันธุศาสตร์ของเมนเดล",
            "ตารางพันเนตต์สี่ช่อง A ถึง D มีขนาด 2×2, 2×1, 4×4 และ 4×1 พร้อมภาพเมล็ดในแต่ละช่องตาราง")


TRAY_STEMS = {
    "F2 of one gene": "ภาพใดเป็นรุ่น F2 จากการผสมลักษณะเดียว ซึ่งอธิบายได้ด้วยกฎข้อที่ 1",
    "testcross of a hybrid": "ภาพใดเป็นลูกจาก testcross ของต้นที่เป็น heterozygous หนึ่งลักษณะ",
    "needs law 2": "ภาพใดเป็นรุ่น F2 ที่ต้องใช้กฎข้อที่ 2 อธิบาย",
    "all alike": "ภาพใดเป็นรุ่น F1 จากพ่อแม่พันธุ์แท้ที่มีลักษณะต่างกัน",
}


@question_type("biology.posn2560_q109", display_name={"th": "อัตราส่วนฟีโนไทป์กับกฎของเมนเดล"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class SeedTrays(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TRAY_PANELS), rng.choice(tuple(TRAY_STEMS))
        return _panel(
            109, f"เมล็ดถั่วลันเตาถาดละ 16 เมล็ด แสดงอัตราส่วนตามทฤษฎีของการผสมสี่แบบ สีเหลืองและเมล็ดกลมเป็นลักษณะเด่น {TRAY_STEMS[case]}", spec,
            q109.solve(case=case, parts=spec.parts),
            "นับเมล็ดแต่ละแบบแล้วทำเป็นอัตราส่วน จากนั้นดูว่ามีลักษณะต่างกันกี่ลักษณะ",
            "พันธุศาสตร์ของเมนเดล",
            "ถาดเมล็ดถั่วสี่ช่อง A ถึง D ถาดละ 16 เมล็ด มีสัดส่วนสีและรูปร่างของเมล็ดต่างกัน")


PEN_STEMS = {
    "law 2": "ภาพใดเปรียบได้กับกฎข้อที่ 2 คือยีนแต่ละคู่แยกกัน แล้วแต่ละกล่องได้หนึ่งหน่วยจากทุกคู่",
    "law 1 only": "ภาพใดเปรียบได้กับกฎข้อที่ 1 ของยีนเพียงคู่เดียว",
    "pairs did not part": "ภาพใดผิดกฎข้อที่ 1 เพราะแต่ละคู่ไม่แยกออกจากกัน",
    "unequal shares": "ภาพใดผิดหลักของเมนเดล เพราะสองกล่องได้จำนวนหน่วยไม่เท่ากัน",
}


@question_type("biology.posn2560_q110", display_name={"th": "แบบจำลองกฎของเมนเดล"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class PenBoxes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(PEN_PANELS), rng.choice(tuple(PEN_STEMS))
        return _panel(
            110, f"เปรียบกล่องสองใบเป็นเซลล์สืบพันธุ์ และเครื่องเขียนสีเดียวกันสองแท่งเป็นยีนหนึ่งคู่ {PEN_STEMS[case]}", spec,
            q110.solve(case=case, parts=spec.parts),
            "ดูทีละสีว่าสองแท่งของคู่เดียวกันแยกไปคนละกล่องหรือไม่ แล้วนับว่ามีกี่คู่",
            "พันธุศาสตร์ของเมนเดล",
            "ภาพสี่ช่อง A ถึง D แต่ละช่องมีกล่องสองใบใส่ปากกาแดง ปากกาน้ำเงิน หรือดินสอดำ")

# ---- wave 12 ----------------------------------------------------------------

POLLEN_STEMS = {
    "8 kinds": "ภาพใดสร้างเรณูที่มีจีโนไทป์ต่างกันได้ 8 แบบ",
    "4 kinds": "ภาพใดสร้างเรณูที่มีจีโนไทป์ต่างกันได้ 4 แบบ",
    "2 kinds": "ภาพใดสร้างเรณูที่มีจีโนไทป์ต่างกันได้ 2 แบบ",
    "1 kind": "ภาพใดสร้างเรณูที่มีจีโนไทป์ได้เพียงแบบเดียว",
}


@question_type("biology.posn2560_q111", display_name={"th": "จำนวนแบบของเรณู"},
               level=LEVEL, subject=SUBJECT, topic="พันธุศาสตร์ของเมนเดล")
class PollenKinds(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(POLLEN_PANELS), rng.choice(tuple(POLLEN_STEMS))
        return _panel(
            111, f"ภาพโครโมโซมคู่เหมือนในเซลล์ที่จะแบ่งไมโอซิสเพื่อสร้างเรณูของพืชสี่ต้น ยีนทั้งสามคู่แยกกันอย่างอิสระ {POLLEN_STEMS[case]}", spec,
            q111.solve(case=case, parts=spec.parts),
            "นับเฉพาะคู่ที่มีแอลลีลต่างกัน คู่เหล่านี้ให้ได้คู่ละ 2 แบบ แล้วนำมาคูณกัน",
            "พันธุศาสตร์ของเมนเดล",
            "ภาพเซลล์สี่ช่อง A ถึง D แต่ละเซลล์มีโครโมโซมสามคู่ที่เขียนแอลลีลของยีน A B และ C ไว้")


PLACE_STEMS = {
    "follows Mendel": "ยีนในโครงสร้างหมายเลขใดถ่ายทอดตามกฎของเมนเดล",
    "organelle for respiration": "หมายเลขใดเป็นออร์แกเนลล์สำหรับหายใจระดับเซลล์ที่มียีนของตนเอง ซึ่งกฎของเมนเดลอธิบายไม่ได้",
    "organelle for photosynthesis": "หมายเลขใดเป็นออร์แกเนลล์สำหรับสังเคราะห์ด้วยแสงที่มียีนของตนเอง ซึ่งกฎของเมนเดลอธิบายไม่ได้",
    "no meiosis at all": "หมายเลขใดเป็นสารพันธุกรรมของสิ่งมีชีวิตที่ไม่แบ่งเซลล์แบบไมโอซิส",
}


@question_type("biology.posn2560_q112", display_name={"th": "ขอบเขตของกฎของเมนเดล"},
               level=LEVEL, subject=SUBJECT, topic="ส่วนขยายของพันธุศาสตร์เมนเดล")
class GenePlaces(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GENE_PLACE_PLATES), rng.choice(tuple(PLACE_STEMS))
        return _numbered(
            112, f"ภาพตำแหน่งของสารพันธุกรรมในเซลล์พืชและแบคทีเรีย (ไม่ได้วาดตามมาตราส่วน) {PLACE_STEMS[case]}", spec,
            q112.solve(case=case, parts=spec.parts), "picks",
            "กฎของเมนเดลอาศัยโครโมโซมที่อยู่เป็นคู่และแยกจากกันในไมโอซิส",
            "ส่วนขยายของพันธุศาสตร์เมนเดล",
            "ภาพเซลล์พืชที่มีนิวเคลียส คลอโรพลาสต์ และไมโทคอนเดรีย ข้างเซลล์แบคทีเรียที่มีโครโมโซมรูปวง มีเส้นชี้หมายเลข 1 ถึง 4")


ALLELE_STEMS = {
    "multiple alleles": "ภาพใดแสดง multiple alleles",
    "two alleles": "ภาพใดมียีนควบคุมลักษณะหนึ่งตำแหน่ง และประชากรมีแอลลีลสองแบบ",
    "polygenes": "ภาพใดเป็นลักษณะที่ควบคุมด้วยยีนหลายตำแหน่ง",
    "no variation": "ภาพใดประชากรไม่มีความหลากหลายของแอลลีล",
}


@question_type("biology.posn2560_q113", display_name={"th": "มัลติเพิลแอลลีล"},
               level=LEVEL, subject=SUBJECT, topic="ส่วนขยายของพันธุศาสตร์เมนเดล")
class BeetleAlleles(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ALLELE_PANELS), rng.choice(tuple(ALLELE_STEMS))
        return _panel(
            113, f"ตัวอย่างด้วงจากประชากรสี่กลุ่ม แถบบนโครโมโซมคือแอลลีลของยีนที่ควบคุมสี {ALLELE_STEMS[case]}", spec,
            q113.solve(case=case, parts=spec.parts),
            "ดูว่าแต่ละตัวมีโครโมโซมที่เกี่ยวข้องกี่คู่ แล้วนับแอลลีลที่ต่างกันจากทุกตัวในประชากร",
            "ส่วนขยายของพันธุศาสตร์เมนเดล",
            "ภาพด้วงสี่ช่อง A ถึง D ช่องละสี่ตัว ข้างตัวมีโครโมโซมคู่เหมือนที่มีแถบแอลลีลเป็นตัวเลขหรือตัวอักษร")


DOMINANCE_STEMS = {
    "incomplete dominance": "ภาพใดเป็น incomplete dominance",
    "codominance": "ภาพใดเป็น codominance",
    "red is dominant": "ภาพใดแอลลีลของดอกสีแดงข่มแอลลีลของดอกสีขาวอย่างสมบูรณ์",
    "white is dominant": "ภาพใดแอลลีลของดอกสีขาวข่มแอลลีลของดอกสีแดงอย่างสมบูรณ์",
}


@question_type("biology.posn2560_q114", display_name={"th": "ความสัมพันธ์ระหว่างแอลลีล"},
               level=LEVEL, subject=SUBJECT, topic="ส่วนขยายของพันธุศาสตร์เมนเดล")
class FlowerDominance(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DOMINANCE_PANELS), rng.choice(tuple(DOMINANCE_STEMS))
        return _panel(
            114, f"ภาพการผสมพืชพันธุ์แท้ดอกสีแดงกับดอกสีขาวสี่ชนิด และลูกรุ่น F1 {DOMINANCE_STEMS[case]}", spec,
            q114.solve(case=case, parts=spec.parts),
            "เทียบดอกรุ่น F1 กับพ่อแม่ว่าเหมือนฝ่ายเดียว อยู่กึ่งกลาง หรือเห็นทั้งสองแบบ",
            "ส่วนขยายของพันธุศาสตร์เมนเดล",
            "ภาพการผสมสี่ช่อง A ถึง D รุ่น P เป็นดอกแดงกับดอกขาว รุ่น F1 เป็นดอกแดง ชมพู ขาวมีปื้นแดง หรือขาว")


BLOOD_STEMS = {
    "both alleles show": "ภาพใดเป็นหมู่เลือดที่แอลลีลทั้งสองแสดงออกร่วมกัน",
    "homozygous recessive": "ภาพใดเป็นหมู่เลือดของคนที่มีจีโนไทป์ ii",
    "only anti-B": "ภาพใดเป็นหมู่เลือดที่พลาสมามีเฉพาะแอนติบอดี B",
    "only anti-A": "ภาพใดเป็นหมู่เลือดที่พลาสมามีเฉพาะแอนติบอดี A",
}


@question_type("biology.posn2560_q115", display_name={"th": "หมู่เลือด ABO"},
               level=LEVEL, subject=SUBJECT, topic="ส่วนขยายของพันธุศาสตร์เมนเดล")
class BloodGroups(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BLOOD_PANELS), rng.choice(tuple(BLOOD_STEMS))
        return _panel(
            115, f"แบบจำลองเซลล์เม็ดเลือดแดงของคนสี่คน สามเหลี่ยมคือแอนติเจน A วงกลมเล็กคือแอนติเจน B {BLOOD_STEMS[case]}", spec,
            q115.solve(case=case, parts=spec.parts),
            "แอลลีล IA และ IB สร้างแอนติเจนของตนเอง ส่วน i ไม่สร้าง และพลาสมาไม่มีแอนติบอดีต่อแอนติเจนของตนเอง",
            "ส่วนขยายของพันธุศาสตร์เมนเดล",
            "ภาพเซลล์เม็ดเลือดแดงสี่ช่อง A ถึง D ผิวเซลล์มีรูปสามเหลี่ยม วงกลมเล็ก ทั้งสองแบบ หรือไม่มี")


CEMENT_STEMS = {
    "firmly cemented": "ภาพใดเป็นหินตะกอนที่มีวัตถุประสานเต็มช่องว่างระหว่างเม็ดตะกอน",
    "cement starting": "ภาพใดวัตถุประสานเริ่มตกผลึกรอบเม็ดตะกอน แต่ยังมีช่องว่างที่มีน้ำ",
    "pressed only": "ภาพใดเม็ดตะกอนถูกบีบอัดจนชิดกันแล้ว แต่ยังไม่มีวัตถุประสาน",
    "not yet buried": "ภาพใดเม็ดตะกอนยังไม่ถูกบีบอัด",
}


@question_type("biology.posn2560_q116", display_name={"th": "การเกิดหินตะกอน"},
               level=LEVEL, subject=SUBJECT, topic="หินตะกอนและซากดึกดำบรรพ์")
class RockCement(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ROCK_PANELS), rng.choice(tuple(CEMENT_STEMS))
        return _panel(
            116, f"ภาพขยายของตะกอนสี่ระยะก่อนกลายเป็นหิน สีฟ้าคือน้ำ ผลึกสีขาวอมม่วงคือวัตถุประสาน เช่น CaCO3 หรือ SiO2 {CEMENT_STEMS[case]}", spec,
            q116.solve(case=case, parts=spec.parts),
            "ดูว่าเม็ดตะกอนชิดกันหรือไม่ แล้วดูว่าในช่องว่างเป็นน้ำหรือผลึก",
            "หินตะกอนและซากดึกดำบรรพ์",
            "ภาพขยายวงกลมสี่ช่อง A ถึง D แสดงเม็ดตะกอนที่ห่างหรือชิดกัน โดยมีน้ำหรือผลึกอยู่ระหว่างเม็ด")


CHANGE_STEMS = {
    "stretch lost": "ภาพใดเป็น deletion",
    "stretch repeated": "ภาพใดเป็น duplication",
    "stretch turned round": "ภาพใดเป็น inversion",
    "swapped with another": "ภาพใดเป็น translocation",
}


@question_type("biology.posn2560_q117", display_name={"th": "มิวเทชันระดับโครโมโซม"},
               level=LEVEL, subject=SUBJECT, topic="มิวเทชัน")
class ChromosomeChanges(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CHROMOSOME_PANELS), rng.choice(tuple(CHANGE_STEMS))
        return _panel(
            117, f"ภาพโครโมโซมก่อนและหลังเกิดมิวเทชัน ตัวอักษรแทนช่วงของยีน {CHANGE_STEMS[case]}", spec,
            q117.solve(case=case, parts=spec.parts),
            "เทียบตัวอักษรก่อนและหลัง ว่าหายไป ซ้ำ เรียงกลับ หรือย้ายไปโครโมโซมอื่น",
            "มิวเทชัน",
            "ภาพโครโมโซมสี่ช่อง A ถึง D แบ่งเป็นช่วงสีที่มีตัวอักษร ด้านบนก่อนเปลี่ยนและด้านล่างหลังเปลี่ยน")


EVIDENCE_STEMS = {
    "analogous": "ภาพใดเป็นโครงสร้างอะนาโลกัส",
    "homologous": "ภาพใดเป็นโครงสร้างฮอโมโลกัส",
    "embryology": "ภาพใดเป็นหลักฐานจากวิทยาเอ็มบริโอ",
    "radiometric dating": "ภาพใดใช้ประมาณอายุของซากดึกดำบรรพ์",
}


@question_type("biology.posn2560_q118", display_name={"th": "หลักฐานทางวิวัฒนาการ"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการ")
class EvolutionEvidence(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(EVIDENCE_PANELS), rng.choice(tuple(EVIDENCE_STEMS))
        return _panel(
            118, f"ภาพปีกนกกับปีกแมลง กระดูกแขนคนกับครีบวาฬ (สีเดียวกันคือกระดูกชิ้นที่ตรงกัน) เอ็มบริโอของปลากับไก่ และกราฟการสลายของไอโซโทปกัมมันตรังสี {EVIDENCE_STEMS[case]}", spec,
            q118.solve(case=case, parts=spec.parts),
            "โครงสร้างที่ทำหน้าที่เหมือนกันอาจมีที่มาต่างกัน ส่วนโครงสร้างที่มีแบบแผนเดียวกันอาจทำหน้าที่ต่างกัน",
            "วิวัฒนาการ",
            "ภาพสี่ช่อง A ถึง D เป็นปีกสองแบบ กระดูกรยางค์หน้าสองแบบ เอ็มบริโอสองตัว และกราฟเส้นโค้งลดลง")


BILL_STEMS = {
    "cracks seeds": "ภาพใดมีจะงอยปากเหมาะกับการกะเทาะเมล็ดพืชแข็ง",
    "picks insects": "ภาพใดมีจะงอยปากเหมาะกับการจิกแมลงตัวเล็กตามใบไม้",
    "reaches nectar": "ภาพใดมีจะงอยปากเหมาะกับการดูดน้ำต้อยในดอกไม้รูปหลอดยาว",
    "tears meat": "ภาพใดมีจะงอยปากเหมาะกับการฉีกเนื้อ",
}


@question_type("biology.posn2560_q119", display_name={"th": "จะงอยปากกับอาหารของนก"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการ")
class BirdBills(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(BILL_PANELS), rng.choice(tuple(BILL_STEMS))
        return _panel(
            119, f"ภาพนกสี่ชนิดที่มีจะงอยปากต่างกันจากการคัดเลือกโดยธรรมชาติ {BILL_STEMS[case]}", spec,
            q119.solve(case=case, parts=spec.parts),
            "ดูความหนาที่โคน ความยาว และรูปร่างของปลายจะงอยปาก",
            "วิวัฒนาการ",
            "ภาพครึ่งตัวของนกสี่ช่อง A ถึง D มีจะงอยปากหนารูปกรวย เล็กแหลม ยาวโค้ง หรือปลายงุ้ม")


DRIFT_STEMS = {
    "R fixed": "ภาพใดความถี่ของแอลลีลเปลี่ยนต่อไม่ได้แล้ว เพราะประชากรเหลือเพียงแอลลีล R",
    "R lost": "ภาพใดแอลลีล R หายไปจากประชากร",
    "still drifting": "ภาพใดเป็นประชากรขนาดเล็กที่ความถี่ของแอลลีลยังเปลี่ยนต่อไปได้ในรุ่นที่ 30",
    "large and steady": "ภาพใดเป็นประชากรขนาดใหญ่ที่ความถี่ของแอลลีลแทบไม่เปลี่ยน",
}


@question_type("biology.posn2560_q120", display_name={"th": "การเปลี่ยนความถี่ยีนอย่างไม่เจาะจง"},
               level=LEVEL, subject=SUBJECT, topic="วิวัฒนาการ")
class AlleleDrift(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(DRIFT_PANELS), rng.choice(tuple(DRIFT_STEMS))
        return _panel(
            120, f"ผลการจำลองความถี่ของแอลลีลใน 30 รุ่นของประชากรสี่กลุ่ม ทุกกลุ่มเริ่มจาก R = 0.6 และ r = 0.4 โดยไม่มีการคัดเลือก มิวเทชัน หรือการอพยพ {DRIFT_STEMS[case]}", spec,
            q120.solve(case=case, parts=spec.parts),
            "ความถี่เปลี่ยนโดยบังเอิญได้ตราบเท่าที่ยังมีทั้งสองแอลลีล และยิ่งประชากรเล็กยิ่งแกว่งมาก",
            "วิวัฒนาการ",
            "กราฟสี่ช่อง A ถึง D เส้นแดงคือความถี่ของ R เส้นน้ำเงินคือความถี่ของ r ตั้งแต่รุ่นที่ 0 ถึง 30")

# ---- wave 13 ----------------------------------------------------------------

ROUTE_STEMS = {
    "neurotransmitter": "ภาพใดเป็นการทำงานของ neurotransmitter",
    "neurohormone": "ภาพใดเป็นการทำงานของ neurohormone",
    "endocrine hormone": "ภาพใดเป็นฮอร์โมนจากต่อมไร้ท่อที่ไม่ได้สร้างจากเซลล์ประสาท",
    "local signal": "ภาพใดเป็นสารที่ออกฤทธิ์ต่อเซลล์ข้างเคียงโดยแพร่ผ่านของเหลวระหว่างเซลล์",
}


@question_type("biology.posn2560_q121", display_name={"th": "เส้นทางของสารสื่อระหว่างเซลล์"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class SignalRoutes(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(ROUTE_PANELS), rng.choice(tuple(ROUTE_STEMS))
        return _panel(
            121, f"ภาพการส่งสารเคมี (จุดสีม่วง) จากเซลล์ผู้สร้างไปยังเซลล์เป้าหมายสีฟ้า {ROUTE_STEMS[case]}", spec,
            q121.solve(case=case, parts=spec.parts),
            "ดูว่าเซลล์ผู้สร้างเป็นเซลล์ประสาทหรือไม่ แล้วดูว่าสารผ่านหลอดเลือดหรือไม่",
            "ระบบต่อมไร้ท่อ",
            "ภาพสี่ช่อง A ถึง D แสดงเซลล์ประสาทหรือเซลล์ต่อมปล่อยสารไปยังเซลล์เป้าหมาย โดยมีหรือไม่มีหลอดเลือด")


TARGET_STEMS = {
    "not a gland": "หมายเลขใดเป็นเป้าหมายที่ไม่ใช่ต่อมไร้ท่อ",
    "TSH": "หมายเลขใดเป็นเป้าหมายของ TSH",
    "ACTH": "หมายเลขใดเป็นเป้าหมายของ ACTH",
    "FSH": "หมายเลขใดเป็นเป้าหมายของ FSH",
}


@question_type("biology.posn2560_q122", display_name={"th": "อวัยวะเป้าหมายของฮอร์โมนจากต่อมใต้สมอง"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class PituitaryTargets(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(TARGET_PLATES), rng.choice(tuple(TARGET_STEMS))
        return _numbered(
            122, f"แผนภาพเป้าหมายของฮอร์โมนจากต่อมใต้สมอง {TARGET_STEMS[case]}", spec,
            q122.solve(case=case, parts=spec.parts), "picks",
            "นึกว่าเป้าหมายแต่ละแห่งหลั่งฮอร์โมนของตนเองต่อหรือไม่ และชื่อฮอร์โมนบอกต่อมเป้าหมาย",
            "ระบบต่อมไร้ท่อ",
            "ภาพสมองและต่อมใต้สมอง มีลูกศรไปยังต่อมไทรอยด์ ต่อมหมวกไตบนไต รังไข่ และผิวหนังที่มีเซลล์สร้างเม็ดสี มีเส้นชี้หมายเลข 1 ถึง 4")


GLAND_STEMS = {
    "weak and swollen": "ถ้าตัดต่อมหมายเลขใดออก ร่างกายจะอ่อนเพลียและบวมทั้งตัวเพราะเมแทบอลิซึมลดลง",
    "calcium falls": "ถ้าตัดต่อมหมายเลขใดออก แคลเซียมในเลือดจะลดลงมาก",
    "salt is lost": "ถ้าตัดต่อมหมายเลขใดออก ร่างกายจะเสียโซเดียมทางปัสสาวะมาก",
    "sugar rises": "ถ้าตัดต่อมหมายเลขใดออก น้ำตาลในเลือดจะสูงมาก",
}


@question_type("biology.posn2560_q123", display_name={"th": "ต่อมไร้ท่อและผลของการขาดฮอร์โมน"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class BodyGlands(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(GLAND_PLATES), rng.choice(tuple(GLAND_STEMS))
        return _numbered(
            123, f"ภาพตำแหน่งของต่อมไร้ท่อในร่างกาย (จุดสีเหลืองวาดให้เห็นจากด้านหน้า แม้อยู่ด้านหลังของต่อมที่คอ) {GLAND_STEMS[case]}", spec,
            q123.solve(case=case, parts=spec.parts), "picks",
            "ระบุชื่อต่อมจากตำแหน่ง แล้วนึกถึงฮอร์โมนหลักของต่อมนั้น",
            "ระบบต่อมไร้ท่อ",
            "ภาพศีรษะและลำตัว มีต่อมที่คอ จุดเล็กสี่จุดบนต่อมนั้น ต่อมเหนือไต และตับอ่อน มีเส้นชี้หมายเลข 1 ถึง 4")


CORTISOL_STEMS = {
    "Cushing, adrenal": "ภาพใดเป็น Cushing's syndrome ที่เกิดจากเนื้องอกของต่อมหมวกไตส่วนนอก",
    "Cushing, pituitary": "ภาพใดเป็น Cushing's syndrome ที่เกิดจากเนื้องอกของต่อมใต้สมอง",
    "adrenal failure": "ภาพใดเป็นภาวะที่ต่อมหมวกไตส่วนนอกเสื่อม",
    "healthy": "ภาพใดเป็นคนปกติ",
}


@question_type("biology.posn2560_q124", display_name={"th": "การควบคุมคอร์ติซอลแบบย้อนกลับ"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class CortisolLevels(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CORTISOL_PANELS), rng.choice(tuple(CORTISOL_STEMS))
        return _panel(
            124, f"กราฟแท่งแสดงระดับ ACTH จากต่อมใต้สมองและคอร์ติซอล (glucocorticoid) จากต่อมหมวกไตส่วนนอก แถบสีเขียวคือระดับปกติ {CORTISOL_STEMS[case]}", spec,
            q124.solve(case=case, parts=spec.parts),
            "คอร์ติซอลที่สูงยับยั้งการหลั่ง ACTH ดังนั้น ACTH จะต่ำถ้าต้นเหตุอยู่ที่ต่อมหมวกไต",
            "ระบบต่อมไร้ท่อ",
            "กราฟแท่งสี่ช่อง A ถึง D เทียบระดับ ACTH และคอร์ติซอลกับระดับปกติ")


REMOVAL_STEMS = {
    "PTH": "ภาพใดอธิบายอาการเกร็งและชักกระตุกจากการขาด PTH",
    "insulin": "ภาพใดเป็นผลจากการขาดอินซูลิน",
    "aldosterone": "ภาพใดเป็นผลจากการขาดแอลโดสเตอโรน",
    "thyroxine": "ภาพใดเป็นผลจากการตัดต่อมไทรอยด์ โดยเหลือต่อมพาราไทรอยด์ไว้",
}


@question_type("biology.posn2560_q125", display_name={"th": "ผลของการตัดต่อมไร้ท่อต่อเลือด"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class GlandRemoval(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(REMOVAL_PANELS), rng.choice(tuple(REMOVAL_STEMS))
        return _panel(
            125, f"กราฟแสดงสารในเลือดหลังตัดต่อมไร้ท่อที่ต่างกันสี่ต่อม แถบสีเขียวคือช่วงปกติ (ค่าสมมติโดยประมาณ) {REMOVAL_STEMS[case]}", spec,
            q125.solve(case=case, parts=spec.parts),
            "จับคู่ฮอร์โมนกับสารในเลือดที่ฮอร์โมนนั้นควบคุม",
            "ระบบต่อมไร้ท่อ",
            "กราฟเส้นสี่ช่อง A ถึง D ของแคลเซียม กลูโคส โซเดียม และ T4 ในเลือดหลังตัดต่อม")


HEIGHT_STEMS = {
    "dwarfism": "เส้นหมายเลขใดเป็นเด็กที่ขาด STH ตั้งแต่เล็ก",
    "gigantism": "เส้นหมายเลขใดเป็นเด็กที่มี STH มากเกินไป",
    "early puberty": "เส้นหมายเลขใดเป็นเด็กที่เข้าสู่วัยหนุ่มสาวเร็วกว่าปกติ",
    "normal": "เส้นหมายเลขใดเป็นการเจริญเติบโตปกติ",
}


@question_type("biology.posn2560_q126", display_name={"th": "ฮอร์โมนการเจริญเติบโตกับความสูง"},
               level=LEVEL, subject=SUBJECT, topic="ระบบต่อมไร้ท่อ")
class HeightCurves(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(HEIGHT_GRAPHS), rng.choice(tuple(HEIGHT_STEMS))
        return _numbered(
            126, f"กราฟความสูงของคนสี่คนตั้งแต่แรกเกิดถึงอายุ 20 ปี (ค่าสมมติโดยประมาณ) หนึ่งคนปกติ สูง 175 เซนติเมตรเมื่อโตเต็มที่ {HEIGHT_STEMS[case]}", spec,
            q126.solve(case=case, parts=spec.parts), "picks",
            "เทียบความสูงกับคนปกติทั้งตอนอายุ 8 ปีและเมื่อโตเต็มที่ ฮอร์โมนเพศทำให้แผ่นกระดูกอ่อนปิดเร็ว",
            "ระบบต่อมไร้ท่อ",
            "กราฟเส้นความสูงตามอายุสี่เส้น มีหมายเลข 1 ถึง 4 ที่ปลายเส้น")


MUSCLE_STEMS = {
    "stores calcium": "หมายเลขใดเก็บและปล่อยแคลเซียมไอออนที่นำไปสู่การหดตัว",
    "releases the transmitter": "หมายเลขใดปล่อยสารสื่อประสาท",
    "carries the impulse in": "หมายเลขใดนำกระแสประสาทจากผิวเซลล์ลงไปด้านใน",
    "calcium binds here": "หมายเลขใดมีโปรตีนที่แคลเซียมไอออนไปจับ",
}


@question_type("biology.posn2560_q127", display_name={"th": "จากกระแสประสาทถึงการหดตัวของกล้ามเนื้อ"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสิ่งมีชีวิต")
class MuscleSignal(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MUSCLE_PLATES), rng.choice(tuple(MUSCLE_STEMS))
        return _numbered(
            127, f"ภาพตัดของเซลล์กล้ามเนื้อลายกับปลายเซลล์ประสาท จุดสีส้มคือแคลเซียมไอออน {MUSCLE_STEMS[case]}", spec,
            q127.solve(case=case, parts=spec.parts), "picks",
            "ไล่ตามลำดับ สารสื่อประสาท กระแสไฟฟ้าที่เยื่อหุ้มเซลล์ แคลเซียมไอออน แล้วจึงเส้นใยโปรตีน",
            "การเคลื่อนที่ของสิ่งมีชีวิต",
            "ภาพปลายประสาทเหนือเซลล์กล้ามเนื้อ เยื่อหุ้มที่เว้าลงเป็นท่อ ถุงร่างแหสีเขียว และเส้นใยบางกับเส้นใยหนา มีเส้นชี้หมายเลข 1 ถึง 4")


CILIUM_STEMS = {
    "dynein": "หมายเลขใดคือ dynein ซึ่งใช้ ATP ทำให้ซิเลียโบกพัด",
    "doublets": "หมายเลขใดคือไมโครทิวบูลคู่ที่เรียงเป็นวงรอบนอก 9 ชุด",
    "central pair": "หมายเลขใดคือไมโครทิวบูลคู่กลาง",
    "membrane": "หมายเลขใดคือเยื่อหุ้มที่ต่อเนื่องกับเยื่อหุ้มเซลล์",
}


@question_type("biology.posn2560_q128", display_name={"th": "โครงสร้างของซิเลีย"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสิ่งมีชีวิต")
class CiliumSection(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(CILIUM_PLATES), rng.choice(tuple(CILIUM_STEMS))
        return _numbered(
            128, f"ภาพตัดขวางของซิเลียแบบ 9 + 2 ซึ่งพบในพารามีเซียม {CILIUM_STEMS[case]}", spec,
            q128.solve(case=case, parts=spec.parts), "picks",
            "หาไมโครทิวบูลก่อน แล้วดูแขนสั้น ๆ ที่ยื่นจากชุดหนึ่งไปหาชุดถัดไป",
            "การเคลื่อนที่ของสิ่งมีชีวิต",
            "ภาพวงกลมที่มีวงไมโครทิวบูลสีน้ำเงินเก้าชุดล้อมรอบคู่กลางสีเขียว มีแขนสีแดงและเยื่อหุ้มสีม่วง มีเส้นชี้หมายเลข 1 ถึง 4")


MOVER_STEMS = {
    "fast both ways": "สัตว์ในภาพใดเคลื่อนที่ไปข้างหน้าและถอยหลังได้อย่างรวดเร็ว",
    "ring and long muscles": "สัตว์ในภาพใดเคลื่อนที่โดยกล้ามเนื้อวงกับกล้ามเนื้อตามยาวทำงานตรงข้ามกันและใช้เดือยยึดดิน",
    "pulsing bell": "สัตว์ในภาพใดเคลื่อนที่ช้า ๆ โดยการหดตัวเป็นจังหวะของขอบร่ม",
    "side muscles in turn": "สัตว์ในภาพใดเคลื่อนที่โดยกล้ามเนื้อสองข้างลำตัวหดตัวสลับกันจนหางโบกไปมา",
}


@question_type("biology.posn2560_q129", display_name={"th": "การเคลื่อนที่ของสัตว์"},
               level=LEVEL, subject=SUBJECT, topic="การเคลื่อนที่ของสิ่งมีชีวิต")
class AnimalMovement(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(MOVER_PANELS), rng.choice(tuple(MOVER_STEMS))
        return _panel(
            129, f"ภาพสัตว์สี่ชนิดที่มีวิธีเคลื่อนที่ต่างกัน {MOVER_STEMS[case]}", spec,
            q129.solve(case=case, parts=spec.parts),
            "ดูว่าแรงผลักมาจากน้ำที่พ่นออก จากหาง หรือจากกล้ามเนื้อที่บีบลำตัวเป็นช่วง",
            "การเคลื่อนที่ของสิ่งมีชีวิต",
            "ภาพสี่ช่อง A ถึง D เป็นหมึก ไส้เดือนดิน แมงกะพรุน และฉลาม")


SCENT_STEMS = {
    "not a pheromone": "กลิ่นหรือสารในภาพใดไม่ใช่ฟีโรโมน",
    "trail": "ภาพใดเป็นฟีโรโมนที่ใช้บอกเส้นทาง",
    "mate": "ภาพใดเป็นฟีโรโมนที่ใช้ดึงดูดเพศตรงข้าม",
    "taken in as food": "ภาพใดเป็นฟีโรโมนที่ผู้รับได้รับโดยการกินและสัมผัส",
}


@question_type("biology.posn2560_q130", display_name={"th": "ฟีโรโมน"},
               level=LEVEL, subject=SUBJECT, topic="พฤติกรรมของสัตว์")
class ScentSignals(_Base):
    def build(self, rng, **params):
        spec, case = rng.choice(SCENT_PANELS), rng.choice(tuple(SCENT_STEMS))
        return _panel(
            130, f"ภาพสัตว์ที่ตอบสนองต่อสารเคมี ได้แก่ มดเดินตามกัน ผีเสื้อกลางคืนเพศผู้บินหาเพศเมีย ผึ้งงานเลียสารจากนางพญา และผึ้งบินไปหาดอกไม้ {SCENT_STEMS[case]}", spec,
            q130.solve(case=case, parts=spec.parts),
            "ฟีโรโมนมีผลต่อสัตว์ชนิดเดียวกับผู้สร้าง ดูว่าผู้สร้างกับผู้รับเป็นชนิดเดียวกันหรือไม่",
            "พฤติกรรมของสัตว์",
            "ภาพสี่ช่อง A ถึง D เป็นมดบนทางเดิน ผีเสื้อกลางคืนสองตัว นางพญาผึ้งกับผึ้งงานบนรวง และผึ้งกับดอกไม้")
