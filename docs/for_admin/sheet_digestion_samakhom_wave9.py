"""Knowledge claims for the สมาคมคณิตศาสตร์ฯ ม.ปลาย papers, wave 9 (re-runnable, idempotent).

The Rathcenter re-typesets of the papers of 2554 to 2562 and 2566 to 2568:
``mathematics/level/upper-secondary/{3780..3791}-25xx.pdf``, 35 questions each up
to 2561, then 25, 25, 25 and 26. Claimed by exam tag, ``สมาคมคณิตฯ ม.ปลาย (พ.ย. 25xx/n)``.
No new units and no new sets.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_samakhom_wave9.py``
"""
from sheet_digestion_pat1_wave1 import apply

# Year -> the unit of each item, without the 'math.' prefix ('+' joins two units)
OWN = {
    2554: (
        'logic.equivalence', 'set.region-algebra', 'real.intervals-inequalities', 'function.domain-range', 'log.basics',
        'conic.standard-forms', 'matrix.det-properties', 'vector.dot-angle', 'trig.sum-double-formulas', 'complex.modulus-rules',
        'series.sigma', 'matrix.adjugate', 'calculus.area-between', 'stats.position', 'counting.adjacency',
        'function.composition-inverse', 'function.relation-pairs', 'entrance.factor-product-extremes', 'log.inequality', 'real.remainders',
        'series.sequence-limit', 'trig.graph-properties', 'calculus.tangent-conditions', 'complex.arithmetic', 'stats.spread',
        'parabola.from-features', 'counting.combination', 'entrance.integer-fraction-pairs', 'probability.sequential-no-replacement',
        'vector.dot-angle',
        'series.telescoping', 'trig.identity-reduce', 'complex.polynomial-solve', 'trig.sum-double-formulas', 'circle.tangency',
    ),
    2555: (
        'conic.standard-forms', 'probability.union', 'sequence.arithmetic', 'complex.polar-roots', 'calculus.accumulation',
        'expeq.advanced', 'matrix.det-properties', 'function.domain-range', 'probability.draw-together', 'trig.arcsin-arccos-complement',
        'complex.modulus-rules', 'entrance.rational-conditions', 'matrix.arithmetic', 'calculus.derivative-definition',
        'trig.identity-reduce',
        'function.composition-inverse', 'trig.equation-substitution', 'real.gcd-lcm-product', 'vector.basics',
        'entrance.constrained-extremum',
        'parabola.from-features', 'counting.addition-cases', 'line.point-distance', 'calculus.extrema-basics', 'complex.polar-roots',
        'sequence.arithmetic-tricks', 'real.intervals-inequalities', 'trig.obtuse-test', 'calculus.parabola-area', 'set.extremal',
        'trig.equation-count', 'log.inequality', 'sequence.patterns', 'entrance.trailing-zeros', 'calculus.trig-limits',
    ),
    2556: (
        'set.operations', 'logic.verbal-deduction', 'abs.properties', 'entrance.defined-operation', 'function.relation-pairs',
        'expeq.advanced', 'set.identities', 'stats.central', 'stats.regression-line', 'vector.dot-angle',
        'calculus.extrema-basics+calculus.definite-integral-properties', 'expeq.advanced', 'trig.sum-double-formulas', 'conic.general-form',
        'conic.focal-definition+matrix.det-properties',
        'sequence.arithmetic', 'entrance.integer-fraction-pairs', 'complex.polar-roots', 'entrance.divisor-count-formula',
        'complex.polynomial-solve',
        'sequence.arithmetic-tricks', 'random.normal-table', 'series.infinite-geometric', 'probability.random-arrangement',
        'trig.product-sum',
        'trig.cosine-rule', 'calculus.tangent-conditions', 'poly.remainder-theorem', 'trig.product-sum', 'trig.sum-double-formulas',
        'entrance.integer-fraction-pairs', 'series.telescoping', 'vector.dot-angle', 'sequence.patterns', 'complex.polar-roots',
    ),
    2557: (
        'set.region-algebra', 'matrix.det-properties', 'series.telescoping', 'function.domain-range', 'vector.dot-angle',
        'trig.equation-count', 'parabola.from-features', 'expeq.advanced', 'stats.regression-line', 'calculus.tangent-conditions',
        'probability.independent-trials', 'trig.inverse-compose', 'trig.sum-double-formulas', 'trig.sum-double-formulas',
        'complex.polar-roots',
        'circle.basics', 'stats.spread', 'entrance.integer-statements', 'circle.basics', 'log.equation-advanced',
        'counting.permutation', 'complex.polynomial-solve', 'vector.dot-angle', 'entrance.linear-diophantine-count', 'log.inequality',
        'calculus.limits-continuity', 'calculus.parabola-area', 'logic.quantifier-real', 'matrix.power-cycle', 'abs.piecewise-equation',
        'probability.draw-together', 'counting.stars-bars', 'trig.sum-double-formulas', 'calculus.trig-limits', 'complex.modulus-rules',
    ),
    2558: (
        'set.identities', 'logic.quantifier-finite', 'function.monotonic', 'function.domain-range', 'vector.triple-product',
        'log.mixed-bases', 'trig.inverse-compose', 'complex.arithmetic', 'matrix.row-operations', 'counting.permutation',
        'complex.arithmetic', 'trig.identity-reduce', 'probability.classical', 'function.graph-inequality', 'conic.general-form',
        'series.sigma', 'calculus.definite-integral-properties', 'function.composition-inverse', 'expeq.advanced', 'vector.dot-angle',
        'trig.inverse-compose', 'counting.stars-bars', 'circle.tangency', 'abs.properties', 'matrix.det-properties',
        'calculus.limits-continuity', 'series.telescoping', 'complex.modulus-rules', 'entrance.integer-fraction-pairs', 'trig.product-sum',
        'probability.classical', 'matrix.power-cycle', 'stats.spread', 'calculus.definite-integral-properties', 'trig.sum-double-formulas',
    ),
    2559: (
        'set.three-set-formula', 'logic.verbal-deduction', 'log.mixed-bases', 'calculus.limits-continuity', 'calculus.accumulation',
        'calculus.derivative-definition', 'vector.cross-product', 'matrix.det-properties', 'vector.cross-product', 'radical.equations',
        'complex.arithmetic', 'function.composition-inverse', 'trig.equation-substitution', 'complex.arithmetic', 'matrix.det-properties',
        'calculus.limits-continuity', 'entrance.congruence-arithmetic', 'conic.standard-forms', 'trig.sum-double-formulas',
        'counting.adjacency',
        'trig.arcsin-arccos-complement', 'counting.binomial-theorem', 'log.equation-advanced', 'stats.central', 'counting.permutation',
        'sequence.arithmetic', 'ineq.integer-count', 'series.sigma', 'counting.addition-cases', 'calculus.parabola-area',
        'matrix.det-properties', 'poly.remainder-theorem', 'series.telescoping', 'entrance.conjugate-irrational-root', 'matrix.arithmetic',
    ),
    2560: (
        'analysis.supremum-topology', 'logic.verbal-deduction', 'quad.discriminant', 'circle.basics', 'function.composition-inverse',
        'entrance.chase-catch-up-time', 'trig.product-sum', 'stats.spread', 'probability.random-route', 'analysis.sequence-limits',
        'analysis.sequence-limits', 'trig.arcsin-arccos-complement', 'series.telescoping', 'complex.polynomial-solve', 'complex.arithmetic',
        'function.composition-inverse', 'vector.dot-angle', 'conic.focal-definition', 'calculus.parabola-area', 'circle.basics',
        'log.mixed-bases', 'calculus.tangent-conditions', 'log.equation-advanced+abs.inequality', 'matrix.arithmetic',
        'entrance.units-digit-power',
        'log.equation-advanced', 'expeq.advanced', 'counting.permutation', 'calculus.extrema-basics', 'probability.independent-trials',
        'calculus.limits-continuity', 'trig.equation-substitution', 'log.equation-advanced', 'matrix.matrix-equation',
        'trig.sum-double-formulas',
    ),
    2561: (
        'set.basics', 'logic.verbal-deduction', 'set.divisibility-counting', 'expeq.advanced', 'calculus.limits-continuity',
        'function.composition-inverse', 'entrance.recurrence-remainder', 'stats.spread', 'analysis.sequence-limits',
        'trig.sum-double-formulas',
        'calculus.accumulation', 'calculus.derivative-definition', 'complex.modulus-rules', 'trig.inverse-compose',
        'matrix.matrix-equation',
        'set.two-set-word', 'function.domain-range', 'circle.basics', 'circle.tangency', 'log.equation-advanced',
        'vector.cross-product', 'counting.binomial-theorem', 'entrance.continued-fraction', 'function.domain-range',
        'entrance.difference-of-squares-count',
        'series.infinite-geometric', 'entrance.number-triple-conditions', 'probability.draw-together', 'complex.modulus-rules',
        'log.equation-advanced',
        'matrix.matrix-equation', 'probability.random-arrangement', 'vector.identities', 'trig.cosine-rule', 'trig.identity-reduce',
    ),
    2562: (
        'logic.deduce-values', 'log.basics', 'conic.standard-forms', 'trig.graph-properties', 'function.relation-pairs',
        'probability.digit-numbers', 'vector.cross-product', 'poly.remainder-theorem', 'complex.modulus-rules', 'calculus.extrema-basics',
        'matrix.adjugate', 'ineq.integer-count', 'probability.classical', 'derivative.inverse-product', 'matrix.det-properties',
        'entrance.integer-fraction-pairs', 'log.equation-advanced', 'matrix.det-properties', 'probability.random-route', 'random.binomial',
        'vector.dot-angle', 'analysis.riemann-integral', 'matrix.matrix-equation', 'series.telescoping', 'complex.polynomial-solve',
    ),
    2566: (
        'counting.binomial-theorem', 'vector.dot-angle', 'line.distance-midpoint', 'conic.general-form', 'entrance.rational-conditions',
        'probability.random-arrangement', 'logic.custom-connective', 'probability.independent-trials', 'set.recover-set',
        'conic.general-form',
        'sequence.patterns', 'matrix.det-properties', 'entrance.logic-deduction', 'conic.standard-forms', 'circle.basics',
        'poly.rational-roots', 'calculus.limits-continuity', 'probability.classical', 'quad.roots-coefficients', 'trig.sum-double-formulas',
        'trig.area-sine', 'entrance.congruence-arithmetic', 'complex.modulus-rules', 'derivative.rules', 'trig.product-sum',
    ),
    2567: (
        'counting.combination', 'complex.polar-roots', 'function.domain-range', 'logic.verbal-deduction+set.two-set-word',
        'derivative.composite',
        'calculus.limits-continuity', 'complex.polar-roots', 'vector.cross-product', 'probability.independent-trials',
        'conic.focal-definition',
        'stats.data-from-conditions', 'function.composition-inverse', 'matrix.det-properties', 'random.expected-value',
        'counting.addition-cases',
        'entrance.mean-correction', 'calculus.accumulation', 'logic.quantifier-finite', 'conic.focal-definition', 'matrix.power-cycle',
        'complex.modulus-rules', 'series.sigma', 'entrance.constrained-extremum', 'trig.cosine-rule', 'conic.focal-definition',
    ),
    2568: (
        'set.union-formula', 'function.relation-pairs', 'conic.standard-forms', 'sequence.geometric-tricks', 'random.expected-value',
        'entrance.sd-consecutive-integers', 'logic.deduce-values', 'abs.inequality', 'random.distribution-variance',
        'probability.draw-together',
        'random.expected-value', 'series.infinite-geometric', 'stats.position', 'matrix.row-operations', 'trig.equation-substitution',
        'expeq.advanced', 'calculus.lines-and-planes', 'entrance.polynomial-operations', 'function.domain-range', 'counting.permutation',
        'log.equation-advanced', 'complex.modulus-rules', 'circle.tangency', 'trig.product-sum', 'series.telescoping',
        'counting.binomial-theorem',
    ),
}

if __name__ == '__main__':
    assert [len(v) for v in OWN.values()] == [35] * 8 + [25, 25, 25, 26], [len(v) for v in OWN.values()]
    apply([('math.' + uid, f'สมาคมคณิตฯ ม.ปลาย (พ.ย. {year}/{n})') for year, units in OWN.items()
           for n, joined in enumerate(units, 1) for uid in joined.split('+')], {}, {}, {})
