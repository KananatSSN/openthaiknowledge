"""Knowledge claims for the scanned maths entrance papers, wave 3 (re-runnable, idempotent).

PCSHS Science-Mathematics Test 2566 (the second half of 8441; its first half
repeats PCSHS 2559), five Satri Withaya ม.1 pre-tests (2559, 2564, two 2568
papers and two 2569 papers; the full 2569 booklets 3824 and 3825 repeat
23486 and 23488) and Suankularb Wittayalai's ม.1 pre-tests (2560, 2562,
2563, round 8 of 2565, rounds 11 and 12 with their GATE papers). Every
question is claimed by its exam tag on an existing unit; the skills were all
claimed by earlier waves.
"""
from pathlib import Path
import runpy

_scans2 = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_entrance_scans2.py')))
_wave2b = _scans2['_wave2b']

PCSHS66 = 'PCSHS SMT 2566/'
SATRI59 = 'สตรีวิทยา Pre-Test 2559/'
SATRI64 = 'สตรีวิทยา Pre-Test 2564/'
SATRI68A = 'สตรีวิทยา Pre-Test 2568 (22818)/'
SATRI68B = 'สตรีวิทยา Pre-Test 2568 (23490)/'
SATRI69A = 'สตรีวิทยา Pre-Test 2569 (23486)/'
SATRI69B = 'สตรีวิทยา Pre-Test 2569 (23488)/'
SK60 = 'สวนกุหลาบ Pre-test 2560/'
SK62 = 'สวนกุหลาบ Pre-test 2562/'
SK63 = 'สวนกุหลาบ Pre-test 2563/'
SK65 = 'สวนกุหลาบ Pre-test ครั้งที่ 8 2565/'
SK68 = 'สวนกุหลาบ Pre-test ครั้งที่ 11 2568/'
SK68G = 'สวนกุหลาบ Pre-test ครั้งที่ 11 GATE 2568/'
SK69 = 'สวนกุหลาบ Pre-test ครั้งที่ 12 2569/'
SK69G = 'สวนกุหลาบ Pre-test ครั้งที่ 12 GATE 2569/'

EXTEND = {}


def claim(prefix, mapping):
    for slug, ns in mapping.items():
        EXTEND.setdefault('math.entrance.' + slug, []).extend(prefix + str(n) for n in ns)


def pcshs66():
    claim(PCSHS66, {
        'fraction-order-of-operations': [1], 'remainder-conditions': [2], 'savings-schedule': [3],
        'parallel-angle-chase': [4], 'arithmetic-pattern-term': [5], 'fraction-of-whole-equation': [6],
        'defined-operation': [7], 'ratio-chain-parts': [8], 'shaded-area-circles': [9, 19],
        'tank-volume-fraction': [10], 'magic-square': [11], 'gcd-with-remainders': [12],
        'arithmetic-table-entry': [13], 'chord-angle-chase': [14], 'map-scale-ratio': [15],
        'telescoping-fraction-sum': [16], 'grid-pattern-relation': [17], 'square-circle-radius': [18],
        'composite-solid-volume': [20], 'password-positions': [21], 'mixed-operations': [22],
        'linear-cost-model': [23], 'arithmetic-sum': [24, 25],
    })


def satri():
    claim(SATRI59, {
        'integer-statements': [1], 'whole-from-percent': [2], 'defined-operation': [3],
        'continued-fraction': [4], 'composite-solid-volume': [5], 'parallel-angle-chase': [6, 27],
        'shaded-area-circles': [7], 'gcd-spacing': [8], 'linear-distribution-equation': [9],
        'best-buy-unit-price': [10, 30], 'range-count-multiples': [11], 'calendar-weekday': [12],
        'pie-angle-share': [13], 'capacity-units-word': [14], 'composite-squares-area': [15, 16],
        'counting-arrangements': [17], 'mean-total-parts': [18, 28], 'compare-discounts': [19, 21],
        'small-integer-system': [20], 'chart-two-series': [22], 'triangle-area-ratio': [23],
        'arc-perimeter': [24], 'tank-volume-fraction': [25], 'coin-count-system': [26],
        'circle-scale-area': [29],
    })
    claim(SATRI64, {
        'cryptarithm-digits': [1], 'distinct-digit-numbers': [2], 'gcd-lcm-statements': [3],
        'lcm-meeting-time': [4], 'multi-step-money': [5], 'defined-operation': [6],
        'figure-pattern-count': [7], 'fraction-of-whole-equation': [8], 'decimal-expression': [9, 12],
        'ratio-chain-parts': [10], 'successive-percent-increase': [11], 'wire-shapes-perimeter': [13],
        'quadrilateral-properties': [14], 'triangle-area-ratio': [15], 'square-circle-radius': [16],
        'tank-volume-fraction': [17], 'recast-volume-count': [18], 'composite-solid-volume': [19],
        'pie-angle-share': [20],
    })
    claim(SATRI68A, {
        'distinct-prime-factors': [1], 'order-of-operations-nested': [2], 'divisor-count-formula': [3],
        'gcd-with-remainders': [4], 'decimal-money-word': [5], 'wire-shapes-perimeter': [6],
        'parallel-angle-chase': [7], 'shaded-area-circles': [8], 'triangle-area-ratio': [9],
        'square-sector-shaded': [10], 'ratio-chain-parts': [11], 'pie-angle-share': [12],
        'table-reading': [13], 'prism-net': [14], 'figure-pattern-count': [15, 16],
        'work-backwards-money': [17], 'painted-cube-faces': [18], 'cost-profit-ratio': [19],
        'compare-discounts': [20],
    })
    claim(SATRI68B, {
        'order-of-operations-nested': [1], 'defined-operation': [2], 'gcd-with-remainders': [3],
        'calendar-weekday': [4], 'fraction-order-of-operations': [5], 'symbol-grid-equations': [6],
        'distance-fraction-units': [7], 'decimal-money-word': [8], 'telescoping-fraction-sum': [9],
        'parallel-angle-chase': [10], 'square-rectangle-area': [11], 'fraction-of-whole-equation': [12],
        'overlapping-circle-petals': [13], 'count-squares-figure': [14], 'whole-from-percent': [15],
        'shaded-area-circles': [16], 'percent-categories': [17], 'prism-net': [18], 'table-reading': [19],
        'figure-pattern-count': [20], 'arithmetic-pattern-term': [21], 'work-backwards-money': [22],
        'arc-perimeter': [23], 'legs-count-equation': [24], 'compare-discounts': [25],
    })
    claim(SATRI69A, {
        'linear-diophantine-count': [1], 'range-count-multiples': [2], 'divisor-count-formula': [3],
        'lcm-meeting-time': [4], 'decimal-expression': [5], 'fraction-order-of-operations': [6],
        'decimal-money-word': [7], 'gcd-lcm-statements': [8], 'continued-fraction': [9],
        'magic-square': [10], 'triangle-area-ratio': [11], 'overlapping-circle-petals': [12],
        'parallel-angle-chase': [13], 'pipe-fill-rates': [14], 'square-sector-shaded': [15],
        'markup-then-discount': [16], 'grid-pattern-relation': [17], 'pie-angle-share': [18],
        'table-reading': [19], 'congruent-triangles-area': [20], 'max-intersections': [21],
        'ratio-chain-parts': [22], 'task-scheduling': [23], 'chase-catch-up-time': [24],
        'logic-deduction': [25],
    })
    claim(SATRI69B, {
        'next-palindrome': [1], 'table-reading': [2, 16], 'gcd-lcm-statements': [3],
        'gcd-with-remainders': [4], 'multi-step-money': [5, 6], 'cost-profit-ratio': [7],
        'linear-cost-model': [8], 'triangle-angle-sum': [9], 'tiling-cost-estimate': [10],
        'shaded-area-circles': [11], 'fraction-of-remainder': [12], 'composite-squares-area': [13],
        'markup-then-discount': [14], 'pie-angle-share': [15], 'prism-pyramid-volume': [17],
        'figure-pattern-count': [18], 'multiplier-pattern-terms': [19], 'digit-condition-casework': [20],
    })


def suankularb():
    claim(SK60, {
        'integer-statements': [1], 'gcd-lcm-statements': [2], 'compare-fraction-expressions': [3],
        'defined-operation': [4], 'order-of-operations-nested': [5], 'markup-then-discount': [6, 9, 26],
        'continued-fraction': [7], 'fraction-of-remainder': [8], 'arithmetic-sum': [10],
        'solve-linear-equation': [11, 13], 'small-integer-system': [12, 30], 'square-sector-shaded': [14],
        'square-rectangle-area': [15], 'quadrilateral-properties': [16], 'age-fraction-relations': [17],
        'coin-count-system': [18], 'lcm-meeting-time': [19], 'halving-sum': [20], 'triangle-angle-sum': [21],
        'nested-tangent-circles': [22], 'distinct-digit-numbers': [23], 'grid-pattern-relation': [24],
        'cryptarithm-digits': [25], 'table-reading': [27], 'distinct-prime-factors': [28],
        'figure-pattern-count': [29],
    })
    claim(SK62, {
        'defined-operation': [1], 'gcd-spacing': [2], 'cost-profit-ratio': [3],
        'isosceles-trapezoid-area': [4], 'tank-volume-fraction': [5, 21], 'clock-elapsed-time': [6],
        'map-directions': [7], 'quadrilateral-properties': [8, 24], 'prism-net': [9],
        'parallel-angle-chase': [10, 26], 'figure-pattern-count': [11], 'square-rectangle-area': [12, 20],
        'pie-angle-share': [13, 29], 'event-certainty': [14, 30], 'triangle-inequality': [15],
        'decimal-place-value': [16], 'fraction-order-of-operations': [17], 'gcd-lcm-statements': [18],
        'compound-deposits': [19], 'ceiling-division-units': [22], 'map-scale-ratio': [23],
        'solid-net-folding': [25], 'fibonacci-like-sum': [27], 'solve-linear-equation': [28],
    })
    claim(SK63, {
        'range-count-multiples': [1], 'compare-fraction-expressions': [2], 'cost-profit-ratio': [3],
        'gcd-with-remainders': [4], 'order-of-operations-nested': [5], 'mean-total-parts': [6],
        'rate-over-time': [7], 'best-buy-unit-price': [8], 'gcd-lcm-statements': [9, 10],
        'fraction-order-of-operations': [11], 'compare-decimal-times': [12], 'ratio-chain-parts': [13],
        'map-scale-ratio': [14], 'arithmetic-pattern-term': [15], 'arithmetic-sum': [16],
        'reading-durations': [17], 'angle-sum-straight-line': [18], 'parallel-angle-chase': [19],
        'triangle-angle-sum': [20], 'polygon-diagonals-angle-sum': [21], 'table-reading': [22, 28, 29],
        'square-rectangle-area': [23], 'shaded-area-circles': [24], 'pythagoras-figures': [25],
        'solid-net-folding': [26], 'tank-volume-fraction': [27], 'venn-region-counts': [30],
    })
    claim(SK65, {
        'integer-statements': [1], 'order-of-operations-nested': [2], 'cryptarithm-digits': [3],
        'cost-profit-ratio': [4], 'whole-from-percent': [5], 'percent-change-count': [6],
        'markup-then-discount': [7, 9], 'successive-percent-increase': [8], 'gcd-spacing': [10],
        'integer-bounds-inequalities': [11], 'defined-operation': [12], 'land-units-percent': [13],
        'compare-fraction-expressions': [14], 'shaded-percent-grid': [15], 'solid-net-folding': [16, 17],
        'clock-elapsed-time': [18], 'solve-linear-equation': [19], 'pie-angle-share': [20, 21, 22, 23],
        'shaded-area-circles': [24], 'square-rectangle-area': [25], 'parallel-angle-chase': [26],
        'gcd-lcm-statements': [27], 'triangle-area-ratio': [28], 'arithmetic-sum': [29],
        'volume-units-trips': [30],
    })
    claim(SK68, {
        'lcm-meeting-time': [1], 'multi-step-money': [2, 3, 15], 'digit-position-sequence': [4],
        'divisor-count-formula': [5], 'fraction-of-remainder': [6], 'continued-fraction': [7],
        'similar-triangles-ratio': [8], 'shaded-area-circles': [9, 16], 'wire-shapes-perimeter': [10],
        'best-buy-unit-price': [11], 'parallel-angle-chase': [12], 'polygon-diagonals-angle-sum': [13],
        'triangle-angle-sum': [14], 'telescoping-product': [17], 'fraction-order-of-operations': [18],
        'cost-profit-ratio': [19], 'distributive-pairing': [20],
    })
    claim(SK68G, {
        'lcm-meeting-time': [1], 'gcd-with-remainders': [2], 'distinct-prime-factors': [3],
        'telescoping-product': [4], 'decimal-expression': [5], 'ratio-chain-parts': [6],
        'percent-categories': [7], 'grid-pattern-relation': [8], 'compare-fraction-expressions': [9],
        'arc-perimeter': [10], 'polygon-diagonals-angle-sum': [11], 'triangle-area-ratio': [12, 20],
        'parallel-angle-chase': [13], 'tank-volume-fraction': [14, 22], 'percent-change-count': [15],
        'digit-condition-casework': [16], 'pipe-fill-rates': [17], 'clock-hands': [18],
        'successive-percent-increase': [19], 'gcd-lcm-statements': [21], 'chart-two-series': [23],
        'pythagoras-figures': [24], 'decode-from-examples': [25],
    })
    claim(SK69, {
        'divisor-condition-sum': [1], 'gcd-lcm-statements': [2], 'remainder-conditions': [3],
        'gcd-with-remainders': [4], 'fraction-of-remainder': [5], 'telescoping-product': [6],
        'work-together-rate': [7], 'rate-over-time': [8], 'group-ratio-equation': [9],
        'multi-step-money': [10, 11], 'grid-pattern-relation': [12], 'polygon-diagonals-angle-sum': [13],
        'pythagoras-figures': [14], 'arc-perimeter': [15], 'triangle-area-ratio': [16, 19],
        'parallel-angle-chase': [17], 'tank-volume-fraction': [18], 'pie-angle-share': [20],
    })
    claim(SK69G, {
        'count-multiples-either': [1], 'work-backwards-money': [2], 'arithmetic-pattern-term': [3],
        'gcd-lcm-statements': [4], 'pouring-shares': [5], 'percent-of-mixture-volume': [6],
        'triangle-angle-sum': [7], 'arc-perimeter': [8], 'congruent-triangles-area': [9],
        'best-buy-unit-price': [10], 'percent-change-count': [11], 'reciprocal-substitution-system': [12],
        'digit-position-sequence': [13], 'multi-step-money': [14], 'digit-condition-casework': [15],
        'polygon-diagonals-angle-sum': [16], 'shaded-area-circles': [17, 19], 'remainder-conditions': [18],
        'distributive-pairing': [20], 'geometric-sum-closed-form': [21], 'dilution': [22],
        'fraction-order-of-operations': [23], 'square-rectangle-area': [24], 'pie-angle-share': [25],
    })


def main():
    pcshs66()
    satri()
    suankularb()
    _wave2b['EXTEND'].clear()
    _wave2b['EXTEND'].update(EXTEND)
    _wave2b['apply_extend']()


if __name__ == '__main__':
    main()
