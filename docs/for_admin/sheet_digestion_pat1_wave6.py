"""Knowledge claims for the PAT 1 papers, wave 6 (re-runnable, idempotent).

The Rathcenter re-typesets of March, July and October 2553 and March 2554:
``mathematics/level/upper-secondary/{74,75,76,77}-PAT1-*.pdf``, 50 questions each,
claimed by exam tag, ``PAT 1 (<sitting>/n)``. No new units; ``COVER`` points one
older uncovered unit at the set written for this wave and one at an existing set.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_pat1_wave6.py``
"""
from sheet_digestion_pat1_wave1 import apply

COVER = {
    'math.entrance.power-equals-one-cases': ['math.power_equals_one_m4'],
    'math.entrance.latin-square-fill': ['math.latin_missing_sum_p1'],
}

# Sitting -> the unit of each item, without the 'math.' prefix ('+' joins two units)
OWN = {
    'มี.ค. 2553': (  # items 1–50
        'logic.tautology', 'logic.quantifier-real+logic.negation', 'set.basics', 'abs.inequality', 'function.composition-inverse',
        'function.domain-range', 'trig.sum-double-formulas', 'conic.standard-forms', 'line.point-distance', 'log.basics',
        'expeq.advanced', 'expeq.advanced', 'function.composition-inverse', 'vector.dot-angle', 'line.distance-midpoint',
        'complex.modulus-rules', 'series.infinite-geometric', 'derivative.composite', 'probability.draw-together', 'probability.union',
        'stats.central', 'power.compare', 'entrance.decode-from-examples', 'entrance.defined-operation', 'logic.verbal-deduction',
        'set.three-set-formula', 'radical.equations', 'counting.addition-cases', 'trig.inverse-compose', 'trig.sum-double-formulas',
        'matrix.det-properties', 'matrix.matrix-equation', 'vector.dot-angle', 'complex.arithmetic', 'series.sequence-limit',
        'series.telescoping', 'calculus.limits-continuity', 'calculus.accumulation', 'calculus.tangent-conditions', 'counting.addition-cases',
        'counting.adjacency', 'stats.spread', 'stats.data-from-conditions', 'stats.transform-sums', 'entrance.calendar-weekday',
        'entrance.gcd-spacing', 'function.composition-inverse', 'entrance.cryptarithm-digits', 'entrance.symbol-grid-equations',
        'entrance.row-pattern-position',
    ),
    'ก.ค. 2553': (  # items 1–50
        'logic.deduce-values', 'logic.quantifier-finite', 'set.basics', 'abs.inequality', 'function.composition-inverse',
        'trig.inverse-compose', 'trig.cosine-rule', 'conic.standard-forms', 'line.slope-equation', 'power.compare+log.mixed-bases',
        'expeq.advanced+log.equation-advanced', 'matrix.arithmetic', 'trig.sum-double-formulas', 'log.mixed-bases', 'complex.arithmetic',
        'vector.identities', 'sequence.geometric', 'function.composition-inverse', 'calculus.limits-continuity', 'stats.transform-sums',
        'stats.spread', 'probability.union', 'series.sigma', 'power.compare', 'entrance.row-pattern-position',
        'set.three-set-formula', 'radical.equations', 'function.composition-inverse', 'trig.product-sum', 'matrix.matrix-equation',
        'matrix.det-properties', 'vector.dot-angle', 'complex.polar-roots', 'series.sequence-limit', 'series.sequence-limit',
        'calculus.extrema-basics', 'calculus.definite-integral-properties', 'derivative.rules', 'series.telescoping',
        'series.infinite-geometric',
        'counting.addition-cases', 'counting.addition-cases', 'stats.transform-sums', 'stats.position', 'entrance.count-triangles-figure',
        'sequence.patterns', 'entrance.symbol-grid-equations', 'entrance.latin-square-fill', 'entrance.defined-operation',
        'entrance.row-pattern-position',
    ),
    'ต.ค. 2553': (  # items 1–50
        'logic.tautology', 'logic.quantifier-real', 'set.basics', 'function.is-function', 'entrance.defined-operation',
        'series.infinite-geometric', 'trig.cosine-rule', 'circle.tangency+parabola.from-features', 'entrance.coordinate-triangle-area',
        'entrance.cubic-vieta-squared-roots',
        'log.equation-advanced', 'matrix.matrix-equation', 'complex.modulus-rules+complex.equation-parts', 'vector.dot-angle',
        'vector.identities',
        'series.sequence-limit', 'sequence.arithmetic', 'calculus.limits-continuity', 'calculus.definite-integral-properties',
        'entrance.defined-operation',
        'stats.central+stats.position', 'set.three-set-formula', 'stats.data-from-conditions', 'entrance.cryptarithm-digits',
        'entrance.divisibility-chain',
        'set.extremal', 'radical.equations', 'log.equation-advanced', 'entrance.power-equals-one-cases', 'sequence.terms',
        'trig.inverse-compose', 'trig.product-sum', 'trig.identity-reduce', 'circle.tangency', 'log.mixed-bases',
        'matrix.det-properties', 'series.sequence-limit', 'sequence.arithmetic', 'sequence.terms', 'series.telescoping',
        'series.telescoping', 'function.composition-inverse', 'entrance.pairwise-sum-mean', 'entrance.distinct-digit-numbers', 'stats.central',
        'stats.data-from-conditions', 'derivative.composite', 'complex.equation-parts', 'sequence.geometric', 'entrance.magic-square',
    ),
    'มี.ค. 2554': (  # items 1–50
        'logic.deduce-values', 'logic.quantifier-real', 'function.domain-range', 'entrance.reciprocal-substitution-system',
        'function.composition-inverse',
        'trig.sum-double-formulas', 'trig.inverse-compose', 'parabola.from-features', 'conic.standard-forms', 'log.inequality',
        'expeq.advanced', 'matrix.det-properties', 'complex.modulus-rules', 'complex.conjugate-root', 'vector.identities',
        'sequence.terms', 'sequence.arithmetic', 'calculus.limits-continuity', 'calculus.tangent-conditions', 'derivative.composite',
        'probability.complement', 'probability.random-arrangement', 'stats.position', 'random.normal-table', 'random.normal-table',
        'set.three-set-formula', 'set.basics', 'abs.integer-solutions', 'expeq.advanced', 'trig.sum-double-formulas',
        'entrance.remainder-conditions', 'trig.cosine-rule', 'trig.equation-count', 'entrance.parabola-line-tangency', 'complex.modulus-rules',
        'vector.points', 'matrix.det-properties', 'line.linear-programming', 'sequence.geometric+sequence.arithmetic', 'series.sequence-limit',
        'function.composition-inverse', 'derivative.composite', 'calculus.tangent-conditions', 'calculus.limits-continuity',
        'counting.combination',
        'counting.permutation', 'stats.regression-line', 'sequence.terms', 'entrance.defined-operation', 'entrance.cryptarithm-digits',
    ),
}

if __name__ == '__main__':
    assert [len(v) for v in OWN.values()] == [50, 50, 50, 50]
    apply([('math.' + uid, f'PAT 1 ({sitting}/{n})') for sitting, units in OWN.items()
           for n, joined in enumerate(units, 1) for uid in joined.split('+')], {}, {}, COVER)
