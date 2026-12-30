"""Knowledge claims for the Thailand Mathematics Contest (TMC) papers of ม.1 (re-runnable, idempotent).

``mathematics/level/secondary-1/*-TMC-*.pdf``, 30 items each, claimed by their exam tag
``TMC ครั้งที่ e ม.1 (พ.ศ. y/n)``.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tmc_m1.py``
"""
from sheet_digestion_pat1_wave1 import apply

# (contest, academic year) -> unit(s) of items 1–30 without ``math.``
OWN = {
    (1, 2553): '''
        entrance.percent-of-mixture-volume entrance.alternating-square-sum entrance.units-digit-power
        entrance.rate-over-time preolympiad.integer-facts entrance.solve-linear-equation entrance.defined-operation
        entrance.angle-sum-straight-line entrance.angle-sum-straight-line entrance.integer-part-division
        entrance.digit-condition-casework preolympiad.number-classes power.compare entrance.polynomial-operations
        entrance.powers-evaluate entrance.solve-linear-equation sequence.patterns entrance.star-polygon-angles
        preolympiad.triangle-angles entrance.logic-deduction entrance.triangle-area-ratio entrance.triangle-angle-sum
        entrance.integer-part-division entrance.calendar-weekday entrance.telescoping-product entrance.number-base-codes
        entrance.divisor-count-formula entrance.telescoping-fraction-sum entrance.number-base-codes entrance.cryptarithm-digits''',
    (2, 2554): '''
        power.laws entrance.fraction-decimal-conversion entrance.mixed-number-quantities entrance.pie-angle-share
        entrance.triangle-angle-sum secondary3.semicircle-angle entrance.units-digit-power preolympiad.number-classes
        entrance.defined-operation entrance.decode-from-examples entrance.fraction-of-remainder power.laws
        entrance.telescoping-fraction-sum power.compare entrance.polynomial-operations preolympiad.triangle-angles
        entrance.triangle-angle-sum entrance.square-sector-shaded entrance.number-base-codes entrance.divisor-count-formula
        entrance.gcd-lcm-statements entrance.successive-percent-increase entrance.markup-then-discount
        entrance.ratio-chain-parts entrance.rationalize-surds entrance.integer-fraction-pairs
        entrance.paper-folding+entrance.similar-right-triangles-parallel entrance.venn-region-counts
        entrance.pairwise-sum-mean entrance.divisor-count-formula''',
    (3, 2555): '''
        entrance.telescoping-product entrance.number-base-codes entrance.powers-evaluate entrance.parallel-angle-chase
        entrance.parallel-angle-chase entrance.pythagoras-figures entrance.decode-from-examples preolympiad.number-classes
        entrance.gcd-lcm-statements entrance.row-pattern-position entrance.algebraic-price entrance.compare-fraction-expressions
        entrance.coin-count-system entrance.polynomial-operations power.laws entrance.triangle-area-ratio
        entrance.square-sector-shaded entrance.triangle-angle-sum+entrance.linear-diophantine-count
        entrance.count-multiples-either sequence.patterns preolympiad.number-classes entrance.percent-change-count
        abs.definition abs.definition entrance.consecutive-product-plus-one preolympiad.triangle-angles
        entrance.divisor-count-formula entrance.number-triple-conditions entrance.nested-tangent-circles
        entrance.recurrence-remainder''',
    (8, 2563): '''
        entrance.solve-linear-equation power.laws entrance.integer-part-division preolympiad.triangle-angles
        entrance.triangle-area-ratio entrance.triangle-area-ratio power.laws entrance.distinct-digit-numbers
        entrance.distinct-prime-factors entrance.distinct-digit-numbers entrance.map-colouring entrance.digit-condition-casework
        entrance.cube-sum-identity abs.definition entrance.difference-of-squares-count entrance.similar-triangles-ratio
        preolympiad.cyclic-quad-angles entrance.square-sector-shaded entrance.congruence-reasoning preolympiad.number-classes
        entrance.markup-then-discount entrance.calendar-weekday entrance.decode-from-examples entrance.decode-from-examples
        entrance.decode-from-examples entrance.integer-part-division entrance.pythagoras-figures entrance.next-palindrome
        entrance.integer-expression counting.permutation''',
    (9, 2564): '''
        real.rational-expressions power.laws entrance.arithmetic-sum secondary3.central-to-inscribed
        entrance.right-triangle-two-heights entrance.coordinate-triangle-area entrance.rate-over-time
        entrance.divisor-count-formula entrance.divisor-count-formula entrance.small-integer-system
        entrance.digit-condition-casework entrance.pigeonhole-basic preolympiad.special-products
        entrance.telescoping-product entrance.solve-linear-equation entrance.triangle-angle-sum
        entrance.similar-triangles-ratio trig.right-triangle-ratios preolympiad.integer-facts
        preolympiad.factorial-prime-power entrance.difference-of-squares-count probability.classical
        linear.word-inequality entrance.subtraction-game entrance.powers-evaluate entrance.chord-angle-chase
        entrance.number-base-codes preolympiad.integer-facts entrance.adjacent-colour-sequences entrance.chase-catch-up-time''',
    (10, 2565): '''
        preolympiad.special-products preolympiad.special-products power.compare preolympiad.cylinder-volume
        entrance.triangle-angle-sum line.slope-equation entrance.number-base-codes preolympiad.factorial-prime-power
        entrance.units-digit-power entrance.inequality-bounds entrance.powers-of-two-measuring
        entrance.small-integer-system power.laws entrance.telescoping-fraction-sum real.rational-expressions
        entrance.similar-triangles-ratio entrance.chord-angle-chase trig.right-triangle-ratios
        entrance.congruence-arithmetic entrance.units-digit-power entrance.units-digit-power
        entrance.digit-condition-casework entrance.data-conditions-statistics entrance.scoring-equation
        radical.denest entrance.pythagoras-figures entrance.next-palindrome entrance.units-digit-power
        preolympiad.factorial-prime-power entrance.powers-of-two-measuring''',
    (11, 2566): '''
        power.laws preolympiad.special-products entrance.powers-evaluate entrance.triangle-angle-sum
        entrance.square-sector-shaded entrance.triangle-area-ratio entrance.number-base-codes entrance.units-digit-power
        preolympiad.number-classes probability.random-experiment entrance.pigeonhole-basic entrance.calendar-weekday
        abs.definition entrance.telescoping-fraction-sum entrance.cube-sum-identity entrance.similar-triangles-ratio
        trig.figure-chasing entrance.square-rectangle-area entrance.integer-fraction-pairs entrance.congruence-arithmetic
        entrance.distinct-prime-factors preolympiad.factorial-prime-power entrance.digit-condition-casework
        entrance.round-robin-points entrance.cube-sum-identity entrance.pythagoras-figures entrance.similar-triangles-ratio
        entrance.linear-diophantine-count counting.multiplication entrance.inequality-bounds''',
    (13, 2568): '''
        entrance.halving-sum abs.definition power.laws entrance.square-rectangle-area entrance.triangle-inequality
        entrance.parallel-angle-chase preolympiad.number-classes entrance.congruence-arithmetic entrance.calendar-weekday
        entrance.pigeonhole-basic entrance.arithmetic-sum preolympiad.integer-facts preolympiad.special-products
        entrance.ratio-chain-parts entrance.telescoping-product entrance.triangle-angle-sum trig.figure-chasing
        entrance.triangle-area-ratio entrance.integer-expression entrance.cost-profit-ratio entrance.divisor-count-formula
        entrance.digit-condition-casework entrance.inequality-bounds counting.permutation entrance.arithmetic-sum
        entrance.percent-change-count entrance.similar-triangles-ratio entrance.rate-over-time
        entrance.cryptarithm-digits entrance.scoring-equation''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TMC ครั้งที่ {edition} ม.1 (พ.ศ. {year}/{n})') for (edition, year), text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, {}, {})
