"""Knowledge claims for the university course exams, part 3 (re-runnable, idempotent).

The other ten Suranaree papers: the Calculus I midterm of 1/2540 (bound with a
Numerical Methods midterm in one scan), two Calculus II finals and seven
Calculus III finals, which at Suranaree cover multiple integrals and
differential equations. New units go into the calculus topic files of part 2
and into three new ones: differential equations at แคลคูลัส 2 (the level of
the existing ODE sets), Laplace transforms at แคลคูลัส 3 and numerical methods
at แคลคูลัส 1 (beside Newton's method). Items whose skill a part 2 unit or a
school unit already names are tagged on that unit.
"""
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
_part1 = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_university1.py')))
write_topic = _part1['write_topic']

C1_40 = 'มทส. 103101 กลางภาค 1/2540/'
NM_40 = 'มทส. 103202 กลางภาค 1/2540/'
C2_51 = 'มทส. 103102 ปลายภาค 3/2551/'
C2_53 = 'มทส. 103102 ปลายภาค 2/2553/'
C3_48 = 'มทส. 103105 ปลายภาค 1/2548/'
C3_49 = 'มทส. 103105 ปลายภาค 1/2549/'
C3_51 = 'มทส. 103105 ปลายภาค 1/2551/'
C3_51B = 'มทส. 103105 ปลายภาค 2/2551/'
C3_53 = 'มทส. 103105 ปลายภาค 1/2553/'
C3_54 = 'มทส. 103105 ปลายภาค 1/2554/'
C3_55 = 'มทส. 103105 ปลายภาค 1/2555/'

# (file slug, topic, level, new_topic)
LIMITS1 = ('calculus1-limits-derivatives', 'ลิมิต', 'แคลคูลัส 1', False)
APPS1 = ('calculus1-derivative-applications', 'การประยุกต์ของอนุพันธ์', 'แคลคูลัส 1', True)
DERIV1 = ('calculus1-derivative-rules', 'กฎการหาอนุพันธ์', 'แคลคูลัส 1', False)
NUMERIC1 = ('calculus1-numerical-methods', 'ระเบียบวิธีเชิงตัวเลข', 'แคลคูลัส 1', True)
VECTORS3 = ('calculus3-vectors-in-space', 'เวกเตอร์และเรขาคณิตในปริภูมิสามมิติ', 'แคลคูลัส 3', True)
ODE2 = ('calculus2-differential-equations', 'สมการเชิงอนุพันธ์เบื้องต้น', 'แคลคูลัส 2', False)
LAPLACE3 = ('calculus3-laplace-transform', 'การแปลงลาปลาซ', 'แคลคูลัส 3', True)

FILES, EXTEND = {}, {}


def u(file, slug, title, statement, claims, covered=()):
    """claims: [(prefix, item numbers)]."""
    slug_, topic, level, new_topic = file
    unit = dict(id='math.calculus.' + slug, kind='procedure', title=title, statement=statement,
                steps=['ระบุรูปแบบของโจทย์และเลือกวิธี', statement, 'ตรวจคำตอบโดยแทนค่ากลับหรือหาอนุพันธ์'],
                sources=[{'tag': p + str(n)} for p, ns in claims for n in ns],
                covered_by=list(covered))
    if new_topic:
        unit['new_topic'] = True
    FILES.setdefault((slug_, topic, level), []).append(unit)


def claim(prefix, mapping):
    for key, ns in mapping.items():
        EXTEND.setdefault(key, []).extend(prefix + str(n) for n in ns)


def units():
    u(LIMITS1, 'trig-limits', 'ลิมิตของฟังก์ชันตรีโกณมิติ',
      'ใช้ lim sin x/x = 1 เมื่อ x → 0 (เขียน 1 − cos 2x = 2 sin² x, tan x = sin x/cos x) '
      'และทฤษฎีบทการบีบเมื่อมีตัวประกอบที่มีขอบเขต เช่น |sin(·)| ≤ 1',
      [(C1_40, [7, 8, '25.1'])], ['math.lhopital_trig', 'math.squeeze_theorem'])
    u(LIMITS1, 'derivative-definition', 'นิยามอนุพันธ์และการหาอนุพันธ์ได้',
      'f′(a) = lim (f(a + h) − f(a))/h; f หาอนุพันธ์ได้ที่ a เมื่ออนุพันธ์ทางซ้ายเท่ากับทางขวา '
      '(กราฟไม่มีมุมแหลม ไม่ขาดตอน และไม่มีเส้นสัมผัสแนวดิ่ง); อ่านกราฟของ f′ จากความชันของ f',
      [(C1_40, [4, 12, 13, 14])])
    u(APPS1, 'related-rates', 'อัตราสัมพัทธ์',
      'เขียนความสัมพันธ์ระหว่างปริมาณ (เช่น V = (4/3)πr³) หาอนุพันธ์เทียบกับเวลาทั้งสองข้าง '
      'แล้วแทนค่าขณะที่กำหนด โดยระวังหน่วย',
      [(C1_40, [20, 21])], ['math.related_rates', 'math.related_rates_square'])
    u(APPS1, 'mean-value-theorem', 'ทฤษฎีบทค่ามัชฌิม',
      'ถ้า f ต่อเนื่องบน ⟦a, b⟧ และหาอนุพันธ์ได้บน (a, b) จะมี c ที่ f′(c) = (f(b) − f(a))/(b − a); '
      'ตรวจเงื่อนไขก่อนใช้ (|x − 4| หาอนุพันธ์ไม่ได้ที่ 4)',
      [(C1_40, [22, 23])], ['math.mean_value_theorem', 'math.mvt_c_value'])
    u(APPS1, 'curve-sketching', 'การร่างกราฟด้วยอนุพันธ์',
      'หาเส้นกำกับแนวนอน (ลิมิตที่อนันต์) และแนวตั้ง (ตัวส่วนเป็นศูนย์) ช่วงเพิ่ม-ลดจากเครื่องหมายของ f′ '
      'ค่าสุดขีดสัมพัทธ์จากการเปลี่ยนเครื่องหมายของ f′ และจุดเปลี่ยนเว้าจากการเปลี่ยนเครื่องหมายของ f″',
      [(C1_40, [24] + [f'26.{k}' for k in range(1, 9)])],
      ['math.increasing_interval', 'math.decreasing_interval'])
    u(DERIV1, 'inverse-trig-derivatives', 'อนุพันธ์ของฟังก์ชันตรีโกณมิติผกผัน',
      '(arcsin x)′ = 1/√(1 − x²), (arctan x)′ = 1/(1 + x²), (arcsec x)′ = 1/(|x|√(x² − 1)) ใช้ร่วมกับกฎลูกโซ่',
      [(C2_51, [1])])
    u(NUMERIC1, 'number-base-fractions', 'การเปลี่ยนฐานของจำนวนที่มีส่วนทศนิยม',
      'ส่วนจำนวนเต็มเปลี่ยนด้วยการหารซ้ำ ส่วนทศนิยมเปลี่ยนด้วยการคูณฐานซ้ำ '
      'และ (dₙ…d₀.d₋₁d₋₂)_b = Σ dₖ bᵏ', [(NM_40, [27])], ['math.number_base_m1'])
    u(NUMERIC1, 'secant-method', 'ระเบียบวิธีเซแคนต์',
      'pₙ₊₁ = pₙ − f(pₙ)(pₙ − pₙ₋₁)/(f(pₙ) − f(pₙ₋₁)) เริ่มจากค่าเริ่มต้นสองค่า แล้วทำซ้ำ',
      [(NM_40, [28])])
    u(NUMERIC1, 'gauss-seidel', 'ระเบียบวิธีเกาส์-ไซเดล',
      'แก้สมการที่ i หา xᵢ แล้วใช้ค่าใหม่ทันทีในสมการถัดไป ทำซ้ำจากค่าเริ่มต้น; '
      'วัดความคลาดเคลื่อนด้วยนอร์มยูนิฟอร์ม ‖x‖∞ = max |xᵢ|',
      [(NM_40, [30])])
    u(NUMERIC1, 'condition-number', 'จำนวนกำหนดของเมทริกซ์',
      'cond(A) = ‖A‖ ‖A⁻¹‖ ตามนอร์มที่เลือก; cond(A) ใหญ่แปลว่าระบบอยู่ในสภาวะไม่ดี '
      '(คำตอบเปลี่ยนมากเมื่อข้อมูลเปลี่ยนเล็กน้อย)',
      [(NM_40, [31])])
    u(VECTORS3, 'sphere-equation', 'สมการทรงกลม',
      'จัดกำลังสองสมบูรณ์ใน x² + y² + z² + Dx + Ey + Fz + G = 0 ได้ (x − h)² + (y − k)² + (z − l)² = r² '
      'จุดศูนย์กลาง (h, k, l) รัศมี r',
      [(C2_51, [11, 12]), (C2_53, [11, 12])])
    u(ODE2, 'first-order-ode-types', 'ชนิดและผลเฉลยของสมการเชิงอนุพันธ์อันดับหนึ่ง',
      'จำแนกชนิด: แยกตัวแปรได้, เอกพันธุ์ (y′ = F(y/x) แทน y = vx), เชิงเส้น (y′ + P y = Q ใช้ตัวประกอบอินทิเกรต '
      'e^(∫P dx)); หาผลเฉลยทั่วไปแล้วหาค่าคงตัวจากเงื่อนไขค่าตั้งต้น',
      [(C3_48, [2]), (C3_49, [14, 15, 16]), (C3_51, [1]), (C3_51B, [9, 10, 11, 12]),
       (C3_53, range(11, 19)), (C3_54, range(1, 9)), (C3_55, range(11, 19))],
      ['math.separable_ode', 'math.integrating_factor', 'math.ode_order'])
    u(ODE2, 'exact-equations', 'สมการเชิงอนุพันธ์แม่นตรง',
      'M dx + N dy = 0 แม่นตรงเมื่อ ∂M/∂y = ∂N/∂x; หา F ที่ F_x = M, F_y = N แล้วผลเฉลยคือ F(x, y) = C',
      [(C3_48, [3]), (C3_49, [11, 12, 13, 31]), (C3_51, [2]), (C3_53, [31]), (C3_54, [21]),
       (C3_55, [36])])
    u(ODE2, 'second-order-homogeneous', 'สมการเชิงเส้นอันดับสองสัมประสิทธิ์คงตัว (เอกพันธุ์)',
      'สมการแคแรกเทอริสติก r² + ar + b = 0: รากจริงต่างกันให้ c₁e^(r₁x) + c₂e^(r₂x), รากซ้ำให้ (c₁ + c₂x)e^(rx), '
      'รากเชิงซ้อน α ± βi ให้ e^(αx)(c₁ cos βx + c₂ sin βx)',
      [(C3_49, [17, 18, 19, 23]), (C3_55, [19])])
    u(ODE2, 'undetermined-coefficients', 'ระเบียบวิธีเทียบสัมประสิทธิ์',
      'เดารูป y_p ตาม r(x) (พหุนาม, e^(kx), sin/cos และผลคูณ) แล้วคูณด้วย x เมื่อพจน์ซ้ำกับ y_h '
      '(คูณ x² เมื่อเป็นรากซ้ำ); แทนหาค่าคงตัว แล้ว y = y_h + y_p',
      [(C3_48, [4]), (C3_49, [20, 21, 22, 24, 25]), (C3_51, [3]), (C3_51B, [13, 14, 15, 16]),
       (C3_53, [19, 20, 21, 22, 32]), (C3_54, [9, 10, 11, 12]), (C3_55, range(20, 27))])
    u(ODE2, 'variation-of-parameters', 'ระเบียบวิธีการแปรผันของตัวแปรเสริม',
      'เมื่อ y_h = c₁y₁ + c₂y₂ ให้ y_p = u y₁ + v y₂ โดย u′ = −y₂ r/(W a), v′ = y₁ r/(W a) '
      '(W คือรอนสเกียน, a สัมประสิทธิ์ของ y″) แล้วหาปริพันธ์',
      [(C3_49, [26, 27]), (C3_51, [4]), (C3_53, [23, 24, 25, 33]), (C3_54, [13, 14, 15]),
       (C3_55, [27, 28, 29])])
    u(LAPLACE3, 'laplace-transforms', 'การแปลงลาปลาซและการแปลงผกผัน',
      'ใช้ตาราง ℒ{xⁿ} = n!/sⁿ⁺¹, ℒ{e^(ax)} = 1/(s − a), ℒ{sin bx} = b/(s² + b²), ℒ{cos bx} = s/(s² + b²) '
      'และการเลื่อน ℒ{e^(ax) f} = F(s − a); การแปลงผกผันใช้เศษส่วนย่อยและกำลังสองสมบูรณ์ของตัวส่วน',
      [(C3_48, [5]), (C3_49, [28, 29, 30]), (C3_51, [5]), (C3_51B, [17, 18, 19, 20]),
       (C3_53, range(26, 31)), (C3_54, range(16, 21)), (C3_55, range(30, 36))])
    u(LAPLACE3, 'laplace-initial-value-problems', 'การแก้ปัญหาค่าตั้งต้นด้วยการแปลงลาปลาซ',
      'ℒ{y′} = sY − y(0), ℒ{y″} = s²Y − s y(0) − y′(0); แปลงสมการ แก้หา Y(s) แล้วแปลงผกผันได้ y(x)',
      [(C3_48, [6]), (C3_49, [32]), (C3_51, [6]), (C3_53, [34]), (C3_54, [22]), (C3_55, [37])])


def school_and_part2_units():
    c = 'math.calculus.'
    claim(C1_40, {'math.function.transformations': [1, 2],
                  c + 'limits-continuity': [3, 5, 6, 9, 10],
                  'math.derivative.rules': [11, 15, 16],
                  'math.derivative.composite': [19, '25.2'],
                  c + 'tangent-conditions': [17, 18, '25.3']})
    claim(NM_40, {'math.matrix.row-operations': [29]})
    vectors_calc2 = {
        C2_51: {c + 'basic-antiderivative-forms': [2, 10], c + 'trig-substitution-integrals': [3, 4],
                c + 'partial-fraction-integrals': [5, 6, 7, 8], c + 'hyperbolic-derivatives': [9],
                'math.vector.points': [13], 'math.vector.basics': [14, 15, 16],
                'math.vector.dot-angle': [17], 'math.vector.identities': [18, 19],
                c + 'vector-projection': [20, 21], 'math.vector.cross-product': [22],
                'math.vector.triple-product': [23, 24], c + 'lines-and-planes': range(25, 44),
                c + 'vector-valued-functions': range(44, 48), c + 'multivariable-limits': [48],
                c + 'partial-derivatives': [49, 53], c + 'multivariable-chain-rule': [50, 51, 52],
                c + 'gradient-directional-derivative': [54, 55, 56],
                c + 'two-variable-extrema': range(57, 61)},
        C2_53: {c + 'trig-power-integrals': [1, 2, 9], c + 'u-substitution': [3, 4, 8],
                c + 'improper-integrals': [5], c + 'integration-by-parts': [6, 7],
                c + 'trig-substitution-integrals': [10], 'math.vector.identities': [13],
                'math.vector.triple-product': [14, 19, 20], 'math.vector.basics': [15, 16],
                c + 'vector-projection': [17, 18], c + 'lines-and-planes': range(21, 36),
                c + 'vector-valued-functions': range(36, 40), c + 'multivariable-limits': [40],
                c + 'partial-derivatives': [41, 42, 46, 47], c + 'multivariable-chain-rule': [43, 44, 45],
                c + 'gradient-directional-derivative': [48, 49, 50], c + 'two-variable-extrema': [51]},
    }
    for prefix, mapping in vectors_calc2.items():
        claim(prefix, mapping)
    claim(C3_48, {c + 'reverse-order-of-integration': [1]})
    claim(C3_49, {c + 'iterated-double-integrals': [1], c + 'reverse-order-of-integration': [2, 3, 4],
                  c + 'triple-integrals': [5, 6, 7], c + 'cylindrical-spherical-integrals': [8, 9, 10]})
    claim(C3_51B, {c + 'cylindrical-spherical-integrals': range(1, 9)})
    claim(C3_53, {c + 'triple-integrals': [1, 2], c + 'iterated-double-integrals': [3, 4],
                  c + 'polar-double-integrals': [5, 6], c + 'cylindrical-spherical-integrals': range(7, 11)})
    claim(C3_55, {c + 'reverse-order-of-integration': range(1, 6), c + 'polar-double-integrals': range(6, 11)})


def main():
    units()
    school_and_part2_units()
    for (slug, topic_name, level), us in FILES.items():
        write_topic(ROOT / f'otk/knowledge/math/{slug}.json', topic_name, us, level)
    _part1['EXTEND'].clear()
    _part1['EXTEND'].update(EXTEND)
    _part1['apply_extend']()


if __name__ == '__main__':
    main()
