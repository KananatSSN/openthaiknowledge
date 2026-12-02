"""Knowledge claims for the scanned maths entrance papers, wave 2 (re-runnable, idempotent).

Four PCSHS Science-Mathematics Tests (2565 with TutorDD's answers, 2560 and the
two 2559 scans, 13039 the lower-secondary paper and 30660 the primary one),
Samsen Wittayalai's ม.1 paper (tagged 2558, its solutions are headed 2559),
two Patumwan ม.1 papers (2555, and 2560 with a Big Brain practice set whose
eight items repeat Patumwan 2555 items 1-8 and are tagged on their own) and
the handwritten สอวน. 2561 camp-1 paper. Every question is claimed by its
exam tag; most skills already have a unit and get these tags on it
(``extend``). New units come from skills these papers add, and their topic
and level are read from the topic file they join.
"""
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
_wave2b = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_entrance_wave2b.py')))
write_topic = _wave2b['write_topic']

PCSHS65 = 'PCSHS SMT 2565/'
PCSHS60 = 'PCSHS SMT 2560/'
PCSHS59M = 'PCSHS SMT 2559 (13039)/'
PCSHS59P = 'PCSHS SMT 2559 (30660)/'
SAMSEN58 = 'เข้า ม.1 สามเสนวิทยาลัย 2558/'
PATUM55 = 'เข้า ม.1 สาธิตปทุมวัน 2555/'
PATUM60 = 'เข้า ม.1 สาธิตปทุมวัน 2560/'
BIGBRAIN = 'ชุดเสริมบิ๊กเบรน เข้า ม.1/'
POSN61 = 'สอวน. คณิตศาสตร์ 2561/'

FILES, EXTEND = {}, {}


def topic(slug):
    head = json.loads((ROOT / f'otk/knowledge/math/entrance-{slug}.json').read_text(encoding='utf-8'))
    return ('entrance-' + slug, head['topic'], head['level'])


def u(file, slug, statement, tags, covered=()):
    unit = dict(id='math.entrance.' + slug, kind='procedure', title=statement[:60], statement=statement,
                steps=['ระบุสิ่งที่โจทย์กำหนดและสิ่งที่ต้องหา', statement, 'ตรวจคำตอบกับเงื่อนไขของโจทย์'],
                sources=[{'tag': t} for t in tags], covered_by=['math.' + k for k in covered])
    FILES.setdefault(topic(file), []).append(unit)


def claim(prefix, mapping):
    """mapping: {slug: item numbers}; numbers may be ints or 'part.n' strings."""
    for slug, ns in mapping.items():
        EXTEND.setdefault('math.entrance.' + slug, []).extend(prefix + str(n) for n in ns)


def new_units():
    u('primary-patterns', 'multiplier-pattern-terms',
      'หาพจน์ที่หายไปในแบบรูปที่แต่ละพจน์ได้จากพจน์ก่อนหน้าคูณหรือหารด้วยตัวคูณที่เปลี่ยนไปตามลำดับ (×2, ×3, ×4, … หรือ ÷2 ทุกครั้ง)',
      [PCSHS65 + '3'])
    u('number-theory', 'next-palindrome',
      'หาจำนวนพาลินโดรมถัดไปที่อยู่ในช่วงที่กำหนด โดยไล่เลขโดดจากหลักกลางและหลักนอกสุด แล้วหาผลต่างกับจำนวนเดิม',
      [PCSHS65 + '13'])
    u('counting', 'venn-region-counts',
      'เขียนแผนภาพเวนน์ของกลุ่มที่ซ้อนทับกัน แล้วเติมจำนวนในแต่ละส่วน (เฉพาะกลุ่มเดียว สองกลุ่ม สามกลุ่ม) เพื่อหาจำนวนที่ถาม',
      [PCSHS65 + '21.1', PCSHS65 + '21.2', PCSHS65 + '21.3'])
    u('primary-word-problems', 'latin-square-fill',
      'เติมสัญลักษณ์ลงตาราง n × n ให้แต่ละแถวและแต่ละหลักมีสัญลักษณ์ครบโดยไม่ซ้ำ แล้วรวมค่าของช่องที่ถาม',
      [PCSHS65 + '23', PCSHS59P + '2.6'])
    u('primary-fractions', 'unit-fraction-sum',
      'เขียนเศษส่วนเป็นผลบวกของเศษส่วนที่มีตัวเศษเป็น 1 (เศษส่วนแบบอียิปต์) โดยดึงเศษส่วน 1/n ที่ใหญ่ที่สุดที่ไม่เกินออกทีละตัว',
      [PCSHS60 + '1.4'])
    u('number-theory', 'divisor-count-formula',
      'แยกตัวประกอบเฉพาะ n = p^a · q^b · … แล้วนับตัวหารด้วย (a + 1)(b + 1)…; นับตัวหารที่เป็นกำลังสองด้วยเลขชี้กำลังคู่ '
      'หรือหาจำนวนที่น้อยที่สุดที่มีจำนวนตัวหารตามกำหนด',
      [PCSHS60 + '2.1', POSN61 + '3', POSN61 + '30'])
    u('primary-shapes', 'tile-shape-enumeration',
      'นับรูปแบบที่ต่างกันของการต่อกระเบื้องรูปเดียวกันด้านชนด้าน โดยถือว่ารูปที่หมุนหรือพลิกแล้วทับกันได้เป็นรูปเดียวกัน',
      [PCSHS60 + '2.7'])
    u('discriminant', 'always-positive-quadratic',
      'ใช้ว่า ax² + bx + c > 0 ทุก x เมื่อ a > 0 และ b² − 4ac < 0 เพื่อหาช่วงหรือจำนวนของพารามิเตอร์ที่ทำให้อสมการเป็นจริงทุกค่า',
      [PCSHS59M + '1.6'])
    u('counting', 'grid-path-count',
      'นับเส้นทางที่สั้นที่สุดบนตารางถนนด้วยการบวกจำนวนวิธีจากจุดซ้ายและล่าง (หรือ C(m + n, m)) และคูณสองช่วงเมื่อต้องผ่านจุดที่กำหนด',
      [PCSHS59P + '1.6'])
    u('primary-word-problems', 'logic-deduction',
      'จัดข้อมูลเป็นตารางหรือแผนผัง แล้วใช้เงื่อนไขทีละข้อตัดกรณีที่ขัดแย้ง (ใครนั่งตรงไหน ใส่สีอะไร ใครพูดจริง) จนเหลือกรณีเดียว',
      [PCSHS59P + '1.13', POSN61 + '1'])
    u('primary-whole-numbers', 'queue-position-count',
      'หาจำนวนคนในแถวจากลำดับที่นับจากหัวแถวและท้ายแถว: ทั้งหมด = ลำดับจากหน้า + ลำดับจากหลัง − 1',
      [PATUM55 + '1', BIGBRAIN + '1'])
    u('primary-time', 'calendar-weekday',
      'ใช้ว่าวันเดียวกันของสัปดาห์ห่างกัน 7 วัน หาวันที่ของวันนั้นจากผลรวมที่กำหนด แล้วนับต่อข้ามเดือนตามจำนวนวันของเดือนเพื่อหาวันในสัปดาห์',
      [PATUM60 + '1.6'])
    u('number-theory', 'units-digit-power',
      'หาหลักหน่วยของ aⁿ จากรอบซ้ำของหลักหน่วยของกำลัง (รอบละ 4) หลังจากหาเลขชี้กำลังตามที่โจทย์กำหนด',
      [POSN61 + '2'])


def pcshs65():
    claim(PCSHS65, {
        'order-of-operations-nested': [1], 'fraction-order-of-operations': [2], 'parallel-angle-chase': [4],
        'pie-angle-share': [5], 'count-squares-figure': [6], 'triangle-area-ratio': [7],
        'squares-from-rectangle': [8], 'whole-from-percent': [9], 'coin-count-system': [10],
        'number-triple-conditions': [11], 'lcm-meeting-time': [12], 'fuel-rate': [14],
        'angle-sum-straight-line': [15], 'shaded-area-circles': [16], 'stacked-blocks-volume': [17],
        'square-rectangle-area': [18], 'percent-change-count': [19], 'pouring-shares': [20],
        'defined-operation': [22], 'multi-step-money': [24], 'digit-condition-casework': [25],
    })


def pcshs60():
    claim(PCSHS60, {
        'cryptarithm-digits': ['1.1'], 'multi-step-money': ['1.2'], 'mean-total-parts': ['1.3'],
        'shaded-area-circles': ['1.5'], 'rate-over-time': ['1.6'], 'weight-relations': ['1.7'],
        'figure-pattern-count': ['1.8', '2.9'], 'integer-fraction-pairs': ['1.9'],
        'integer-bounds-inequalities': ['1.10'], 'arithmetic-sum': ['1.11'], 'defined-operation': ['1.12', '2.3'],
        'parallel-angle-chase': ['1.13', '2.10'], 'pie-angle-share': ['1.14'], 'composite-solid-surface': ['1.15'],
        'order-of-operations-nested': ['2.2'], 'number-base-codes': ['2.4'], 'exponent-laws-m2': ['2.5'],
        'legs-count-equation': ['2.6'], 'overlapping-circle-petals': ['2.8'], 'task-scheduling': ['3.1'],
        'linear-cost-model': ['3.2.1', '3.2.2', '3.2.3'],
    })


def pcshs59():
    claim(PCSHS59M, {
        'gcd-lcm-statements': ['1.1'], 'number-base-codes': ['1.2'], 'small-integer-system': ['1.3'],
        'compare-fraction-expressions': ['1.4'], 'exponent-laws-m2': ['1.5'], 'alloy-percent': ['1.7'],
        'integer-mean-order': ['1.8'], 'chord-angle-chase': ['1.9'], 'similar-triangles-ratio': ['1.10', '2.11'],
        'trig-ratio-expressions': ['1.11'], 'intersecting-chords-power': ['1.12'], 'recast-volume-count': ['1.13'],
        'composite-solid-volume': ['1.14', '1.15'], 'rational-division-simplify': ['2.1'],
        'repeating-decimal-fraction': ['2.2', '2.5'], 'estimate-sum-bounds': ['2.3'],
        'polynomial-operations': ['2.4'], 'rationalize-surds': ['2.6'], 'symmetric-sum-product': ['2.7'],
        'consecutive-product-plus-one': ['2.8'], 'pie-angle-share': ['2.9'],
        'right-triangle-cevian-cosine': ['2.10'], 'shaded-area-circles': ['2.12'],
        'similar-right-triangles-parallel': ['2.13'], 'probability-without-replacement': ['2.14'],
        'data-conditions-statistics': ['2.15'],
    })
    claim(PCSHS59P, {
        'wire-shapes-perimeter': ['1.1'], 'digit-position-sequence': ['1.2'], 'distributive-pairing': ['1.3'],
        'markup-then-discount': ['1.4'], 'solid-net-folding': ['1.5'], 'gcd-with-remainders': ['1.7'],
        'composite-solid-volume': ['1.8'], 'gcd-lcm-statements': ['1.9'], 'painted-cube-faces': ['1.10'],
        'continued-fraction': ['1.11'], 'weight-relations': ['1.12'], 'parallel-angle-chase': ['1.14'],
        'pie-angle-share': ['1.15'], 'ratio-chain-parts': ['2.1'], 'tiling-cost-estimate': ['2.2'],
        'fibonacci-like-sum': ['2.3'], 'triangle-area-ratio': ['2.4'], 'chase-catch-up-time': ['2.5'],
        'block-fraction-sum': ['2.7'], 'figure-pattern-count': ['2.8'], 'geometric-sum-closed-form': ['2.9'],
        'defined-operation': ['2.10'],
    })


def samsen58():
    claim(SAMSEN58, {
        'gcd-spacing': [1], 'continued-fraction': [2], 'integer-fraction-pairs': [3], 'age-fraction-relations': [4],
        'coin-count-system': [5], 'group-ratio-equation': [6], 'map-directions': [7],
        'order-of-operations-nested': [8], 'digit-pattern-sequence': [9], 'quadrilateral-properties': [10],
        'square-rectangle-area': [11], 'wire-shapes-perimeter': [12], 'shaded-area-circles': [13],
        'stacked-blocks-volume': [14], 'tank-volume-fraction': [15], 'figure-pattern-count': [16],
        'outfit-count-condition': [17], 'percent-after-adding': [18], 'markup-then-discount': [19],
        'chart-two-series': [20],
    })


def patumwan():
    shared = {  # Patumwan 2555 items 1-8 are the Big Brain items 1-8
        'arithmetic-pattern-term': [2], 'algebraic-price': [3], 'linear-distribution-equation': [4],
        'telescoping-fraction-sum': [5], 'continued-fraction': [6], 'integer-statements': [7], 'gcd-spacing': [8],
    }
    claim(BIGBRAIN, shared)
    claim(PATUM55, shared)
    claim(PATUM55, {
        'gcd-spacing': [9], 'square-fifteen-degree-point': [10], 'rate-over-time': [11],
        'solve-linear-equation': [12], 'fence-area-partition': [13], 'arc-perimeter': [14],
        'right-triangle-two-heights': [15], 'composite-solid-volume': [16, 20], 'group-ratio-equation': [17],
        'counting-arrangements': [18], 'prism-pyramid-volume': [19], 'blend-price-profit': [21],
        'successive-percent-increase': [22], 'decimal-money-word': [23], 'fraction-of-remainder': [24],
        'chart-two-series': [25],
    })
    claim(PATUM60, {
        'powers-evaluate': ['1.1'], 'fraction-of-remainder': ['1.2'], 'arithmetic-sum': ['1.3'],
        'painted-cube-faces': ['1.4'], 'linear-distribution-equation': ['1.5'], 'gcd-with-remainders': ['1.7'],
        'quadrilateral-properties': ['1.8'], 'triangle-angle-sum': ['1.9'], 'magic-square': ['1.10'],
        'square-sector-shaded': ['1.11'],
    })


def posn61():
    claim(POSN61, {
        'gcd-lcm-statements': [4], 'congruence-arithmetic': [5, 7], 'remainder-conditions': [6],
        'subset-sum-threshold-count': [8], 'pythagoras-figures': [9], 'symmetric-sum-product': [10],
        'integer-expression': [11], 'inequality-bounds': [12], 'cube-sum-identity': [13],
        'digit-condition-casework': [14, 27], 'polynomial-operations': [15], 'factor-theorem-unknowns': [16],
        'incircle-right-triangle': [17], 'quadrilateral-region-ratio': [18],
        'similar-right-triangles-parallel': [19], 'tangent-lengths-area': [20],
        'cone-equal-volume-system': [21], 'similar-triangles-ratio': [22], 'chord-angle-chase': [23],
        'intersecting-chords-power': [24], 'transfer-two-stage': [25], 'cube-colourings': [26],
        'guessing-binomial': [28], 'two-event-union': [29],
    })


def main():
    new_units()
    pcshs65()
    pcshs60()
    pcshs59()
    samsen58()
    patumwan()
    posn61()
    for (slug, topic_name, level), units in FILES.items():
        write_topic(ROOT / f'otk/knowledge/math/{slug}.json', topic_name, units, level)
    _wave2b['EXTEND'].clear()
    _wave2b['EXTEND'].update(EXTEND)
    _wave2b['apply_extend']()


if __name__ == '__main__':
    main()
