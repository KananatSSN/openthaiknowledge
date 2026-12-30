"""Knowledge claims for the Mathematical Association's yearly contest books, upper secondary (re-runnable, idempotent).

In ``mathematics/level/upper-secondary/``, ``10089`` holds the contests of 2541–2545 and ``9475`` those of 2538–2540 (its
2541 and 2542 repeat ``10089``); every item is claimed by its exam tag ``สมาคมคณิตฯ ม.ปลาย (พ.ศ. year/n)``; no new units.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_samakhom_books.py``
"""
from sheet_digestion_pat1_wave1 import apply

# year -> the unit(s) of its items in order, without ``math.``
OWN = {
    2545: (
        'set.basics', 'logic.deduce-values', 'logic.quantifier-real+abs.inequality',
        'function.domain-range+log.inequality', 'function.composition-inverse',
        'conic.focal-definition+circle.basics', 'expeq.advanced', 'conic.general-form+line.slope-equation',
        'series.telescoping+log.basics', 'trig.identity-reduce', 'trig.equation-substitution',
        'matrix.det-properties', 'complex.polynomial-solve+complex.modulus-rules', 'series.sequence-limit',
        'calculus.limits-continuity', 'calculus.tangent-conditions', 'calculus.basic-antiderivative-forms',
        'counting.labelled-groups', 'probability.draw-together', 'random.normal-table+stats.position',
        'log.inequality', 'probability.ordered-pairs', 'series.sigma', 'stats.data-from-conditions',
        'trig.inverse-compose', 'vector.basics', 'matrix.det-properties', 'entrance.divisor-count-formula',
        'counting.addition-cases', 'real.remainders',
    ),
    2544: (
        'function.is-function', 'logic.tautology', 'calculus.tangent-conditions', 'trig.cosine-rule+trig.sine-rule',
        'calculus.limits-continuity+calculus.definite-integral-properties', 'function.domain-range',
        'trig.equation-substitution', 'set.identities', 'sequence.arithmetic+sequence.geometric', 'expeq.same-base',
        'vector.dot-angle', 'counting.addition-cases', 'conic.focal-definition+parabola.from-features',
        'conic.general-form+parabola.from-features', 'random.normal-table', 'stats.central+stats.skew',
        'quad.roots-coefficients', 'real.order-properties', 'vector.dot-angle+conic.standard-forms',
        'sequence.geometric+log.basics', 'line.linear-programming', 'circle.tangency', 'expeq.advanced',
        'calculus.optimization', 'matrix.det-properties+quadratic.max-min',
        'series.infinite-geometric+trig.unit-circle-values', 'complex.modulus-rules+complex.powers-of-i',
        'counting.combination', 'series.telescoping', 'real.gcd-lcm-product',
    ),
    2543: (
        'set.basics', 'poly.remainder-theorem', 'logic.quantifier-finite', 'function.composition-inverse',
        'function.monotonic', 'vector.dot-angle', 'vector.dot-angle', 'log.equation-advanced', 'sequence.arithmetic',
        'calculus.limits-continuity', 'derivative.rules', 'probability.classical', 'probability.draw-together',
        'random.normal-table', 'stats.simple-price-index', 'trig.right-triangle-ratios',
        'circle.tangency+line.point-distance', 'conic.focal-definition', 'conic.general-form+conic.focal-definition',
        'trig.inverse-compose', 'trig.unit-circle-values', 'matrix.adjugate', 'complex.polar-roots',
        'calculus.limits-continuity', 'calculus.accumulation', 'line.linear-programming', 'random.binomial',
        'random.normal-table', 'stats.mean-deviation+stats.transform-sums', 'abs.piecewise-equation',
        'logic.equivalence', 'series.sigma', 'calculus.derivative-definition+calculus.tangent-conditions',
        'probability.ordered-pairs+quad.discriminant', 'random.normal-table', 'real.remainders',
    ),
    2542: (
        'abs.inequality+set.operations', 'conic.standard-forms', 'radical.denest', 'trig.identity-reduce',
        'line.linear-programming', 'series.infinite-geometric', 'log.basics', 'calculus.optimization',
        'calculus.parabola-area', 'counting.permutation', 'probability.random-arrangement', 'counting.combination',
        'probability.union', 'stats.quartile-deviation', 'stats.spread', 'logic.quantifier-finite', 'real.remainders',
        'conic.standard-forms', 'trig.identity-reduce+function.domain-range', 'trig.product-sum', 'log.mixed-bases',
        'vector.basics', 'calculus.limits-continuity', 'counting.labelled-groups', 'random.normal-table',
        'matrix.adjugate', 'calculus.tangent-conditions', 'calculus.tangent-conditions',
        'calculus.limits-continuity+calculus.extrema-basics', 'counting.labelled-groups',
        'entrance.divisor-count-formula', 'real.remainders', 'expeq.advanced', 'complex.polar-roots',
        'stats.transform-sums',
    ),
    2541: (
        'set.basics', 'abs.inequality', 'circle.tangency+line.point-distance', 'expeq.advanced', 'log.basics',
        'matrix.matrix-equation+matrix.det-properties', 'complex.polar-roots', 'series.infinite-geometric',
        'calculus.limits-continuity', 'calculus.extrema-basics', 'calculus.accumulation', 'counting.adjacency',
        'counting.multiplication', 'stats.central', 'stats.transform-sums', 'function.composition-inverse',
        'conic.general-form', 'trig.sum-double-formulas', 'function.domain-range+log.inequality', 'vector.dot-angle',
        'vector.basics', 'complex.modulus-rules', 'calculus.optimization', 'probability.classical',
        'stats.regression-line', 'logic.tautology', 'function.is-function', 'trig.inverse-compose',
        'set.divisibility-counting', 'counting.multiplication', 'abs.inequality', 'trig.equation-substitution',
        'real.gcd-lcm-product', 'real.gcd-lcm-pair-recovery', 'stats.data-from-conditions',
    ),
    2540: (
        'set.identities', 'function.relation-pairs', 'conic.standard-forms', 'expeq.advanced', 'trig.inverse-compose',
        'vector.dot-angle', 'complex.polar-roots', 'line.linear-programming', 'calculus.limits-continuity',
        'calculus.limits-continuity', 'derivative.rules+calculus.basic-antiderivative-forms', 'probability.classical',
        'counting.labelled-groups', 'stats.regression-line',
        'stats.quartile-deviation+stats.mean-deviation+stats.coefficient-of-range', 'poly.remainder-theorem',
        'logic.argument-validity', 'function.domain-range', 'log.basics', 'trig.equation-count', 'sequence.patterns',
        'series.sigma', 'calculus.optimization', 'probability.random-arrangement', 'stats.simple-price-index',
        'logic.quantifier-real', 'matrix.adjugate', 'complex.modulus-rules', 'trig.right-triangle-ratios',
        'series.sigma', 'real.factoring', 'abs.piecewise-equation', 'conic.focal-definition',
        'trig.equation-substitution', 'matrix.det-properties',
    ),
    2539: (
        'calculus.limits-continuity', 'calculus.limits-continuity', 'calculus.limits-continuity', 'derivative.rules',
        'calculus.definite-integral-properties', 'calculus.definite-integral-properties',
        'calculus.definite-integral-properties', 'conic.standard-forms+calculus.tangent-conditions',
        'calculus.tangent-conditions', 'matrix.adjugate+matrix.det-properties', 'matrix.det-properties',
        'vector.dot-angle', 'probability.classical+stats.central', 'stats.central+series.telescoping',
        'stats.transform-sums', 'stats.quartile-deviation', 'stats.regression-line', 'counting.combination',
        'counting.combination', 'sequence.arithmetic', 'sequence.geometric', 'set.divisibility-counting',
        'probability.union', 'function.domain-range', 'function.exponential-models', 'logic.connectives',
        'abs.piecewise-equation', 'real.equations', 'function.piecewise', 'real.order-properties', 'expeq.advanced',
        'poly.rational-roots', 'function.monotonic', 'complex.powers-of-i+complex.polar-roots',
        'logic.quantifier-real', 'logic.deduce-values', 'trig.sum-double-formulas+trig.inverse-compose',
        'trig.equation-count', 'trig.inverse-compose', 'trig.inverse-compose', 'trig.equation-substitution',
        'conic.focal-definition', 'counting.permutation', 'log.basics', 'radical.equations', 'complex.conjugate-root',
        'trig.figure-chasing',
    ),
    2538: (
        'function.composition-inverse', 'function.composition-inverse', 'line.slope-equation',
        'line.linear-programming', 'vector.dot-angle', 'vector.dot-angle', 'complex.polar-roots',
        'trig.sine-rule+trig.cosine-rule', 'trig.inverse-compose', 'probability.draw-together',
        'counting.combination', 'counting.multiplication', 'random.binomial', 'probability.sequential-no-replacement',
        'probability.random-experiment', 'stats.central', 'stats.central', 'stats.central',
        'stats.spread+stats.transform-sums', 'stats.position+random.normal-table',
        'stats.coefficient-of-range+stats.quartile-deviation', 'stats.real-income', 'stats.simple-price-index',
        'logic.evaluate-compound', 'logic.quantifier-finite', 'complex.polynomial-solve', 'expeq.advanced',
        'expeq.advanced', 'series.infinite-geometric+log.basics', 'log.basics', 'series.infinite-geometric',
        'real.remainders', 'calculus.limits-continuity', 'calculus.extrema-basics', 'derivative.composite',
        'calculus.definite-integral-properties', 'circle.basics', 'parabola.from-features', 'conic.focal-definition',
        'function.relation-pairs', 'set.operations', 'matrix.cramer', 'line.linear-programming',
        'calculus.limits-continuity', 'calculus.tangent-conditions', 'poly.rational-roots', 'quad.discriminant',
    ),
}

if __name__ == '__main__':
    apply([('math.' + uid, f'สมาคมคณิตฯ ม.ปลาย (พ.ศ. {year}/{n})') for year, units in OWN.items()
           for n, joined in enumerate(units, 1) for uid in joined.split('+')], {}, {}, {})
