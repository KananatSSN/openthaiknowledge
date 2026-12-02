"""Knowledge claims for the university course exams, part 2 (re-runnable, idempotent).

Suranaree University of Technology's Calculus II (103102) and Calculus III
(103105) midterms and finals. Their skills are university calculus, so they get
topic files at the levels the calculus problem sets already use (แคลคูลัส 1,
แคลคูลัส 2) and a new แคลคูลัส 3 for vectors in space, partial derivatives and
multiple integrals. A unit whose skill an existing set already drills lists
that set in ``covered_by``; the rest are gaps for ``sheetpipe plan``. Items on
plain sequences and vectors are tagged on the school units that teach them.
"""
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
_part1 = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_university1.py')))
write_topic = _part1['write_topic']

S2_3_55 = 'มทส. 103102 กลางภาค 3/2555/'
S2_1_61 = 'มทส. 103102 กลางภาค 1/2561/'
S2_2_48 = 'มทส. 103102 ปลายภาค 2/2548/'
S3_48 = 'มทส. 103105 กลางภาค 2548/'
S3_47 = 'มทส. 103105 ปลายภาค 2547/'

INTEGRALS1 = ('calculus1-integration', 'เทคนิคการอินทิเกรต', 'แคลคูลัส 1')
DERIV1 = ('calculus1-derivative-rules', 'กฎการหาอนุพันธ์', 'แคลคูลัส 1')
INTEGRALS2 = ('calculus2-integration-techniques', 'เทคนิคการอินทิเกรตขั้นสูง', 'แคลคูลัส 2')
SERIES2 = ('calculus2-series', 'อนุกรม', 'แคลคูลัส 2')
VECTORS3 = ('calculus3-vectors-in-space', 'เวกเตอร์และเรขาคณิตในปริภูมิสามมิติ', 'แคลคูลัส 3')
PARTIAL3 = ('calculus3-partial-derivatives', 'อนุพันธ์ย่อย', 'แคลคูลัส 3')
MULTIPLE3 = ('calculus3-multiple-integrals', 'ปริพันธ์หลายชั้น', 'แคลคูลัส 3')

FILES, EXTEND = {}, {}


def u(file, slug, title, statement, claims, covered=()):
    """claims: [(prefix, item numbers)]."""
    unit = dict(id='math.calculus.' + slug, kind='procedure', title=title, statement=statement,
                steps=['ระบุรูปแบบของโจทย์และเลือกวิธี', statement, 'ตรวจคำตอบด้วยการหาอนุพันธ์หรือแทนค่ากลับ'],
                sources=[{'tag': p + str(n)} for p, ns in claims for n in ns],
                covered_by=list(covered))
    if file[2] == 'แคลคูลัส 3':  # no problem set has these topics yet
        unit['new_topic'] = True
    FILES.setdefault(file, []).append(unit)


def claim(prefix, mapping):
    for key, ns in mapping.items():
        EXTEND.setdefault(key, []).extend(prefix + str(n) for n in ns)


def units():
    u(INTEGRALS1, 'basic-antiderivative-forms', 'ปริพันธ์รูปแบบมาตรฐาน',
      'หาปริพันธ์จากสูตรมาตรฐาน: ∫ aˣ dx = aˣ/ln a, ∫ dx/(ax + b) = (1/a) ln|ax + b|, ∫ cot x dx = ln|sin x|, '
      '∫ dx/√(a² − x²) = arcsin(x/a), ∫ dx/(1 + x²) = arctan x และปริพันธ์ของค่าสัมบูรณ์โดยแบ่งช่วงที่จุดเปลี่ยนเครื่องหมาย '
      'แล้วแทนขอบเขตตามทฤษฎีบทหลักมูล',
      [(S2_3_55, [1, 2, 3, 8, 9]), (S2_1_61, [1, 2, 3, 4, 9, 20]), (S2_2_48, [1, 5, 6])],
      ['math.indefinite_integral_basic', 'math.ftc_part2_evaluate'])
    u(INTEGRALS1, 'u-substitution', 'การหาปริพันธ์โดยการแทนค่า',
      'แทน u = g(x) เมื่ออินทิแกรนด์มี g′(x) เป็นตัวคูณ (เช่น x/(4 + x²)², x/√(4 − x²)) '
      'เปลี่ยน dx และขอบเขตตาม u แล้วหาปริพันธ์ในตัวแปร u',
      [(S2_3_55, [4, 5]), (S2_1_61, [5, 6])],
      ['math.u_substitution', 'math.u_substitution_definite'])
    u(INTEGRALS2, 'integration-by-parts', 'การหาปริพันธ์ทีละส่วน',
      '∫ u dv = uv − ∫ v du: เลือก u เป็นส่วนที่หาอนุพันธ์แล้วง่ายขึ้น (ln x, พหุนาม) และ dv เป็นส่วนที่หาปริพันธ์ได้ '
      '(eˣ, cos x, dx) เช่น ∫ ln x dx = x ln x − x และ ∫ x cos x dx = x sin x + cos x',
      [(S2_3_55, [6, 7]), (S2_1_61, [7, 8]), (S2_2_48, [4])])
    u(INTEGRALS2, 'trig-power-integrals', 'ปริพันธ์ของกำลังฟังก์ชันตรีโกณมิติ',
      'ลดกำลังด้วย sin² x = (1 − cos 2x)/2, cos² x = (1 + cos 2x)/2 และ tan² x = sec² x − 1 แล้วหาปริพันธ์ทีละพจน์',
      [(S2_3_55, [14]), (S2_1_61, [15, 16]), (S2_2_48, [2, 3])],
      ['math.trig_integral'])
    u(INTEGRALS2, 'trig-substitution-integrals', 'การแทนค่าด้วยฟังก์ชันตรีโกณมิติ',
      'แทน x = a sin θ สำหรับ √(a² − x²), x = a tan θ สำหรับ √(a² + x²) และ x = a sec θ สำหรับ √(x² − a²) '
      'เปลี่ยนขอบเขตเป็นมุม θ บนกิ่งที่ฟังก์ชันเป็นหนึ่งต่อหนึ่ง แล้วแปลงคำตอบกลับเป็น x',
      [(S2_3_55, [15]), (S2_1_61, [17, 18, 19])],
      ['math.trig_substitution'])
    u(INTEGRALS2, 'partial-fraction-integrals', 'การหาปริพันธ์ด้วยเศษส่วนย่อย',
      'แยกตัวส่วนเป็นตัวประกอบ (หารากด้วยทฤษฎีบทตัวประกอบ) เขียน A/(x − a) + (Bx + C)/(x² + bx + c) '
      'หาค่าคงตัวโดยเทียบสัมประสิทธิ์ แล้วหาปริพันธ์ได้พจน์ ln และ arctan',
      [(S2_3_55, [10, 11, 12, 13, 34]), (S2_1_61, [11, 12, 13, 14, 34]), (S2_2_48, [7, 8, 9])],
      ['math.partial_fractions'])
    u(INTEGRALS2, 'improper-integrals', 'ปริพันธ์ไม่ตรงแบบ',
      'ขอบเขตอนันต์หรืออินทิแกรนด์ไม่มีขอบเขตที่จุดหนึ่ง: แยกช่วงที่จุดนั้น เขียนเป็นลิมิตของปริพันธ์จำกัดเขต '
      'แล้วหาลิมิต (ลู่เข้าเมื่อลิมิตมีค่าจำกัด)',
      [(S2_3_55, [16, 17, 18, 19, 20]), (S2_1_61, [10, 21, 22, 23])],
      ['math.improper_integral'])
    u(DERIV1, 'hyperbolic-derivatives', 'อนุพันธ์ของฟังก์ชันไฮเพอร์โบลิก',
      'sinh x = (eˣ − e⁻ˣ)/2, cosh x = (eˣ + e⁻ˣ)/2; (sinh u)′ = cosh u · u′ และ (cosh u)′ = sinh u · u′ ใช้ร่วมกับกฎลูกโซ่',
      [(S2_2_48, [10])])
    u(SERIES2, 'series-convergence-tests', 'การทดสอบการลู่เข้าของอนุกรม',
      'เลือกการทดสอบ: อนุกรมเรขาคณิต (|r| < 1), อนุกรม p (p > 1), อนุกรมสลับ (พจน์ลดลงสู่ 0), การลู่เข้าสัมบูรณ์ '
      'และการทดสอบอัตราส่วน r = lim |aₙ₊₁/aₙ| (r < 1 ลู่เข้า, r > 1 ลู่ออก)',
      [(S2_3_55, [27, 28, 29, 30]), (S2_1_61, [27, 28, 29, 30])],
      ['math.series_convergence_tests', 'math.p_series'])
    u(SERIES2, 'maclaurin-polynomials', 'พหุนามแมคลอรีน',
      'สัมประสิทธิ์ของพหุนามแมคลอรีนคือ aₖ = f⁽ᵏ⁾(0)/k!; ใช้อนุกรมที่รู้ เช่น ln(1 + u) = u − u²/2 + u³/3 − ⋯ '
      'และ sin u = u − u³/3! + u⁵/5! − ⋯ โดยแทน u = 2x',
      [(S2_3_55, [31, 32, 33]), (S2_1_61, [31, 32, 33])],
      ['math.maclaurin_coefficient'])
    u(VECTORS3, 'vector-projection', 'ภาพฉายเวกเตอร์',
      'proj_v u = ((u · v)/|v|²) v และภาพฉายสเกลาร์ (u · v)/|v|; ภาพฉายของ u บน v ต่างจากภาพฉายของ v บน u',
      [(S2_2_48, [14, 15])])
    u(VECTORS3, 'lines-and-planes', 'เส้นตรงและระนาบในปริภูมิสามมิติ',
      'เส้นตรง r = P₀ + t v มีเวกเตอร์ทิศทาง v; ระนาบผ่านสามจุดมีเวกเตอร์แนวฉาก n = P₁P₂ × P₁P₃ และสมการ n · (r − P₁) = 0; '
      'มุมระหว่างระนาบคือมุมระหว่างเวกเตอร์แนวฉาก; หาจุดตัดของเส้นตรงกับระนาบโดยแทนสมการอิงตัวแปรเสริม; '
      'ตรวจว่าเส้นตรงสองเส้นขนาน ตัดกัน หรือเบ้',
      [(S2_2_48, [16, 17, 21, 22, 23, 24, 25, 26, 27, 41])])
    u(VECTORS3, 'vector-valued-functions', 'ฟังก์ชันค่าเวกเตอร์',
      'r(t) มีความเร็ว r′(t) และความเร่ง r″(t); |r(t)| คงตัวก็ต่อเมื่อ r · r′ = 0; อัตราเร็วคือ |r′(t)|',
      [(S2_2_48, [28, 29, 30, 31])])
    u(PARTIAL3, 'multivariable-limits', 'ลิมิตของฟังก์ชันหลายตัวแปร',
      'จัดรูปให้ตัดตัวประกอบที่ทำให้เป็นศูนย์ (เช่น x⁴ − y⁴ = (x − y)(x + y)(x² + y²)) แล้วแทนค่า; '
      'ถ้าลิมิตตามสองเส้นทางต่างกัน ลิมิตไม่มีค่า',
      [(S2_2_48, [32])])
    u(PARTIAL3, 'partial-derivatives', 'อนุพันธ์ย่อย',
      'f_x หาโดยถือ y เป็นค่าคงตัว (ความชันของพื้นผิวในทิศแกน x) และ f_y ในทำนองเดียวกัน; อนุพันธ์ย่อยอันดับสอง f_xy; '
      'อนุพันธ์โดยปริยาย dy/dx = −F_x/F_y',
      [(S2_2_48, [33, 34, 35, 36])], ['math.implicit_diff'])
    u(PARTIAL3, 'multivariable-chain-rule', 'กฎลูกโซ่ของฟังก์ชันหลายตัวแปร',
      'ถ้า z = f(x, y), x = x(u, v), y = y(u, v) แล้ว ∂z/∂u = z_x x_u + z_y y_u และ ∂z/∂v = z_x x_v + z_y y_v; '
      'แทนจุดที่กำหนดหลังหาอนุพันธ์',
      [(S2_2_48, [37, 38, 42, 43])])
    u(PARTIAL3, 'gradient-directional-derivative', 'เกรเดียนต์และอนุพันธ์ระบุทิศทาง',
      '∇f = ⟨f_x, f_y, f_z⟩; อนุพันธ์ระบุทิศทาง D_u f = ∇f · u เมื่อ u เป็นเวกเตอร์หนึ่งหน่วยในทิศที่กำหนด (หารด้วยขนาดก่อน)',
      [(S2_2_48, [39, 40])])
    u(PARTIAL3, 'two-variable-extrema', 'ค่าสุดขีดสัมพัทธ์ของฟังก์ชันสองตัวแปร',
      'จุดวิกฤตคือจุดที่ f_x = f_y = 0; ดิสคริมิแนนต์ D = f_xx f_yy − f_xy²: D > 0 และ f_xx < 0 เป็นค่าสูงสุดสัมพัทธ์, '
      'D > 0 และ f_xx > 0 เป็นค่าต่ำสุดสัมพัทธ์, D < 0 เป็นจุดอานม้า',
      [(S3_48, [1, 2, 3, 4, 5, 6])])
    u(MULTIPLE3, 'iterated-double-integrals', 'ปริพันธ์สองชั้นแบบทำซ้ำ',
      'หาปริพันธ์ชั้นในเทียบกับตัวแปรหนึ่งโดยถือตัวแปรอื่นเป็นค่าคงตัว แล้วหาปริพันธ์ชั้นนอก; ขอบเขตชั้นในอาจเป็นฟังก์ชันของตัวแปรชั้นนอก',
      [(S3_48, [7, 8, 9])])
    u(MULTIPLE3, 'reverse-order-of-integration', 'การสลับลำดับการหาปริพันธ์',
      'วาดบริเวณจากขอบเขตเดิม แล้วเขียนขอบเขตใหม่ตามทฤษฎีบทของ Fubini เมื่ออินทิแกรนด์ไม่มีปฏิยานุพันธ์ในลำดับเดิม '
      '(เช่น sin(x²), sec²(sin x))',
      [(S3_48, [10, 11, 12, 13]), (S3_47, [1])])
    u(MULTIPLE3, 'volume-by-double-integrals', 'ปริมาตรด้วยปริพันธ์สองชั้น',
      'ปริมาตรใต้พื้นผิว z = f(x, y) เหนือบริเวณ R คือ ∬_R f dA; หาภาพฉาย R บนระนาบ xy จากจุดตัดของพื้นผิวกับระนาบ แล้วตั้งขอบเขต',
      [(S3_48, [14, 15, 16, 17, 18, 19, 20, 21])])
    u(MULTIPLE3, 'polar-double-integrals', 'ปริพันธ์สองชั้นในพิกัดเชิงขั้ว',
      'แทน x = r cos θ, y = r sin θ และ dA = r dr dθ; บริเวณวงกลมหรือส่วนของวงกลมมีขอบเขต r, θ เป็นค่าคงตัว; '
      'พื้นที่ระหว่างเส้นโค้งเชิงขั้วหาจากจุดตัด',
      [(S3_48, [22, 23, 24, 25, 26, 27, 28, 29, 30]), (S3_47, [3])],
      ['math.cartesian_to_polar', 'math.polar_area'])
    u(MULTIPLE3, 'triple-integrals', 'ปริพันธ์สามชั้น',
      'ตั้งขอบเขต z จากพื้นผิวล่างถึงบน แล้วขอบเขตของภาพฉาย R บนระนาบ xy; ปริมาตรคือ ∭ dV',
      [(S3_48, [31, 32, 33, 34]), (S3_47, [4, 5])])
    u(MULTIPLE3, 'cylindrical-spherical-integrals', 'ปริพันธ์ในพิกัดทรงกระบอกและทรงกลม',
      'ทรงกระบอก: x = r cos θ, y = r sin θ, dV = r dz dr dθ; ทรงกลม: x = ρ sin φ cos θ, y = ρ sin φ sin θ, z = ρ cos φ, '
      'dV = ρ² sin φ dρ dφ dθ; แปลงพิกัดของจุดและขอบเขตก่อนหาปริพันธ์',
      [(S3_48, [35, 36, 37, 38, 39, 40]), (S3_47, [2])])


def school_units():
    claim(S2_3_55, {'math.sequence.arithmetic': [21, 22, 23], 'math.sequence.geometric': [24, 25],
                    'math.series.infinite-geometric': [26]})
    claim(S2_1_61, {'math.sequence.geometric': [24, 25], 'math.series.infinite-geometric': [26]})
    claim(S2_2_48, {'math.vector.dot-angle': [11], 'math.vector.cross-product': [12, 13],
                    'math.vector.points': [18], 'math.vector.triple-product': [19, 20]})


def main():
    units()
    school_units()
    for (slug, topic_name, level), us in FILES.items():
        write_topic(ROOT / f'otk/knowledge/math/{slug}.json', topic_name, us, level)
    _part1['EXTEND'].clear()
    _part1['EXTEND'].update(EXTEND)
    _part1['apply_extend']()


if __name__ == '__main__':
    main()
