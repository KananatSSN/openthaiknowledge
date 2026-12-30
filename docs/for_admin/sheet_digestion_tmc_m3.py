"""Knowledge claims for the Thailand Mathematics Contest (TMC) papers of ม.3 (re-runnable, idempotent).

``mathematics/level/secondary-3/*-TMC-*.pdf``, 30 items each, claimed by their exam tag
``TMC ครั้งที่ e ม.3 (พ.ศ. y/n)``.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tmc_m3.py``
"""
from sheet_digestion_pat1_wave1 import apply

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
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TMC ครั้งที่ {edition} ม.3 (พ.ศ. {year}/{n})') for (edition, year), text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, {}, {})
