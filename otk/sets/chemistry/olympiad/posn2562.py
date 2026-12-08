"""Generators for reviewed POSN camp-selection chemistry questions (2562)."""

from math import floor, log10

from otk.core.content import text
from otk.core.distractors import fixed
from otk.core.mistakes import named
from otk.core.question import GeneratedQuestion
from otk.core.registry import QuestionType, question_type
from otk.sheets.posn2562_chemistry import (
    q01, q02, q03, q04, q05, q06, q07, q08, q09, q10, q11, q12,
    q13, q14, q15, q16, q17, q18, q19, q20, q21, q22, q23, q24,
    q25, q26, q27, q28, q29, q30, q31, q32, q33, q34, q35, q36,
    q37, q38, q39, q40, q41, q42, q43, q44, q45, q46, q47, q48,
    q49, q50, q51, q52, q53, q54, q55, q56, q57, q58, q59, q60,
    q61, q62, q63, q64, q65, q66, q67, q68, q69, q70, q71, q72,
    q73, q74, q75,
)

LEVEL = {"th": "โอลิมปิก (สอวน.)"}
SHEET_ID = "posn2562_chemistry"
SHEET = "สอวน. ค่าย 1 เคมี (2562)"


def _question(number, stem, choices, answer, topic, hint, mistakes):
    assert len(choices) == 4 and len(set(choices)) == 4
    assert len(mistakes) == 4
    return GeneratedQuestion(
        stem=[text(stem)], correct=[text(choices[answer])],
        distractors=fixed(*(
            [text(named(f"chem.posn2562_q{number:02d}_{mistakes[i]}", choice))]
            for i, choice in enumerate(choices) if i != answer
        )),
        topic=topic, hint=[text(hint)],
    )


class _Base(QuestionType):
    sheet_id = SHEET_ID
    sheet = SHEET


@question_type("chem.posn2562_q01", display_name={"th": "เปรียบเทียบอนุภาคในไอออน"},
               level=LEVEL, subject="เคมี", topic="ไอโซโทปและไอออน")
class ParticleCounts(_Base):
    def build(self, rng, **params):
        v = rng.choice((q01.PARAMS, *q01.VARIANTS))
        choices = ("จำนวนนิวตรอนต่างกัน 4", "ไอออนแรกมีโปรตอนมากกว่า",
                   "อะตอมที่สองมีอิเล็กตรอนมากกว่าไอออนแรก 8",
                   "โปรตอน นิวตรอน และอิเล็กตรอนเท่ากันทั้งหมด")
        return _question(1, f"ไอออน X ประจุ +{v['charge']} มีเลขมวล {v['a']} "
                         f"เลขอะตอม {v['z']}; อะตอม Y มีเลขมวล {v['b']} "
                         f"เลขอะตอม {v['other_z']} ข้อความใดถูกต้อง",
                         choices, q01.solve(**v), "ไอโซโทปและไอออน",
                         "โปรตอน = Z, นิวตรอน = A−Z, อิเล็กตรอน = Z−ประจุ",
                         ("miscounted_neutrons", "reversed_protons", "correct",
                          "ignored_charge"))


@question_type("chem.posn2562_q02", display_name={"th": "เปรียบเทียบพลังงานโฟตอน"},
               level=LEVEL, subject="เคมี", topic="พลังงานและความยาวคลื่นของโฟตอน")
class PhotonEnergy(_Base):
    def build(self, rng, **params):
        v = rng.choice((q02.PARAMS, *q02.VARIANTS))
        choices = (f"ความถี่ {v['frequency']:.1e} Hz",
                   f"พลังงาน {v['energy']:.1e} J",
                   f"ความยาวคลื่น {v['long_nm']} nm",
                   f"ความยาวคลื่น {v['short_nm']} nm")
        return _question(2, "โฟตอนข้อใดมีพลังงานมากที่สุด", choices,
                         q02.solve(**v), "พลังงานและความยาวคลื่นของโฟตอน",
                         "แปลงทุกตัวเลือกเป็นพลังงานด้วย E = hν = hc/λ",
                         ("equated_frequency_with_energy", "ignored_units",
                          "chose_longer_wavelength", "correct"))


@question_type("chem.posn2562_q03", display_name={"th": "ความยาวคลื่นของการเปลี่ยนระดับ"},
               level=LEVEL, subject="เคมี", topic="ระดับพลังงานอิเล็กตรอน")
class AdjacentTransition(_Base):
    def build(self, rng, **params):
        v = rng.choice((q03.PARAMS, *q03.VARIANTS))
        n, wave = v['lower'], v['wavelength_nm']
        choices = (f"สั้นกว่า {wave} nm", f"ยาวกว่า {wave} nm",
                   f"เท่ากับ {wave} nm", f"เท่ากับ {wave} nm แต่เพิ่มจำนวนโฟตอน")
        return _question(3, f"อะตอมแบบไฮโดรเจนใช้แสง {wave} nm "
                         f"กระตุ้นจาก n={n} ไป n={n+1} หากกระตุ้นจาก "
                         f"n={n-1} ไป n={n} ต้องใช้ความยาวคลื่นแบบใด",
                         choices, q03.solve(**v), "ระดับพลังงานอิเล็กตรอน",
                         "ช่วงพลังงานของระดับต่ำกว่ากว้างกว่า; E = hc/λ",
                         ("correct", "reversed_level_gap", "equal_gap",
                          "confused_photon_count_with_energy"))


@question_type("chem.posn2562_q04", display_name={"th": "ลำดับพลังงานออร์บิทัล"},
               level=LEVEL, subject="เคมี", topic="ออร์บิทัลและการจัดอิเล็กตรอน")
class OrbitalEnergy(_Base):
    def build(self, rng, **params):
        v = rng.choice((q04.PARAMS, *q04.VARIANTS))
        choices = ("H: 2p มีพลังงานสูงกว่า 2s",
                   f"Z={v['multielectron_z']}: 3p มีพลังงานสูงกว่า 3s",
                   f"Z={v['metal_z']}: 3d มีพลังงานสูงกว่า 4p",
                   f"Z={v['halogen_z']}: 3d มีพลังงานสูงกว่า 4p")
        return _question(4, "ข้อความใดถูกต้องเกี่ยวกับพลังงานออร์บิทัล",
                         choices, q04.solve(**v), "ออร์บิทัลและการจัดอิเล็กตรอน",
                         "H มีออร์บิทัล n เดียวกันเสมอพลังงาน; หลายอิเล็กตรอน 3s < 3p",
                         ("ignored_hydrogen_degeneracy", "correct",
                          "reversed_3d_4p_metal", "reversed_3d_4p_halogen"))


@question_type("chem.posn2562_q05", display_name={"th": "การจัดอิเล็กตรอนของโลหะแทรนซิชัน"},
               level=LEVEL, subject="เคมี", topic="ออร์บิทัลและการจัดอิเล็กตรอน")
class TransitionConfiguration(_Base):
    def build(self, rng, **params):
        v = rng.choice((q05.PARAMS, *q05.VARIANTS))
        z = v['z']
        choices = (f"Z={z} อยู่หมู่เดียวกับ Z={v['comparison_z']}",
                   f"อะตอม Z={z} มีอิเล็กตรอน 3d จำนวน {z-20} ตัว",
                   f"อะตอม Z={z} มีอิเล็กตรอนเฉพาะระดับ n≤3",
                   "เมื่อเป็นไอออน 2+ จำนวนอิเล็กตรอน 3d ลดลง")
        return _question(5, f"ธาตุเลขอะตอม {z} มีข้อใดถูกต้อง", choices,
                         q05.solve(**v), "ออร์บิทัลและการจัดอิเล็กตรอน",
                         "เขียน [Ar] 3dⁿ4s² แล้วดึง 4s ออกก่อนเมื่อเกิดไอออน",
                         ("confused_transition_groups", "correct",
                          "omitted_4s", "removed_3d_before_4s"))


@question_type("chem.posn2562_q06", display_name={"th": "ออร์บิทัลครึ่งเต็ม"},
               level=LEVEL, subject="เคมี", topic="ออร์บิทัลและการจัดอิเล็กตรอน")
class HalfFilledSubshells(_Base):
    def build(self, rng, **params):
        v = rng.choice((q06.PARAMS, *q06.VARIANTS))
        a, p, m, f = (v[k] for k in ('alkali', 'pnictogen', 'manganese', 'iron'))
        choices = (f"Z={a} และ Z={p}", f"Z={a} และ Z={f}",
                   f"Z={p} และ Z={m}", f"Z={m} และ Z={f}")
        return _question(6, "คู่ใดมีอิเล็กตรอนใน p หรือ d ระดับสูงสุด "
                         "เพียงครึ่งหนึ่งของความจุทั้งสองธาตุ", choices,
                         q06.solve(**v), "ออร์บิทัลและการจัดอิเล็กตรอน",
                         "p ครึ่งเต็มคือ p³; d ครึ่งเต็มคือ d⁵",
                         ("mistook_s1_for_half_p", "mistook_d6_for_half_d",
                          "correct", "mistook_d6_for_half_d"))


@question_type("chem.posn2562_q07", display_name={"th": "แนวโน้มการรับอิเล็กตรอน"},
               level=LEVEL, subject="เคมี", topic="สัมพรรคภาพอิเล็กตรอน")
class ElectronAffinity(_Base):
    def build(self, rng, **params):
        v = rng.choice((q07.PARAMS, *q07.VARIANTS))
        configs = {12: "[Ne] 3s²", 13: "[Ne] 3s²3p¹",
                   14: "[Ne] 3s²3p²", 15: "[Ne] 3s²3p³"}
        choices = tuple(configs[z] for z in v['options'])
        mistakes = tuple("correct" if z == 14 else
                         "assumed_half_filled_p3_best" if z == 15 else
                         "assumed_group13_best" if z == 13 else
                         "assumed_filled_3s_best" for z in v['options'])
        return _question(7, "อะตอมใดรับอิเล็กตรอนได้ดีที่สุดในกลุ่มนี้",
                         choices, q07.solve(**v), "สัมพรรคภาพอิเล็กตรอน",
                         "เปรียบเทียบสัมพรรคภาพอิเล็กตรอน; p³ ครึ่งเต็มต้านการเพิ่ม",
                         mistakes)


@question_type("chem.posn2562_q08", display_name={"th": "อนุมานสูตรออกไซด์จาก IE"},
               level=LEVEL, subject="เคมี", topic="พลังงานไอออไนเซชัน")
class IonizationJump(_Base):
    def build(self, rng, **params):
        v = rng.choice((q08.PARAMS, *q08.VARIANTS))
        ies = ', '.join(str(n) for n in v['ies'])
        choices = ("ธาตุ X ไม่นำไฟฟ้า", "คลอไรด์ของ X เป็นแก๊สที่อุณหภูมิห้อง",
                   "ออกไซด์ของ X มีสัดส่วน X:O เท่ากับ 1:1",
                   "X มีเลขออกซิเดชันลบในสารธรรมชาติ")
        return _question(8, f"IE₁–IE₆ ของ X (kJ/mol) คือ {ies} ข้อใดถูกต้อง",
                         choices, q08.solve(**v), "พลังงานไอออไนเซชัน",
                         "ดูจุดที่ IE กระโดดมาก เพื่อหาเวเลนซ์อิเล็กตรอน",
                         ("mistook_metal_for_nonmetal", "assumed_ionic_halide_gas",
                          "correct", "assigned_negative_metal_oxidation"))


@question_type("chem.posn2562_q09", display_name={"th": "สมบัติออกไซด์ของอโลหะ"},
               level=LEVEL, subject="เคมี", topic="ออกไซด์กรดและออกไซด์เบส")
class AcidicTrioxide(_Base):
    def build(self, rng, **params):
        v = rng.choice((q09.PARAMS, *q09.VARIANTS))
        x, m = v['nonmetal'], v['metal']
        choices = (f"ธาตุ {x} อยู่ในหมู่ 13 ของตารางธาตุ",
                   f"เกลือโซเดียมจาก {x}O₃ มีสูตร Na{x}O₄",
                   f"คลอไรด์จาก {m}O กับ HCl มีสูตร {m}Cl",
                   f"สารละลาย {x}O₃ ในน้ำมีสมบัติเป็นกรด")
        return _question(9, f"ออกไซด์ {x}O₃ ทำปฏิกิริยากับเบส และ {m}O "
                         "เป็นสารไอออนิก ข้อใดถูกต้อง", choices,
                         q09.solve(**v), "ออกไซด์กรดและออกไซด์เบส",
                         "อโลหะออกไซด์ที่ให้กรดทำให้น้ำเป็นกรด; ดุลประจุของเกลือ",
                         ("confused_group16_with13", "missed_second_sodium",
                          "missed_second_chloride", "correct"))


@question_type("chem.posn2562_q10", display_name={"th": "คลอไรด์ของธาตุหมู่ 13"},
               level=LEVEL, subject="เคมี", topic="พันธะโคเวเลนต์และไฮโดรลิซิส")
class Group13Chloride(_Base):
    def build(self, rng, **params):
        v = rng.choice((q10.PARAMS, *q10.VARIANTS))
        symbol = {5: "B", 13: "Al", 31: "Ga"}[v['z']]
        base = (f"สูตรคือ {symbol}Cl₂", "มีพันธะโคเวเลนต์",
                "เป็นของเหลวไม่ละลายน้ำที่อุณหภูมิห้อง",
                "เติมน้ำแล้วสารละลายเป็นกลาง")
        choices = tuple(base[i] for i in v['order'])
        errors = tuple(("assumed_dichloride", "correct", "assumed_inert_liquid",
                        "ignored_hydrolysis")[i] for i in v['order'])
        return _question(10, f"ธาตุ X มีเลขอะตอม {v['z']} คลอไรด์ของ X "
                         "มีสมบัติใดถูกต้อง", choices, q10.solve(**v),
                         "พันธะโคเวเลนต์และไฮโดรลิซิส",
                         "หมู่ 13 ให้ XCl₃ และไฮโดรลิซิสในน้ำ", errors)


@question_type("chem.posn2562_q11", display_name={"th": "โลหะที่ให้น้ำเกิดไฮโดรเจน"},
               level=LEVEL, subject="เคมี", topic="ปฏิกิริยาของโลหะกับน้ำ")
class AlkaliMetalWater(_Base):
    def build(self, rng, **params):
        v = rng.choice((q11.PARAMS, *q11.VARIANTS))
        choices = tuple(v[k] for k in ('alkali', 'second', 'third', 'fourth'))
        errors = tuple("correct" if symbol == v['alkali'] else
                       "assumed_beryllium_reacts_cold" if symbol == "Be" else
                       "assumed_zinc_reacts_cold" if symbol == "Zn" else
                       "assumed_ammonia_makes_hydrogen" for symbol in choices)
        return _question(11, "สารใดทำปฏิกิริยากับน้ำที่อุณหภูมิห้อง "
                         "และความดันบรรยากาศให้แก๊ส H₂", choices,
                         q11.solve(**v), "ปฏิกิริยาของโลหะกับน้ำ",
                         "โลหะหมู่ 1 ทำปฏิกิริยากับน้ำเย็น; Zn ต้องใช้ไอน้ำ",
                         errors)


@question_type("chem.posn2562_q12", display_name={"th": "ลำดับความว่องไวของแฮโลเจน"},
               level=LEVEL, subject="เคมี", topic="ปฏิกิริยาแทนที่ของแฮโลเจน")
class HalogenDisplacement(_Base):
    def build(self, rng, **params):
        v = rng.choice((q12.PARAMS, *q12.VARIANTS))
        choices = ("I และ II", "II และ III", "I และ III", "I เท่านั้น")
        return _question(12, f"พิจารณา I: Br₂ + {v['alkali']} → bromide; "
                         f"II: I₂ + {v['bromide']} → iodide + Br₂; "
                         f"III: Br₂ + {v['chloride']} → bromide + Cl₂ "
                         "ปฏิกิริยาใดเกิดได้เอง", choices, q12.solve(**v),
                         "ปฏิกิริยาแทนที่ของแฮโลเจน",
                         "กำลังออกซิไดซ์ Cl₂ > Br₂ > I₂",
                         ("assumed_iodine_displaces_bromine",
                          "reversed_halogen_strength", "assumed_bromine_displaces_chlorine",
                          "correct"))


@question_type("chem.posn2562_q13", display_name={"th": 'ไฮโดรเจนกับสมบัติคล้ายแฮโลเจน'},
               level=LEVEL, subject="เคมี", topic='สมบัติของไฮโดรเจน')
class ReviewedQuestion13(_Base):
    def build(self, rng, **params):
        v = rng.choice((q13.PARAMS, *q13.VARIANTS))
        choices = ('I, III และ IV', 'II, III และ IV', 'I และ III เท่านั้น', 'II และ IV เท่านั้น')
        mistakes = ('includes_positive_hydrogen', 'overstates_electron_affinity', 'correct', 'misses_diatomic_hydrogen')
        order = v["order"]
        return _question(13, 'ข้อใดแสดงสมบัติของไฮโดรเจนคล้ายแฮโลเจน: I เป็น H₂ พันธะเดี่ยว; II รับอิเล็กตรอนแล้วคายพลังงานมาก; III ใน NaH มีเลขออกซิเดชัน −1; IV ใน HCl มีเลขออกซิเดชัน +1'.replace("⁽ᴬ⁾", str(v["mass"]) if "mass" in v else "⁽ᴬ⁾").replace("⁽ᴬ⁺¹⁾", str(v["mass"] + 1) if "mass" in v else "⁽ᴬ⁺¹⁾"),
                         tuple(choices[i] for i in order), q13.solve(**v),
                         'สมบัติของไฮโดรเจน', 'เปรียบเทียบ H₂ กับ X₂ และ H⁻ ในไฮไดรด์กับ X⁻',
                         tuple(mistakes[i] for i in order))


@question_type("chem.posn2562_q14", display_name={"th": 'อิเล็กตรอนเดี่ยวของทองแดง'},
               level=LEVEL, subject="เคมี", topic='การจัดอิเล็กตรอนของทองแดง')
class ReviewedQuestion14(_Base):
    def build(self, rng, **params):
        v = rng.choice((q14.PARAMS, *q14.VARIANTS))
        choices = ('1, 0', '1, 1', '0, 0', '1, 3')
        mistakes = ('assumes_cu2_d10', 'correct', 'misses_cu_4s', 'overcounts_cu2_unpaired')
        order = v["order"]
        return _question(14, 'โลหะ X ให้ X₂O และ XO; XO ละลายใน HCl ให้สารละลายสีฟ้า จำนวนอิเล็กตรอนเดี่ยวของ X และ X²⁺ ตามลำดับคือข้อใด'.replace("⁽ᴬ⁾", str(v["mass"]) if "mass" in v else "⁽ᴬ⁾").replace("⁽ᴬ⁺¹⁾", str(v["mass"] + 1) if "mass" in v else "⁽ᴬ⁺¹⁾"),
                         tuple(choices[i] for i in order), q14.solve(**v),
                         'การจัดอิเล็กตรอนของทองแดง', 'X คือ Cu; เขียน [Ar]3d¹⁰4s¹ แล้วดึง 4s ก่อน 3d',
                         tuple(mistakes[i] for i in order))


@question_type("chem.posn2562_q15", display_name={"th": 'พันธะในสารเชิงซ้อนโคบอลต์'},
               level=LEVEL, subject="เคมี", topic='สารเชิงซ้อนและพันธะโคออร์ดิเนต')
class ReviewedQuestion15(_Base):
    def build(self, rng, **params):
        v = rng.choice((q15.PARAMS, *q15.VARIANTS))
        choices = ('ไอออนเชิงซ้อนทำให้สารประกอบมีสี', 'Co มีเลขออกซิเดชัน +3', 'ไอออนเชิงซ้อนมีประจุ +2', 'Co เกิดพันธะไอออนิกกับ N และ Br')
        mistakes = ('assumes_colorless_complex', 'misassigns_cobalt_oxidation', 'misassigns_complex_charge', 'correct')
        order = v["order"]
        return _question(15, 'สำหรับ [Co(NH₃)₅Br]SO₄ ข้อใดผิด'.replace("⁽ᴬ⁾", str(v["mass"]) if "mass" in v else "⁽ᴬ⁾").replace("⁽ᴬ⁺¹⁾", str(v["mass"] + 1) if "mass" in v else "⁽ᴬ⁺¹⁾"),
                         tuple(choices[i] for i in order), q15.solve(**v),
                         'สารเชิงซ้อนและพันธะโคออร์ดิเนต', 'SO₄²⁻ กำหนดประจุไอออนเชิงซ้อน; NH₃ เป็นกลางและ Br⁻ เป็นลิแกนด์',
                         tuple(mistakes[i] for i in order))


@question_type("chem.posn2562_q16", display_name={"th": 'ระบุปฏิกิริยาฟิวชัน'},
               level=LEVEL, subject="เคมี", topic='ปฏิกิริยานิวเคลียร์ฟิวชัน')
class ReviewedQuestion16(_Base):
    def build(self, rng, **params):
        v = rng.choice((q16.PARAMS, *q16.VARIANTS))
        choices = ('²₁H + ²₁H → ³₂He + ¹₀n', '²⁷₁₃Al + ⁴₂He → ³⁰₁₄Si + ¹₁H', '²¹⁴₈₃Bi → ²¹⁴₈₄Po + ⁰₋₁e', '²³⁵₉₂U + ¹₀n → ¹⁴⁴₅₆Ba + ⁸⁹₃₆Kr + 3¹₀n')
        mistakes = ('correct', 'confuses_transmutation_with_fusion', 'confuses_beta_decay_with_fusion', 'confuses_fission_with_fusion')
        order = v["order"]
        return _question(16, 'สมการใดเป็นฟิวชัน'.replace("⁽ᴬ⁾", str(v["mass"]) if "mass" in v else "⁽ᴬ⁾").replace("⁽ᴬ⁺¹⁾", str(v["mass"] + 1) if "mass" in v else "⁽ᴬ⁺¹⁾"),
                         tuple(choices[i] for i in order), q16.solve(**v),
                         'ปฏิกิริยานิวเคลียร์ฟิวชัน', 'ฟิวชันรวมสองนิวเคลียสเบาเป็นนิวเคลียสที่หนักขึ้น',
                         tuple(mistakes[i] for i in order))


@question_type("chem.posn2562_q17", display_name={"th": 'อนุภาคในสมการนิวเคลียร์'},
               level=LEVEL, subject="เคมี", topic='อนุรักษ์เลขมวลและเลขอะตอม')
class ReviewedQuestion17(_Base):
    def build(self, rng, **params):
        v = rng.choice((q17.PARAMS, *q17.VARIANTS))
        choices = ('อนุภาคมวล 2 ประจุ +1; โปรตอน; นิวตรอน', 'p; n; β⁻', 'อนุภาคมวล 2 ประจุ 0; นิวตรอน; โปรตอน', 'นิวตรอน; γ; β⁻')
        mistakes = ('uses_charged_capture', 'confuses_capture_with_proton', 'violates_mass_conservation', 'correct')
        order = v["order"]
        return _question(17, '⁽ᴬ⁾₄₅Rh + a → ⁽ᴬ⁺¹⁾₄₅Rh + b; ⁽ᴬ⁺¹⁾₄₅Rh → ⁽ᴬ⁺¹⁾₄₆Pd + c. a, b, c คือชุดใด'.replace("⁽ᴬ⁾", str(v["mass"]) if "mass" in v else "⁽ᴬ⁾").replace("⁽ᴬ⁺¹⁾", str(v["mass"] + 1) if "mass" in v else "⁽ᴬ⁺¹⁾"),
                         tuple(choices[i] for i in order), q17.solve(**v),
                         'อนุรักษ์เลขมวลและเลขอะตอม', 'ดุล A และ Z ในสมการทั้งสองแยกกัน',
                         tuple(mistakes[i] for i in order))


@question_type("chem.posn2562_q18", display_name={"th": 'การสลายแอลฟาของโบห์เรียม'},
               level=LEVEL, subject="เคมี", topic='การสลายแอลฟาและหมู่ธาตุ')
class ReviewedQuestion18(_Base):
    def build(self, rng, **params):
        v = rng.choice((q18.PARAMS, *q18.VARIANTS))
        choices = ('I และ II', 'II และ III', 'I และ III', 'II เท่านั้น')
        mistakes = ('forgets_alpha_neutrons', 'correct', 'misplaces_bh_group', 'dismisses_possible_oxide')
        order = v["order"]
        return _question(18, '⁽ᴬ⁾₁₀₇Bh สลายแอลฟา: I ลูกมี 105 โปรตอนและ A−107 นิวตรอน; II Bh อยู่หมู่ 7; III BhO₂ เป็นออกไซด์ +4 ที่เป็นไปได้ตามแนวโน้มหมู่ ข้อใดถูก'.replace("⁽ᴬ⁾", str(v["mass"]) if "mass" in v else "⁽ᴬ⁾").replace("⁽ᴬ⁺¹⁾", str(v["mass"] + 1) if "mass" in v else "⁽ᴬ⁺¹⁾"),
                         tuple(choices[i] for i in order), q18.solve(**v),
                         'การสลายแอลฟาและหมู่ธาตุ', 'แอลฟาทำให้ A ลด 4 และ Z ลด 2; ตรวจเลขออกซิเดชันใน BhO₂',
                         tuple(mistakes[i] for i in order))


@question_type("chem.posn2562_q19", display_name={"th": 'สมบัติของแอนติโมนี'},
               level=LEVEL, subject="เคมี", topic='สมบัติธาตุหมู่ 15')
class ReviewedQuestion19(_Base):
    def build(self, rng, **params):
        v = rng.choice((q19.PARAMS, *q19.VARIANTS))
        choices = ('จัดเป็นโลหะที่นำไฟฟ้าได้ไม่ดีนัก', 'ไม่ทำปฏิกิริยากับน้ำเย็นแบบโลหะหมู่ 1', 'มีค่าอิเล็กโทรเนกาติวิตีต่ำกว่าฟอสฟอรัส', 'เกิดเลขออกซิเดชันสูงสุด +5 ได้')
        mistakes = ('correct', 'assumes_alkali_water_reactivity', 'reverses_p_sb_electronegativity', 'misses_sb_plus_five')
        order = v["order"]
        return _question(19, 'ธาตุเลขอะตอม 51 มีข้อความใดผิด'.replace("⁽ᴬ⁾", str(v["mass"]) if "mass" in v else "⁽ᴬ⁾").replace("⁽ᴬ⁺¹⁾", str(v["mass"] + 1) if "mass" in v else "⁽ᴬ⁺¹⁾"),
                         tuple(choices[i] for i in order), q19.solve(**v),
                         'สมบัติธาตุหมู่ 15', 'ธาตุ 51 คือ Sb อยู่ตามแนวกึ่งโลหะในหมู่ 15',
                         tuple(mistakes[i] for i in order))


@question_type("chem.posn2562_q20", display_name={"th": 'ข้อเท็จจริงเกี่ยวกับออกซิเจน'},
               level=LEVEL, subject="เคมี", topic='ออกซิเจนและเปอร์ออกไซด์')
class ReviewedQuestion20(_Base):
    def build(self, rng, **params):
        v = rng.choice((q20.PARAMS, *q20.VARIANTS))
        choices = ('I และ II', 'III และ IV', 'I และ III', 'II และ IV')
        mistakes = ('correct', 'rejects_peroxide_disinfection', 'accepts_ground_ozone', 'assumes_heavy_superoxide')
        order = v["order"]
        return _question(20, 'ข้อใดผิด: I โอโซนระดับพื้นดินมากขึ้นดีต่อสุขภาพ; II ซุปเปอร์ออกไซด์มักเกิดกับโลหะหนักและแทรนซิชัน; III H₂O₂ ใช้ฆ่าเชื้อ; IV ในออกโซแอนไอออนทั่วไปที่ไม่มีพันธะ O–F หรือ O–O, O มีเลขออกซิเดชัน −2'.replace("⁽ᴬ⁾", str(v["mass"]) if "mass" in v else "⁽ᴬ⁾").replace("⁽ᴬ⁺¹⁾", str(v["mass"] + 1) if "mass" in v else "⁽ᴬ⁺¹⁾"),
                         tuple(choices[i] for i in order), q20.solve(**v),
                         'ออกซิเจนและเปอร์ออกไซด์', 'โอโซนระดับพื้นดินระคายทางเดินหายใจ; ซุปเปอร์ออกไซด์เสถียรในโลหะหมู่ 1 ขนาดใหญ่',
                         tuple(mistakes[i] for i in order))


@question_type("chem.posn2562_q21", display_name={"th": 'เรโซแนนซ์และพันธะสาม'},
               level=LEVEL, subject="เคมี", topic='เรโซแนนซ์และชนิดพันธะ')
class ReviewedQuestion21(_Base):
    def build(self, rng, **params):
        v = rng.choice((q21.PARAMS, *q21.VARIANTS))
        choices = ('I และ II', 'I และ III', 'II และ III', 'I, II และ III')
        mistakes = ('misses_ionic_salt_bond', 'correct', 'misses_nitrate_resonance', 'calls_salt_all_covalent')
        order = v["order"]
        return _question(21, 'พิจารณา I NO₃⁻ มีเรโซแนนซ์; II NH₄Br มีแต่พันธะโคเวเลนต์; III C₂H₂ และ HCN ต่างมีพันธะสามใช้อิเล็กตรอนร่วมกัน 6 ตัว ข้อใดถูก'.replace("⁽ᴬ⁾", str(v["mass"]) if "mass" in v else "⁽ᴬ⁾").replace("⁽ᴬ⁺¹⁾", str(v["mass"] + 1) if "mass" in v else "⁽ᴬ⁺¹⁾"),
                         tuple(choices[i] for i in order), q21.solve(**v),
                         'เรโซแนนซ์และชนิดพันธะ', 'พิจารณาพันธะภายในไอออนและแรงยึดระหว่าง NH₄⁺ กับ Br⁻ แยกกัน',
                         tuple(mistakes[i] for i in order))


@question_type("chem.posn2562_q22", display_name={"th": 'รูปร่างไอออนตาม VSEPR'},
               level=LEVEL, subject="เคมี", topic='รูปร่างโมเลกุลตาม VSEPR')
class ReviewedQuestion22(_Base):
    def build(self, rng, **params):
        v = rng.choice((q22.PARAMS, *q22.VARIANTS))
        choices = ('I เท่านั้น', 'II เท่านั้น', 'III เท่านั้น', 'II และ III')
        mistakes = ('assigns_carbon_lone_pair', 'equates_planar_pyramidal', 'correct', 'accepts_shape_equality')
        order = v["order"]
        return _question(22, 'สำหรับ CO₃²⁻, NO₂⁻, SO₃²⁻, ClO₃⁻: I ทุกอะตอมกลางมีคู่โดดเดี่ยว; II CO₃²⁻, SO₃²⁻, ClO₃⁻ รูปร่างเหมือนกัน; III NO₂⁻ และ NH₂⁻ ต่างมุมงอ แต่มุม NO₂⁻ มากกว่า ข้อใดถูก'.replace("⁽ᴬ⁾", str(v["mass"]) if "mass" in v else "⁽ᴬ⁾").replace("⁽ᴬ⁺¹⁾", str(v["mass"] + 1) if "mass" in v else "⁽ᴬ⁺¹⁾"),
                         tuple(choices[i] for i in order), q22.solve(**v),
                         'รูปร่างโมเลกุลตาม VSEPR', 'นับบริเวณอิเล็กตรอนของอะตอมกลาง; CO₃²⁻ เป็น AX₃',
                         tuple(mistakes[i] for i in order))


@question_type("chem.posn2562_q23", display_name={"th": 'การยกเว้นกฎออกเตต'},
               level=LEVEL, subject="เคมี", topic='กฎออกเตตและโครงสร้างลิวอิส')
class ReviewedQuestion23(_Base):
    def build(self, rng, **params):
        v = rng.choice((q23.PARAMS, *q23.VARIANTS))
        choices = ('BF₃, SF₆, XeF₂', 'CO, NO, N₂O', 'NO₂⁻, O₃, I₃⁻', 'N₂O₃, N₂O₄, N₂H₄')
        mistakes = ('correct', 'treats_co_as_non_octet', 'treats_nitrite_as_non_octet', 'treats_hydrazine_as_non_octet')
        order = v["order"]
        return _question(23, 'ชุดใดมีทุกโมเลกุลหรือไอออนที่ไม่เป็นไปตามกฎออกเตต'.replace("⁽ᴬ⁾", str(v["mass"]) if "mass" in v else "⁽ᴬ⁾").replace("⁽ᴬ⁺¹⁾", str(v["mass"] + 1) if "mass" in v else "⁽ᴬ⁺¹⁾"),
                         tuple(choices[i] for i in order), q23.solve(**v),
                         'กฎออกเตตและโครงสร้างลิวอิส', 'นับอิเล็กตรอนรอบ B, S และ Xe แล้วหาตัวอย่างออกเตตในชุดอื่น',
                         tuple(mistakes[i] for i in order))


@question_type("chem.posn2562_q24", display_name={"th": 'ชื่อสารและรูปร่าง VSEPR'},
               level=LEVEL, subject="เคมี", topic='การเรียกชื่อสารและรูปร่างโมเลกุล')
class ReviewedQuestion24(_Base):
    def build(self, rng, **params):
        v = rng.choice((q24.PARAMS, *q24.VARIANTS))
        choices = ('I เท่านั้น', 'II เท่านั้น', 'III เท่านั้น', 'I และ II')
        mistakes = ('correct', 'ignores_oxygen_lone_pairs', 'confuses_si_with_s', 'accepts_linear_of2')
        order = v["order"]
        return _question(24, 'ข้อใดระบุทั้งชื่อและรูปร่างถูก: I Cl₂O ไดคลอรีนมอนอกไซด์ มุมงอ; II OF₂ ออกซิเจนไดฟลูออไรด์ เส้นตรง; III SiF₄ ซัลเฟอร์เตตระฟลูออไรด์ ทรงสี่หน้าบิดเบี้ยว'.replace("⁽ᴬ⁾", str(v["mass"]) if "mass" in v else "⁽ᴬ⁾").replace("⁽ᴬ⁺¹⁾", str(v["mass"] + 1) if "mass" in v else "⁽ᴬ⁺¹⁾"),
                         tuple(choices[i] for i in order), q24.solve(**v),
                         'การเรียกชื่อสารและรูปร่างโมเลกุล', 'Cl₂O และ OF₂ มี O เป็น AX₂E₂; SiF₄ มี Si เป็น AX₄',
                         tuple(mistakes[i] for i in order))


@question_type("chem.posn2562_q25", display_name={"th": 'เรโซแนนซ์ของไซยาเนต'},
               level=LEVEL, subject="เคมี", topic='เรโซแนนซ์และกฎออกเตต')
class ReviewedQuestion25(_Base):
    def build(self, rng, **params):
        v = rng.choice((q25.PARAMS, *q25.VARIANTS))
        choices = ('N≡C=O', 'N≡C–O', 'N=C=O', 'N–C≡O')
        mistakes = ('correct', 'accepts_valid_nitrile_form', 'rejects_valid_double_form', 'rejects_valid_oxide_form')
        order = v["order"]
        return _question(25, 'โครงสร้างพันธะของ NCO⁻ แบบใดไม่เป็นเรโซแนนซ์ที่เป็นไปได้ (พิจารณาออกเตตของ C)'.replace("⁽ᴬ⁾", str(v["mass"]) if "mass" in v else "⁽ᴬ⁾").replace("⁽ᴬ⁺¹⁾", str(v["mass"] + 1) if "mass" in v else "⁽ᴬ⁺¹⁾"),
                         tuple(choices[i] for i in order), q25.solve(**v),
                         'เรโซแนนซ์และกฎออกเตต', 'C คาบ 2 รับอิเล็กตรอนรอบตัวได้ไม่เกิน 8',
                         tuple(mistakes[i] for i in order))


@question_type("chem.posn2562_q26", display_name={"th": 'รูปร่างเหมือนแต่ขั้วต่าง'},
               level=LEVEL, subject="เคมี", topic='รูปร่างและสภาพขั้วโมเลกุล')
class ReviewedQuestion26(_Base):
    def build(self, rng, **params):
        v = rng.choice((q26.PARAMS, *q26.VARIANTS))
        choices = ('POCl₃ และ XeO₄', 'ClF₃ และ PCl₃', 'ClO₂ และ SO₂', 'SF₄ และ GeCl₄')
        mistakes = ('correct', 'equates_t_shape_pyramid', 'mistakes_both_polar_for_opposite', 'equates_seesaw_tetrahedral')
        order = v["order"]
        return _question(26, 'คู่ใดมีรูปร่างโมเลกุลเหมือนกัน แต่สภาพขั้วต่างกัน'.replace("⁽ᴬ⁾", str(v["mass"]) if "mass" in v else "⁽ᴬ⁾").replace("⁽ᴬ⁺¹⁾", str(v["mass"] + 1) if "mass" in v else "⁽ᴬ⁺¹⁾"),
                         tuple(choices[i] for i in order), q26.solve(**v),
                         'รูปร่างและสภาพขั้วโมเลกุล', 'เทียบ VSEPR ก่อน แล้วพิจารณาการหักล้างเวกเตอร์ขั้ว',
                         tuple(mistakes[i] for i in order))


@question_type("chem.posn2562_q27", display_name={"th": 'ผลของคู่โดดเดี่ยวต่อ XeF4'},
               level=LEVEL, subject="เคมี", topic='รูปร่างโมเลกุลตาม VSEPR')
class ReviewedQuestion27(_Base):
    def build(self, rng, **params):
        v = rng.choice((q27.PARAMS, *q27.VARIANTS))
        choices = ('ทรงสี่หน้า → seesaw', 'สี่เหลี่ยมแบนราบ → seesaw', 'สี่เหลี่ยมแบนราบ → พีระมิดฐานสี่เหลี่ยม', 'seesaw → สี่เหลี่ยมแบนราบ')
        mistakes = ('mistakes_initial_xe_shape', 'correct', 'uses_six_domain_after_removal', 'reverses_shape_change')
        order = v["order"]
        return _question(27, 'ถ้าดึงคู่อิเล็กตรอนโดดเดี่ยวหนึ่งคู่ออกจาก Xe ของ XeF₄ แต่ยังมีพันธะ Xe–F สี่พันธะ รูปร่างเดิมและใหม่คือข้อใด'.replace("⁽ᴬ⁾", str(v["mass"]) if "mass" in v else "⁽ᴬ⁾").replace("⁽ᴬ⁺¹⁾", str(v["mass"] + 1) if "mass" in v else "⁽ᴬ⁺¹⁾"),
                         tuple(choices[i] for i in order), q27.solve(**v),
                         'รูปร่างโมเลกุลตาม VSEPR', 'AX₄E₂ มี 6 โดเมน; หลังลดคู่โดดเดี่ยวเป็น AX₄E มี 5 โดเมน',
                         tuple(mistakes[i] for i in order))


@question_type("chem.posn2562_q28", display_name={"th": 'มุมพันธะและรูปร่าง BrF3'},
               level=LEVEL, subject="เคมี", topic='รูปร่างโมเลกุลตาม VSEPR')
class ReviewedQuestion28(_Base):
    def build(self, rng, **params):
        v = rng.choice((q28.PARAMS, *q28.VARIANTS))
        choices = ('I และ II', 'I และ III', 'II และ III', 'I, II และ III')
        mistakes = ('assumes_brf3_trigonal', 'misses_shape_difference', 'correct', 'assumes_all_angles_120')
        order = v["order"]
        return _question(28, 'สำหรับ SO₃, COCl₂, BrF₃: I ทั้งสามมีทุกมุม 120°; II COCl₂ กับ BrF₃ มีรูปร่างต่างกัน; III รอบ Br ใน BrF₃ มี 10 อิเล็กตรอน ข้อใดถูก'.replace("⁽ᴬ⁾", str(v["mass"]) if "mass" in v else "⁽ᴬ⁾").replace("⁽ᴬ⁺¹⁾", str(v["mass"] + 1) if "mass" in v else "⁽ᴬ⁺¹⁾"),
                         tuple(choices[i] for i in order), q28.solve(**v),
                         'รูปร่างโมเลกุลตาม VSEPR', 'BrF₃ เป็น AX₃E₂ มีรูปร่าง T และ 5 โดเมน',
                         tuple(mistakes[i] for i in order))


@question_type("chem.posn2562_q29", display_name={"th": 'แรงยึดเหนี่ยวระหว่างโมเลกุล'},
               level=LEVEL, subject="เคมี", topic='พันธะไฮโดรเจนและแรงระหว่างโมเลกุล')
class ReviewedQuestion29(_Base):
    def build(self, rng, **params):
        v = rng.choice((q29.PARAMS, *q29.VARIANTS))
        choices = ('H₂S, H₂O และ CO₂ ในสถานะก๊าซ', 'PH₃, AsH₃, NH₃', 'CS₂, SO₂, COCl₂', 'CH₃OH, HNO₂, CH₃COOH')
        mistakes = ('treats_h2s_like_water', 'treats_ph3_like_ammonia', 'ignores_cs2_nonpolarity', 'correct')
        order = v["order"]
        return _question(29, 'ชุดใดมีแรงยึดเหนี่ยวระหว่างโมเลกุลชนิดเด่นเหมือนกันทุกสาร'.replace("⁽ᴬ⁾", str(v["mass"]) if "mass" in v else "⁽ᴬ⁾").replace("⁽ᴬ⁺¹⁾", str(v["mass"] + 1) if "mass" in v else "⁽ᴬ⁺¹⁾"),
                         tuple(choices[i] for i in order), q29.solve(**v),
                         'พันธะไฮโดรเจนและแรงระหว่างโมเลกุล', 'การให้พันธะไฮโดรเจนต้องมี H ผูกกับ N, O หรือ F',
                         tuple(mistakes[i] for i in order))


@question_type("chem.posn2562_q30", display_name={"th": 'ความดันไอ จุดเดือด และการละลาย'},
               level=LEVEL, subject="เคมี", topic='แรงระหว่างโมเลกุลและสมบัติสาร')
class ReviewedQuestion30(_Base):
    def build(self, rng, **params):
        v = rng.choice((q30.PARAMS, *q30.VARIANTS))
        choices = ('I เท่านั้น', 'II เท่านั้น', 'III เท่านั้น', 'I และ II')
        mistakes = ('reverses_ccl4_water_vapor_pressure', 'correct', 'assumes_so2_insoluble', 'accepts_false_vapor_claim')
        order = v["order"]
        return _question(30, 'ข้อใดถูก: I ที่ 20 °C CCl₄ มีความดันไอต่ำกว่าน้ำ; II SF₄ มีจุดเดือดสูงกว่า SF₆; III SO₂ ไม่ละลายน้ำ'.replace("⁽ᴬ⁾", str(v["mass"]) if "mass" in v else "⁽ᴬ⁾").replace("⁽ᴬ⁺¹⁾", str(v["mass"] + 1) if "mass" in v else "⁽ᴬ⁺¹⁾"),
                         tuple(choices[i] for i in order), q30.solve(**v),
                         'แรงระหว่างโมเลกุลและสมบัติสาร', 'เทียบความดันไอที่อุณหภูมิเดียวกันและความมีขั้วของ SF₄ กับ SF₆',
                         tuple(mistakes[i] for i in order))


@question_type(
    "chem.posn2562_q31",
    display_name={"th": "สถานะและแรงยึดเหนี่ยว"},
    level=LEVEL,
    subject="เคมี",
    topic="แรงระหว่างโมเลกุลและผลึก",
)
class ReviewedQuestion31(_Base):
    def build(self, rng, **params):
        v = rng.choice((q31.PARAMS, *q31.VARIANTS))
        base = ("I เท่านั้น", "II เท่านั้น", "III เท่านั้น", "I, II และ III")
        errors = (
            "correct",
            "breaks_water_covalent_bond",
            "breaks_graphite_sheet_bond",
            "accepts_both_bond_breaks",
        )
        order = v["order"]
        choices = tuple(base[i] for i in order)
        mistakes = tuple(errors[i] for i in order)
        answer = q31.solve(**v)
        return _question(
            31,
            "พิจารณา I ใน CO₂ แข็งมีแรงยึดเหนี่ยวระหว่างโมเลกุลมากกว่า CO₂ แก๊ส; II น้ำระเหยเพราะพันธะ O–H ขาด; III เขียนด้วยแกรไฟต์เพราะพันธะ C–C ในชั้นขาด ข้อใดถูก",
            choices,
            answer,
            "แรงระหว่างโมเลกุลและผลึก",
            "การเปลี่ยนสถานะและการหลุดของชั้นแกรไฟต์ไม่ทำลายพันธะโคเวเลนต์ในหน่วย",
            mistakes,
        )


@question_type(
    "chem.posn2562_q32",
    display_name={"th": "ตำแหน่งธาตุกับสูตรและขั้ว"},
    level=LEVEL,
    subject="เคมี",
    topic="ตารางธาตุและสมบัติสาร",
)
class ReviewedQuestion32(_Base):
    def build(self, rng, **params):
        v = rng.choice((q32.PARAMS, *q32.VARIANTS))
        base = ("I เท่านั้น", "II เท่านั้น", "III เท่านั้น", "II และ III")
        errors = (
            "writes_mg_p_wrong_formula",
            "correct",
            "assumes_all_pcl_polar",
            "ignores_nonpolar_pcl5",
        )
        order = v["order"]
        choices = tuple(base[i] for i in order)
        mistakes = tuple(errors[i] for i in order)
        answer = q32.solve(**v)
        return _question(
            32,
            "กำหนด A=(คาบ3 หมู่2), D=(คาบ3 หมู่15), E=(คาบ2 หมู่16), G=(คาบ3 หมู่17): I สาร A–D มีสูตร AD₃; II D กับ E มักเกิดแอนไอออน; III สาร G–D เป็นโมเลกุลมีขั้วทั้งหมด ข้อใดถูก",
            choices,
            answer,
            "ตารางธาตุและสมบัติสาร",
            "A=Mg, D=P, E=O, G=Cl; ตรวจ Mg₃P₂ และ PCl₅",
            mistakes,
        )


@question_type(
    "chem.posn2562_q33",
    display_name={"th": "ผลึกโมเลกุลและการนำไฟฟ้า"},
    level=LEVEL,
    subject="เคมี",
    topic="ชนิดผลึกและการนำไฟฟ้า",
)
class ReviewedQuestion33(_Base):
    def build(self, rng, **params):
        v = rng.choice((q33.PARAMS, *q33.VARIANTS))
        base = (
            "NaCl แข็งนำไฟฟ้าได้ดีเพราะมีไอออน",
            "น้ำแข็งกับน้ำแข็งแห้งเป็นผลึกโมเลกุลทั้งคู่",
            "แกรไฟต์กับฟุลเลอรีนนำไฟฟ้าได้ดีเท่ากัน",
            "กำมะถันรอมบิกกับมอนอคลินิกมีสูตรโมเลกุลต่างกัน",
        )
        errors = (
            "assumes_fixed_ions_conduct",
            "correct",
            "equates_carbon_allotrope_conductivity",
            "assumes_sulfur_formulas_differ",
        )
        order = v["order"]
        choices = tuple(base[i] for i in order)
        mistakes = tuple(errors[i] for i in order)
        answer = q33.solve(**v)
        return _question(
            33,
            "ข้อใดถูกเกี่ยวกับผลึกและการนำไฟฟ้า",
            choices,
            answer,
            "ชนิดผลึกและการนำไฟฟ้า",
            "ไอออนในผลึก NaCl เคลื่อนที่ไม่ได้; H₂O และ CO₂ แข็งเป็นผลึกโมเลกุล",
            mistakes,
        )


@question_type(
    "chem.posn2562_q34",
    display_name={"th": "สมดุลไอและการระเหย"},
    level=LEVEL,
    subject="เคมี",
    topic="ความดันไอและการเปลี่ยนสถานะ",
)
class ReviewedQuestion34(_Base):
    def build(self, rng, **params):
        v = rng.choice((q34.PARAMS, *q34.VARIANTS))
        base = ("I และ II", "I และ III", "II และ IV", "III และ IV")
        errors = (
            "correct",
            "calls_evaporation_exothermic",
            "ignores_altitude_pressure",
            "accepts_both_heat_errors",
        )
        order = v["order"]
        choices = tuple(base[i] for i in order)
        mistakes = tuple(errors[i] for i in order)
        answer = q34.solve(**v)
        return _question(
            34,
            "ข้อใดถูก: I แอซีโตนจุดเดือด 56.5 °C ยังระเหยที่ 25 °C; II ความดันไอสมดุลเกิดเมื่ออัตราระเหยเท่าอัตราควบแน่น; III ระเหยเป็นการคายพลังงาน; IV น้ำเดือดที่ยอดดอยกับระดับทะเล 100 °C เท่ากัน",
            choices,
            answer,
            "ความดันไอและการเปลี่ยนสถานะ",
            "อุณหภูมิต่ำกว่าจุดเดือดก็ระเหยได้ และความดันบรรยากาศกำหนดจุดเดือด",
            mistakes,
        )


@question_type(
    "chem.posn2562_q35",
    display_name={"th": "ความดันไอกับจุดเดือด"},
    level=LEVEL,
    subject="เคมี",
    topic="ความดันไอและจุดเดือด",
)
class ReviewedQuestion35(_Base):
    def build(self, rng, **params):
        v = rng.choice((q35.PARAMS, *q35.VARIANTS))
        base = ("I เท่านั้น", "II เท่านั้น", "I และ II", "II และ III")
        errors = ("reverses_vapor_strength", "omits_boiling_order", "accepts_stronger_x", "correct")
        order = v["order"]
        choices = tuple(base[i] for i in order)
        mistakes = tuple(errors[i] for i in order)
        answer = q35.solve(**v)
        return _question(
            35,
            f"ที่ 25 °C X และ Y เป็นของเหลว มีความดันไอ {v['x_vapor']} และ {v['y_vapor']} atm; Z เป็นของแข็ง มีความดันไอ {v['z_vapor']} atm; สมมติว่าเส้นความดันไอไม่ตัดกันจนถึง 1 atm: I X มีแรงระหว่างโมเลกุลมากกว่า Y; II Y มีจุดเยือกแข็งต่ำกว่า Z; III จุดเดือด Z > Y > X ข้อใดถูก",
            choices,
            answer,
            "ความดันไอและจุดเดือด",
            "ที่อุณหภูมิเดียวกันของเหลวที่ความดันไอสูงกว่ามักเดือดต่ำกว่า",
            mistakes,
        )


@question_type(
    "chem.posn2562_q36",
    display_name={"th": "แรงเชื่อมแน่น แรงยึดติด และหยด"},
    level=LEVEL,
    subject="เคมี",
    topic="แรงเชื่อมแน่นและคะปิลลารี",
)
class ReviewedQuestion36(_Base):
    def build(self, rng, **params):
        v = rng.choice((q36.PARAMS, *q36.VARIANTS))
        base = ("I เท่านั้น", "III เท่านั้น", "I และ II", "I และ III")
        errors = (
            "correct",
            "reverses_float_behavior",
            "misreads_density",
            "misreads_both_interactions",
        )
        order = v["order"]
        choices = tuple(base[i] for i in order)
        mistakes = tuple(errors[i] for i in order)
        answer = q36.solve(**v)
        return _question(
            36,
            "จากภาพที่บรรยาย: A มีผิวเว้าและระดับในหลอดสูงขึ้น; B มีผิวนูนและระดับลดลง; หยด B เป็นทรงกลมจมใน A. I A มีแรงเชื่อมแน่นมากกว่าแรงยึดติดกับผนัง; II A เบากว่า B; III หยด A ใน B ลอยอยู่ด้านบน ข้อใดผิด",
            choices,
            answer,
            "แรงเชื่อมแน่นและคะปิลลารี",
            "ผิวเว้าและคะปิลลารีสูงขึ้นแปลว่าแรงยึดติดกับผนังเด่น",
            mistakes,
        )


@question_type(
    "chem.posn2562_q37",
    display_name={"th": "แก๊สกับอุณหภูมิสัมบูรณ์"},
    level=LEVEL,
    subject="เคมี",
    topic="กฎชาร์ลและพลังงานจลน์",
)
class ReviewedQuestion37(_Base):
    def build(self, rng, **params):
        v = rng.choice((q37.PARAMS, *q37.VARIANTS))
        base = ("I และ II", "I และ III", "II และ III", "I, II และ III")
        errors = (
            "correct",
            "treats_ke_as_celsius_ratio",
            "halves_density",
            "rejects_rounded_ke_ratio",
        )
        order = v["order"]
        choices = tuple(base[i] for i in order)
        mistakes = tuple(errors[i] for i in order)
        answer = q37.solve(**v)
        return _question(
            37,
            f"แก๊สที่ความดันคงที่จาก {v['t1']} เป็น {v['t2']} °C: I ปริมาตรเพิ่มเป็นสองเท่า; II ความหนาแน่นเหลือครึ่ง; III พลังงานจลน์เฉลี่ยเพิ่มเป็น 1.1 เท่าเมื่อปัดหนึ่งตำแหน่ง ข้อใดผิด",
            choices,
            answer,
            "กฎชาร์ลและพลังงานจลน์",
            "แปลงองศาเซลเซียสเป็นเคลวินก่อนเทียบอัตราส่วน",
            mistakes,
        )


@question_type(
    "chem.posn2562_q38",
    display_name={"th": "ความดันแก๊สในภาชนะปิด"},
    level=LEVEL,
    subject="เคมี",
    topic="กฎเกย์ลูสแซก",
)
class ReviewedQuestion38(_Base):
    def build(self, rng, **params):
        v = rng.choice((q38.PARAMS, *q38.VARIANTS))
        ans = q38.solve(**v)
        base = tuple(str(x) for x in (round(ans / 2, 2), round(ans / 4, 2), ans, round(ans * 6, 2)))
        errors = (
            "halves_absolute_temperature",
            "quarters_pressure",
            "correct",
            "uses_celsius_ratio",
        )
        answer = 2
        choices = base
        mistakes = errors
        return _question(
            38,
            f"แก๊สอุดมคติในภาชนะปิดแข็งมีความดัน {v['p1']} atm ที่ {v['t1']} °C; เพิ่มเป็น {v['t2']} °C ความดันสุดท้ายกี่ atm",
            choices,
            answer,
            "กฎเกย์ลูสแซก",
            "ที่ปริมาตรคงที่ P/T เป็นค่าคงที่เมื่อ T เป็นเคลวิน",
            mistakes,
        )


@question_type(
    "chem.posn2562_q39",
    display_name={"th": "อัตราส่วนแก๊สก่อนและหลังปฏิกิริยา"},
    level=LEVEL,
    subject="เคมี",
    topic="แก๊สและสารกำหนดปริมาณ",
)
class ReviewedQuestion39(_Base):
    def build(self, rng, **params):
        v = rng.choice((q39.PARAMS, *q39.VARIANTS))
        base = (
            "NO₂ เพียงชนิดเดียว",
            "NO กับ NO₂ โมลเท่ากัน",
            "O₂ กับ NO₂ โมลเท่ากัน",
            "NO₂ มีโมลเป็นสองเท่าของ O₂",
        )
        errors = (
            "assumes_exact_stoichiometry",
            "assumes_no_excess_oxygen",
            "correct",
            "doubles_product_ratio",
        )
        order = v["order"]
        choices = tuple(base[i] for i in order)
        mistakes = tuple(errors[i] for i in order)
        answer = q39.solve(**v)
        return _question(
            39,
            f"ภาชนะ NO ปริมาตร {v['no_volume']} หน่วยที่ความดัน {v['no_pressure']} หน่วย; ภาชนะ O₂ ปริมาตร {v['o2_volume']} หน่วยที่ความดัน {v['o2_pressure']} หน่วย อุณหภูมิเท่ากัน เปิดลิ้นแล้ว 2NO + O₂ → 2NO₂ จนจบ เหลือแก๊สใด",
            choices,
            answer,
            "แก๊สและสารกำหนดปริมาณ",
            "จำนวนโมลเริ่มต้นแปรผันกับ PV; NO เป็นสารกำหนดปริมาณ",
            mistakes,
        )


@question_type(
    "chem.posn2562_q40",
    display_name={"th": "การแพร่และควบแน่นของแก๊ส"},
    level=LEVEL,
    subject="เคมี",
    topic="การแพร่และการควบแน่นแก๊ส",
)
class ReviewedQuestion40(_Base):
    def build(self, rng, **params):
        v = rng.choice((q40.PARAMS, *q40.VARIANTS))
        base = ("I เท่านั้น", "II เท่านั้น", "III เท่านั้น", "II และ III")
        errors = (
            "reverses_graham_law",
            "correct",
            "assumes_identical_molecular_speeds",
            "combines_speed_error",
        )
        order = v["order"]
        choices = tuple(base[i] for i in order)
        mistakes = tuple(errors[i] for i in order)
        answer = q40.solve(**v)
        return _question(
            40,
            "ที่ T และ P เท่ากัน: I SO₂ แพร่เร็วกว่า O₂; II SO₂ ทำเป็นของเหลวง่ายกว่า O₂; III โมเลกุล SO₂ ทุกตัวมีอัตราเร็วเท่ากัน ข้อใดถูก",
            choices,
            answer,
            "การแพร่และการควบแน่นแก๊ส",
            "กฎเกรแฮมให้ความเร็วแปรผกผันกับรากมวลโมลาร์",
            mistakes,
        )


@question_type(
    "chem.posn2562_q41",
    display_name={"th": "จำนวนอะตอมกับมวลโมลาร์"},
    level=LEVEL,
    subject="เคมี",
    topic="โมลและจำนวนอนุภาค",
)
class ReviewedQuestion41(_Base):
    def build(self, rng, **params):
        v = rng.choice((q41.PARAMS, *q41.VARIANTS))
        ans = q41.solve(**v)
        base = ("y/2", "y/4", "y", "4y")
        errors = ("halves_atom_count", "quarters_atom_count", "correct", "quadruples_atom_count")
        answer = {0.5: 0, 0.25: 1, 1: 2, 4: 3}[ans]
        choices = base
        mistakes = errors
        return _question(
            41,
            f"ธาตุ A มวลอะตอม {v['a_mass']} มีมวล x กรัมและ y อะตอม; ธาตุ D มวลอะตอม {v['d_mass']} มีมวล {v['d_sample_multiple']}x กรัม จำนวนอะตอมเป็นเท่าใด",
            choices,
            answer,
            "โมลและจำนวนอนุภาค",
            "จำนวนอะตอมแปรตามมวลตัวอย่างหารมวลอะตอม",
            mistakes,
        )


@question_type(
    "chem.posn2562_q42",
    display_name={"th": "มวลอะตอมจากสารกำหนดปริมาณ"},
    level=LEVEL,
    subject="เคมี",
    topic="สารกำหนดปริมาณและมวลโมลาร์",
)
class ReviewedQuestion42(_Base):
    def build(self, rng, **params):
        v = rng.choice((q42.PARAMS, *q42.VARIANTS))
        ans = q42.solve(**v)
        base = tuple(str(x) for x in (ans - 10, ans, ans + 10, ans + 20))
        errors = (
            "subtracts_extra_mass",
            "correct",
            "adds_extra_mass",
            "misreads_formula_subscript",
        )
        answer = 1
        choices = base
        mistakes = errors
        return _question(
            42,
            f"A + D + E → AD₂E₃: มี A {v['a_g']} g, D {v['d_atoms']:.3e} อะตอม, E {v['e_mol']} mol ได้ผลิตภัณฑ์ {v['product_g']} g; มวลอะตอม A={v['a_mass']}, E={v['e_mass']}. มวลอะตอม D คือเท่าใด",
            choices,
            answer,
            "สารกำหนดปริมาณและมวลโมลาร์",
            "หาสารกำหนดปริมาณจากอัตราส่วน 1:2:3 ก่อนใช้มวลผลิตภัณฑ์",
            mistakes,
        )


@question_type(
    "chem.posn2562_q43",
    display_name={"th": "มวลอะตอมจากการสลายเกลือ"},
    level=LEVEL,
    subject="เคมี",
    topic="อนุรักษ์มวลและปริมาตรแก๊ส",
)
class ReviewedQuestion43(_Base):
    def build(self, rng, **params):
        v = rng.choice((q43.PARAMS, *q43.VARIANTS))
        ans = q43.solve(**v)
        base = tuple(str(x) for x in (ans - 40, ans - 20, ans - 10, ans))
        errors = ("uses_half_gas_mass", "incorrect_stp_volume", "forgets_diatomic_x2", "correct")
        answer = 3
        choices = base
        mistakes = errors
        return _question(
            43,
            f"2MX₂ → 2MX + X₂: เริ่ม MX₂ {v['initial']} g เหลือ MX {v['residue']} g และได้ X₂ {v['gas_cm3']} cm³ ที่ STP มวลอะตอม X เท่าใด",
            choices,
            answer,
            "อนุรักษ์มวลและปริมาตรแก๊ส",
            "มวลที่หายไปเป็น X₂; ที่ STP 1 mol มีปริมาตร 22,400 cm³",
            mistakes,
        )


@question_type(
    "chem.posn2562_q44",
    display_name={"th": "ผลิตคลอรีนจาก MnO2"},
    level=LEVEL,
    subject="เคมี",
    topic="สโตอิชิโอเมทรีสองปฏิกิริยา",
)
class ReviewedQuestion44(_Base):
    def build(self, rng, **params):
        v = rng.choice((q44.PARAMS, *q44.VARIANTS))
        ans = q44.solve(**v)
        base = tuple(str(round(x, 1)) for x in (ans / 3, ans, ans * 2, ans * 4))
        errors = (
            "uses_one_third_chlorine",
            "correct",
            "doubles_chlorine_need",
            "quadruples_chlorine_need",
        )
        answer = 1
        choices = base
        mistakes = errors
        return _question(
            44,
            f"MnO₂ + HCl → MnCl₂ + H₂O + Cl₂; Cl₂ + NaOH(ร้อน) → NaCl + NaClO₃ + H₂O. ถ้าใช้ NaOH {v['naoh_mol']} mol ต้องใช้ MnO₂ กี่กรัม (M={v['mno2_molar']})",
            choices,
            answer,
            "สโตอิชิโอเมทรีสองปฏิกิริยา",
            "ดุลสมการ Cl₂ + NaOH(ร้อน) ก่อน: 3Cl₂ ต่อ 6NaOH",
            mistakes,
        )


@question_type(
    "chem.posn2562_q45",
    display_name={"th": "สูตรผลิตภัณฑ์จากปริมาตรแก๊ส"},
    level=LEVEL,
    subject="เคมี",
    topic="สูตรโมเลกุลจากปริมาตรแก๊ส",
)
class ReviewedQuestion45(_Base):
    def build(self, rng, **params):
        v = rng.choice((q45.PARAMS, *q45.VARIANTS))
        ans = q45.solve(**v)
        base = ("XY", "XY₃", "X₂Y", "X₂Y₃")
        errors = (
            "drops_x_atom",
            "assumes_three_y_per_product",
            "correct",
            "keeps_all_y_in_each_product",
        )
        answer = ((1, 1), (1, 3), (2, 1), (2, 3)).index(ans)
        choices = base
        mistakes = errors
        return _question(
            45,
            f"ที่ T,P คงที่ X₂ {v['x2_volume']} cm³ กับ Y₃ {v['y3_volume']} cm³ ให้แก๊ส Z เพียงชนิดเดียว {v['product_volume']} cm³ สูตร Z คือข้อใด",
            choices,
            answer,
            "สูตรโมเลกุลจากปริมาตรแก๊ส",
            "ใช้ปริมาตรเป็นอัตราส่วนโมลแล้วดุลอะตอม X และ Y",
            mistakes,
        )


@question_type(
    "chem.posn2562_q46",
    display_name={"th": "สูตรเอมพิริคัลจากไฮโดรลิซิส"},
    level=LEVEL,
    subject="เคมี",
    topic="สูตรเอมพิริคัลและดุลมวล",
)
class ReviewedQuestion46(_Base):
    def build(self, rng, **params):
        v = rng.choice((q46.PARAMS, *q46.VARIANTS))
        ans = q46.solve(**v)
        base = ("AXZ", "AXZ₂", "AXZ₃", "AXZ₅")
        errors = ("underestimates_z_ratio", "misses_one_z", "correct", "overestimates_z_ratio")
        answer = ((1, 1, 1), (1, 1, 2), (1, 1, 3), (1, 1, 5)).index(ans)
        choices = base
        mistakes = errors
        return _question(
            46,
            f"สาร A,X,Z มวล {v['sample_g']} g ให้ H₃AO₄ {v['acid_g']} g และ HZ {v['hz_g']} g เมื่อไฮโดรลิซิส; มวลอะตอม A={v['a_mass']}, X={v['x_mass']}, Z={v['z_mass']}. สูตรเอมพิริคัลคือข้อใด",
            choices,
            answer,
            "สูตรเอมพิริคัลและดุลมวล",
            "หาโมล A จาก H₃AO₄ และโมล Z จาก HZ; X ได้จากมวลที่เหลือ",
            mistakes,
        )


@question_type(
    "chem.posn2562_q47",
    display_name={"th": "ร้อยละผลได้ของ NO"},
    level=LEVEL,
    subject="เคมี",
    topic="สารกำหนดปริมาณและร้อยละผลได้",
)
class ReviewedQuestion47(_Base):
    def build(self, rng, **params):
        v = rng.choice((q47.PARAMS, *q47.VARIANTS))
        ans = q47.solve(**v)
        base = tuple(str(round(ans * f)) for f in (0.48, 0.64, 0.8, 1))
        errors = (
            "uses_wrong_nh3_ratio",
            "miscomputes_limiting_o2",
            "undercounts_theoretical_no",
            "correct",
        )
        answer = 3
        choices = base
        mistakes = errors
        return _question(
            47,
            f"4NH₃ + 5O₂ → 4NO + 6H₂O: ใช้ NH₃ {v['nh3_g']} g และ O₂ {v['o2_g']} g ได้ NO จริง {v['no_g']} g ร้อยละผลได้เท่าใด",
            choices,
            answer,
            "สารกำหนดปริมาณและร้อยละผลได้",
            "เทียบโมลสารตั้งต้นกับ 4:5 แล้วหารผลได้จริงด้วยผลได้ตามทฤษฎี",
            mistakes,
        )


@question_type(
    "chem.posn2562_q48",
    display_name={"th": "องค์ประกอบกรดจากการเผาไหม้"},
    level=LEVEL,
    subject="เคมี",
    topic="องค์ประกอบธาตุจากการเผาไหม้",
)
class ReviewedQuestion48(_Base):
    def build(self, rng, **params):
        v = rng.choice((q48.PARAMS, *q48.VARIANTS))
        base = ("I และ II", "I และ III", "II และ III", "I, II และ III")
        errors = (
            "overstates_c_h_ratio",
            "miscomputes_oxygen_fraction",
            "correct",
            "accepts_all_composition_claims",
        )
        order = v["order"]
        choices = tuple(base[i] for i in order)
        mistakes = tuple(errors[i] for i in order)
        answer = q48.solve(**v)
        return _question(
            48,
            f"เผากรด C,H,O {v['sample_mg']:.2f} mg ได้ CO₂ {v['co2_mg']:.2f} mg และ H₂O {v['h2o_mg']:.2f} mg: I ร้อยละ C มากกว่า H ราว 8 เท่า; II O เท่ากับ 53.3%; III มี C 1.6 mg ข้อใดถูก",
            choices,
            answer,
            "องค์ประกอบธาตุจากการเผาไหม้",
            "มวล C = 12/44 ของ CO₂; มวล H = 2/18 ของ H₂O",
            mistakes,
        )


@question_type("chem.posn2562_q49", display_name={"th": 'เผาไพไรต์ให้ซัลเฟอร์ไดออกไซด์'},
               level=LEVEL, subject="เคมี", topic='สโตอิชิโอเมทรีแร่และร้อยละโดยมวล')
class ReviewedQuestion49(_Base):
    def build(self, rng, **params):
        v = rng.choice((q49.PARAMS, *q49.VARIANTS))
        ans = q49.solve(**v)
        base = tuple(str(round(x,2)) for x in (ans/4,ans,ans*10,ans*20))
        errors = ('forgets_second_sulfur_and_fraction', 'correct', 'treats_percent_as_half', 'omits_percent_conversion')
        choices = base
        mistakes = errors
        answer = 1
        return _question(49, f'ตัวอย่างแร่ {v["sample_g"]} g มี FeS₂ {v["pyrite_percent"]}% โดยมวล; เผาจนสมบูรณ์ให้ Fe₂O₃ และ SO₂ ได้ SO₂ กี่กรัม', choices, answer, 'สโตอิชิโอเมทรีแร่และร้อยละโดยมวล',
                         'ดุล 4FeS₂ + 11O₂ → 2Fe₂O₃ + 8SO₂', mistakes)


@question_type("chem.posn2562_q50", display_name={"th": 'ยูเรียกับสารกำหนดปริมาณ'},
               level=LEVEL, subject="เคมี", topic='สารกำหนดปริมาณและยูเรีย')
class ReviewedQuestion50(_Base):
    def build(self, rng, **params):
        v = rng.choice((q50.PARAMS, *q50.VARIANTS))
        base = ('NH₃ ถูกใช้ 4 mol','CO₂ เหลือ 22 g','ได้ยูเรียเพียง 75 g','NH₃ เป็นสารกำหนดปริมาณ')
        errors = ('confuses_ammonia_consumption', 'miscounts_co2_excess', 'correct', 'misidentifies_limiting_reagent')
        order = v["order"]
        choices = tuple(base[i] for i in order)
        mistakes = tuple(errors[i] for i in order)
        answer = q50.solve(**v)
        return _question(50, '2NH₃ + CO₂ → (NH₂)₂CO + H₂O; เริ่ม NH₃ 68 g และ CO₂ 2.5 mol ข้อใดผิด', choices, answer, 'สารกำหนดปริมาณและยูเรีย',
                         'เทียบ NH₃ 4 mol กับอัตราส่วน 2:1 ก่อนหามวลยูเรีย', mistakes)


@question_type("chem.posn2562_q51", display_name={"th": 'คลอไรด์ในสารละลายผสม'},
               level=LEVEL, subject="เคมี", topic='การตกตะกอนและความเข้มข้น')
class ReviewedQuestion51(_Base):
    def build(self, rng, **params):
        v = rng.choice((q51.PARAMS, *q51.VARIANTS))
        ans = q51.solve(**v)
        base = tuple(str(round(ans*k,2)) for k in (1,2,3,4))
        errors = ('correct', 'forgets_two_chlorides', 'triples_calcium_chloride', 'quadruples_calcium_chloride')
        choices = base
        mistakes = errors
        answer = 0
        return _question(51, f'สารผสม HCl {v["hcl_m"]} M กับ CaCl₂: ตัวอย่าง {v["aliquot_l"]*1000:g} mL ให้ AgCl {v["agcl_g"]} g เมื่อตกตะกอนด้วย AgNO₃ เกินพอ. CaCl₂ มีกี่ g/L', choices, answer, 'การตกตะกอนและความเข้มข้น',
                         'คลอไรด์จาก HCl ต้องหักจากคลอไรด์รวมก่อนหารสองเพื่อหา CaCl₂', mistakes)


@question_type("chem.posn2562_q52", display_name={"th": 'ละลายเบสหลังเปลี่ยนเกลือ'},
               level=LEVEL, subject="เคมี", topic='ความสามารถละลายและดุลมวล')
class ReviewedQuestion52(_Base):
    def build(self, rng, **params):
        v = rng.choice((q52.PARAMS, *q52.VARIANTS))
        ans = q52.solve(**v)
        base = tuple(str(round(ans*k,2)) for k in (0.25,0.5,0.75,1))
        errors = ('forgets_salt_solubility', 'halves_required_dilution', 'ignores_molar_mass_conversion', 'correct')
        choices = base
        mistakes = errors
        answer = 3
        return _question(52, f'เกลือ [R₃NH]Cl ละลายสูงสุด {v["salt_sol_g_l"]} g/L ในน้ำ {v["sample_l"]} L; เปลี่ยนเป็น R₃N ทั้งหมดซึ่งละลายได้ {v["base_sol_g_l"]} g/L. M(R₃N)={v["base_molar"]}, M(เกลือ)={v["salt_molar"]}. ต้องใช้น้ำทั้งหมดกี่ลิตร', choices, answer, 'ความสามารถละลายและดุลมวล',
                         'แปลงมวลเกลือเป็นโมล แล้วคูณมวลโมลาร์ R₃N ก่อนหารความสามารถละลาย', mistakes)


@question_type("chem.posn2562_q53", display_name={"th": 'หน่วยความเข้มข้นกรดแอซีติก'},
               level=LEVEL, subject="เคมี", topic='โมลาลิตีและองค์ประกอบสารละลาย')
class ReviewedQuestion53(_Base):
    def build(self, rng, **params):
        v = rng.choice((q53.PARAMS, *q53.VARIANTS))
        base = ('น้ำมีมวล 600 g','กรดมี 60% โดยมวล','ความเข้มข้นเท่ากับ 25 mol/kg','กรดมี 69% โดยโมล')
        errors = ('miscomputes_water_mass', 'miscomputes_mass_percent', 'confuses_molarity_molality', 'correct')
        order = v["order"]
        choices = tuple(base[i] for i in order)
        mistakes = tuple(errors[i] for i in order)
        answer = q53.solve(**v)
        return _question(53, 'CH₃COOH 15 M ปริมาตร 1 L ความหนาแน่น 1.50 g/mL: ข้อใดผิด', choices, answer, 'โมลาลิตีและองค์ประกอบสารละลาย',
                         'หามวลสารละลาย 1500 g และมวลกรด 900 g; โมลน้ำคือ 600/18', mistakes)


@question_type("chem.posn2562_q54", display_name={"th": 'โมลาริตีเบนซีนในตัวทำละลายโทลูอีน'},
               level=LEVEL, subject="เคมี", topic='โมลาริตีสารละลายผสม')
class ReviewedQuestion54(_Base):
    def build(self, rng, **params):
        v = rng.choice((q54.PARAMS, *q54.VARIANTS))
        ans = q54.solve(**v)
        base = (str(ans),str(round((v['benzene_ml']*v['benzene_density']/v['benzene_molar'])/(v['toluene_ml']/1000),2)),str(round((v['toluene_ml']*.9/92)/((v['benzene_ml']+v['toluene_ml'])/1000),2)),str(round(ans+(v['toluene_ml']*.9/92)/((v['benzene_ml']+v['toluene_ml'])/1000),2)))
        errors = ('correct', 'uses_solvent_volume', 'reports_toluene_molarity', 'counts_both_solutes')
        choices = base
        mistakes = errors
        answer = 0
        return _question(54, f'ผสมเบนซีน {v["benzene_ml"]} mL กับโทลูอีน {v["toluene_ml"]} mL โดยถือว่าปริมาตรรวมบวกตรงกัน เบนซีนมีความหนาแน่น {v["benzene_density"]} g/mL และ M={v["benzene_molar"]}; โทลูอีนมีความหนาแน่น 0.900 g/mL และ M=92. โมลาริตีของเบนซีนเท่าใด', choices, answer, 'โมลาริตีสารละลายผสม',
                         'โมลเบนซีน = มวลเบนซีน/78; หารปริมาตรรวมเป็นลิตร', mistakes)


@question_type("chem.posn2562_q55", display_name={"th": 'เปรียบเทียบโมลาลิตีที่ร้อยละมวลเท่ากัน'},
               level=LEVEL, subject="เคมี", topic='โมลาลิตีและมวลโมลาร์')
class ReviewedQuestion55(_Base):
    def build(self, rng, **params):
        v = rng.choice((q55.PARAMS, *q55.VARIANTS))
        base = ('กรดแอซีติก > เอทานอล > NaOH','เอทานอล > NaOH > กรดแอซีติก','NaOH > กรดแอซีติก > เอทานอล','NaOH > เอทานอล > กรดแอซีติก')
        errors = ('ranks_by_molar_mass', 'swaps_naoh_ethanol', 'swaps_acid_ethanol', 'correct')
        order = v["order"]
        choices = tuple(base[i] for i in order)
        mistakes = tuple(errors[i] for i in order)
        answer = q55.solve(**v)
        return _question(55, f'สารละลายในน้ำทุกชนิดเข้มข้น {v["percent"]}% โดยมวล; M(NaOH)=40, M(C₂H₅OH)=46, M(CH₃COOH)=60. ลำดับโมลาลิตีจากมากไปน้อยคือข้อใด', choices, answer, 'โมลาลิตีและมวลโมลาร์',
                         'ที่ร้อยละมวลเท่ากัน มวลน้ำเท่ากัน; เปรียบเทียบจำนวนโมลของตัวถูกละลาย', mistakes)


@question_type("chem.posn2562_q56", display_name={"th": 'เตรียมสารละลายปรอทไนเตรต'},
               level=LEVEL, subject="เคมี", topic='ร้อยละมวลต่อปริมาตรและสูตรเกลือ')
class ReviewedQuestion56(_Base):
    def build(self, rng, **params):
        v = rng.choice((q56.PARAMS, *q56.VARIANTS))
        ans = q56.solve(**v)
        hg_g = v["hg_percent_wv"] * v["volume_l"] * 10
        base = tuple(str(round(x,2)) for x in (ans-hg_g,hg_g,hg_g+hg_g*62/v['hg_atomic'],ans))
        errors = ('counts_only_nitrate_mass', 'uses_hg_mass_as_salt', 'forgets_second_nitrate', 'correct')
        choices = base
        mistakes = errors
        answer = 3
        return _question(56, f'เตรียม Hg(NO₃)₂ {v["volume_l"]} L ให้มี Hg {v["hg_percent_wv"]}% มวลต่อปริมาตร; Hg={v["hg_atomic"]}, N=14, O=16. ต้องชั่ง Hg(NO₃)₂ กี่กรัม', choices, answer, 'ร้อยละมวลต่อปริมาตรและสูตรเกลือ',
                         'คิดมวล Hg จาก g ต่อ 100 mL แล้วคูณอัตราส่วน M(Hg(NO₃)₂)/M(Hg)', mistakes)


@question_type("chem.posn2562_q57", display_name={"th": 'เจือจางสารละลายโซเดียมไฮดรอกไซด์'},
               level=LEVEL, subject="เคมี", topic='การเจือจางจากร้อยละมวล')
class ReviewedQuestion57(_Base):
    def build(self, rng, **params):
        v = rng.choice((q57.PARAMS, *q57.VARIANTS))
        ans = q57.solve(**v)
        base = tuple(str(round(x,2)) for x in (ans*10/9,ans,ans/2,ans*4/9))
        errors = ('ignores_stock_volume_in_total', 'correct', 'halves_solute_amount', 'overdilutes_solution')
        choices = base
        mistakes = errors
        answer = 1
        return _question(57, f'NaOH {v["stock_percent"]}% โดยมวล ความหนาแน่น {v["density"]} g/mL ปริมาตร {v["stock_ml"]} mL; เติมน้ำ {v["water_ml"]} mL (ถือว่าปริมาตรบวกตรงกัน) โมลาริตีสุดท้ายเท่าใด', choices, answer, 'การเจือจางจากร้อยละมวล',
                         'มวล NaOH = ปริมาตรตั้งต้น × ความหนาแน่น × ร้อยละมวล', mistakes)


@question_type("chem.posn2562_q58", display_name={"th": 'จุดเยือกแข็งของสารละลายสองชนิด'},
               level=LEVEL, subject="เคมี", topic='การลดจุดเยือกแข็ง')
class ReviewedQuestion58(_Base):
    def build(self, rng, **params):
        v = rng.choice((q58.PARAMS, *q58.VARIANTS))
        ans = q58.solve(**v)
        wrong = round(ans * 0.6, 2)
        base = (f'X ต่ำกว่า Y {wrong} °C',f'Y ต่ำกว่า X {wrong} °C',f'X ต่ำกว่า Y {ans} °C',f'Y ต่ำกว่า X {ans} °C')
        errors = ('reverses_freezing_order_small', 'uses_wrong_molality_difference', 'reverses_freezing_order', 'correct')
        choices = base
        mistakes = errors
        answer = 3
        return _question(58, f'X ในน้ำ {v["x_percent"]}% โดยมวล M={v["x_molar"]}; Y ในน้ำ {v["y_percent"]}% M={v["y_molar"]}. เป็นสารไม่แตกตัวและ Kf น้ำ={v["kf"]} °C·kg/mol; จุดเยือกแข็งต่างกันอย่างไร', choices, answer, 'การลดจุดเยือกแข็ง',
                         'คำนวณโมลาลิตีจากตัวถูกละลายต่อมวลน้ำ แล้วใช้ ΔTf=Kf m', mistakes)


@question_type("chem.posn2562_q59", display_name={"th": 'จุดเยือกแข็งเท่ากันของสองสารละลาย'},
               level=LEVEL, subject="เคมี", topic='สมบัติคอลลิเกทีฟและโมลาลิตี')
class ReviewedQuestion59(_Base):
    def build(self, rng, **params):
        v = rng.choice((q59.PARAMS, *q59.VARIANTS))
        ans = q59.solve(**v)
        base = tuple(str(round(ans*k,2)) for k in (1/9,1/4,1,2.25))
        errors = ('uses_molar_ratio_without_water', 'uses_half_required_moles', 'correct', 'overcounts_glucose_moles')
        choices = base
        mistakes = errors
        answer = 2
        return _question(59, f'เอทิลีนไกลคอล {v["eg_g"]} g (M={v["eg_molar"]}) ในน้ำ {v["eg_water_g"]} g มีจุดเยือกแข็งเท่ากับกลูโคส (M={v["glucose_molar"]}) ในน้ำ {v["glucose_water_g"]} g; ต้องใช้กลูโคสกี่กรัม', choices, answer, 'สมบัติคอลลิเกทีฟและโมลาลิตี',
                         'สารไม่แตกตัวที่จุดเยือกแข็งเท่ากันมีโมลาลิตีเท่ากัน', mistakes)


@question_type("chem.posn2562_q60", display_name={"th": 'จุดเดือดกับจุดเยือกแข็ง'},
               level=LEVEL, subject="เคมี", topic='ค่าคงที่คอลลิเกทีฟของน้ำ')
class ReviewedQuestion60(_Base):
    def build(self, rng, **params):
        v = rng.choice((q60.PARAMS, *q60.VARIANTS))
        ans = q60.solve(**v)
        wrong = round((v["boiling_c"] - 100) * v["kb"] / v["kf"], 2)
        base = tuple(str(x) for x in (ans,-wrong,wrong,-ans))
        errors = ('correct', 'uses_inverse_k_ratio_negative', 'uses_inverse_k_ratio_positive', 'reports_freezing_rise')
        choices = base
        mistakes = errors
        answer = 0
        return _question(60, f'สารละลายไม่แตกตัวในน้ำเดือดที่ {v["boiling_c"]} °C; ให้ Kb={v["kb"]}, Kf={v["kf"]} °C·kg/mol จุดเยือกแข็งคือเท่าใด', choices, answer, 'ค่าคงที่คอลลิเกทีฟของน้ำ',
                         'ΔTb=Kb m และ ΔTf=Kf m จึง ΔTf=ΔTb Kf/Kb', mistakes)


@question_type("chem.posn2562_q61", display_name={"th": 'การจัดอิเล็กตรอนของ Tc3+'},
               level=LEVEL, subject="เคมี", topic='การจัดอิเล็กตรอนของไอออนแทรนซิชัน')
class ReviewedQuestion61(_Base):
    def build(self, rng, **params):
        v = rng.choice((q61.PARAMS, *q61.VARIANTS))
        base = ('[Kr] 4d⁵','[Kr] 4d³5s¹','[Kr] 4d⁴','[Kr] 4d²5s²')
        errors = ('removes_only_5s', 'leaves_5s_electron', 'correct', 'removes_4d_before_5s')
        order = v["order"]
        choices = tuple(base[i] for i in order)
        mistakes = tuple(errors[i] for i in order)
        answer = q61.solve(**v)
        return _question(61, f'ธาตุ X มีเลขมวล {v["mass"]} และนิวตรอน {v["neutrons"]}; การจัดอิเล็กตรอนของ X³⁺ คือข้อใด', choices, answer, 'การจัดอิเล็กตรอนของไอออนแทรนซิชัน',
                         'เลขอะตอมคือ A−N; ธาตุ 43 คือ Tc และดึง 5s ก่อน 4d', mistakes)


@question_type("chem.posn2562_q62", display_name={"th": 'เลขออกซิเดชันของไนโตรเจน'},
               level=LEVEL, subject="เคมี", topic='เลขออกซิเดชัน')
class ReviewedQuestion62(_Base):
    def build(self, rng, **params):
        v = rng.choice((q62.PARAMS, *q62.VARIANTS))
        base = ('+5, −3, −2, +1','+3, −3, −2, +1','+5, +3, −2, +1','+5, −3, −1, +2')
        errors = ('correct', 'miscounts_nitrate_charge', 'miscounts_ammonium_charge', 'ignores_average_nitrous_oxide')
        order = v["order"]
        choices = tuple(base[i] for i in order)
        mistakes = tuple(errors[i] for i in order)
        answer = q62.solve(**v)
        return _question(62, 'หาเลขออกซิเดชัน N ใน NO₃⁻, NH₄⁺, N₂H₄ และค่าเฉลี่ยของ N ใน N₂O ตามลำดับ', choices, answer, 'เลขออกซิเดชัน',
                         'ให้ O=−2 และ H=+1 แล้วดุลผลรวมเลขออกซิเดชันกับประจุ', mistakes)


@question_type("chem.posn2562_q63", display_name={"th": 'หมู่ธาตุและพลังงานไอออไนเซชัน'},
               level=LEVEL, subject="เคมี", topic='การจัดอิเล็กตรอนและแนวโน้มคาบ')
class ReviewedQuestion63(_Base):
    def build(self, rng, **params):
        v = rng.choice((q63.PARAMS, *q63.VARIANTS))
        base = ('A, D','D, A','E, A','D, G')
        errors = ('confuses_oxygen_group', 'correct', 'treats_excited_sc_as_group13', 'chooses_sodium_highest_ie')
        order = v["order"]
        choices = tuple(base[i] for i in order)
        mistakes = tuple(errors[i] for i in order)
        answer = q63.solve(**v)
        return _question(63, 'กำหนด A:1s²2s²2p⁴; D:[Ne]3s²3p¹; E:[Ar]4s²4p¹ (สถานะกระตุ้น); G:[Ne]3s¹. คู่ใดให้ธาตุหมู่ 13 และธาตุที่ใช้พลังงานมากสุดในการเสียอิเล็กตรอนแรก ตามลำดับ', choices, answer, 'การจัดอิเล็กตรอนและแนวโน้มคาบ',
                         'นับอิเล็กตรอนทั้งหมดของ E แม้อยู่สถานะกระตุ้น; เปรียบเทียบ IE₁', mistakes)


@question_type("chem.posn2562_q64", display_name={"th": 'สมการไอออนิกสุทธิของตะกอน'},
               level=LEVEL, subject="เคมี", topic='ปฏิกิริยาการตกตะกอน')
class ReviewedQuestion64(_Base):
    def build(self, rng, **params):
        v = rng.choice((q64.PARAMS, *q64.VARIANTS))
        base = ('I Ca²⁺+CO₃²⁻→CaCO₃; II Al³⁺+Cl⁻→AlCl₃; III Ba²⁺+SO₄²⁻→BaSO₄','I Ca²⁺+CO₃²⁻→CaCO₃; III Ba²⁺+SO₄²⁻→BaSO₄; IV Sr²⁺+HPO₄²⁻→SrHPO₄','I Ca²⁺+CO₃²⁻→CaCO₃; IV Sr²⁺+HPO₄²⁻→SrHPO₄; V Mg²⁺+Cl⁻→MgCl₂','II Al³⁺+Cl⁻→AlCl₃; III Ba²⁺+SO₄²⁻→BaSO₄; V Mg²⁺+Cl⁻→MgCl₂')
        errors = ('assumes_alcl3_precipitates', 'correct', 'assumes_mgcl2_precipitates', 'ignores_calcium_carbonate')
        order = v["order"]
        choices = tuple(base[i] for i in order)
        mistakes = tuple(errors[i] for i in order)
        answer = q64.solve(**v)
        return _question(64, 'ผสม I CaCl₂+Na₂CO₃; II Al₂(SO₄)₃+HCl; III Ba(NO₃)₂+Na₂SO₄; IV SrCl₂+Na₂HPO₄; V Mg(NO₃)₂+KCl. ชุดใดมีตะกอน และสมการไอออนิกสุทธิข้อใดถูก', choices, answer, 'ปฏิกิริยาการตกตะกอน',
                         'คาร์บอเนตของ Ca และซัลเฟตของ Ba ไม่ละลาย; SrHPO₄ ตกตะกอน', mistakes)


@question_type("chem.posn2562_q65", display_name={"th": 'ครึ่งชีวิตและมวลคงเหลือ'},
               level=LEVEL, subject="เคมี", topic='การสลายกัมมันตรังสี')
class ReviewedQuestion65(_Base):
    def build(self, rng, **params):
        v = rng.choice((q65.PARAMS, *q65.VARIANTS))
        ans = q65.solve(**v)
        base = (f'{ans[0]} เดือน; {ans[1]} mg',f'{ans[0]} เดือน; {round(ans[1]*2,3)} mg',f'{round(ans[0]*2,2)} เดือน; {ans[1]} mg',f'{round(ans[0]*2,2)} เดือน; {round(ans[1]*2,3)} mg')
        errors = ('correct', 'one_fewer_halving', 'doubles_half_life', 'doubles_both_results')
        choices = base
        mistakes = errors
        answer = 0
        return _question(65, f'ไอโซโทปเริ่ม {v["start_mg"]} mg ผ่าน 12 เดือนเหลือ {v["after_12_mg"]} mg ครึ่งชีวิตกี่เดือน และเมื่อครบ 18 เดือนเหลือกี่ mg', choices, answer, 'การสลายกัมมันตรังสี',
                         'นับว่ามวลลดลงครึ่งหนึ่งกี่ครั้งใน 12 เดือน แล้วต่อไปถึงเดือนที่ 18', mistakes)


@question_type("chem.posn2562_q66", display_name={"th": 'พลังงานพันธะ C=O จากเอนทัลปี'},
               level=LEVEL, subject="เคมี", topic='พลังงานพันธะและเอนทัลปี')
class ReviewedQuestion66(_Base):
    def build(self, rng, **params):
        v = rng.choice((q66.PARAMS, *q66.VARIANTS))
        ans = q66.solve(**v)
        base = tuple(str(x) for x in (ans-v['c_c'],v['c_triple_o']-v['c_c'],ans,v['c_triple_o']))
        errors = ('subtracts_c_c_twice', 'drops_reaction_enthalpy', 'correct', 'uses_co_triple_bond')
        choices = base
        mistakes = errors
        answer = 2
        return _question(66, f'CH₃OH + CO → CH₃COOH มี ΔH={v["delta_h"]} kJ/mol; จากตารางพันธะ C–C={v["c_c"]} และ C≡O={v["c_triple_o"]} kJ/mol (พันธะ C–H, C–O, O–H เหมือนกันทั้งสองด้าน) พลังงานพันธะ C=O คือเท่าใด', choices, answer, 'พลังงานพันธะและเอนทัลปี',
                         'ΔH = ผลรวมพันธะที่แตก − ผลรวมพันธะที่เกิด; ตัดพันธะที่เหมือนกันสองข้าง', mistakes)


_SUPERSCRIPT = str.maketrans("0123456789-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
_SUBSCRIPT = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


def _sig3(value):
    """Three significant figures; large or tiny values as a × 10ⁿ."""
    if value != 0 and not 1e-3 <= abs(value) < 1e5:
        mantissa, exponent = f"{value:.2e}".split("e")
        return f"{mantissa} × 10{str(int(exponent)).translate(_SUPERSCRIPT)}"
    rounded = float(f"{value:.3g}")
    decimals = max(0, 2 - floor(log10(abs(rounded)))) if rounded else 2
    return f"{rounded:.{decimals}f}"


def _ion(formula):
    """NO2+ -> NO₂⁺, ClO3- -> ClO₃⁻; the one-atom ions are spelled out."""
    single = {"Cl-": "Cl⁻", "O2-": "O²⁻"}
    if formula in single:
        return single[formula]
    body, charge = formula[:-1], formula[-1]
    return body.translate(_SUBSCRIPT) + ("⁺" if charge == "+" else "⁻")


def _numeric(number, stem, values, mistakes, topic, hint):
    choices = tuple(_sig3(v) for v in values)
    return _question(number, stem, choices, 0, topic, hint, ("correct", *mistakes))


@question_type("chem.posn2562_q67", display_name={"th": 'จำนวนพันธะ C–Cl ที่เกิดขึ้น'},
               level=LEVEL, subject="เคมี", topic='โมลและจำนวนพันธะ')
class ReviewedQuestion67(_Base):
    def build(self, rng, **params):
        v = rng.choice((q67.PARAMS, *q67.VARIANTS))
        n, k = v["methane_mol"], v["chlorines"]
        product = {3: "CHCl₃", 2: "CH₂Cl₂"}[k]
        values = (q67.solve(**v), n * q67.AVOGADRO, n * k, 4 * n * q67.AVOGADRO)
        return _numeric(67, f'ใช้ CH₄ {n:.2f} mol ทำปฏิกิริยากับ Cl₂ โดยคาร์บอนทุกอะตอมกลายเป็น {product} ทั้งหมด จะเกิดพันธะ C–Cl ทั้งหมดกี่พันธะ (N_A = 6.02 × 10²³ mol⁻¹)',
                        values, ('one_bond_per_molecule', 'reports_moles_not_bonds', 'counts_all_four_carbon_bonds'),
                        'โมลและจำนวนพันธะ', f'1 โมเลกุล {product} มีพันธะ C–Cl {k} พันธะ; จำนวนโมเลกุล = โมล × N_A')


@question_type("chem.posn2562_q68", display_name={"th": 'ไอออนหลายอะตอมจากการจัดอิเล็กตรอน'},
               level=LEVEL, subject="เคมี", topic='ไอออนหลายอะตอมจากการจัดอิเล็กตรอน')
class ReviewedQuestion68(_Base):
    def build(self, rng, **params):
        v = rng.choice((q68.PARAMS, *q68.VARIANTS))
        options = q68._with_anions(v["anions"])
        base = tuple(f'ไอออนบวก A–D: {_ion(c[0])}, {_ion(c[1])} | ไอออนลบ D–E: {_ion(c[2])}, {_ion(c[3])}' for c in options)
        errors = ('correct', 'offers_anions_as_cations', 'mixes_anion_into_cations', 'uses_other_and_single_element_ions')
        order = v["order"]
        choices = tuple(base[i] for i in order)
        mistakes = tuple(errors[i] for i in order)
        return _question(68, 'ธาตุ A: 1s² 2s² 2p³, D: 1s² 2s² 2p⁴, E: 1s² 2s² 2p⁶ 3s² 3p⁵ ข้อใดให้ไอออนบวกที่ประกอบด้วยธาตุ A และ D สองชนิด และไอออนลบที่ประกอบด้วยธาตุ D และ E สองชนิด ได้ถูกต้อง',
                         choices, q68.solve(**v), 'ไอออนหลายอะตอมจากการจัดอิเล็กตรอน',
                         'นับอิเล็กตรอนเพื่อหาเลขอะตอม: A=N, D=O, E=Cl; ไอออนต้องมีธาตุทั้งสองและมีประจุตามที่ถาม', mistakes)


@question_type("chem.posn2562_q69", display_name={"th": 'ปริมาตร N₂ จากถุงลมนิรภัย'},
               level=LEVEL, subject="เคมี", topic='ปริมาตรแก๊สจากการสลายตัว')
class ReviewedQuestion69(_Base):
    invent_numbers = True  # computed answer: near values on the short side cannot be right

    def build(self, rng, **params):
        v = rng.choice((q69.PARAMS, *q69.VARIANTS))
        n = v["mass_g"] / 65
        values = (q69.solve(**v), n * 22.4, 3 * n * 22.4, n * 2 / 3 * 22.4)
        return _numeric(69, f'NaN₃ {v["mass_g"]} g สลายตัวสมบูรณ์ตามสมการ 2NaN₃(s) → 2Na(s) + 3N₂(g) ถุงลมพองตัวด้วย N₂ กี่ลิตรที่ 0 °C ความดัน 1 atm (มวลอะตอม Na 23, N 14; แก๊ส 1 mol = 22.4 L)',
                        values, ('one_to_one_ratio', 'ignores_two_in_2nan3', 'inverts_mole_ratio'),
                        'ปริมาตรแก๊สจากการสลายตัว', 'mol N₂ = mol NaN₃ × 3/2; ที่ STP แก๊ส 1 mol มีปริมาตร 22.4 L')


@question_type("chem.posn2562_q70", display_name={"th": 'มวลโมเลกุลจากไอในกระบอกฉีดยา'},
               level=LEVEL, subject="เคมี", topic='มวลโมเลกุลจากกฎแก๊สอุดมคติ')
class ReviewedQuestion70(_Base):
    invent_numbers = True  # computed answer: near values on the short side cannot be right

    def build(self, rng, **params):
        v = rng.choice((q70.PARAMS, *q70.VARIANTS))
        value = q70.solve(**v)
        values = (value, value / 1000, value * 8.314 / q70.R, 1 / value)
        return _numeric(70, f'สารอินทรีย์ {v["mass_g"]:.2f} g ระเหยเป็นไอในกระบอกฉีดยาปริมาตร {v["volume_cm3"]} cm³ ที่ {v["temperature_k"]} K มีความดัน {v["pressure_atm"]:.2f} atm มวลโมเลกุลของสารนี้เป็นเท่าใด (g/mol) ใช้ R = 0.0821 L·atm/(mol·K)',
                        values, ('keeps_volume_in_cm3', 'uses_si_gas_constant', 'inverts_ideal_gas_relation'),
                        'มวลโมเลกุลจากกฎแก๊สอุดมคติ', 'PV = (m/M)RT ⇒ M = mRT/(PV) โดยแปลง V เป็น dm³')


@question_type("chem.posn2562_q71", display_name={"th": 'ร้อยละโดยมวลของ X ใน XZ₂'},
               level=LEVEL, subject="เคมี", topic='ร้อยละโดยมวลในสารประกอบ')
class ReviewedQuestion71(_Base):
    invent_numbers = True  # computed answer: near values on the short side cannot be right

    def build(self, rng, **params):
        v = rng.choice((q71.PARAMS, *q71.VARIANTS))
        p = v["percent"]
        values = (q71.solve(**v), 100 / (1 + 2 * (100 - p) / p), p / 2, p)
        return _numeric(71, f'ร้อยละโดยมวลของ X ใน X₂Z เท่ากับ {p:.1f} ร้อยละโดยมวลของ X ใน XZ₂ เป็นเท่าใด',
                        values, ('ignores_two_in_xz2', 'halves_percentage', 'keeps_same_percentage'),
                        'ร้อยละโดยมวลในสารประกอบ', 'จาก X₂Z หาอัตราส่วนมวลอะตอม Z/X ก่อน แล้วคิด X/(X+2Z)')


@question_type("chem.posn2562_q72", display_name={"th": 'มวลแร่จากผลได้สองขั้นตอน'},
               level=LEVEL, subject="เคมี", topic='ร้อยละผลได้สองขั้นตอน')
class ReviewedQuestion72(_Base):
    invent_numbers = True  # computed answer: near values on the short side cannot be right

    def build(self, rng, **params):
        v = rng.choice((q72.PARAMS, *q72.VARIANTS))
        y1, y2 = v["roast_yield"], v["reduce_yield"]
        ideal = v["target_g"] / v["metal"] * (v["metal"] + 32)
        values = (q72.solve(**v), ideal, ideal * y1 * y2, ideal / y2)
        return _numeric(72, f'ถลุงแร่ XS (มวลอะตอม X = {v["metal"]}, S = 32) สองขั้น: XS + O₂ → XO + SO₂ ผลได้ร้อยละ {y1 * 100:.1f} แล้ว XO + CO → X + CO₂ ผลได้ร้อยละ {y2 * 100:.1f} ถ้าต้องการ X {v["target_g"]:.1f} g ต้องใช้แร่ XS กี่กรัม',
                        values, ('ignores_yields', 'multiplies_by_yields', 'uses_one_yield'),
                        'ร้อยละผลได้สองขั้นตอน', 'ผลได้รวม = ผลได้ขั้น 1 × ผลได้ขั้น 2; mol XS = mol X ÷ ผลได้รวม')


@question_type("chem.posn2562_q73", display_name={"th": 'ร้อยละสารเจือปนจากมวลไนเทรต'},
               level=LEVEL, subject="เคมี", topic='ดุลมวลและสารเจือปน')
class ReviewedQuestion73(_Base):
    invent_numbers = True  # computed answer: near values on the short side cannot be right

    def build(self, rng, **params):
        v = rng.choice((q73.PARAMS, *q73.VARIANTS))
        value = q73.solve(**v)
        only_na = (v["sample_g"] - v["nitrate_g"] / 170 * 62) / v["sample_g"] * 100
        only_k = (v["sample_g"] - v["nitrate_g"] / 202 * 94) / v["sample_g"] * 100
        values = (value, 100 - value, only_na, only_k)
        return _numeric(73, f'สารตัวอย่าง {v["sample_g"]:.2f} g มีออกไซด์ปกติของ Na และของ K โมลเท่ากัน กับสารเจือปนที่ไม่ละลายใน HNO₃ เติม HNO₃ มากเกินพอ กรอง แล้วระเหยแห้งได้สารประกอบไนเทรต {v["nitrate_g"]:.2f} g สารเจือปนมีร้อยละโดยมวลเท่าใด (Na 23, K 39, N 14, O 16)',
                        values, ('reports_oxide_percent', 'assumes_only_sodium_oxide', 'assumes_only_potassium_oxide'),
                        'ดุลมวลและสารเจือปน', 'Na₂O + 2HNO₃ → 2NaNO₃ + H₂O และ K₂O + 2HNO₃ → 2KNO₃ + H₂O; ออกไซด์แต่ละชนิด n mol ให้ไนเทรต 2n mol')


@question_type("chem.posn2562_q74", display_name={"th": 'ความเข้มข้น Cl⁻ ในสารละลายผสม'},
               level=LEVEL, subject="เคมี", topic='ความเข้มข้นไอออนในสารละลายผสม')
class ReviewedQuestion74(_Base):
    invent_numbers = True  # computed answer: near values on the short side cannot be right

    def build(self, rng, **params):
        v = rng.choice((q74.PARAMS, *q74.VARIANTS))
        c1, v1, c2, v2 = v["nh4cl_m"], v["nh4cl_cm3"], v["fecl3_m"], v["fecl3_cm3"]
        values = (q74.solve(**v), (c1 * v1 + c2 * v2) / (v1 + v2), c1 + 3 * c2, c1 + c2)
        return _numeric(74, f'ผสม NH₄Cl {c1:.2f} mol/dm³ {v1} cm³ กับ FeCl₃ {c2:.2f} mol/dm³ {v2} cm³ โดยไม่เกิดปฏิกิริยา ความเข้มข้นของ Cl⁻ ในสารละลายผสมเป็นเท่าใด (mol/dm³)',
                        values, ('ignores_three_chloride_per_fecl3', 'ignores_dilution', 'adds_concentrations'),
                        'ความเข้มข้นไอออนในสารละลายผสม', 'รวมโมล Cl⁻ จากทั้งสองสาร (FeCl₃ ให้ 3 Cl⁻) แล้วหารด้วยปริมาตรรวม')


_Q75_FORMULAS = ("C₄H₆NO₂", "C₈H₁₂N₂O₄", "C₁₂H₁₈N₃O₆", "C₁₆H₂₄N₄O₈")


@question_type("chem.posn2562_q75", display_name={"th": 'สูตรโมเลกุลจากการเพิ่มจุดเดือด'},
               level=LEVEL, subject="เคมี", topic='สูตรโมเลกุลจากการเพิ่มจุดเดือด')
class ReviewedQuestion75(_Base):
    def build(self, rng, **params):
        v = rng.choice((q75.PARAMS, *q75.VARIANTS))
        n = q75.solve(**v)
        mistakes = tuple("correct" if k == n else f"gives_multiple_{k}" for k in range(1, 5))
        return _question(75, f'สารอินทรีย์มีสูตรเอมพิริคัล C₄H₆NO₂ ละลาย {v["mass_g"]:.2f} g ในเอทานอล {v["solvent_g"]:.2f} g ได้สารละลายจุดเดือด {v["boiling"]:.2f} °C (เอทานอลเดือด {v["pure"]} °C, K_b = {v["kb"]} °C/m) สูตรโมเลกุลคือข้อใด',
                         _Q75_FORMULAS, n - 1, 'สูตรโมเลกุลจากการเพิ่มจุดเดือด',
                         'ΔT_b = K_b·m ⇒ m; mol = m × kg ตัวทำละลาย; M = มวล/mol แล้วหาร 100 g/mol ของสูตรเอมพิริคัล', mistakes)

