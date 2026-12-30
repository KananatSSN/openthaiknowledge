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
    (8, 2563): '''
        set.three-set-formula logic.tautology preolympiad.number-classes power.laws conic.standard-forms function.is-function
        real.remainders logic.quantifier-finite radical.equations conic.general-form
        function.is-function function.composition-inverse abs.inequality counting.stars-bars real.intervals-inequalities
        function.domain-range conic.focal-definition conic.standard-forms preolympiad.number-classes
        entrance.distinct-digit-numbers real.factoring set.recover-set real.equations entrance.coordinate-region-area
        sequence.patterns sequence.patterns series.sigma radical.simplify entrance.integer-part-division
        entrance.integer-part-division+real.equations''',
    (9, 2564): '''
        set.basics logic.equivalence function.exponential-models set.divisibility-counting conic.standard-forms
        function.domain-range set.operations logic.tautology real.equations abs.inequality conic.general-form
        function.composition-inverse set.basics function.composition-inverse abs.piecewise-equation function.piecewise
        real.factoring+set.basics line.slope-equation real.intervals-inequalities preolympiad.number-classes
        abs.piecewise-equation abs.piecewise-equation function.domain-range conic.standard-forms function.piecewise
        function.piecewise function.piecewise function.composition-inverse function.composition-inverse
        function.composition-inverse''',
    (10, 2565): '''
        real.rational-expressions logic.negation logic.evaluate-compound abs.definition real.equations
        function.composition-inverse function.piecewise entrance.distinct-prime-factors line.point-distance
        line.slope-equation real.equations entrance.distinct-digit-numbers set.three-set-formula quad.discriminant
        expeq.advanced abs.piecewise-equation real.intervals-inequalities function.composition-inverse
        entrance.logic-deduction probability.table probability.table function.domain-range real.intervals-inequalities
        poly.remainder-theorem function.composition-inverse function.piecewise real.equations
        abs.piecewise-equation+entrance.coordinate-region-area conic.standard-forms entrance.number-base-codes''',
    (11, 2566): '''
        set.basics set.basics logic.quantifier-real+preolympiad.number-classes function.is-function expeq.same-base
        line.slope-equation set.recover-set function.is-function function.composition-inverse circle.basics
        line.distance-midpoint set.three-set-formula set.recover-set poly.unknown-coefficients poly.rational-roots
        real.intervals-inequalities function.monotonic function.piecewise function.graph-inequality
        function.composition-inverse abs.piecewise-equation conic.standard-forms quadratic.max-min line.slope-equation
        probability.classical line.slope-equation poly.remainder-theorem counting.permutation abs.definition
        probability.draw-together''',
    (13, 2568): '''
        real.rational-expressions real.factoring entrance.divisor-count-formula trig.sine-rule expeq.same-base
        function.domain-range logic.equivalence real.remainders real.intervals-inequalities function.composition-inverse
        conic.focal-definition parabola.from-features line.point-distance abs.properties real.factoring
        function.composition-inverse linear.word-inequality logic.quantifier-real sequence.patterns set.basics
        set.three-set-formula radical.equations conic.focal-definition real.equations
        real.intervals-inequalities+entrance.distinct-prime-factors line.slope-equation function.composition-inverse
        function.linear-models probability.classical series.sigma''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TMC ครั้งที่ {edition} ม.4 (พ.ศ. {year}/{n})') for (edition, year), text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, {}, {})
