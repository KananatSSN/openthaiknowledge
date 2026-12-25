"""Knowledge claims for the PAT 1 papers, wave 2 (re-runnable, idempotent).

The Rathcenter re-typesets of March 2559, October 2559 and March 2560:
``mathematics/level/upper-secondary/{87,88,89}-PAT1-*.pdf``, 45 questions each,
claimed by exam tag, ``PAT 1 (<sitting>/n)``. No new units; ``COVER`` points an
older uncovered unit at the set written for this wave.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_pat1_wave2.py``
"""
from sheet_digestion_pat1_wave1 import apply

COVER = {
    'math.entrance.adjacent-colour-sequences': ['math.adjacent_colour_rows_m4'],
}

# Sitting -> the unit of each item, without the 'math.' prefix ('+' joins two units)
OWN = {
    'มี.ค. 2559': (  # items 1–45
        'logic.tautology', 'set.three-set-formula', 'power.compare', 'trig.sum-double-formulas', 'trig.cosine-rule',
        'set.identities', 'logic.quantifier-real', 'log.equation-advanced', 'trig.product-sum', 'function.composition-inverse',
        'conic.standard-forms', 'radical.equations', 'conic.focal-definition', 'line.linear-programming', 'circle.basics',
        'parabola.from-features', 'calculus.limits-continuity', 'function.composition-inverse', 'expeq.advanced', 'sequence.arithmetic',
        'stats.transform-sums', 'stats.position', 'counting.adjacency', 'series.telescoping', 'entrance.reciprocal-substitution-system',
        'matrix.matrix-equation', 'stats.regression-line', 'calculus.cubic-critical-points', 'probability.union', 'radical.simplify',
        'expeq.advanced', 'abs.piecewise-equation', 'complex.modulus-rules', 'calculus.definite-integral-properties', 'series.infinite-geometric',
        'real.equations', 'random.normal-table', 'trig.inverse-compose', 'matrix.matrix-equation', 'derivative.rules',
        'conic.general-form', 'calculus.limits-continuity', 'stats.spread', 'vector.identities', 'counting.addition-cases',
    ),
    'ต.ค. 2559': (  # items 1–45
        'logic.tautology', 'logic.quantifier-finite', 'set.identities', 'real.order-properties', 'abs.piecewise-equation',
        'log.inequality', 'function.composition-inverse', 'calculus.cubic-critical-points', 'real.field-properties', 'complex.modulus-rules',
        'trig.sum-double-formulas', 'function.domain-range', 'function.composition-inverse', 'line.linear-programming', 'probability.draw-together',
        'matrix.det-properties', 'conic.standard-forms', 'trig.cosine-rule', 'entrance.parabola-line-tangency', 'matrix.arithmetic',
        'stats.data-from-conditions', 'line.slope-equation', 'stats.transform-sums', 'vector.identities', 'series.sequence-limit',
        'calculus.definite-integral-properties', 'log.inequality', 'sequence.arithmetic', 'counting.addition-cases', 'log.equation-advanced',
        'set.region-algebra', 'vector.cross-product', 'series.infinite-geometric', 'trig.equation-substitution', 'calculus.definite-integral-properties',
        'trig.inverse-compose', 'radical.equations', 'stats.transform-sums', 'stats.regression-line', 'stats.transform-sums',
        'sequence.arithmetic', 'calculus.limits-continuity', 'calculus.accumulation', 'function.composition-inverse', 'line.linear-programming',
    ),
    'มี.ค. 2560': (  # items 1–45
        'set.identities', 'set.three-set-formula', 'logic.deduce-values', 'trig.inverse-compose', 'trig.product-sum',
        'vector.identities', 'trig.identity-reduce', 'stats.data-from-conditions', 'series.infinite-geometric', 'conic.standard-forms',
        'series.infinite-geometric', 'probability.union', 'vector.identities', 'stats.transform-sums', 'matrix.det-properties',
        'conic.focal-definition', 'calculus.area-between', 'abs.inequality', 'logic.quantifier-finite', 'stats.position',
        'function.domain-range', 'log.inequality', 'function.composition-inverse', 'expeq.advanced', 'function.piecewise',
        'radical.equations', 'stats.regression-line', 'real.field-properties', 'expeq.same-base', 'line.point-distance',
        'log.inequality', 'entrance.adjacent-colour-sequences', 'calculus.extrema-basics', 'stats.position', 'random.normal-table',
        'function.piecewise', 'matrix.matrix-equation', 'calculus.limits-continuity', 'complex.equation-parts', 'sequence.arithmetic+series.telescoping',
        'calculus.limits-continuity', 'trig.equation-substitution', 'expeq.advanced', 'entrance.ratio-chain-parts', 'line.linear-programming',
    ),
}

if __name__ == '__main__':
    apply([('math.' + uid, f'PAT 1 ({sitting}/{n})') for sitting, units in OWN.items()
           for n, joined in enumerate(units, 1) for uid in joined.split('+')], {}, {}, COVER)
