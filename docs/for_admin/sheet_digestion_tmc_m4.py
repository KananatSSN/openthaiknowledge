"""Knowledge claims for the Thailand Mathematics Contest (TMC) papers of ม.4 (re-runnable, idempotent).

``mathematics/level/secondary-4/*-TMC-*.pdf``, 30 items each, claimed by their exam tag
``TMC ครั้งที่ e ม.4 (พ.ศ. y/n)``.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tmc_m4.py``
"""
from sheet_digestion_pat1_wave1 import apply

# (contest, academic year) -> unit(s) of items 1–30 without ``math.``
OWN = {
    (1, 2553): '''
        set.basics logic.evaluate-compound logic.equivalence radical.simplify real.order-properties real.remainders
        matrix.arithmetic function.relation-pairs function.composition-inverse conic.standard-forms line.slope-equation
        power.laws logic.argument-validity logic.quantifier-real abs.inequality abs.piecewise-equation
        real.remainders matrix.matrix-equation matrix.row-operations parabola.from-features function.composition-inverse
        function.domain-range trig.right-triangle-ratios entrance.coordinate-region-area
        set.three-set-formula set.divisibility-counting real.equations secondary3.exact-linear-system conic.focal-definition
        abs.integer-solutions''',
    (2, 2554): '''
        abs.piecewise-equation real.equations entrance.logic-deduction set.basics entrance.number-base-codes
        matrix.adjugate conic.standard-forms function.is-function entrance.coordinate-region-area power.laws expeq.same-base
        trig.right-triangle-ratios set.identities logic.custom-connective logic.quantifier-finite real.intervals-inequalities
        algebra.groups-operations+entrance.integer-fraction-pairs entrance.distinct-digit-numbers+real.remainders
        matrix.det-properties line.point-distance circle.tangency calculus.tangent-conditions function.composition-inverse
        function.composition-inverse trig.figure-chasing real.remainders+entrance.divisor-count-formula
        entrance.conjugate-irrational-root+poly.remainder-theorem line.point-distance parabola.from-features
        matrix.det-properties''',
    (3, 2555): '''
        real.intervals-inequalities logic.quantifier-real+preolympiad.number-classes set.operations radical.simplify counting.binomial-theorem
        real.remainders matrix.det-properties function.composition-inverse function.composition-inverse
        parabola.from-features trig.reduction trig.figure-chasing real.factoring logic.argument-validity logic.tautology
        abs.definition function.domain-range function.graph-inequality circle.basics conic.standard-forms
        matrix.det-properties matrix.matrix-equation poly.remainder-theorem linear.word-inequality set.extremal
        real.intervals-inequalities line.slope-equation entrance.integer-part-division entrance.distinct-prime-factors
        entrance.fibonacci-like-sum''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TMC ครั้งที่ {edition} ม.4 (พ.ศ. {year}/{n})') for (edition, year), text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, {}, {})
