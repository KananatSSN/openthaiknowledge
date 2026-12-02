"""Knowledge claims for the university-run exam papers, part 1 (re-runnable, idempotent).

Khon Kaen University's NETSAT maths papers as students recollected them (2567
February and August, 2567 from 30593, 2569, 2569 round 1 and round 2) and the
PSU Mathematics Competition papers of Prince of Songkla University (2567 and
2568 at upper primary, lower and upper secondary, and the 2569 lower-secondary
paper photographed by a candidate). These are school-level papers, so every
question is claimed by its exam tag on an existing unit of the school topics;
four skills that recur and had no unit get one in the entrance topic they
join.
"""
import glob
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[2]
_wave2b = runpy.run_path(str(Path(__file__).with_name('sheet_digestion_entrance_wave2b.py')))
write_topic = _wave2b['write_topic']

N69 = 'NETSAT 2569 (23631)/'
N2_69 = 'NETSAT 2/2569 (30346)/'
N67 = 'NETSAT 2567 (30593)/'
N69_1 = 'NETSAT 2569/1 (46)/'
N67AUG = 'NETSAT ส.ค. 2567 (52)/'
N67FEB = 'NETSAT ก.พ. 2567 (74498)/'
P67P = 'PMC 2567 ประถมปลาย/'
P67L = 'PMC 2567 ม.ต้น/'
P67U = 'PMC 2567 ม.ปลาย/'
P68P = 'PMC 2568 ประถมปลาย/'
P68L = 'PMC 2568 ม.ต้น/'
P68U = 'PMC 2568 ม.ปลาย/'
P69L = 'PMC 2569 ม.ต้น/'

FILES, EXTEND = {}, {}


def unit_id(key):
    return key if key.startswith('math.') else 'math.entrance.' + key


def topic(slug):
    head = json.loads((ROOT / f'otk/knowledge/math/entrance-{slug}.json').read_text(encoding='utf-8'))
    return ('entrance-' + slug, head['topic'], head['level'])


def u(file, slug, statement, tags):
    unit = dict(id='math.entrance.' + slug, kind='procedure', title=statement[:60], statement=statement,
                steps=['ระบุสิ่งที่โจทย์กำหนดและสิ่งที่ต้องหา', statement, 'ตรวจคำตอบกับเงื่อนไขของโจทย์'],
                sources=[{'tag': t} for t in tags], covered_by=[])
    FILES.setdefault(topic(file), []).append(unit)


def claim(prefix, mapping):
    for key, ns in mapping.items():
        EXTEND.setdefault(unit_id(key), []).extend(prefix + str(n) for n in ns)


def new_units():
    u('geometry', 'angle-bisection-construction',
      'สร้างมุมด้วยวงเวียนและสันตรง: มุมฉากและมุม 60° สร้างได้โดยตรง แล้วแบ่งครึ่งมุมซ้ำ (90 → 45 → 22.5) '
      'หรือรวมผลต่างของมุมที่สร้างได้ (75 = 60 + 15) แล้วนับจำนวนครั้งที่แบ่งครึ่ง',
      [N69 + '30', N69_1 + '29'])
    u('functions', 'inverse-variation',
      'y แปรผกผันกับ x หมายถึง xy = k คงตัว: หา k จากคู่ค่าที่ให้มา แล้วหาค่าอีกตัวจาก y = k/x',
      [N67 + '2', N67FEB + '22'])
    u('number-theory', 'trailing-zeros',
      'จำนวน 0 ที่ลงท้ายผลคูณคือจำนวนตัวประกอบ 10 = 2 × 5: นับเลขชี้กำลังของ 5 (และของ 2) ในผลคูณทั้งหมด '
      'เช่นนับพหุคูณของ 5, 25, 125 ในช่วง แล้วเลือกค่าที่น้อยกว่า',
      [P68P + '34', P69L + '17'])
    u('geometry', 'mirror-reflection-unfolding',
      'แสงหรือภาพที่สะท้อนในกระจกหาได้โดยคลี่สะท้อน: ภาพของจุดอยู่ห่างกระจกเท่ากับจุดเดิมแต่อยู่อีกฝั่ง '
      'และเส้นทางสะท้อนหลายครั้งในกรอบสี่เหลี่ยมคือเส้นตรงในตารางที่คลี่ออก นับเส้นกริดที่ตัดผ่าน',
      [P68P + '40', P69L + '37'])


def netsat():
    claim(N69, {
        'math.secondary3.semicircle-angle': [1], 'math.function.domain-range': [2, 10, 34],
        'math.function.composition-inverse': [3], 'math.abs.inequality': [4], 'math.log.mixed-bases': [5],
        'math.trig.unit-circle-values': [6], 'math.complex.arithmetic': [7], 'math.power.compare': [8],
        'math.expeq.same-base': [9], 'radical-substitution-equation': [11], 'math.set.two-set-word': [12],
        'clock-hands': [13], 'math.sequence.arithmetic': [14], 'math.sequence.patterns': [15],
        'math.function.piecewise': [16], 'math.random.binomial': [17], 'coordinate-triangle-area': [18],
        'pythagoras-figures': [19], 'math.logic.quantifier-finite': [20], 'cyclic-counting-game': [21],
        'math.counting.complement': [22], 'cone-from-sector': [23, 24], 'tiling-cost-estimate': [25],
        'triple-count-constraint': [26], 'math.stats.data-from-conditions': [27], 'box-plot-quartiles': [28],
        'transformations-coordinates': [29], 'math.trig.sum-double-formulas': [31],
        'math.poly.division-algorithm': [32], 'math.set.region-expression': [33],
    })
    claim(N2_69, {
        'math.trig.area-sine': [1], 'math.radical.denest': [2], 'continued-fraction': [3],
        'math.real.order-properties': [4], 'math.set.basics': [5], 'math.sequence.arithmetic-word': [6],
        'lcm-meeting-time': [7], 'math.poly.unknown-coefficients': [8], 'math.set.divisibility-counting': [9],
        'math.function.composition-inverse': [10, 19, 21], 'math.logic.quantifier-finite': [11],
        'arc-perimeter': [12], 'transformations-coordinates': [13], 'math.log.inequality': [14],
        'math.function.domain-range': [15, 18, 29], 'math.expeq.advanced': [16], 'math.log.basics': [17],
        'math.function.relation-pairs': [20], 'math.sequence.arithmetic': [22, 40],
        'math.sequence.geometric': [23], 'math.complex.arithmetic': [24],
        'similar-triangles-ratio': [25, 39], 'chord-angle-chase': [26], 'math.trig.equation-count': [27],
        'math.probability.independent-trials': [28], 'math.real.intervals-inequalities': [30],
        'math.probability.classical': [31], 'math.conic.standard-forms': [32], 'pythagoras-figures': [33],
        'prism-pyramid-volume': [34], 'math.line.slope-equation': [35], 'box-plot-compare': [36, 37],
        'math.stats.central': [38],
    })
    claim(N67, {
        'integer-expression': [1], 'math.quad.word-problems': [3, 4, 5], 'math.function.linear-models': [6, 7],
        'math.quadratic.max-min': [8, 9, 10], 'similar-triangles-ratio': [11, 12], 'composite-solid-volume': [13],
        'tank-volume-fraction': [14], 'pythagoras-figures': [15, 16],
        'math.secondary3.quadratic-geometric-dimension': [17], 'math.trig.unit-circle-values': [18],
        'math.trig.cosine-rule': [19], 'math.trig.area-sine': [20], 'math.complex.polynomial-solve': [21],
        'math.counting.permutation': [22], 'arrangement-formula': [23], 'cube-colourings': [24, 25],
        'math.probability.complement': [26], 'math.sequence.geometric': [27], 'digit-pattern-sequence': [28],
        'parallel-angle-chase': [29], 'polygon-diagonals-angle-sum': [30], 'math.derivative.rules': [31, 32],
    })
    claim(N69_1, {
        'math.function.is-function': [1], 'math.function.composition-inverse': [2], 'math.abs.inequality': [3],
        'math.log.mixed-bases': [4], 'math.trig.unit-circle-values': [5], 'math.complex.arithmetic': [6],
        'math.power.compare': [7], 'math.expeq.same-base': [8], 'math.function.domain-range': [9, 34],
        'radical-substitution-equation': [10], 'math.set.two-set-word': [11], 'math.set.region-expression': [12],
        'math.sequence.arithmetic': [13], 'math.sequence.patterns': [14], 'math.function.piecewise': [15],
        'coordinate-triangle-area': [16], 'math.logic.quantifier-finite': [17], 'cyclic-counting-game': [18],
        'math.secondary3.semicircle-angle': [19], 'cone-from-sector': [20], 'math.counting.complement': [21],
        'math.random.binomial': [22], 'clock-hands': [23], 'tiling-cost-estimate': [24],
        'triple-count-constraint': [25], 'box-plot-quartiles': [26], 'math.stats.data-from-conditions': [27],
        'pythagoras-figures': [28], 'transformations-coordinates': [30], 'similar-triangles-ratio': [31],
        'math.trig.sum-double-formulas': [32], 'math.poly.division-algorithm': [33],
    })
    claim(N67AUG, {
        'rationalize-surds': [1], 'math.expeq.advanced': [2], 'chord-angle-chase': [3],
        'intersecting-chords-power': [4], 'similar-triangles-ratio': [5, 6], 'math.quad.word-problems': [7, 8],
        'math.function.exponential-models': [9], 'wire-shapes-perimeter': [10], 'recast-volume-count': [11, 12],
        'pythagoras-figures': [13], 'math.probability.classical': [14], 'math.counting.labelled-groups': [15],
        'math.sequence.geometric': [16], 'math.sequence.patterns': [17, 18], 'math.real.remainders': [19],
        'math.radical.equations': [20], 'math.real.intervals-inequalities': [21],
        'math.abs.integer-solutions': [22], 'math.complex.polar-roots': [23],
        'math.trig.sum-double-formulas': [24], 'math.logic.deduce-values': [25], 'coordinate-region-area': [26],
        'math.conic.standard-forms': [27], 'math.function.composition-inverse': [28],
        'math.function.domain-range': [29], 'math.stats.position': [30],
    })
    claim(N67FEB, {
        'composite-solid-volume': [1], 'tank-volume-fraction': [2], 'pythagoras-figures': [3, 4],
        'math.trig.unit-circle-values': [5], 'math.quad.word-problems': [6, 7, 8], 'math.derivative.rules': [9, 10],
        'math.complex.polynomial-solve': [11, 23], 'congruence-reasoning': [12, 13, 14],
        'parallel-angle-chase': [15], 'polygon-diagonals-angle-sum': [16], 'math.quadratic.max-min': [17, 28],
        'math.sequence.geometric': [18], 'math.function.linear-models': [19], 'integer-expression': [20],
        'similar-triangles-ratio': [21], 'math.secondary3.quadratic-geometric-dimension': [24],
        'math.trig.cosine-rule': [25], 'math.trig.area-sine': [26], 'digit-pattern-sequence': [27],
        'math.counting.permutation': [29], 'math.probability.complement': [30], 'arrangement-formula': [31],
        'cube-colourings': [32, 33],
    })


def pmc():
    claim(P67P, {
        'order-of-operations-nested': [1], 'unit-fraction-sum': [2], 'gcd-lcm-statements': [3],
        'compare-fraction-expressions': [4], 'mean-total-parts': [5], 'ratio-chain-parts': [6, 20],
        'decimal-expression': [7], 'savings-schedule': [8, 29], 'percent-categories': [9],
        'fraction-order-of-operations': [10], 'linear-distribution-equation': [11], 'composite-squares-area': [12],
        'fraction-inequality-statements': [13], 'small-integer-system': [14], 'triangle-angle-sum': [15, 22, 39],
        'compound-deposits': [16], 'multiplier-pattern-terms': [17], 'fraction-decimal-conversion': [18],
        'mixed-operations': [19], 'triangle-area-ratio': [21, 26], 'chart-two-series': [23],
        'defined-operation': [24], 'fraction-of-remainder': [25, 30], 'event-certainty': [27],
        'fraction-change-system': [28], 'arc-perimeter': [31], 'figure-pattern-count': [32],
        'lcm-meeting-time': [33], 'counting-arrangements': [34, 36], 'powers-evaluate': [35],
        'pairwise-sum-mean': [37], 'digit-condition-casework': [38], 'composite-solid-volume': [40],
    })
    claim(P67L, {
        'pie-angle-share': [1], 'math.probability.classical': [2], 'pipe-fill-rates': [3],
        'successive-percent-increase': [4], 'blend-price-profit': [5], 'circle-scale-area': [6],
        'two-observer-elevation': [7], 'pythagoras-figures': [8, 20, 29], 'symmetric-sum-product': [9],
        'math.secondary3.semicircle-angle': [10], 'math.probability.digit-numbers': [11],
        'ratio-chain-linear-system': [12], 'consecutive-sum-correction': [13], 'stacked-blocks-volume': [14],
        'box-surface-from-relations': [15], 'painted-cube-faces': [16], 'isosceles-area-trig': [17],
        'units-digit-power': [18], 'composite-solid-volume': [19], 'chord-angle-chase': [21],
        'hexagon-midpoint-triangle': [22], 'cube-sum-identity': [23], 'factor-theorem-unknowns': [24],
        'integer-fraction-pairs': [25], 'quadratic-profit-max': [26], 'parabola-line-tangency': [27],
        'perpendicular-lines-intercepts': [28], 'math.secondary3.tangent-chord-angles': [30],
        'board-move-count': [31], 'cyclic-quad-cosine-rule': [32], 'math.stats.data-from-conditions': [33],
        'divisor-count-formula': [34], 'exponential-system-substitution': [35], 'math.series.telescoping': [36],
        'cubic-vieta-squared-roots': [37], 'math.radical.denest': [38], 'coordinate-triangle-area': [39],
        'defined-operation': [40],
    })
    claim(P67U, {
        'math.logic.tautology': [1], 'math.logic.deduce-values': [2], 'math.abs.inequality': [3],
        'math.power.compare': [4], 'math.log.mixed-bases': [5], 'math.trig.cosine-rule': [6],
        'math.probability.draw-together': [7], 'math.random.binomial': [8], 'math.stats.transform-sums': [9],
        'math.random.normal-table': [10], 'math.set.three-set-formula': [11], 'math.real.field-properties': [12],
        'math.line.point-distance': [13], 'math.conic.standard-forms': [14, 32, 34],
        'math.log.equation-advanced': [15], 'math.trig.inverse-compose': [16], 'math.trig.unit-circle-values': [17],
        'math.function.graph-inequality': [18], 'math.trig.radian-arc': [19], 'math.matrix.det-properties': [20],
        'math.matrix.unique-solution': [21], 'math.vector.identities': [22], 'math.complex.polar-roots': [23],
        'math.probability.sequential-no-replacement': [24], 'math.matrix.row-operations': [25],
        'math.sequence.geometric-tricks': [26], 'math.series.sequence-limit': [27],
        'math.calculus.limits-continuity': [28], 'math.conic.focal-definition': [29],
        'math.series.infinite-geometric': [30], 'math.function.domain-range': [31],
        'math.derivative.inverse-product': [33], 'math.poly.rational-roots': [35],
        'math.complex.conjugate-root': [36], 'guessing-binomial': [37], 'math.counting.coloring': [38],
        'math.derivative.composite': [39], 'math.trig.equation-count': [40],
    })
    claim(P68P, {
        'table-reading': [1], 'distributive-pairing': [2], 'range-count-multiples': [3],
        'distinct-prime-factors': [4], 'ratio-chain-parts': [5, 11], 'clock-elapsed-time': [6, 22],
        'quadrilateral-properties': [7], 'shaded-area-circles': [8, 21], 'wire-shapes-perimeter': [9],
        'rate-over-time': [10], 'capacity-units-word': [12], 'gcd-lcm-statements': [13],
        'triangle-angle-sum': [14, 27, 38], 'magic-square': [15], 'composite-squares-area': [16, 28, 32],
        'age-fraction-relations': [17], 'square-rectangle-area': [18], 'fraction-order-of-operations': [19],
        'divisor-count-formula': [20], 'unit-fraction-sum': [23], 'markup-then-discount': [24],
        'percent-of-mixture-volume': [25], 'multi-step-money': [26], 'pythagoras-figures': [29, 30],
        'composite-solid-surface': [31], 'figure-pattern-count': [33], 'digit-pattern-sequence': [35],
        'chase-catch-up-time': [36], 'triangle-area-ratio': [37], 'digit-condition-casework': [39],
    })
    claim(P68L, {
        'parallel-angle-chase': [1], 'box-plot-quartiles': [2], 'mean-adjust-total': [3],
        'transformations-coordinates': [4], 'coordinate-region-area': [5], 'rate-over-time': [6],
        'remainder-conditions': [7, 36], 'linear-cost-model': [8], 'triangle-angle-sum': [9],
        'rationalize-surds': [10], 'math.radical.equations': [11], 'cone-from-sector': [12],
        'distinct-digit-numbers': [13], 'math.series.telescoping': [14], 'pythagoras-figures': [15, 30, 37],
        'compare-roots-by-powers': [16], 'parabola-parameters': [17], 'math.stats.data-from-conditions': [18],
        'tangent-lengths-area': [19], 'telescoping-fraction-sum': [20], 'symmetric-sum-product': [21],
        'factor-theorem-unknowns': [22], 'meeting-speed-system': [23], 'quadratic-substitution-equation': [24],
        'math.probability.independent-trials': [25], 'math.poly.remainder-theorem': [26],
        'nested-tangent-circles': [27], 'pyramid-lateral-area': [28], 'units-digit-power': [29],
        'number-base-codes': [31], 'cubic-vieta-squared-roots': [32], 'rational-substitution': [33],
        'coordinate-triangle-area': [34], 'math.trig.cosine-rule': [35], 'math.log.applications': [38],
        'arc-perimeter': [39], 'chord-angle-chase': [40],
    })
    claim(P68U, {
        'math.logic.tautology': [1], 'math.function.composition-inverse': [2, 27], 'math.expeq.advanced': [3],
        'math.log.inequality': [4], 'math.conic.focal-definition': [5], 'math.vector.points': [6],
        'math.conic.standard-forms': [7], 'math.stats.central': [8], 'math.probability.union': [9],
        'math.random.normal-table': [10], 'math.set.three-set-formula': [11], 'math.quadratic.max-min': [12],
        'math.poly.division-algorithm': [13], 'math.real.intervals-inequalities': [14],
        'math.function.domain-range': [15], 'math.trig.sum-double-formulas': [16],
        'math.trig.arcsin-arccos-complement': [17], 'math.matrix.det-properties': [18],
        'math.matrix.row-operations': [19], 'math.matrix.arithmetic': [20], 'math.vector.identities': [21],
        'math.vector.triple-product': [22], 'math.complex.modulus-rules': [23, 24],
        'math.counting.multiplication': [25], 'math.counting.permutation': [26],
        'math.calculus.limits-continuity': [28], 'math.derivative.composite': [29],
        'math.calculus.extrema-basics': [30], 'math.abs.piecewise-equation': [31], 'math.logic.connectives': [32],
        'math.trig.identity-reduce': [33], 'math.complex.polar-roots': [34], 'math.probability.ordered-pairs': [35],
        'math.function.piecewise': [36], 'math.sequence.terms': [37], 'math.series.infinite-geometric': [38],
        'math.sequence.arithmetic': [39], 'math.trig.product-sum': [40],
    })
    claim(P69L, {
        'parallel-angle-chase': [1], 'rationalize-surds': [2], 'math.counting.coloring': [3],
        'math.quad.discriminant': [4], 'reciprocal-substitution-system': [5],
        'math.trig.right-triangle-ratios': [6], 'recast-volume-count': [7], 'percent-categories': [8],
        'two-price-system-discount': [9], 'tank-volume-fraction': [10], 'math.abs.integer-solutions': [11],
        'coordinate-triangle-area': [12], 'quadratic-substitution-equation': [13],
        'factor-theorem-conditions': [14], 'constrained-extremum': [15], 'age-ratio-system': [16],
        'math.expeq.advanced': [18], 'paper-folding': [19], 'math.probability.digit-numbers': [20],
        'math.probability.classical': [21], 'board-invariant': [22], 'logic-deduction': [23],
        'triangle-area-ratio': [24], 'similar-triangles-ratio': [25], 'quadrilateral-region-ratio': [26],
        'tangent-lengths-area': [27], 'tangent-diameter-angles': [28], 'views-surface-area': [29],
        'median-of-patterned-list': [30], 'number-base-codes': [31], 'integer-expression': [32],
        'work-backwards-money': [33], 'moving-points-distance': [34], 'pie-angle-share': [35],
        'math.function.transformations': [36], 'chord-angle-chase': [38], 'pythagoras-figures': [39],
        'count-squares-figure': [40],
    })


def apply_extend():
    """Append each pending tag to its unit, in any topic file, keeping the file's indentation."""
    pending = {k: list(v) for k, v in EXTEND.items()}
    for f in sorted(glob.glob(str(ROOT / 'otk/knowledge/math/*.json'))):
        text = Path(f).read_text(encoding='utf-8')
        raw = json.loads(text)
        changed = False
        for unit in raw.get('units', []):
            for tag in pending.pop(unit['id'], []):
                if {'tag': tag} not in unit['sources']:
                    unit['sources'].append({'tag': tag})
                    changed = True
        if changed:
            second = text.split('\n', 2)[1]
            indent = len(second) - len(second.lstrip(' ')) or 1
            Path(f).write_text(json.dumps(raw, ensure_ascii=False, indent=indent) + '\n', encoding='utf-8')
    assert not pending, f'no such unit: {sorted(pending)}'


def main():
    new_units()
    netsat()
    pmc()
    for (slug, topic_name, level), units in FILES.items():
        write_topic(ROOT / f'otk/knowledge/math/{slug}.json', topic_name, units, level)
    apply_extend()


if __name__ == '__main__':
    main()
