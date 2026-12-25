"""Knowledge claims for the PAT 1 papers, wave 3 (re-runnable, idempotent).

The Rathcenter re-typesets of November 2557, March 2558 and October 2558:
``mathematics/level/upper-secondary/{84,85,86}-PAT1-*.pdf``, 45 questions each,
claimed by exam tag, ``PAT 1 (<sitting>/n)``. No new units; ``COVER`` points two
older uncovered units at the sets written for this wave.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_pat1_wave3.py``
"""
from sheet_digestion_pat1_wave1 import apply

COVER = {
    'math.entrance.sum-of-squares-zero': ['math.squares_sum_zero_m4'],
    'math.entrance.digit-condition-casework': ['math.digit_condition_numbers_m4'],
}

# Sitting -> the unit of each item, without the 'math.' prefix ('+' joins two units)
OWN = {
    'พ.ย. 2557': (  # items 1–45
        'logic.equivalence', 'logic.quantifier-real', 'trig.cosine-rule', 'entrance.divisibility-chain', 'log.equation-advanced',
        'trig.product-sum', 'calculus.tangent-conditions', 'probability.classical', 'complex.equation-parts', 'conic.standard-forms',
        'circle.tangency', 'vector.dot-angle', 'real.intervals-inequalities', 'log.equation-advanced', 'real.order-properties',
        'derivative.composite', 'line.slope-equation', 'line.linear-programming', 'calculus.definite-integral-properties', 'series.infinite-geometric',
        'power.compare', 'counting.combination', 'stats.data-from-conditions', 'stats.regression-line', 'stats.spread',
        'matrix.det-properties', 'random.normal-table', 'stats.position', 'trig.equation-substitution', 'real.order-properties',
        'set.region-algebra', 'trig.inverse-compose', 'complex.modulus-rules', 'expeq.advanced', 'series.telescoping',
        'matrix.arithmetic', 'counting.combination', 'sequence.arithmetic+series.sigma', 'radical.equations', 'trig.equation-substitution',
        'calculus.definite-integral-properties', 'function.composition-inverse', 'expeq.advanced', 'derivative.rules', 'sequence.terms',
    ),
    'มี.ค. 2558': (  # items 1–45
        'logic.quantifier-real', 'logic.deduce-values', 'radical.equations', 'function.domain-range', 'abs.inequality',
        'trig.identity-reduce', 'trig.cosine-rule', 'trig.product-sum', 'probability.union', 'conic.general-form',
        'circle.tangency', 'vector.dot-angle', 'complex.modulus-rules', 'trig.sum-double-formulas', 'entrance.percent-categories',
        'log.basics', 'calculus.limits-continuity', 'matrix.matrix-equation', 'conic.focal-definition', 'function.composition-inverse',
        'matrix.adjugate', 'line.linear-programming', 'log.equation-advanced', 'stats.regression-line', 'stats.transform-sums',
        'entrance.integer-bounds-inequalities', 'random.normal-table', 'stats.data-from-conditions', 'complex.polar-roots', 'entrance.sum-of-squares-zero',
        'set.region-algebra', 'trig.sum-double-formulas', 'log.equation-advanced', 'stats.position', 'derivative.rules',
        'counting.addition-cases', 'expeq.advanced', 'sequence.arithmetic', 'radical.equations', 'calculus.definite-integral-properties',
        'calculus.limits-continuity', 'series.telescoping', 'counting.complement', 'series.sequence-limit', 'abs.piecewise-equation',
    ),
    'ต.ค. 2558': (  # items 1–45
        'logic.deduce-values', 'set.three-set-formula', 'abs.inequality', 'trig.sum-double-formulas', 'trig.equation-substitution',
        'trig.inverse-compose', 'trig.sum-double-formulas', 'log.equation-advanced', 'function.is-function', 'parabola.from-features',
        'conic.focal-definition', 'logic.quantifier-real', 'calculus.limits-continuity', 'calculus.tangent-conditions', 'function.composition-inverse',
        'vector.dot-angle', 'probability.random-arrangement', 'function.composition-inverse', 'complex.equation-parts', 'series.infinite-geometric',
        'stats.transform-sums', 'random.normal-table', 'series.infinite-geometric', 'function.domain-range', 'line.linear-programming',
        'matrix.matrix-equation', 'vector.identities', 'real.order-properties', 'entrance.grouped-mean-unknown-frequency', 'entrance.percent-categories',
        'set.extremal', 'expeq.advanced', 'calculus.limits-continuity', 'calculus.definite-integral-properties', 'log.mixed-bases',
        'matrix.det-properties', 'sequence.arithmetic', 'entrance.digit-condition-casework', 'stats.regression-line', 'conic.standard-forms',
        'real.factoring', 'radical.equations', 'radical.equations', 'stats.transform-sums', 'entrance.cryptarithm-digits',
    ),
}

if __name__ == '__main__':
    apply([('math.' + uid, f'PAT 1 ({sitting}/{n})') for sitting, units in OWN.items()
           for n, joined in enumerate(units, 1) for uid in joined.split('+')], {}, {}, COVER)
