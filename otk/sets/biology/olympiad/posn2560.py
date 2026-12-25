"""Generators for reviewed POSN camp-selection biology questions (2560)."""

from fractions import Fraction

from otk.core.content import image, text
from otk.core.distractors import fixed
from otk.core.mistakes import named
from otk.core.question import GeneratedQuestion
from otk.core.registry import QuestionType, question_type
from otk.sets._support.cell_diagrams import (
    ANIMAL_CELLS, ATP_ORGANELLES, COMPARTMENTS, LINKAGE_PAIRS, MEIOSIS_PANELS, OSMOSIS_GRAPHS,
    PLANT_CELLS,
)
from otk.sheets.posn2560_biology import q01, q02, q04, q05, q07, q12, q15, q16, q17, q20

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
