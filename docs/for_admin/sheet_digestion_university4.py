"""Knowledge claims for the university course exams, part 4 (re-runnable, idempotent).

The 39 Burapha (มบ.) papers: contemporary mathematics (finance, 30210159),
calculus for health science and for engineering (302114, 30211364, 30211764,
30212159, 30212164, 73214 "แคลคูลัส"), Engineering Mathematics II (30212264:
vectors in space, multiple and line integrals, polar curves, integral
applications) and the differential-equations courses (30222164, 302281,
30228159: series, ODEs, Laplace and Fourier transforms, PDEs). Items are claimed
per paper by unit; new units go into the calculus topic files of parts 2-3 and
into four new topic files (integral applications and polar coordinates at
แคลคูลัส 2, Fourier series and PDEs at แคลคูลัส 3, everyday finance at ม.5).
"""
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
_part1 = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_university1.py')))
write_topic = _part1['write_topic']

P = {   # digest file → tag prefix
    '73210': 'มบ. 30210159 กลางภาค 3/2560/',
    '73212': 'มบ. 30211364 กลางภาค 1/2566/',
    '73213': 'มบ. 30211364 ปลายภาค 1/2566/',
    '73214': 'มบ. แคลคูลัส ปลายภาค 2565/',
    '73216': 'มบ. 302114 กลางภาค 1/2559/',
    '73217': 'มบ. 302114 กลางภาค 1/2556/',
    '73218': 'มบ. 302114 กลางภาค 1/2557/',
    '73219': 'มบ. 302114 กลางภาค 1/2556 ชุด 2/',
    '73220': 'มบ. 302114 ปลายภาค 1/2559/',
    '73221': 'มบ. 302114 กลางภาค 1/2558/',
    '73223': 'มบ. 302114 ปลายภาค 1/2556/',
    '73224': 'มบ. 30212164 ปลายภาค 2/2565/',
    '73225': 'มบ. 30212164 กลางภาค 2/2565/',
    '73227': 'มบ. 30212159 กลางภาค 1/2560/',
    '73228': 'มบ. 30212159 กลางภาค 3/2560/',
    '73229': 'มบ. 30212159 กลางภาค 3/2559/',
    '73230': 'มบ. 30212159 ปลายภาค 1/2560/',
    '73231': 'มบ. 30212159 ปลายภาค 3/2560/',
    '73232': 'มบ. 30212159 กลางภาค 3/2559 ชุด 2/',
    '73233': 'มบ. 30212264 ปลายภาค 2/2567/',
    '73234': 'มบ. 30212264 กลางภาค 2/2567/',
    '73237': 'มบ. 30212264 กลางภาค 2/2565/',
    '73238': 'มบ. 30212264 ปลายภาค 2/2565/',
    '73239': 'มบ. 30222164 ปลายภาค 1/2567/',
    '73240': 'มบ. 30222164 กลางภาค 1/2567/',
    '73242': 'มบ. 30222164 ปลายภาค 1/2566/',
    '73243': 'มบ. 30222164 กลางภาค 1/2566/',
    '73245': 'มบ. 30222164 ปลายภาค 1/2565/',
    '73246': 'มบ. 30222164 กลางภาค 1/2565/',
    '73248': 'มบ. 30228159 กลางภาค 2/2561/',
    '73249': 'มบ. 302281 กลางภาค 2/2560/',
    '73250': 'มบ. 302281 กลางภาค 2/2559/',
    '73251': 'มบ. 302281 กลางภาค 2/2558/',
    '73252': 'มบ. 302281 กลางภาค 2/2557/',
    '73253': 'มบ. 30228159 ปลายภาค 2/2561/',
    '73254': 'มบ. 302281 ปลายภาค 2/2559/',
    '73255': 'มบ. 302281 ปลายภาค 2/2557/',
    '73294': 'มบ. 30211764 กลางภาค 1/2565/',
    '73295': 'มบ. 30211764 กลางภาค 1/2565 ชุด 2/',
}

# (file slug, topic, level, new_topic)
LIMITS1 = ('calculus1-limits-derivatives', 'ลิมิต', 'แคลคูลัส 1', False)
DERIV1 = ('calculus1-derivative-rules', 'กฎการหาอนุพันธ์', 'แคลคูลัส 1', False)
APPS1 = ('calculus1-derivative-applications', 'การประยุกต์ของอนุพันธ์', 'แคลคูลัส 1', True)
INTEG1 = ('calculus1-integration', 'เทคนิคการอินทิเกรต', 'แคลคูลัส 1', False)
NUMERIC1 = ('calculus1-numerical-methods', 'ระเบียบวิธีเชิงตัวเลข', 'แคลคูลัส 1', True)
INTAPP2 = ('calculus2-integral-applications', 'การประยุกต์ของปริพันธ์', 'แคลคูลัส 2', True)
POLAR2 = ('calculus2-polar-coordinates', 'พิกัดเชิงขั้ว', 'แคลคูลัส 2', True)
SERIES2 = ('calculus2-series', 'อนุกรม', 'แคลคูลัส 2', False)
ODE2 = ('calculus2-differential-equations', 'สมการเชิงอนุพันธ์เบื้องต้น', 'แคลคูลัส 2', False)
LAPLACE3 = ('calculus3-laplace-transform', 'การแปลงลาปลาซ', 'แคลคูลัส 3', True)
FOURIER3 = ('calculus3-fourier-pde', 'อนุกรมฟูริเยร์และสมการเชิงอนุพันธ์ย่อย', 'แคลคูลัส 3', True)
MULTI3 = ('calculus3-multiple-integrals', 'ปริพันธ์หลายชั้น', 'แคลคูลัส 3', True)
FINANCE = ('finance-everyday', 'คณิตศาสตร์การเงินในชีวิตประจำวัน', 'ม.5', True)

FILES = {}
C = 'math.calculus.'


def u(file, uid, title, statement, covered=()):
    """A new unit; its sources come from CLAIMS below."""
    slug, topic, level, new_topic = file
    unit = dict(id=uid, kind='procedure', title=title, statement=statement,
                steps=['ระบุรูปแบบของโจทย์และเลือกวิธี', statement, 'ตรวจคำตอบโดยแทนค่ากลับหรือหาอนุพันธ์'],
                sources=[], covered_by=list(covered))
    if new_topic:
        unit['new_topic'] = True
    FILES.setdefault((slug, topic, level), []).append(unit)


def new_units():
    u(LIMITS1, C + 'lhopital-rule', 'กฎของโลปิตาล',
      'รูปแบบ 0/0 หรือ ∞/∞ ให้หาอนุพันธ์เศษและส่วนแยกกัน; รูปแบบ 0·∞, ∞ − ∞ ให้จัดเป็นเศษส่วนก่อน '
      'และรูปแบบ 1^∞, 0⁰, ∞⁰ ให้ใส่ ln แล้วหาลิมิตของเลขชี้กำลัง',
      ['math.lhopital', 'math.lhopital_polynomial', 'math.lhopital_trig'])
    u(DERIV1, C + 'transcendental-derivatives', 'อนุพันธ์ของฟังก์ชันชี้กำลัง ลอการิทึม และตรีโกณมิติ',
      'd/dx aˣ = aˣ ln a, d/dx logₐ x = 1/(x ln a), อนุพันธ์ของ sin, cos, tan, sec, csc, cot '
      'รวมกับกฎผลคูณ ผลหาร และกฎลูกโซ่ (ฟังก์ชันซ้อนหลายชั้นและอนุพันธ์อันดับสูง)',
      ['math.derivative_transcendental', 'math.derivative_exp_log', 'math.derivative_trig_rule',
       'math.chain_rule_trig', 'math.higher_order_derivative'])
    u(DERIV1, C + 'implicit-logarithmic-differentiation', 'อนุพันธ์โดยปริยายและการหาอนุพันธ์ด้วยลอการิทึม',
      'สมการที่ y ไม่แยกเป็นฟังก์ชันของ x ให้หาอนุพันธ์ทั้งสองข้างโดยถือ y เป็นฟังก์ชันของ x แล้วแก้หา dy/dx; '
      'ฟังก์ชันรูป f(x)^g(x) หรือผลคูณผลหารยาว ให้ใส่ ln ทั้งสองข้างก่อนหาอนุพันธ์',
      ['math.implicit_diff', 'math.implicit_slope_at_point', 'math.log_diff_setup', 'math.logarithmic_diff'])
    u(DERIV1, C + 'inverse-function-derivative', 'อนุพันธ์ของฟังก์ชันผกผัน',
      '(f⁻¹)′(b) = 1/f′(a) เมื่อ f(a) = b: แก้หา a จาก f(a) = b ก่อน แล้วใช้ส่วนกลับของ f′(a)')
    u(DERIV1, C + 'parametric-equations', 'สมการอิงตัวแปรเสริม',
      'วาดกราฟของ x = x(t), y = y(t) พร้อมทิศทางหรือกำจัด t; dy/dx = (dy/dt)/(dx/dt) '
      'และ d²y/dx² = (d/dt(dy/dx))/(dx/dt)',
      ['math.parametric_derivative', 'math.parametric_second_derivative', 'math.parametric_eliminate'])
    u(APPS1, C + 'linear-approximation', 'การประมาณค่าเชิงเส้นและค่าเชิงอนุพันธ์',
      'f(a + Δx) ≈ f(a) + f′(a)Δx โดยเลือก a ที่หาค่าได้ง่ายใกล้จุดที่ต้องการ (dy = f′(x) dx)',
      ['math.linear_approximation', 'math.linear_approximation_sqrt'])
    u(APPS1, C + 'optimization', 'ปัญหาค่าสูงสุดและต่ำสุด',
      'เขียนปริมาณที่ต้องการให้มากหรือน้อยที่สุดเป็นฟังก์ชันตัวแปรเดียวโดยใช้เงื่อนไขของโจทย์ '
      'หาจุดวิกฤตในโดเมนที่สมเหตุสมผล แล้วเทียบค่าที่จุดวิกฤตและปลายช่วง',
      ['math.optimization_area', 'math.optimization_max_area_fence', 'math.optimization_max_product'])
    u(INTEG1, C + 'definite-integral-properties', 'ปริพันธ์จำกัดเขตและทฤษฎีบทหลักมูล',
      'ใช้สมบัติ ∫ₐᵇ = −∫ᵦᵃ, ∫ₐᵃ = 0, ∫ₐᶜ = ∫ₐᵇ + ∫ᵦᶜ และความเป็นเชิงเส้น; ฟังก์ชันเป็นช่วงให้แยกช่วง; '
      'd/dx ∫ₐ^g(x) f(t) dt = f(g(x)) g′(x); หาเส้นโค้งจากความชันและจุดที่ผ่านด้วยปฏิยานุพันธ์',
      ['math.integral_properties_m5', 'math.integral_split_m6', 'math.definite_integral'])
    u(NUMERIC1, C + 'numerical-integration', 'การหาปริพันธ์เชิงตัวเลข',
      'กฎสี่เหลี่ยมคางหมู (Δx/2)(y₀ + 2y₁ + … + 2yₙ₋₁ + yₙ) และกฎของซิมป์สัน '
      '(Δx/3)(y₀ + 4y₁ + 2y₂ + … + 4yₙ₋₁ + yₙ) เมื่อ n คู่ จากสูตรหรือตารางค่า')
    u(INTAPP2, C + 'volume-of-revolution', 'ปริมาตรของรูปทรงที่เกิดจากการหมุน',
      'วิธีจาน/แหวน V = π∫(R² − r²) และวิธีเปลือกทรงกระบอก V = 2π∫(รัศมี)(ความสูง) '
      'โดยวัดรัศมีจากแกนหมุนที่กำหนด',
      ['math.volume_of_revolution'])
    u(INTAPP2, C + 'arc-length-surface-area', 'ความยาวส่วนโค้งและพื้นที่ผิวจากการหมุน',
      'L = ∫√(1 + (dy/dx)²) dx หรือ ∫√((dx/dt)² + (dy/dt)²) dt; พื้นที่ผิว S = 2π∫(รัศมี) ds',
      ['math.arc_length', 'math.surface_area_revolution'])
    u(INTAPP2, C + 'average-value-probability-density', 'ค่าเฉลี่ยของฟังก์ชันและฟังก์ชันความหนาแน่นความน่าจะเป็น',
      'ค่าเฉลี่ย (1/(b − a))∫ₐᵇ f และหา c ที่ f(c) เท่าค่าเฉลี่ย; pdf ต้องไม่เป็นลบและ ∫ f = 1 '
      'แล้ว P(a < X < b) = ∫ₐᵇ f',
      ['math.average_value'])
    u(POLAR2, C + 'polar-coordinates-curves', 'พิกัดเชิงขั้วและเส้นโค้งเชิงขั้ว',
      'x = r cos θ, y = r sin θ, r² = x² + y²; รู้จักกราฟวงกลม คาร์ดิออยด์ ลิมาซอง กุหลาบ เลมนิสเคต; '
      'พื้นที่ (1/2)∫r² dθ และความยาวส่วนโค้ง ∫√(r² + (dr/dθ)²) dθ',
      ['math.polar_area', 'math.cartesian_to_polar', 'math.polar_to_cartesian'])
    u(SERIES2, C + 'power-series-convergence', 'ช่วงการลู่เข้าของอนุกรมกำลัง',
      'ใช้การทดสอบอัตราส่วนหารัศมีการลู่เข้า แล้วตรวจที่ปลายช่วงทั้งสองแยกกัน',
      ['math.power_series_radius'])
    u(ODE2, C + 'ode-classification', 'การจำแนกสมการเชิงอนุพันธ์',
      'บอก ODE/PDE อันดับ (อนุพันธ์สูงสุด) ระดับขั้น (เลขชี้กำลังของอนุพันธ์สูงสุด) เชิงเส้นหรือไม่ '
      'เอกพันธ์หรือไม่ และ IVP/BVP; ตรวจผลเฉลยโดยแทนค่ากลับ',
      ['math.ode_order'])
    u(ODE2, C + 'ode-applications', 'การประยุกต์ของสมการเชิงอนุพันธ์อันดับหนึ่ง',
      'การเติบโตและการสลาย dy/dt = ky ได้ y = y₀e^(kt); แนววิถีเชิงตั้งฉาก: หา dy/dx ของวงศ์เส้นโค้ง '
      'กำจัดค่าคงตัว แล้วแก้ dy/dx = −1/(ความชันเดิม)',
      ['math.exponential_growth', 'math.separable_ode'])
    u(ODE2, C + 'wronskian-fundamental-sets', 'รอนสเกียนและเซตผลเฉลยหลักมูล',
      'W(y₁, y₂) = y₁y₂′ − y₁′y₂ ≠ 0 แสดงว่าเป็นอิสระเชิงเส้น ผลเฉลยทั่วไปคือ c₁y₁ + c₂y₂ '
      'แล้วใช้เงื่อนไขค่าเริ่มต้นหา c₁, c₂')
    u(ODE2, C + 'cauchy-euler-reduction-of-order', 'สมการโคชี-ออยเลอร์และการลดอันดับ',
      'x²y″ + axy′ + by = 0 ให้ y = xᵐ ได้ m(m − 1) + am + b = 0 (หรือแทน x = eᵗ); '
      'เมื่อรู้ผลเฉลย y₁ ให้ y₂ = y₁∫e^(−∫P dx)/y₁² dx')
    u(ODE2, C + 'series-solutions-singular-points', 'ผลเฉลยอนุกรมกำลังและจุดเอกฐาน',
      'เขียน y″ + P(x)y′ + Q(x)y = 0; x₀ เป็นจุดสามัญถ้า P, Q วิเคราะห์ได้ ถ้าไม่เป็นจุดเอกฐาน '
      'ปกติเมื่อ (x − x₀)P และ (x − x₀)²Q วิเคราะห์ได้; รอบจุดสามัญให้ y = Σ aₙ(x − x₀)ⁿ หาความสัมพันธ์เวียนเกิด')
    u(ODE2, C + 'linear-ode-systems', 'ระบบสมการเชิงอนุพันธ์เชิงเส้น',
      'กำจัดตัวแปร (ตัวดำเนินการ D) หรือใช้การแปลงลาปลาซกับทุกสมการ แก้ระบบพีชคณิตใน X(s), Y(s) '
      'แล้วแปลงผกผัน')
    u(LAPLACE3, C + 'laplace-step-functions', 'ฟังก์ชันขั้นบันไดหนึ่งหน่วยกับการแปลงลาปลาซ',
      'เขียนฟังก์ชันเป็นช่วงด้วย u_c(t); ℒ{f(t − c)u_c(t)} = e^(−cs)F(s) และ ℒ{g(t)u_c(t)} = e^(−cs)ℒ{g(t + c)}; '
      'ตัวประกอบ e^(−cs) ใน F(s) ให้เลื่อนผลแปลงผกผันไป c')
    u(LAPLACE3, C + 'laplace-convolution', 'สังวัตนาการกับการแปลงลาปลาซผกผัน',
      'ℒ⁻¹{F(s)G(s)} = ∫₀ᵗ f(τ)g(t − τ) dτ: แยก H(s) เป็นผลคูณของผลแปลงที่รู้จักแล้วเขียนปริพันธ์สังวัตนาการ')
    u(FOURIER3, C + 'fourier-series-transform', 'อนุกรมฟูริเยร์และการแปลงฟูริเยร์',
      'a₀ = (1/π)∫f, aₙ = (1/π)∫f cos nx, bₙ = (1/π)∫f sin nx บนช่วงคาบ (ฟังก์ชันคี่มีแต่ bₙ); '
      'การแปลงฟูริเยร์ F(ω) = ∫ f(x)e^(−iωx) dx คำนวณแยกตามช่วงที่ f ไม่เป็นศูนย์')
    u(FOURIER3, C + 'pde-classification-solutions', 'การจำแนกและการแก้สมการเชิงอนุพันธ์ย่อย',
      'จำแนกอันดับ เชิงเส้น กึ่งเชิงเส้น (semilinear) คล้ายเชิงเส้น (quasilinear) และเอกพันธ์; '
      'ตรวจผลเฉลยโดยแทนค่า; แก้ u_xy = f โดยอินทิเกรตทีละตัวแปร (ค่าคงตัวเป็นฟังก์ชัน) '
      'และสมการอันดับหนึ่ง au_x + bu_t = f ด้วยเส้นลักษณะเฉพาะ')
    u(MULTI3, C + 'line-integrals', 'ปริพันธ์ตามเส้น',
      'ทำ C เป็นสมการอิงตัวแปรเสริม r(t) แล้ว ∫_C f ds = ∫ f(r(t)) |r′(t)| dt')
    u(FINANCE, 'math.finance.simple-interest-discount', 'ดอกเบี้ยเชิงเดียว ส่วนลด และค่างวดอัตราราบ',
      'I = Prt (นับเวลาแท้จริงเป็นวัน/365 หรือปกติ/360); ส่วนลดธนาคาร D = Adt; ผ่อนแบบอัตราราบ '
      'ค่างวด = (P + Prt)/จำนวนงวด',
      ['math.simple_interest', 'math.simple_interest_principal_m5', 'math.simple_interest_rate_m5',
       'math.simple_interest_years_m5'])
    u(FINANCE, 'math.finance.price-index-inflation', 'ดัชนีราคาผู้บริโภคและอัตราเงินเฟ้อ',
      'ราคาปีที่ 2 = ราคาปีที่ 1 × CPI₂/CPI₁; อัตราเงินเฟ้อ = (CPI₂ − CPI₁)/CPI₁ × 100%; '
      'ค่าของเงินปี 2 เทียบปี 1 = CPI₁/CPI₂')
    u(FINANCE, 'math.finance.personal-income-tax', 'ภาษีเงินได้บุคคลธรรมดาและการวางแผนการเงิน',
      'เงินได้สุทธิ = เงินได้ − ค่าใช้จ่าย − ค่าลดหย่อน (เช่น RMF ไม่เกิน 15% ของเงินได้) แล้วคิดภาษีแบบขั้นบันได; '
      'เครดิตภาษีเงินปันผล = ปันผล × t/(1 − t); ใช้จ่ายตามรายรับและออมก่อนใช้')


def spec(text):
    """'1-4 5.1-3 9' → [1, 2, 3, 4, '5.1', '5.2', '5.3', 9]."""
    out = []
    for tok in text.split():
        if '-' in tok:
            a, b = tok.split('-')
            if '.' in a:
                head, k = a.split('.')
                out += [f'{head}.{j}' for j in range(int(k), int(b) + 1)]
            else:
                out += list(range(int(a), int(b) + 1))
        else:
            out.append(tok if '.' in tok else int(tok))
    return out


LIM, TRIGLIM, LH = 'math.calculus.limits-continuity', C + 'trig-limits', C + 'lhopital-rule'
DEF, TRANS, IMPL, INV, PARA = (C + 'derivative-definition', C + 'transcendental-derivatives',
                               C + 'implicit-logarithmic-differentiation', C + 'inverse-function-derivative',
                               C + 'parametric-equations')
HYP, ITRIG, POLY = C + 'hyperbolic-derivatives', C + 'inverse-trig-derivatives', 'math.derivative.rules'
TAN, LIN, OPT, REL, EXT, SKETCH = (C + 'tangent-conditions', C + 'linear-approximation', C + 'optimization',
                                   C + 'related-rates', C + 'extrema-basics', C + 'curve-sketching')
PIECE, TRANSF, CONIC = 'math.function.piecewise', 'math.function.transformations', 'math.conic.standard-forms'
BASIC, USUB, PARTS, TPOW, TSUB, PF, IMPROPER, DPROP = (
    C + 'basic-antiderivative-forms', C + 'u-substitution', C + 'integration-by-parts', C + 'trig-power-integrals',
    C + 'trig-substitution-integrals', C + 'partial-fraction-integrals', C + 'improper-integrals',
    C + 'definite-integral-properties')
AREA, ACCUM, VOL, ARC, AVG, NUMINT, POLAR = (C + 'area-between', C + 'accumulation', C + 'volume-of-revolution',
                                             C + 'arc-length-surface-area', C + 'average-value-probability-density',
                                             C + 'numerical-integration', C + 'polar-coordinates-curves')
SERIES, MAC, POWER, SEQ = (C + 'series-convergence-tests', C + 'maclaurin-polynomials', C + 'power-series-convergence',
                           'math.series.sequence-limit')
FIRST, EXACT, HOM, UNDET, VARP = (C + 'first-order-ode-types', C + 'exact-equations', C + 'second-order-homogeneous',
                                  C + 'undetermined-coefficients', C + 'variation-of-parameters')
CLASS, ODEAPP, WRON, EULER, SERSOL, SYS = (C + 'ode-classification', C + 'ode-applications',
                                          C + 'wronskian-fundamental-sets', C + 'cauchy-euler-reduction-of-order',
                                          C + 'series-solutions-singular-points', C + 'linear-ode-systems')
LAP, LIVP, STEP, CONV, FOUR, PDE = (C + 'laplace-transforms', C + 'laplace-initial-value-problems',
                                    C + 'laplace-step-functions', C + 'laplace-convolution',
                                    C + 'fourier-series-transform', C + 'pde-classification-solutions')
MLIM, PART, CHAIN = C + 'multivariable-limits', C + 'partial-derivatives', C + 'multivariable-chain-rule'
LINES, VVF, ITER, REV, VOL2, POL2, TRIPLE, CYLSPH, LINEINT = (
    C + 'lines-and-planes', C + 'vector-valued-functions', C + 'iterated-double-integrals',
    C + 'reverse-order-of-integration', C + 'volume-by-double-integrals', C + 'polar-double-integrals',
    C + 'triple-integrals', C + 'cylindrical-spherical-integrals', C + 'line-integrals')
ROWS = 'math.matrix.row-operations'
F = 'math.finance.'

CLAIMS = {
    # Contemporary mathematics: percent, CPI, interest, annuities, tax
    '73210': {'math.primary5.principal-plus-percent': '1', 'math.primary5.discount-loss': '2',
              F + 'price-index-inflation': '3-6', F + 'simple-interest-discount': '7-14',
              F + 'compound': '15 16 17 19 20 21 22 23', F + 'compounding-periods': '18',
              F + 'personal-income-tax': '24-28'},
    # Calculus I (30211364, 30211764, 302114, 30212159/64)
    '73212': {PIECE: '1-4', LIM: '5.1-4 6-11 21 12', DEF: '13', TRANS: '14-19', TRIGLIM: '20',
              LH: '22 23', LIN: '24'},
    '73213': {EXT: '1.1-3 2.1-3 3', OPT: '4', BASIC: '5', USUB: '6-9', PARTS: '10-12', DPROP: '13 14.1-4 15',
              AREA: '16-18', CLASS: '19.1-4', FIRST: '20', ODEAPP: '21'},
    '73214': {EXT: '1.1-3 2', OPT: '3', BASIC: '4', USUB: '5-7', PARTS: '8 9', DPROP: '10', AREA: '11 12',
              CLASS: '13.1-3', FIRST: '14', ODEAPP: '15'},
    '73216': {PIECE: '1', PARA: '2 13', LIM: '3.1-4 4-7 8', DEF: '9', TRANS: '10.1-3', INV: '11',
              IMPL: '12 14', TAN: '15', LIN: '16', BASIC: '17', DPROP: '18.1-2', REL: '19', OPT: '20',
              FIRST: '21', ACCUM: '22'},
    '73217': {LIM: '1.1-2 2-6 7', DEF: '8', TRANS: '9.1-4 14 15', IMPL: '10 13', PARA: '11', INV: '12',
              REL: '16', OPT: '17', TAN: '18', LIN: '19'},
    '73218': {PIECE: '1', PARA: '2 11', LIM: '3.1-4 4 5 6.1-2', DEF: '7', TRANS: '8.1-3', INV: '9',
              IMPL: '10 12', TAN: '13', LIN: '14', REL: '15', OPT: '16'},
    '73219': {PIECE: '1 3', PARA: '2 17', LIM: '4.1-2 5 6 7.1-2 8 9 11', TRIGLIM: '10', DEF: '12',
              POLY: '13.1-3', INV: '14', IMPL: '15 18', TRANS: '16.1-2', TAN: '19', LIN: '20', REL: '21', OPT: '22'},
    '73220': {USUB: '1 2', PARTS: '3', PF: '4', LH: '5 6', IMPROPER: '7 8', AREA: '9', VOL: '10.1-2',
              SEQ: '11.1-2', SERIES: '12 13.1-5', POWER: '14', MAC: '15'},
    '73221': {DPROP: '1 2 3', BASIC: '4', PARTS: '5', USUB: '6 7', LH: '8 9', IMPROPER: '10 11', AREA: '12',
              VOL: '13.1-2', SERIES: '14.1-5 15', MAC: '16', SEQ: '17.1-2'},
    '73223': {DPROP: '1 2 3', USUB: '4 5', BASIC: '6', PARTS: '7', PF: '8', IMPROPER: '9', LH: '10', AREA: '11',
              VOL: '12', SEQ: '13.1-2', SERIES: '14 15.1-3'},
    '73224': {BASIC: '1', USUB: '2 3 4', PARTS: '5 6', TPOW: '7-10', PF: '11 12', DPROP: '13 14', AREA: '15 16',
              MLIM: '17 18 19', PART: '20 21', CHAIN: '22 23', LIN: '24'},
    '73225': {ROWS: '1', LIM: '2-7 8', DEF: '9', ITRIG: '10', TRANS: '11 13 14', HYP: '12', IMPL: '15 17',
              PARA: '16', TAN: '18', LIN: '19', REL: '20', EXT: '21 23.1-3', OPT: '22', SKETCH: '23.4-6'},
    '73227': {ROWS: '1', PIECE: '2 3', PARA: '4 21', LIM: '5.1-4 6.1-2 7-11 12', SKETCH: '13.1-2',
              DEF: '14', HYP: '15', TRANS: '16', ITRIG: '17', IMPL: '18 20', INV: '19', TAN: '22', LIN: '23',
              REL: '24'},
    '73228': {ROWS: '1.1-2', CONIC: '2.1', PIECE: '2.2', PARA: '2.3 14', LIM: '3.1-5 4 5',
              SKETCH: '6.1-2', DEF: '7', TRANS: '8', HYP: '9 11', ITRIG: '10', IMPL: '12 15', INV: '13', TAN: '16',
              LIN: '17', REL: '18'},
    '73229': {PIECE: '1', PARA: '2 17', LIM: '3-7 9', TRIGLIM: '8', DEF: '10', SKETCH: '11.1-2',
              TRANS: '12 14', HYP: '13', IMPL: '15 16', INV: '18', TAN: '19', LIN: '20', REL: '21', ROWS: '22'},
    '73230': {EXT: '1.1-3 2 3', SKETCH: '1.4-6', OPT: '4', BASIC: '5 6', USUB: '7 8 9 17', FIRST: '10',
              PARTS: '11 12', TPOW: '13 14 15', TSUB: '16', PF: '18 19'},
    '73231': {EXT: '1 2.1-3', SKETCH: '2.4-6', BASIC: '3', USUB: '4 5 6 7', PARTS: '8 9', TPOW: '10 11 12',
              TSUB: '13', PF: '14 15', FIRST: '16', OPT: '17'},
    '73232': {BASIC: '1 2', USUB: '3 4 5', PARTS: '6 7', TPOW: '8-11', TSUB: '12', PF: '13 14', EXT: '15.1 15.3',
              SKETCH: '15.2 15.4 15.5', DPROP: '16', FIRST: '17', OPT: '18'},
    '73294': {TRANSF: '1 2', LIM: '3-8 9.1-3 10', DEF: '11', TRANS: '12-17', TAN: '18', REL: '19',
              EXT: '20.1-3 21', OPT: '22'},
    '73295': {EXT: '1', OPT: '2', BASIC: '3 4', USUB: '5 6 7 8', PARTS: '9 10', FIRST: '11', DPROP: '12.1-5 13',
              AREA: '14 15', AVG: '16 17.1-2', PART: '18.1-2 19', CHAIN: '20 21.1-2'},
    # Engineering Mathematics II (30212264)
    '73233': {LINES: '1.1-2 2-5', VVF: '6-11', LINEINT: '12', ITER: '13 14 15.1', REV: '15.2', POL2: '16',
              CYLSPH: '17 19 20', TRIPLE: '18'},
    '73234': {VOL: '1 2 3', ARC: '4 5', POLAR: '6-12', NUMINT: '13 14', LH: '15 16 17', IMPROPER: '18 19 20'},
    '73237': {VOL: '1 2 3', ARC: '4 5', NUMINT: '6 7', POLAR: '8-10 11.1-5 12-14', LH: '15 16 17',
              IMPROPER: '18 19 20'},
    '73238': {LINES: '1-4', VVF: '5-10', LINEINT: '11 12', ITER: '13 16', VOL2: '14 19', REV: '15',
              POL2: '17 18', CYLSPH: '20 21 22'},
    # Differential equations (30222164, 302281, 30228159)
    '73239': {HOM: '1 2 3', UNDET: '4 5', FOUR: '6', LAP: '7 9.1-6 10.1-3 10.5 10.6', STEP: '8 9.7 10.4',
              CONV: '11', LIVP: '12 13', PDE: '14.1-5 15.1-5 16 17 18'},
    '73240': {SEQ: '1', SERIES: '2-10', MAC: '11', POWER: '12', FOUR: '13', CLASS: '14.1-4', FIRST: '15 18',
              EXACT: '16 17', ODEAPP: '19'},
    '73242': {HOM: '1 2 3', UNDET: '4 5', FOUR: '6', LAP: '7.1 7.2 10.1 10.2', STEP: '7.3 8 10.3', CONV: '9',
              LIVP: '11 12', PDE: '13.1-2 14 15 16'},
    '73243': {SEQ: '1 2', SERIES: '3-11', POWER: '12', MAC: '13', FOUR: '14', CLASS: '15.1-4', FIRST: '16 19',
              EXACT: '17 18', ODEAPP: '20'},
    '73245': {HOM: '1 2 3', UNDET: '4 5', FOUR: '6', STEP: '7 8.4 10.3', LAP: '8.1-3 10.1 10.2 10.4', CONV: '9',
              LIVP: '11 12', PDE: '13.1-5 14 15 16'},
    '73246': {SEQ: '1', SERIES: '2-9', POWER: '10', MAC: '11', FOUR: '12', FIRST: '13 16', EXACT: '14 15.1-2',
              ODEAPP: '17'},
    '73248': {FIRST: '1 2 5', EXACT: '3 4', ODEAPP: '6', WRON: '7 8', EULER: '9 15', HOM: '10 11 13.1',
              UNDET: '12 13.2', VARP: '14'},
    '73249': {FIRST: '1 2 5', EXACT: '3 4.1-2', ODEAPP: '6', EULER: '7 10', UNDET: '8', VARP: '9'},
    '73250': {FIRST: '1 2 3 5 6', EXACT: '4', ODEAPP: '7', WRON: '8.1-2', EULER: '9 15', HOM: '10 11 13.1',
              UNDET: '12 13.2', VARP: '14'},
    '73251': {FIRST: '1 2 6', EXACT: '3 4', ODEAPP: '5', WRON: '7.1-2', EULER: '7.3-4 9 14', HOM: '8 10 11',
              UNDET: '12', VARP: '13'},
    '73252': {CLASS: '1.1-7 2', FIRST: '3 4 6 7', EXACT: '5', ODEAPP: '8', WRON: '9', EULER: '10',
              HOM: '11-14'},
    '73253': {SERSOL: '1 2', STEP: '3 4 5.2 5.3 6.3', LAP: '5.1 6.1 6.2 6.4', CONV: '7', LIVP: '8 9', SYS: '10',
              PDE: '11', FOUR: '12'},
    '73254': {SERSOL: '1.1-3 2', STEP: '3 4 5.2 5.3 6.3', LAP: '5.1 6.1 6.2 6.4', CONV: '7', LIVP: '8 9',
              SYS: '10'},
    '73255': {UNDET: '1.1-2 2', VARP: '3', EULER: '4', SERSOL: '5.1-2 6', STEP: '7 8.2 9.1', LAP: '8.1 9.2',
              CONV: '10', LIVP: '11', SYS: '12'},
}


def main():
    new_units()
    new_ids = {un['id']: un for us in FILES.values() for un in us}
    extend = {}
    for key, mapping in CLAIMS.items():
        seen = set()
        for uid, nums in mapping.items():
            for n in spec(nums):
                assert (key, str(n)) not in seen, (key, n)
                seen.add((key, str(n)))
                tag = P[key] + str(n)
                if uid in new_ids:
                    new_ids[uid]['sources'].append({'tag': tag})
                else:
                    extend.setdefault(uid, []).append(tag)
    for (slug, topic_name, level), us in FILES.items():
        write_topic(ROOT / f'otk/knowledge/math/{slug}.json', topic_name, us, level)
    _part1['EXTEND'].clear()
    _part1['EXTEND'].update(extend)
    _part1['apply_extend']()


if __name__ == '__main__':
    main()
