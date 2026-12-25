"""Knowledge claims for the PAT 1 papers, wave 5 (re-runnable, idempotent).

The Rathcenter re-typesets of December 2554, March 2555 and October 2555:
``mathematics/level/upper-secondary/{78,79,80}-PAT1-*.pdf``, 50 questions each,
claimed by exam tag, ``PAT 1 (<sitting>/n)``. No new units; ``COVER`` points two
older uncovered units at the sets written for this wave.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_pat1_wave5.py``
"""
from sheet_digestion_pat1_wave1 import apply

COVER = {
    'math.entrance.triple-count-constraint': ['math.integer_triples_count_m4'],
    'math.entrance.remainder-conditions': ['math.remainder_conditions_m1'],
}

# Sitting -> the unit of each item, without the 'math.' prefix ('+' joins two units)
OWN = {
    'ธ.ค. 2554': (  # items 1–50
        'logic.deduce-values', 'logic.quantifier-finite', 'set.union-formula', 'expeq.advanced', 'function.domain-range',
        'circle.tangency', 'function.composition-inverse', 'trig.equation-substitution', 'parabola.from-features', 'matrix.matrix-equation',
        'line.linear-programming', 'vector.basics', 'vector.points', 'complex.polar-roots', 'sequence.arithmetic',
        'trig.inverse-compose', 'calculus.tangent-conditions', 'calculus.definite-integral-properties', 'probability.random-arrangement', 'probability.union',
        'stats.position', 'random.normal-table', 'entrance.defined-operation', 'entrance.triple-count-constraint', 'entrance.defined-operation',
        'set.three-set-formula', 'expeq.advanced+abs.piecewise-equation', 'function.composition-inverse', 'abs.piecewise-equation', 'line.point-distance',
        'trig.product-sum', 'matrix.det-properties', 'vector.dot-angle', 'complex.arithmetic', 'stats.data-from-conditions',
        'series.infinite-geometric', 'series.sequence-limit', 'calculus.definite-integral-properties', 'calculus.definite-integral-properties', 'calculus.limits-continuity',
        'trig.identity-reduce', 'series.sigma', 'trig.cosine-rule', 'counting.addition-cases', 'counting.addition-cases',
        'log.equation-advanced', 'random.normal-table', 'stats.transform-sums', 'sequence.terms', 'sequence.terms',
    ),
    'มี.ค. 2555': (  # items 1–50
        'set.venn-read', 'logic.equivalence', 'abs.inequality', 'function.domain-range', 'power.compare',
        'trig.cosine-rule', 'conic.focal-definition', 'parabola.from-features', 'expeq.advanced', 'log.equation-advanced',
        'log.equation-advanced+log.mixed-bases', 'vector.points', 'matrix.det-properties', 'vector.identities', 'series.infinite-geometric+sequence.arithmetic',
        'calculus.tangent-conditions', 'calculus.limits-continuity', 'derivative.composite', 'line.linear-programming', 'stats.transform-sums',
        'probability.draw-together', 'stats.central', 'stats.spread', 'entrance.defined-operation', 'entrance.compare-radicals-infinite-nest',
        'set.extremal', 'poly.remainder-theorem', 'trig.sum-double-formulas', 'trig.inverse-compose', 'matrix.det-properties',
        'poly.unknown-coefficients', 'complex.modulus-rules', 'complex.equation-parts', 'sequence.geometric', 'series.telescoping',
        'series.sequence-limit', 'function.composition-inverse', 'function.composition-inverse', 'calculus.tangent-conditions', 'calculus.limits-continuity',
        'entrance.triple-count-constraint', 'stats.central', 'probability.draw-together', 'stats.position', 'random.normal-table',
        'counting.adjacency', 'entrance.remainder-conditions', 'abs.piecewise-equation', 'entrance.cryptarithm-digits', 'entrance.integer-bounds-inequalities',
    ),
    'ต.ค. 2555': (  # items 1–50
        'set.identities', 'logic.tautology', 'logic.deduce-values+logic.quantifier-real', 'abs.inequality', 'expeq.advanced',
        'function.composition-inverse', 'function.domain-range', 'trig.product-sum', 'trig.product-sum', 'trig.inverse-compose',
        'conic.focal-definition', 'expeq.advanced', 'matrix.adjugate', 'line.linear-programming', 'vector.dot-angle',
        'trig.cosine-rule', 'complex.modulus-rules', 'series.infinite-geometric', 'sequence.geometric', 'calculus.definite-integral-properties',
        'calculus.limits-continuity', 'probability.classical', 'stats.regression-line', 'random.normal-table', 'entrance.magic-square',
        'set.two-set-word', 'radical.equations', 'trig.inverse-compose', 'trig.sum-double-formulas', 'log.equation-advanced',
        'circle.basics', 'parabola.from-features', 'matrix.det-properties', 'series.telescoping', 'complex.modulus-rules',
        'sequence.arithmetic', 'calculus.extrema-basics', 'calculus.limits-continuity', 'calculus.accumulation', 'line.slope-equation',
        'counting.addition-cases', 'entrance.cryptarithm-digits', 'expeq.same-base', 'set.three-set-formula', 'probability.union',
        'stats.data-from-conditions', 'random.normal-table', 'stats.central', 'series.telescoping', 'entrance.integer-bounds-inequalities',
    ),
}

if __name__ == '__main__':
    assert [len(v) for v in OWN.values()] == [50, 50, 50]
    apply([('math.' + uid, f'PAT 1 ({sitting}/{n})') for sitting, units in OWN.items()
           for n, joined in enumerate(units, 1) for uid in joined.split('+')], {}, {}, COVER)
