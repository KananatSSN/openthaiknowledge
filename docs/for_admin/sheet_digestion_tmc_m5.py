"""Knowledge claims for the Thailand Mathematics Contest (TMC) papers of ม.5 (re-runnable, idempotent).

``mathematics/level/secondary-5/*-TMC-*.pdf``, 30 items each, claimed by their exam tag
``TMC ครั้งที่ e ม.5 (พ.ศ. y/n)``. One new unit: the sum of the degrees of a graph.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tmc_m5.py``
"""
from sheet_digestion_pat1_wave1 import apply

NEW = {'entrance-counting': [{
    'id': 'math.entrance.degree-sum-parity',
    'kind': 'concept',
    'title': 'ผลรวมดีกรีของกราฟ',
    'statement': 'ผลรวมดีกรีของจุดยอดทุกจุดเท่ากับสองเท่าของจำนวนเส้นเชื่อม จึงเป็นจำนวนคู่เสมอ',
    'steps': [
        'แทนคนหรือสถานที่ด้วยจุดยอด และการจับมือหรือถนนด้วยเส้นเชื่อม',
        'บวกดีกรีทั้งหมดแล้วเทียบกับสองเท่าของจำนวนเส้นเชื่อม ถ้าได้จำนวนคี่ กราฟนั้นไม่มี',
        'ถ้าไม่ขัดแย้ง ให้วาดกราฟตัวอย่างเพื่อยืนยันว่าเป็นไปได้',
    ],
    'sources': [],
    'covered_by': [],
}]}

# (contest, academic year) -> unit(s) of items 1–30 without ``math.``
OWN = {
    (1, 2553): '''
        power.laws log.basics trig.product-sum trig.inverse-compose vector.basics+vector.dot-angle complex.arithmetic
        complex.modulus-rules counting.multiplication probability.draw-together counting.coloring entrance.mean-correction
        line.linear-programming power.compare log.basics trig.inverse-compose trig.equation-count trig.sine-rule vector.points
        vector.identities complex.modulus-rules complex.polar-roots counting.labelled-groups counting.coloring
        counting.binomial-theorem+entrance.divisor-count-formula log.mixed-bases sequence.geometric vector.basics
        complex.conjugate-root+poly.remainder-theorem counting.multiplication log.inequality''',
    (2, 2554): '''
        trig.right-triangle-ratios trig.sum-double-formulas expeq.same-base log.basics vector.identities complex.powers-of-i
        real.equations power.laws entrance.degree-sum-parity entrance.logic-deduction counting.multiplication
        stats.data-from-conditions log.mixed-bases real.remainders trig.product-sum trig.unit-circle-values
        trig.inverse-compose+function.monotonic trig.figure-chasing line.slope-equation complex.arithmetic complex.polar-roots
        sequence.arithmetic set.two-set-word+probability.draw-together probability.digit-numbers log.basics
        counting.binomial-theorem vector.dot-angle complex.conjugate-root+entrance.conjugate-irrational-root
        counting.complement entrance.cube-colourings''',
    (3, 2555): '''
        trig.figure-chasing trig.reduction log.mixed-bases log.basics+function.composition-inverse radical.simplify
        counting.binomial-theorem counting.addition-cases counting.permutation entrance.degree-sum-parity complex.polar-roots
        vector.dot-angle sequence.arithmetic log.basics trig.sum-double-formulas trig.figure-chasing vector.cross-product
        series.telescoping real.factoring complex.polar-roots complex.conjugate-root counting.adjacency stats.transform-sums
        linear.word-inequality entrance.divisor-count-formula counting.binomial-theorem trig.unit-circle-values
        entrance.distinct-prime-factors vector.dot-angle set.extremal entrance.fibonacci-like-sum''',
    (8, 2563): '''
        log.mixed-bases series.telescoping+log.basics trig.inverse-compose vector.dot-angle complex.arithmetic
        counting.adjacency matrix.det-properties trig.unit-circle-values vector.identities counting.permutation
        matrix.adjugate sequence.arithmetic log.inequality log.inequality+entrance.coordinate-region-area trig.product-sum
        log.equation-advanced conic.standard-forms+probability.ordered-pairs trig.equation-count
        function.composition-inverse+function.domain-range complex.polar-roots complex.polynomial-solve+probability.draw-together
        log.mixed-bases trig.cosine-rule complex.conjugate-root sequence.patterns sequence.patterns sequence.patterns
        radical.simplify entrance.integer-part-division entrance.integer-part-division''',
    (9, 2564): '''
        log.basics log.basics matrix.arithmetic log.basics vector.dot-angle complex.arithmetic matrix.arithmetic
        function.domain-range matrix.adjugate trig.sum-double-formulas power.laws+series.telescoping complex.modulus-rules
        trig.sum-double-formulas log.inequality trig.identity-reduce vector.cross-product counting.permutation
        probability.union complex.polynomial-solve complex.polar-roots trig.product-sum vector.dot-angle+probability.classical
        complex.modulus-rules trig.inverse-compose function.piecewise function.piecewise function.piecewise
        function.piecewise+function.composition-inverse function.piecewise+function.composition-inverse
        function.piecewise+function.composition-inverse''',
    (10, 2565): '''
        log.basics log.basics trig.reduction vector.dot-angle counting.addition-cases matrix.arithmetic
        function.domain-range log.basics complex.modulus-rules vector.dot-angle complex.polynomial-solve log.basics log.basics
        sequence.patterns sequence.geometric+sequence.arithmetic trig.cosine-rule vector.identities log.equation-advanced
        function.exponential-models function.exponential-models trig.unit-circle-values trig.unit-circle-values
        complex.modulus-rules probability.draw-together sequence.patterns matrix.arithmetic poly.division-algorithm
        function.exponential-models+abs.piecewise-equation trig.reduction entrance.number-base-codes''',
    (11, 2566): '''
        log.basics log.basics trig.unit-circle-values vector.points counting.adjacency matrix.det-properties
        power.laws trig.identity-reduce complex.modulus-rules complex.arithmetic function.transformations trig.inverse-compose
        log.inequality radical.equations sequence.arithmetic vector.triple-product function.composition-inverse
        matrix.adjugate complex.modulus-rules+conic.focal-definition vector.basics+trig.sum-double-formulas
        trig.inverse-compose complex.powers-of-i trig.unit-circle-values random.binomial complex.modulus-rules
        complex.polynomial-solve trig.sum-double-formulas sequence.arithmetic expeq.advanced probability.draw-together''',
    (13, 2568): '''
        radical.simplify power.laws entrance.distinct-prime-factors sequence.arithmetic+real.remainders
        matrix.det-properties vector.identities log.mixed-bases trig.unit-circle-values trig.inverse-compose
        trig.unit-circle-values complex.polar-roots vector.cross-product radical.equations function.graph-inequality
        trig.reduction counting.combination probability.sequential-no-replacement linear.word-inequality
        log.basics+quad.roots-coefficients real.factoring sequence.patterns sequence.arithmetic matrix.matrix-equation
        complex.modulus-rules vector.identities counting.stars-bars line.slope-equation function.piecewise
        complex.polynomial-solve sequence.patterns''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TMC ครั้งที่ {edition} ม.5 (พ.ศ. {year}/{n})') for (edition, year), text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, NEW, {})
