"""Knowledge claims for the scanned maths entrance papers, wave 1 (re-runnable, idempotent).

KVIS 2568 round 1 (a recollection), the four MWIT scans (three from ครูตั้ม's
channel, tagged by entry year, and the Math Round 1 2568 scan), Triam Udom
2566, Yasothon Pittayakom's อัจฉริยภาพคณิตศาสตร์ ม.3 2569 and the PCSHS
Science-Mathematics Test 2568. Every question is claimed by its exam tag; most
skills were claimed by earlier waves and get these tags on the same unit
(``extend``). ``covered_by`` names only sets that practise the skill.
"""
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
_wave2b = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_entrance_wave2b.py')))
write_topic = _wave2b['write_topic']

KVIS68 = 'เข้า ม.4 KVIS 2568/'
MWIT65 = 'เข้า ม.4 MWIT 2566 รอบ 1 (ครูตั้ม)/'
MWIT66 = 'เข้า ม.4 MWIT 2567 รอบ 1 (ครูตั้ม)/'
MWIT67 = 'เข้า ม.4 MWIT 2568 รอบ 1 (ครูตั้ม)/'
MWIT68 = 'เข้า ม.4 MWIT 2568 รอบ 1 (Math Round 1)/'
TU66 = 'เข้า ม.4 เตรียมอุดมฯ 2566/'
YASO = 'ยโสธรพิทยาคม ม.3 2569/'
PCSHS68 = 'PCSHS SMT 2568/'

M1NUM = ('entrance-number-theory', 'จำนวนเต็ม', 'ม.1')
M4POLY = ('entrance-polynomials', 'การหารพหุนาม', 'ม.4')
M6SERIES = ('entrance-series', 'อนุกรม', 'ม.6')

FILES, EXTEND = {}, {}


def u(file, slug, statement, tags, covered=()):
    unit = dict(id='math.entrance.' + slug, kind='procedure', title=statement[:60], statement=statement,
                steps=['ระบุสิ่งที่โจทย์กำหนดและสิ่งที่ต้องหา', statement, 'ตรวจคำตอบกับเงื่อนไขของโจทย์'],
                sources=[{'tag': t} for t in tags], covered_by=['math.' + k for k in covered])
    FILES.setdefault(file, []).append(unit)


def claim(prefix, mapping):
    """mapping: {slug: item numbers}; numbers may be ints or 'part.n' strings."""
    for slug, ns in mapping.items():
        EXTEND.setdefault('math.entrance.' + slug, []).extend(prefix + str(n) for n in ns)


def new_units():
    u(M4POLY, 'cube-sum-identity',
      'ใช้เอกลักษณ์ a³ + b³ + c³ − 3abc = (a + b + c)(a² + b² + c² − ab − bc − ca) หรือ a + b + c = 0 ⇒ a³ + b³ + c³ = 3abc '
      'และ (x³ + y³)/(x² − xy + y²) = x + y เพื่อย่อนิพจน์กำลังสาม',
      [TU66 + '13', TU66 + '19', TU66 + '22'])
    u(M6SERIES, 'geometric-sum-closed-form',
      'เขียนผลบวกของกำลังที่เรียงกันเป็นรูปปิด (r − 1)(rⁿ + … + r + 1) = rⁿ⁺¹ − 1 แล้วเทียบเป็นกำลังของจำนวนเต็ม',
      [TU66 + '16'])
    u(M6SERIES, 'factor-product-telescoping',
      'แยกตัวประกอบแต่ละพจน์ของผลคูณ (เช่น x⁴ + 4 = (x² − 2x + 2)(x² + 2x + 2)) ให้ตัวประกอบตัดกันระหว่างเศษและส่วน',
      [TU66 + '20'])
    u(M1NUM, 'decode-from-examples',
      'อนุมานกฎของรหัสจากตัวอย่างที่ให้ (ลำดับของส่วนผสมหรือตำแหน่งของเลข) แล้วเข้ารหัสหรือถอดรหัสกรณีใหม่',
      [PCSHS68 + '3.2'])


def kvis68():
    claim(KVIS68, {
        'successive-percent-increase': [1], 'gcd-spacing': [2], 'counting-arrangements': [3],
        'shaded-area-circles': [4], 'train-passing': [5], 'pythagoras-figures': [6],
        'quadrilateral-region-ratio': [7], 'mean-correction': [8], 'box-plot-quartiles': [9],
    })


def mwit():
    claim(MWIT65, {
        'gcd-lcm-statements': [1], 'sums-of-all-but-one': [2], 'data-conditions-statistics': [3],
        'factor-product-extremes': [4], 'defined-operation': [5, 9], 'telescoping-product': [6],
        'max-intersections': [7], 'cryptarithm-digits': [8], 'inscribed-trapezoid-area': [12],
        'ratio-chain-parts': [13], 'integer-fraction-pairs': [14], 'composite-squares-area': [15, 18],
        'round-robin-points': [16, 17], 'triangle-angle-sum': [19], 'transformations-coordinates': [20],
        'route-count-bridges': [21], 'paper-folding': [22], 'circle-scale-area': [23, 24],
        'number-base-codes': [28, 29], 'chart-two-series': [30], 'equilateral-triangle-area': [31],
    })
    claim(MWIT66, {
        'compare-discounts': [1], 'hexagon-midpoint-triangle': [2], 'percent-categories': [3],
        'heading-turns': [4], 'median-frequency-table': [5], 'volume-units-trips': [6],
        'exponent-laws-compare': [7], 'cyclic-counting-game': [8], 'figure-pattern-count': [14],
        'number-triple-conditions': [15], 'data-conditions-statistics': [16], 'chase-catch-up-time': [17],
        'fence-area-partition': [18], 'legs-count-equation': [19], 'isosceles-trapezoid-area': [20],
        'sign-grid-count': [21], 'integer-mean-order': [22], 'reciprocal-arithmetic-sum': [23],
        'defined-operation': [24], 'distinct-prime-factors': [25], 'square-circle-radius': [26],
        'parallel-angle-chase': [27], 'gcd-with-remainders': [28],
        'number-base-codes': list(range(29, 37)),
    })
    claim(MWIT67, {
        'remainder-conditions': [1], 'real-roots-of-powers': [2], 'two-price-system-discount': [3],
        'sales-relations': [4, 5, 10], 'tank-volume-fraction': [6], 'periodic-schedule-total': [7],
        'quadrilateral-region-ratio': [8], 'rotation-point-triangle': [9], 'digit-position-sequence': [11],
        'trapezoid-reflection': [12], 'exponent-expression-square': [13], 'mean-correction': [14],
        'probability-without-replacement': [15], 'weighted-average': [16], 'sum-of-squares-zero': [17],
        'mean-median-mode-conditions': [18], 'prism-pyramid-volume': [19], 'dice-sum-probability': [20],
        'composite-squares-area': [21], 'number-base-codes': [22, 23, 24, 25, 26],
    })
    claim(MWIT68, {
        'remainder-conditions': [1], 'real-roots-of-powers': [2], 'two-price-system-discount': [3],
        'sales-relations': [4, 5, 19], 'periodic-schedule-total': [7], 'mean-total-parts': [8],
        'probability-without-replacement': [9], 'trapezoid-reflection': [10], 'tank-volume-fraction': [11],
        'prism-pyramid-volume': [12], 'exponent-expression-square': [13], 'dice-sum-probability': [14],
        'sum-of-squares-zero': [15], 'quadrilateral-region-ratio': [16], 'mean-correction': [17],
        'mean-median-mode-conditions': [18], 'composite-squares-area': [20], 'weighted-average': [21],
        'digit-position-sequence': [22], 'number-base-codes': [23, 24, 25, 26, 27],
    })


def tu66():
    claim(TU66, {
        'order-of-operations-nested': [1], 'pythagoras-figures': [2], 'roots-arithmetic': [3, 28],
        'congruence-arithmetic': [4], 'rational-substitution': [5], 'reciprocal-power-identity': [6, 14],
        'right-triangle-cevian-cosine': [7], 'parabola-parameters': [8], 'factor-theorem-unknowns': [9],
        'chord-angle-chase': [10], 'integer-expression': [11], 'radical-simplify-solve': [12],
        'telescoping-fraction-sum': [15], 'pentagon-area-parallel': [17], 'square-points-angle': [18],
        'symmetric-sum-product': [21], 'ratio-chain-linear-system': [23], 'sum-of-squares-formula': [24],
        'british-flag-theorem': [25], 'equilateral-triangle-area': [26], 'trapezoid-special-angles': [27],
        'reciprocal-substitution-system': [29], 'two-radical-equation': [30],
    })


def yasothon():
    claim(YASO, {
        'integer-bounds-inequalities': ['1.1', '2.1'], 'inequality-bounds': ['1.2', '1.5'],
        'mean-total-parts': ['1.3'], 'pythagoras-figures': ['1.4', '1.12', '1.17', '1.18'],
        'factor-theorem-unknowns': ['1.6', '2.4'], 'rational-division-simplify': ['1.7'],
        'polynomial-operations': ['1.8'], 'telescoping-product': ['1.9'],
        'quadratic-substitution-equation': ['1.10', '1.28'], 'factor-quadratic-conditions': ['1.11', '1.14'],
        'rational-substitution': ['1.13'], 'roots-arithmetic': ['1.15'],
        'similar-right-triangles-parallel': ['1.16'], 'similar-triangles-ratio': ['1.19', '2.8', '2.9'],
        'two-observer-elevation': ['1.20'],
        'parabola-parameters': ['1.21', '1.22', '1.23', '1.24', '1.25'],
        'box-plot-compare': ['1.26'], 'box-plot-quartiles': ['1.27'], 'coin-count-system': ['2.2'],
        'composite-solid-volume': ['2.3'], 'symmetric-sum-product': ['2.5', '2.7'],
        'radical-substitution-equation': ['2.6'], 'mean-median-mode-conditions': ['2.10'],
    })


def pcshs68():
    claim(PCSHS68, {
        'telescoping-product': ['1.1'], 'markup-then-discount': ['1.2'], 'symbol-grid-equations': ['1.3'],
        'figure-pattern-count': ['1.4'], 'parallel-angle-chase': ['1.5'],
        'shaded-area-circles': ['1.6', '1.7', '2.6', '2.7'], 'paper-folding': ['1.8'],
        'multi-step-money': ['1.9', '3.3'], 'chart-two-series': ['1.10', '2.10'],
        'gcd-lcm-statements': ['2.1'], 'cryptarithm-digits': ['2.2'], 'algebraic-price': ['2.3'],
        'number-triple-conditions': ['2.4'], 'composite-solid-volume': ['2.5'],
        'composite-solid-surface': ['2.8'], 'percent-categories': ['2.9'], 'cyclic-counting-game': ['3.1'],
        'dice-sum-probability': ['3.4'], 'scoring-equation': ['3.5'],
    })


def main():
    new_units()
    kvis68()
    mwit()
    tu66()
    yasothon()
    pcshs68()
    for (slug, topic, level), units in FILES.items():
        write_topic(ROOT / f'otk/knowledge/math/{slug}.json', topic, units, level)
    _wave2b['EXTEND'].clear()
    _wave2b['EXTEND'].update(EXTEND)
    _wave2b['apply_extend']()


if __name__ == '__main__':
    main()
