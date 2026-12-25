"""Knowledge claims for the PAT 1 papers, wave 4 (re-runnable, idempotent).

The Rathcenter re-typesets of March 2556, March 2557 and April 2557:
``mathematics/level/upper-secondary/{81,82,83}-PAT1-*.pdf``, 50, 45 and 45
questions, claimed by exam tag, ``PAT 1 (<sitting>/n)``. No new units; ``COVER``
points two older uncovered units at the sets written for this wave.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_pat1_wave4.py``
"""
from sheet_digestion_pat1_wave1 import apply

COVER = {
    'math.entrance.compare-roots-by-powers': ['math.compare_roots_m5'],
    'math.entrance.trig-sum-to-product': ['math.sin_cos_product_m5'],
}

# Sitting -> the unit of each item, without the 'math.' prefix ('+' joins two units)
OWN = {
    'มี.ค. 2556': (  # items 1–50
        'logic.evaluate-compound+set.identities', 'set.identities', 'logic.quantifier-real', 'abs.inequality', 'function.domain-range',
        'function.relation-pairs', 'function.composition-inverse', 'circle.tangency', 'trig.identity-reduce', 'trig.inverse-compose',
        'function.piecewise', 'log.inequality', 'matrix.matrix-equation', 'line.linear-programming', 'vector.dot-angle',
        'trig.cosine-rule', 'conic.general-form', 'series.telescoping', 'calculus.limits-continuity', 'calculus.tangent-conditions',
        'probability.union', 'probability.classical', 'stats.spread', 'stats.central', 'entrance.compare-roots-by-powers',
        'set.union-formula', 'expeq.advanced', 'entrance.trig-sum-to-product', 'log.equation-advanced', 'expeq.advanced',
        'conic.focal-definition', 'trig.inverse-compose', 'matrix.det-properties', 'series.infinite-geometric', 'complex.modulus-rules',
        'sequence.arithmetic', 'series.telescoping', 'calculus.limits-continuity', 'derivative.rules', 'complex.conjugate-root',
        'counting.adjacency', 'entrance.integer-bounds-inequalities', 'entrance.cryptarithm-digits', 'counting.complement', 'vector.dot-angle',
        'random.normal-table', 'stats.regression-line', 'entrance.defined-operation', 'entrance.defined-operation', 'function.composition-inverse',
    ),
    'มี.ค. 2557': (  # items 1–45
        'set.region-algebra', 'logic.evaluate-compound', 'logic.equivalence', 'radical.equations', 'abs.piecewise-equation',
        'function.domain-range', 'matrix.det-properties', 'circle.tangency', 'conic.standard-forms', 'conic.focal-definition',
        'trig.product-sum', 'trig.inverse-compose', 'vector.identities', 'complex.equation-parts', 'probability.solve-for-count',
        'counting.complement', 'calculus.limits-continuity', 'calculus.definite-integral-properties', 'calculus.extrema-basics', 'series.sequence-limit',
        'real.factoring', 'stats.regression-line', 'trig.sum-double-formulas', 'stats.spread', 'stats.central',
        'sequence.terms', 'matrix.matrix-equation', 'line.linear-programming', 'entrance.divisibility-chain', 'entrance.cryptarithm-digits',
        'radical.equations', 'complex.equation-parts', 'trig.cosine-rule', 'log.equation-advanced', 'expeq.advanced',
        'trig.product-sum', 'series.sequence-limit', 'function.composition-inverse', 'counting.addition-cases', 'stats.data-from-conditions',
        'random.normal-table', 'derivative.rules', 'poly.remainder-theorem', 'sequence.terms', 'entrance.integer-bounds-inequalities',
    ),
    'เม.ย. 2557': (  # items 1–45
        'set.three-set-formula', 'logic.quantifier-real', 'logic.deduce-values', 'abs.piecewise-equation', 'abs.inequality',
        'function.composition-inverse', 'matrix.matrix-equation', 'conic.standard-forms', 'conic.general-form', 'line.point-distance',
        'trig.cosine-rule', 'trig.inverse-compose', 'trig.sum-double-formulas', 'vector.dot-angle', 'probability.digit-numbers',
        'counting.permutation', 'calculus.limits-continuity', 'calculus.definite-integral-properties', 'calculus.definite-integral-properties', 'series.sequence-limit',
        'complex.equation-parts', 'stats.regression-line', 'log.equation-advanced+log.mixed-bases', 'random.normal-table', 'stats.position',
        'vector.cross-product', 'matrix.det-properties', 'line.linear-programming', 'real.order-properties', 'function.composition-inverse',
        'log.equation-advanced', 'trig.cosine-rule', 'trig.sum-double-formulas', 'log.equation-advanced', 'function.composition-inverse',
        'sequence.arithmetic', 'sequence.terms', 'counting.adjacency', 'stats.transform-sums', 'stats.data-from-conditions',
        'calculus.tangent-conditions', 'derivative.rules', 'entrance.digit-condition-casework', 'series.telescoping', 'real.factoring',
    ),
}

if __name__ == '__main__':
    assert [len(v) for v in OWN.values()] == [50, 45, 45]
    apply([('math.' + uid, f'PAT 1 ({sitting}/{n})') for sitting, units in OWN.items()
           for n, joined in enumerate(units, 1) for uid in joined.split('+')], {}, {}, COVER)
