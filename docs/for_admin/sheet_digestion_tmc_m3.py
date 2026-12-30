"""Knowledge claims for the Thailand Mathematics Contest (TMC) papers of ม.3 (re-runnable, idempotent).

``mathematics/level/secondary-3/*-TMC-*.pdf``, 30 items each, claimed by their exam tag
``TMC ครั้งที่ e ม.3 (พ.ศ. y/n)``. Three new units: the pigeonhole principle, the subtraction game and powers of two as
measures.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tmc_m3.py``
"""
from sheet_digestion_pat1_wave1 import apply

NEW = {'entrance-counting': [{
    'id': 'math.entrance.pigeonhole-basic',
    'kind': 'concept',
    'title': 'หลักรังนกพิราบ: จำนวนน้อยที่สุดที่รับประกันว่ามีกลุ่มซ้ำ',
    'statement': 'ถ้าแบ่งของ n ชิ้นลงใน k กลุ่ม จะมีอย่างน้อยหนึ่งกลุ่มที่มีไม่น้อยกว่า ⌈n/k⌉ ชิ้น และอย่างน้อยหนึ่งกลุ่มที่มีไม่เกิน ⌊n/k⌋ ชิ้น (ทุกชิ้นอยู่ในกลุ่มเดียวเท่านั้น)',
    'steps': [
        'ระบุว่าอะไรคือของ และอะไรคือกลุ่ม',
        'พิจารณากรณีแย่ที่สุดที่ยังไม่เกิดสิ่งที่ต้องการ แล้วเพิ่มอีกหนึ่ง',
        'ยกตัวอย่างหักล้างข้อสรุปที่แรงเกินไป',
    ],
    'sources': [],
    'covered_by': [],
}, {
    'id': 'math.entrance.subtraction-game',
    'kind': 'procedure',
    'title': 'เกมหยิบของออกจากกอง: หาตำแหน่งแพ้จากศูนย์ขึ้นไป',
    'statement': 'ตำแหน่งแพ้คือจำนวนที่หยิบแล้วไปถึงได้แต่ตำแหน่งชนะ ตำแหน่งแพ้มักซ้ำเป็นรอบ',
    'steps': [
        'ให้ 0 เป็นตำแหน่งแพ้ของผู้ที่ต้องหยิบ',
        'ไล่จากน้อยไปมาก จำนวนที่หยิบแล้วเหลือตำแหน่งแพ้ได้เป็นตำแหน่งชนะ นอกนั้นเป็นตำแหน่งแพ้',
        'หารอบซ้ำของตำแหน่งแพ้ แล้วใช้เศษจากการหารตัดสินจำนวนที่ถาม',
    ],
    'sources': [],
    'covered_by': [],
}, {
    'id': 'math.entrance.powers-of-two-measuring',
    'kind': 'concept',
    'title': 'ใช้กำลังของสองประกอบเป็นจำนวนที่ต้องการ',
    'statement': 'จำนวน 1, 2, 4, …, 2^(k−1) บวกกันได้ทุกจำนวนตั้งแต่ 1 ถึง 2^k − 1 และเมื่อลบได้ด้วยอาจใช้จำนวนพจน์น้อยลง',
    'steps': [
        'เขียนจำนวนที่ต้องการในฐานสองเพื่อหาพจน์ที่ใช้บวก',
        'ถ้าลบได้ ให้ลองเขียนเป็นผลต่างของกำลังของสองเพื่อลดจำนวนพจน์',
        'ตรวจว่าจำนวนพจน์น้อยกว่านี้ทำไม่ได้',
    ],
    'sources': [],
    'covered_by': [],
}]}

# (contest, academic year) -> unit(s) of items 1–30 without ``math.``
OWN = {
    (1, 2553): '''
        entrance.polynomial-operations power.laws entrance.markup-then-discount real.rational-expressions entrance.tangent-lengths-area
        secondary3.compound-negative-inequality entrance.mean-to-median secondary3.exact-linear-system secondary3.exact-linear-system
        quadratic.max-min secondary3.solve-factor-quadratic entrance.pair-sum-prime-probability radical.denest
        poly.rational-roots+primary6.right-triangle-area real.factoring real.rational-expressions entrance.composite-solid-surface
        entrance.right-triangle-two-heights sequence.arithmetic quad.word-problems poly.remainder-theorem trig.reduction
        secondary3.square-pyramid-slant-volume trig.area-sine poly.division-algorithm entrance.next-palindrome
        parabola.from-features entrance.composite-solid-surface entrance.similar-triangles-ratio entrance.cryptarithm-digits''',
    (2, 2554): '''
        quadratic.max-min entrance.exponent-expression-square real.factoring trig.right-triangle-ratios
        entrance.square-fifteen-degree-point entrance.similar-triangles-ratio entrance.units-digit-power entrance.roots-arithmetic
        entrance.distinct-prime-factors entrance.percent-change-count probability.digit-numbers entrance.mean-median-mode-conditions
        quad.roots-coefficients real.equations power.laws trig.right-triangle-ratios entrance.composite-solid-volume
        line.slope-equation+line.distance-midpoint entrance.distinct-digit-numbers+real.remainders expeq.same-base
        algebra.groups-operations+entrance.integer-fraction-pairs quad.discriminant
        entrance.polygon-diagonals-angle-sum+series.telescoping entrance.logic-deduction sequence.arithmetic
        entrance.conjugate-irrational-root+poly.remainder-theorem entrance.pythagoras-figures entrance.gcd-with-remainders
        radical.simplify entrance.divisor-count-formula''',
    (3, 2555): '''
        power.rational-evaluate entrance.continued-fraction+secondary3.solve-factor-quadratic entrance.integer-bounds-inequalities
        entrance.similar-triangles-ratio trig.right-triangle-ratios+secondary3.semicircle-angle line.slope-equation
        entrance.distinct-prime-factors entrance.trailing-zeros sequence.arithmetic entrance.mean-total-parts
        entrance.pair-sum-prime-probability primary6.ratio-percent poly.remainder-theorem quad.roots-coefficients
        quad.word-problems secondary3.cylinder-sphere-recast-count entrance.square-sector-shaded trig.identity-reduce
        expeq.same-base real.remainders real.order-properties entrance.transformations-coordinates line.slope-equation
        abs.definition entrance.consecutive-product-plus-one preolympiad.triangle-angles entrance.divisor-condition-sum
        circle.basics circle.tangency entrance.digit-pattern-sequence''',
    (8, 2563): '''
        entrance.roots-arithmetic entrance.difference-of-squares-count entrance.polynomial-operations
        entrance.right-triangle-two-heights entrance.square-rectangle-area entrance.angle-sum-straight-line real.remainders
        preolympiad.integer-facts entrance.markup-then-discount entrance.digit-condition-casework sequence.arithmetic-word
        entrance.number-triple-conditions abs.definition entrance.rationalize-surds quadratic.max-min
        preolympiad.cyclic-quad-angles entrance.triangle-area-ratio entrance.vertex-on-axis entrance.divisor-count-formula
        entrance.digit-condition-casework secondary3.solve-factor-quadratic entrance.calendar-weekday
        entrance.decode-from-examples entrance.decode-from-examples entrance.decode-from-examples
        entrance.continued-fraction+secondary3.irrational-quadratic-roots entrance.incircle-right-triangle
        entrance.next-palindrome entrance.units-digit-power counting.permutation''',
    (9, 2564): '''
        radical.simplify real.factoring entrance.consecutive-product-digits
        secondary3.semicircle-angle+entrance.pythagoras-figures secondary3.central-to-inscribed
        entrance.equilateral-triangle-area entrance.divisor-count-formula entrance.distinct-prime-factors
        preolympiad.factorial-prime-power entrance.pigeonhole-basic counting.multiplication sequence.arithmetic
        poly.rational-roots preolympiad.factorial-prime-power quadratic.max-min entrance.right-triangle-two-heights
        parabola.from-features entrance.tangent-lengths-area entrance.distinct-prime-factors
        entrance.difference-of-squares-count secondary3.joint-worker-time+quad.word-problems entrance.subtraction-game
        probability.classical linear.word-inequality entrance.factor-product-telescoping+entrance.divisor-count-formula
        radical.denest entrance.chord-angle-chase entrance.number-base-codes entrance.adjacent-colour-sequences
        entrance.chase-catch-up-time''',
    (10, 2565): '''
        radical.simplify power.laws series.telescoping entrance.pythagoras-figures secondary3.central-to-inscribed
        entrance.square-points-angle preolympiad.number-classes entrance.range-count-multiples entrance.units-digit-power
        entrance.distinct-digit-numbers entrance.powers-of-two-measuring entrance.small-integer-system quadratic.max-min
        entrance.ratio-chain-linear-system entrance.telescoping-fraction-sum entrance.triangle-area-ratio
        entrance.always-positive-quadratic entrance.congruence-reasoning entrance.units-digit-power entrance.units-digit-power
        entrance.consecutive-product-digits probability.independent-trials entrance.scoring-equation
        entrance.data-conditions-statistics quad.roots-coefficients entrance.factor-product-telescoping
        trig.right-triangle-ratios entrance.units-digit-power preolympiad.factorial-prime-power
        entrance.powers-of-two-measuring''',
    (11, 2566): '''
        power.laws preolympiad.special-products entrance.powers-evaluate entrance.triangle-angle-sum
        entrance.equilateral-triangle-area entrance.similar-triangles-ratio entrance.roots-arithmetic real.remainders
        entrance.distinct-prime-factors entrance.calendar-weekday probability.random-experiment entrance.pigeonhole-basic
        entrance.constrained-extremum series.telescoping real.rational-expressions line.distance-midpoint
        entrance.pythagoras-figures trig.figure-chasing real.factoring entrance.gcd-with-remainders
        entrance.congruence-arithmetic entrance.round-robin-points probability.draw-together entrance.median-of-patterned-list
        radical.denest line.slope-equation+entrance.coordinate-triangle-area entrance.similar-triangles-ratio real.factoring
        counting.multiplication probability.draw-together''',
    (13, 2568): '''
        preolympiad.factorial-prime-power entrance.repeating-decimal-fraction entrance.ratio-chain-linear-system
        preolympiad.triangle-angles quad.discriminant secondary3.sphere-surface preolympiad.integer-facts
        entrance.workers-length-days entrance.arithmetic-sum entrance.digit-condition-casework sequence.arithmetic
        entrance.pigeonhole-basic linear.word-inequality secondary3.irrational-quadratic-roots quad.roots-coefficients
        entrance.similar-triangles-ratio trig.figure-chasing entrance.similar-triangles-ratio
        entrance.difference-of-squares-count entrance.divisor-count-formula entrance.markup-then-discount
        probability.random-experiment entrance.cryptarithm-digits probability.classical entrance.work-backwards-money
        radical.equations preolympiad.cyclic-quad-angles entrance.meeting-speed-system entrance.inequality-bounds
        entrance.scoring-equation''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TMC ครั้งที่ {edition} ม.3 (พ.ศ. {year}/{n})') for (edition, year), text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, NEW, {})
