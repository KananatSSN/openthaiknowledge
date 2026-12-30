"""Knowledge claims for the Thailand Mathematics Contest (TMC) papers of ม.2 (re-runnable, idempotent).

``mathematics/level/secondary-2/*-TMC-*.pdf``, 30 items each, claimed by their exam tag
``TMC ครั้งที่ e ม.2 (พ.ศ. y/n)``.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tmc_m2.py``
"""
from sheet_digestion_pat1_wave1 import apply

# (contest, academic year) -> unit(s) of items 1–30 without ``math.``
OWN = {
    (1, 2553): '''
        real.factoring power.laws entrance.ratio-chain-parts secondary3.exact-linear-system entrance.composite-squares-area
        entrance.similar-triangles-ratio entrance.divisor-count-formula entrance.continued-fraction
        entrance.polynomial-operations entrance.alloy-percent entrance.pythagoras-figures entrance.defined-operation
        real.factoring quad.roots-coefficients entrance.ratio-power-relations secondary3.semicircle-angle
        entrance.right-triangle-two-heights entrance.similar-triangles-ratio entrance.triangle-angle-sum
        preolympiad.triangle-angles entrance.inverse-variation entrance.divisor-condition-sum sequence.patterns
        entrance.dilution poly.unknown-coefficients entrance.equilateral-triangle-area entrance.reciprocal-substitution-system
        preolympiad.triangle-angles entrance.congruence-reasoning entrance.cryptarithm-digits''',
    (2, 2554): '''
        power.laws entrance.rational-expression-monomial real.factoring entrance.inscribed-trapezoid-area
        entrance.paper-folding entrance.nested-tangent-circles entrance.units-digit-power entrance.congruence-reasoning
        entrance.distinct-prime-factors entrance.fraction-change-system entrance.pie-angle-share entrance.inverse-variation
        entrance.rationalize-surds power.laws entrance.rational-division-simplify entrance.pythagoras-figures
        entrance.pythagoras-figures entrance.nested-tangent-circles entrance.alternating-square-sum
        entrance.sums-of-all-but-one entrance.counts-from-sum-product entrance.successive-percent-increase
        entrance.integer-part-division entrance.telescoping-fraction-sum+entrance.polygon-diagonals-angle-sum
        entrance.cube-sum-identity entrance.divisor-condition-sum entrance.paper-folding+entrance.similar-right-triangles-parallel
        entrance.rationalize-surds entrance.square-sector-shaded entrance.divisor-count-formula''',
    (3, 2555): '''
        radical.simplify radical.simplify entrance.roots-arithmetic secondary3.semicircle-angle
        entrance.ratio-chain-parts entrance.number-base-codes preolympiad.integer-facts entrance.distinct-prime-factors
        real.remainders entrance.ratio-chain-linear-system primary6.ratio-percent entrance.pie-angle-share
        secondary3.two-item-prices real.factoring real.rational-expressions entrance.paper-folding
        entrance.square-sector-shaded entrance.mirror-reflection-unfolding radical.denest preolympiad.number-classes
        entrance.digit-condition-casework entrance.inverse-variation power.root-signs abs.definition
        entrance.consecutive-product-plus-one preolympiad.triangle-angles entrance.divisor-count-formula
        entrance.pythagoras-figures entrance.nested-tangent-circles entrance.recurrence-remainder''',
    (8, 2563): '''
        entrance.difference-of-squares-count entrance.compare-roots-by-powers real.order-properties
        entrance.square-points-angle entrance.triangle-area-ratio entrance.triangle-inequality entrance.range-count-multiples
        preolympiad.number-classes entrance.successive-percent-increase entrance.distinct-digit-numbers
        entrance.round-robin-points preolympiad.integer-facts secondary3.irrational-quadratic-roots
        entrance.compare-radicals-infinite-nest entrance.polynomial-operations preolympiad.cyclic-quad-angles
        entrance.triangle-area-ratio entrance.number-triple-conditions real.remainders entrance.digit-condition-casework
        entrance.divisor-count-formula entrance.calendar-weekday entrance.decode-from-examples entrance.decode-from-examples
        entrance.decode-from-examples entrance.arithmetic-sum entrance.incircle-right-triangle entrance.next-palindrome
        entrance.number-triple-conditions counting.permutation''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TMC ครั้งที่ {edition} ม.2 (พ.ศ. {year}/{n})') for (edition, year), text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, {}, {})
