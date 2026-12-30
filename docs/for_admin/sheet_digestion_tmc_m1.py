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
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TMC ครั้งที่ {edition} ม.1 (พ.ศ. {year}/{n})') for (edition, year), text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, {}, {})
