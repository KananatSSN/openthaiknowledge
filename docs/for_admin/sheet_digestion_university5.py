"""Knowledge claims for the university course exams, part 5 (re-runnable, idempotent).

The 26 Suan Sunandha Rajabhat (สวนสุนันทา) papers: calculus I and II in Thai
(MAP1402, MAP1403), abstract algebra (MAI3307, MAC3310, MAP2403) and
mathematical analysis (MAC3309, MAP2406, and the MAC3310 analysis papers of
2/2564). Calculus items reuse the units of parts 2-4. Abstract algebra and real
analysis, mostly proofs, get two new topic files at the level อุดมศึกษา, one
unit per recurring skill; the Riemann-integral unit also takes the upper and
lower sums of the MAP1402 final.
"""
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
_part1 = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_university1.py')))
write_topic = _part1['write_topic']

P = {   # digest file → tag prefix
    '72718': 'สวนสุนันทา MAP1402 กลางภาค 1/2561/',
    '72719': 'สวนสุนันทา MAP1402 ปลายภาค 1/2561/',
    '72730': 'สวนสุนันทา MAP1403 กลางภาค 2/2561/',
    '72732': 'สวนสุนันทา MAP1403 ปลายภาค 2/2561/',
    '72745': 'สวนสุนันทา MAI3307 กลางภาค 1/2568/',
    '72746': 'สวนสุนันทา MAI3307 ปลายภาค 1/2568/',
    '72747': 'สวนสุนันทา MAC3310 กลางภาค 1/2567/',
    '72748': 'สวนสุนันทา MAC3310 ปลายภาค 1/2567/',
    '72749': 'สวนสุนันทา MAC3310 กลางภาค 1/2566/',
    '72750': 'สวนสุนันทา MAC3310 ปลายภาค 1/2566/',
    '72751': 'สวนสุนันทา MAC3310 กลางภาค 1/2564/',
    '72752': 'สวนสุนันทา MAC3310 ปลายภาค 1/2564/',
    '72753': 'สวนสุนันทา MAP2403 กลางภาค 1/2562/',
    '72755': 'สวนสุนันทา MAP2403 ปลายภาค 1/2562/',
    '72761': 'สวนสุนันทา MAC3309 กลางภาค 2/2567/',
    '72762': 'สวนสุนันทา MAC3309 ปลายภาค 2/2567/',
    '72764': 'สวนสุนันทา MAC3309 กลางภาค 2/2566/',
    '72765': 'สวนสุนันทา MAC3309 ปลายภาค 2/2566/',
    '72766': 'สวนสุนันทา MAC3309 กลางภาค 2/2565/',
    '72767': 'สวนสุนันทา MAC3309 ปลายภาค 2/2565/',
    '72768': 'สวนสุนันทา MAC3310 กลางภาค 2/2564/',
    '72769': 'สวนสุนันทา MAC3310 ปลายภาค 2/2564/',
    '72770': 'สวนสุนันทา MAP2406 กลางภาค 2/2562/',
    '72771': 'สวนสุนันทา MAP2406 ปลายภาค 2/2562/',
    '72772': 'สวนสุนันทา MAP2406 กลางภาค 2/2561/',
    '72773': 'สวนสุนันทา MAP2406 ปลายภาค 2/2561/',
}

ALGEBRA = ('abstract-algebra', 'พีชคณิตนามธรรม', 'อุดมศึกษา', True)
ANALYSIS = ('real-analysis', 'การวิเคราะห์เชิงจริง', 'อุดมศึกษา', True)
FILES = {}


def u(file, uid, title, statement, covered=()):
    """A new unit; its sources come from CLAIMS below."""
    slug, topic, level, new_topic = file
    unit = dict(id=uid, kind='procedure', title=title, statement=statement,
                steps=['ระบุนิยามและทฤษฎีบทที่เกี่ยวข้อง', statement, 'ตรวจว่าทุกเงื่อนไขของนิยามครบถ้วน'],
                sources=[], covered_by=list(covered))
    if new_topic:
        unit['new_topic'] = True
    FILES.setdefault((slug, topic, level), []).append(unit)


A, R = 'math.algebra.', 'math.analysis.'


def new_units():
    u(ALGEBRA, A + 'integers-induction', 'จำนวนเต็ม ความสัมพันธ์ และอุปนัยเชิงคณิตศาสตร์',
      'ใช้ขั้นตอนวิธีการหาร ห.ร.ม. (gcd(a, b) = 1 เมื่อมี ax + by = 1) ฟังก์ชัน φ และ τ '
      'ตรวจสมบัติสะท้อน สมมาตร ถ่ายทอดของความสัมพันธ์ และพิสูจน์สูตรด้วยอุปนัยเชิงคณิตศาสตร์')
    u(ALGEBRA, A + 'groups-operations', 'การดำเนินการทวิภาคและกรุป',
      'ตรวจปิด เปลี่ยนกลุ่ม เอกลักษณ์ ตัวผกผัน (กึ่งกรุป โมนอยด์ กรุป อาบีเลียน); เติมตารางเคย์เลย์; '
      'อันดับของสมาชิก; ตัวผกผันการคูณใน ℤₙˣ ด้วยขั้นตอนวิธีของยุคลิด')
    u(ALGEBRA, A + 'subgroups-cyclic', 'กรุปย่อยและกรุปวัฏจักร',
      'H ≤ G เมื่อไม่ว่างและ ab⁻¹ ∈ H; ใน ℤₙ ตัวก่อกำเนิดคือ k ที่ gcd(k, n) = 1 และกรุปย่อยมีหนึ่งกรุปต่อตัวหาร; '
      'ℤₘ × ℤₙ เป็นวัฏจักรเมื่อ gcd(m, n) = 1; เขียนแลตทิซของกรุปย่อย')
    u(ALGEBRA, A + 'permutations', 'กรุปการเรียงสับเปลี่ยน',
      'คูณวัฏจักรจากขวาไปซ้าย เขียนเป็นวัฏจักรต่างสมาชิก อันดับคือ ค.ร.น. ของความยาววัฏจักร '
      'แล้วลดเลขชี้กำลังด้วยอันดับ')
    u(ALGEBRA, A + 'cosets-quotients', 'โคเซต ทฤษฎีบทลากรองจ์ กรุปย่อยปกติ และกรุปผลหาร',
      '|G| = [G : H]|H|; Ha = Hb ⟺ ab⁻¹ ∈ H; N ⊴ G เมื่อ gNg⁻¹ ⊆ N ทุก g; กรุปผลหาร G/N มี |G|/|N| สมาชิก '
      'และ (Na)(Nb) = N(ab)')
    u(ALGEBRA, A + 'homomorphisms', 'ฟังก์ชันสาทิสสัณฐานและสมสัณฐานของกรุป',
      'ตรวจ φ(ab) = φ(a)φ(b) หา Ker φ; φ เป็นหนึ่งต่อหนึ่งเมื่อ Ker φ ชัดเจน; ทฤษฎีบทสมสัณฐานบทที่หนึ่ง '
      'G/Ker φ ≅ φ(G); ทฤษฎีบทของเคย์เลย์; ℤₘ × ℤₙ ≅ ℤₘₙ เมื่อ gcd(m, n) = 1')
    u(ALGEBRA, A + 'rings-ideals', 'ริง ริงย่อย ไอดีล และตัวหารศูนย์',
      'ตรวจสัจพจน์ของริงและการแจกแจง; ริงย่อยปิดภายใต้ลบและคูณ ไอดีลดูดกลืนการคูณ (ซ้าย/ขวา); '
      'ในℤₙ ตัวหารศูนย์คือ a ≠ 0 ที่ gcd(a, n) > 1; ไอดีลของ ℤₙ ตรงกับตัวหารของ n (ใหญ่สุด/เฉพาะเมื่อเป็นจำนวนเฉพาะ); '
      'ฟังก์ชันสาทิสสัณฐานของริงและเคอร์เนล')
    u(ALGEBRA, A + 'polynomials-fields', 'ริงพหุนาม สมาชิกลดทอนไม่ได้ และฟีลด์',
      'นับพหุนามใน ℤₙ[x]; พหุนามดีกรี 2-3 ลดทอนไม่ได้เมื่อไม่มีราก; ใน ℤ[√−d] ใช้นอร์ม N(a + b√−d) = a² + db² '
      'ตรวจลดทอนไม่ได้และสมาชิกเฉพาะ; F[x]/⟨p(x)⟩ เป็นฟีลด์ขนาด |F|^deg p เมื่อ p ลดทอนไม่ได้ '
      'และหาตัวผกผันด้วยขั้นตอนวิธีของยุคลิด')
    u(ALGEBRA, A + 'school-connections', 'พีชคณิตนามธรรมกับคณิตศาสตร์ในโรงเรียน',
      'เชื่อมสมบัติกรุป ริง ฟีลด์ (ปิด เอกลักษณ์ ตัวผกผัน การแจกแจง) กับระบบจำนวนและพีชคณิตในหลักสูตรแกนกลาง')
    u(ANALYSIS, R + 'real-inequalities', 'อสมการและค่าสัมบูรณ์ของจำนวนจริง',
      'พิสูจน์อสมการโดยจัดเป็นผลบวกกำลังสอง (x − y)² ≥ 0 หรือ AM-GM; แยกกรณีเครื่องหมายเพื่อจัดการค่าสัมบูรณ์; '
      'ใช้อุปนัยเชิงคณิตศาสตร์กับสูตรผลบวก')
    u(ANALYSIS, R + 'supremum-topology', 'ขอบเขตบนน้อยสุด จุดลิมิต และเซตเปิดปิด',
      'แสดงว่า M เป็นขอบเขตบน และสำหรับทุก ε > 0 มีสมาชิกมากกว่า M − ε (สมบัติอาร์คิมีดีส); '
      'a เป็นจุดลิมิตเมื่อทุกย่านของ a มีสมาชิกอื่น; เซตปิดบรรจุจุดลิมิตทั้งหมด เซตเปิดคือส่วนเติมเต็มของเซตปิด')
    u(ANALYSIS, R + 'sequence-limits', 'ลิมิตของลำดับตามนิยามและลำดับโคชี',
      'ให้ ε > 0 หา N จากอสมการ |aₙ − L| < ε (หรือ aₙ > M สำหรับลิมิตอนันต์); ลำดับโคชีเมื่อ |aₘ − aₙ| < ε '
      'ทุก m, n > N และในจำนวนจริงลู่เข้าเมื่อเป็นลำดับโคชี; ใช้ทฤษฎีบทลิมิตของลำดับ')
    u(ANALYSIS, R + 'function-limits-continuity', 'ลิมิตและความต่อเนื่องตามนิยามเอปไซลอน-เดลตา',
      'จำกัด δ ≤ 1 เพื่อหาขอบเขตตัวประกอบที่เหลือ แล้วเลือก δ = min(1, ε/K); ลิมิตอนันต์ใช้ M แทน ε; '
      'ต่อเนื่องสม่ำเสมอเมื่อ δ ไม่ขึ้นกับจุด (เช่นฟังก์ชันลิปชิตซ์ หรือฟังก์ชันต่อเนื่องบนช่วงปิด)')
    u(ANALYSIS, R + 'differentiation-theorems', 'ทฤษฎีบทค่ามัชฌิมและทฤษฎีบทฟังก์ชันผกผัน',
      'พิสูจน์อสมการด้วย MVT: f(x) − f(1) = f′(c)(x − 1) แล้วประมาณ f′(c); f′ > 0 ทำให้ f หนึ่งต่อหนึ่ง '
      'และ (f⁻¹)′(f(a)) = 1/f′(a); หาอนุพันธ์ได้ที่จุดตามนิยามลิมิตผลต่างผลหาร',
      ['math.mean_value_theorem', 'math.mvt_c_value'])
    u(ANALYSIS, R + 'riemann-integral', 'ผลบวกรีมันน์และการหาปริพันธ์ได้',
      'ผลบวกบน U(P, f) และล่าง L(P, f) จากค่าสูงสุดต่ำสุดในแต่ละช่วงย่อย; f หาปริพันธ์ได้เมื่อ U − L < ε; '
      'ผลบวกรีมันน์ของผลแบ่งสม่ำเสมอแล้วให้ n → ∞ ได้ I(f); ใช้การเปลี่ยนตัวแปรและการอินทิเกรตทีละส่วนพิสูจน์สมการปริพันธ์')
    u(ANALYSIS, R + 'series-convergence', 'การลู่เข้าของอนุกรมจำนวนจริง',
      'หาผลบวกของอนุกรมเทเลสโคปและเรขาคณิต; ทดสอบด้วยราก อัตราส่วน การเปรียบเทียบ อนุกรมสลับ และดีริคเลต์; '
      'แยกลู่เข้าสัมบูรณ์กับลู่เข้าแบบมีเงื่อนไข; เกณฑ์โคชีของอนุกรม; ช่วงการลู่เข้าของอนุกรมกำลัง',
      ['math.series_convergence_tests', 'math.series_converges'])


def spec(text):
    """'1-4 5.1-3 9 2.1ก' → [1, 2, 3, 4, '5.1', '5.2', '5.3', 9, '2.1ก']."""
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
            out.append(int(tok) if tok.isdigit() else tok)
    return out


C = 'math.calculus.'
LIM, TRIGLIM, LH, DEF = 'math.calculus.limits-continuity', C + 'trig-limits', C + 'lhopital-rule', C + 'derivative-definition'
TRANS, IMPL, ITRIG, COMP = (C + 'transcendental-derivatives', C + 'implicit-logarithmic-differentiation',
                            C + 'inverse-trig-derivatives', 'math.derivative.composite')
TAN, LIN, OPT, EXT, SKETCH = (C + 'tangent-conditions', C + 'linear-approximation', C + 'optimization',
                              C + 'extrema-basics', C + 'curve-sketching')
BASIC, USUB, PARTS, TPOW, TSUB, PF, IMPROPER, DPROP = (
    C + 'basic-antiderivative-forms', C + 'u-substitution', C + 'integration-by-parts', C + 'trig-power-integrals',
    C + 'trig-substitution-integrals', C + 'partial-fraction-integrals', C + 'improper-integrals',
    C + 'definite-integral-properties')
AREA, VOL, POLAR = C + 'area-between', C + 'volume-of-revolution', C + 'polar-coordinates-curves'
SERIES, MAC, POWER, SEQ = (C + 'series-convergence-tests', C + 'maclaurin-polynomials', C + 'power-series-convergence',
                           'math.series.sequence-limit')
TERMS, ARITH, TELE, GEOM = ('math.sequence.terms', 'math.sequence.arithmetic', 'math.series.telescoping',
                            'math.series.infinite-geometric')
DOT, CROSS, LINES, VVF = 'math.vector.dot-angle', 'math.vector.cross-product', C + 'lines-and-planes', C + 'vector-valued-functions'
MLIM, PART, CHAIN, ITER, REV, POL2 = (C + 'multivariable-limits', C + 'partial-derivatives', C + 'multivariable-chain-rule',
                                      C + 'iterated-double-integrals', C + 'reverse-order-of-integration',
                                      C + 'polar-double-integrals')
FIRST, EXACT = C + 'first-order-ode-types', C + 'exact-equations'
INTS, GROUPS, SUBG, PERM, COSET, HOMO, RING, POLYF, SCHOOLALG = (
    A + 'integers-induction', A + 'groups-operations', A + 'subgroups-cyclic', A + 'permutations',
    A + 'cosets-quotients', A + 'homomorphisms', A + 'rings-ideals', A + 'polynomials-fields', A + 'school-connections')
INEQ, TOPO, RSEQ, FUNLIM, RDIFF, RIEMANN, RSERIES = (
    R + 'real-inequalities', R + 'supremum-topology', R + 'sequence-limits', R + 'function-limits-continuity',
    R + 'differentiation-theorems', R + 'riemann-integral', R + 'series-convergence')

CLAIMS = {
    # Calculus I-II in Thai (MAP1402, MAP1403)
    '72718': {LIM: '1.1-3 2.1 2.2 3.2 4.1 4.2', COMP: '1.4', TRANS: '1.5 1.6 1.7 5.2 6.1', ITRIG: '1.8', EXT: '1.9',
              SKETCH: '1.10 9', TRIGLIM: '3.1', DEF: '5.1', IMPL: '6.2', TAN: '7.1', LIN: '7.2', OPT: '8',
              LH: '10.1 10.2'},
    '72719': {BASIC: '1.1 1.3', DPROP: '1.2 1.5 1.6 4.1 4.2', USUB: '1.4 2.1 2.2 5.2', PF: '1.7 6.1',
              TPOW: '1.8 1.9 6.2', IMPROPER: '1.10 10.1 10.2', RIEMANN: '3.1 3.2', PARTS: '5.1', TSUB: '7',
              AREA: '8', VOL: '9'},
    '72730': {TERMS: '1.1', ARITH: '1.2', TELE: '1.3', GEOM: '1.4 3.1', POWER: '1.5 1.7 5', MAC: '1.6 6.1 6.2 7.1 7.2',
              DOT: '1.8', LINES: '1.9 1.10 8.2 9.1 9.2', SEQ: '2.1 2.2', SERIES: '3.2 4.1 4.2', CROSS: '8.1', VVF: '10'},
    '72732': {POLAR: '1.1 1.8 1.9 1.10 2 3', PART: '1.2 1.3 5.1', MLIM: '1.4 4.1 4.2', ITER: '1.5 7.1', FIRST: '1.6 1.7 9.1 9.2 10.2',
              CHAIN: '5.2', LIN: '6', REV: '7.2', POL2: '8.1 8.2', EXACT: '10.1'},
    # Abstract algebra and analysis
    '72745': {INTS: '1 2 12.1', GROUPS: '3 4 11.1 11.2 11.3 11.4 12.2 13 14.2', COSET: '5 9 10 17.3 18', SUBG: '6 7 8 15.1 15.2 16.1 16.2 16.3 17.1 17.2', PERM: '14.1'},
    '72746': {HOMO: '1 2 6 11.1 11.2 11.3 12.1', RING: '3 4 7 8 9 12.2 13.1 13.2 13.3 14.1 14.2 15 16.1', POLYF: '5 10 16.2 17.1 17.2 18'},
    '72747': {INTS: '1 2 6 12.1', GROUPS: '3 4 11.1 11.2 11.3 11.4 12.2 13 14.2', SUBG: '5 7 8 15.1 15.2 16.1 16.2 16.3', COSET: '9 10 17 18', PERM: '14.1'},
    '72748': {HOMO: '1 2 6 11.1 11.2 11.3 12.1', POLYF: '3 5 10 16.2 17.1 17.2 18.1 18.2', RING: '4 7 8 9 12.2 13.1 13.2 13.3 14.1 14.2 14.3 15 16.1'},
    '72749': {INTS: '1 2 11', GROUPS: '3 4 6 12 13 21.1 21.2 21.3 21.4 22 23', PERM: '5 14 15', SUBG: '7 8 16 17 20 24.1 24.2 25.1 25.2 25.3', COSET: '9 10 18 19 26'},
    '72750': {RING: '1 2 3 6 7 13.1 13.2 14.1 14.2 14.3 15 16', POLYF: '4 5 9 10 17.1 17.2 18.1 18.2', HOMO: '8 11.1 11.2 11.3 12.1 12.2'},
    '72751': {INTS: '1.1 1.2', GROUPS: '2.1ก 2.1ข 2.1ค 2.2 3.1 3.2 4.1 4.2ก 4.2ข 4.2ค', PERM: '5.1 5.2', SUBG: '6.1 6.2 7.1 8.1 8.2 8.3', COSET: '7.2 9.1 9.2 10'},
    '72752': {HOMO: '1.1 1.2 2.1 2.2', RING: '3.1 3.2 4.1 4.2 5.1 5.2 6.1 6.2 7', POLYF: '8 9 10.1 10.2'},
    '72753': {INTS: '1.1 2.1 2.2', GROUPS: '1.2 1.3 1.4 3.1.3 3.2 4 5.1 5.2', PERM: '1.5 6.1 6.2', SUBG: '1.6 1.7 1.8 7.1 7.2 8.1 8.2 8.3', COSET: '1.9 1.10 9.1 9.2 10.1 10.2'},
    '72755': {HOMO: '1.1 1.2 2.1 2.2 3.1 3.2', COSET: '1.3', RING: '1.4 1.5 1.7 1.8 4 5.1 5.2 6.1 6.2 7.1', POLYF: '1.6 1.9 1.10 7.2 8.1 8.2 9.1 9.2', SCHOOLALG: '10.1 10.2'},
    '72761': {INEQ: '1 2', TOPO: '3 7', RSEQ: '4 5 6 10', FUNLIM: '8 9'},
    '72762': {FUNLIM: '1 2', RDIFF: '3 4.1 4.2 4.3', RIEMANN: '5 6 7', RSERIES: '8 9 10'},
    '72764': {INEQ: '1 2', TOPO: '3 7', RSEQ: '4 5 6', FUNLIM: '8 9 10'},
    '72765': {FUNLIM: '1 2', RDIFF: '3 4.1 4.2 4.3', RIEMANN: '5 6 7', RSERIES: '8 9 10'},
    '72766': {INEQ: '1 2', TOPO: '3.1 3.2 7', RSEQ: '4 5 6', FUNLIM: '8 9 10'},
    '72767': {FUNLIM: '1 2', RDIFF: '3 4.1 4.2 4.3', RIEMANN: '5 6.1 6.2 7', RSERIES: '8 9 10'},
    '72768': {INEQ: '1 2', TOPO: '3 7', RSEQ: '4 5 6 10', FUNLIM: '8 9'},
    '72769': {FUNLIM: '1 2', RDIFF: '3 4.1 4.2 4.3', RIEMANN: '5 6.1 6.2 7', RSERIES: '8 9 10'},
    '72770': {INEQ: '1 2', TOPO: '3 7 Extra', RSEQ: '4 5 6', FUNLIM: '8 9 10'},
    '72771': {FUNLIM: '1 2', RDIFF: '3 4', RIEMANN: '5 6 7', RSERIES: '8 9 10'},
    '72772': {INEQ: '1 2 3', TOPO: '4', RSEQ: '5 6 7 8', FUNLIM: '9 10 11 12'},
    '72773': {RDIFF: '1 2 3', RIEMANN: '4 5 10', RSERIES: '6 7 8', RSEQ: '9 12', TOPO: '11'},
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
