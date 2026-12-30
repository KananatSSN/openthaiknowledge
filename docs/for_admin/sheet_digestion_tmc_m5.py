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
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TMC ครั้งที่ {edition} ม.5 (พ.ศ. {year}/{n})') for (edition, year), text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, NEW, {})
