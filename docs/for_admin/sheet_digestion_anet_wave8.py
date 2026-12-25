"""Knowledge claims for the A-NET papers, wave 8 (re-runnable, idempotent).

The Rathcenter re-typesets of A-NET คณิตศาสตร์ 2549 to 2552:
``mathematics/level/unspecified-level/{15358,15357,15356,15355}-A-NET-25xx.pdf``,
35 questions each, claimed by exam tag, ``A-NET (<sitting>/n)``. The second part
is numbered 1–10 again in print; the transcripts and the tags count on, 26–35.
No new units and no new sets.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_anet_wave8.py``
"""
from sheet_digestion_pat1_wave1 import apply

# Sitting -> the unit of each item, without the 'math.' prefix ('+' joins two units)
OWN = {
    'ก.พ. 2549': (
        'real.gcd-lcm-product', 'entrance.exponent-laws-compare', 'counting.binomial-theorem', 'matrix.det-properties',
        'circle.tangency',
        'conic.standard-forms', 'trig.sum-double-formulas', 'trig.equation-substitution', 'logic.quantifier-finite',
        'logic.deduce-values',
        'log.mixed-bases', 'log.inequality', 'vector.triple-product', 'complex.arithmetic', 'complex.modulus-rules',
        'series.sequence-limit', 'calculus.limits-continuity', 'derivative.rules+parabola.from-features', 'calculus.parabola-area',
        'line.linear-programming',
        'probability.draw-together', 'probability.draw-together', 'stats.position', 'stats.transform-sums', 'random.normal-table',
        'function.composition-inverse', 'set.basics', 'function.composition-inverse', 'vector.basics', 'stats.spread',
        'real.intervals-inequalities+abs.inequality', 'series.infinite-geometric', 'matrix.row-operations', 'counting.complement',
        'entrance.remainder-conditions',
    ),
    'มี.ค. 2550': (
        'real.intervals-inequalities', 'logic.negation', 'logic.deduce-values', 'function.domain-range', 'function.composition-inverse',
        'matrix.arithmetic', 'conic.general-form', 'parabola.from-features', 'log.equation-advanced', 'vector.cross-product',
        'vector.basics', 'trig.sum-double-formulas+trig.inverse-compose', 'trig.area-sine', 'line.linear-programming',
        'complex.polynomial-solve',
        'complex.modulus-rules', 'counting.adjacency', 'probability.draw-together', 'series.infinite-geometric+series.telescoping',
        'calculus.limits-continuity',
        'derivative.rules', 'calculus.accumulation', 'stats.position+stats.spread', 'random.normal-table', 'random.normal-table',
        'entrance.remainder-conditions', 'conic.general-form', 'expeq.advanced', 'matrix.adjugate', 'calculus.limits-continuity',
        'abs.inequality', 'function.composition-inverse', 'complex.conjugate-root', 'stats.spread', 'stats.regression-line',
    ),
    'มี.ค. 2551': (
        'logic.deduce-values', 'calculus.definite-integral-properties+logic.quantifier-real', 'abs.inequality',
        'entrance.remainder-conditions', 'complex.equation-parts',
        'complex.polynomial-solve', 'function.composition-inverse', 'function.composition-inverse', 'function.domain-range',
        'set.operations',
        'conic.general-form', 'conic.standard-forms', 'log.equation-advanced', 'vector.dot-angle', 'vector.triple-product',
        'trig.sum-double-formulas', 'matrix.det-properties', 'probability.independent-trials', 'calculus.tangent-conditions',
        'calculus.extrema-basics',
        'stats.central+stats.position', 'stats.spread', 'stats.transform-sums', 'random.normal-table', 'stats.regression-line',
        'abs.inequality', 'poly.unknown-coefficients', 'probability.union', 'matrix.adjugate', 'log.inequality',
        'trig.identity-reduce', 'line.linear-programming', 'series.sequence-limit', 'calculus.limits-continuity', 'calculus.accumulation',
    ),
    'มี.ค. 2552': (
        'logic.quantifier-finite', 'logic.deduce-values', 'real.gcd-lcm-product', 'abs.inequality', 'abs.piecewise-equation',
        'function.domain-range', 'function.composition-inverse', 'conic.standard-forms', 'parabola.from-features',
        'log.equation-advanced',
        'vector.dot-angle', 'trig.product-sum', 'trig.sum-double-formulas', 'matrix.matrix-equation', 'matrix.det-properties',
        'complex.modulus-rules', 'series.sequence-limit', 'series.infinite-geometric', 'derivative.rules', 'calculus.extrema-basics',
        'probability.draw-together', 'probability.draw-together+stats.position', 'random.normal-table', 'stats.spread', 'stats.position',
        'counting.complement', 'entrance.power-equals-one-cases', 'probability.union', 'calculus.accumulation', 'stats.regression-line',
        'complex.arithmetic', 'line.linear-programming', 'log.mixed-bases', 'counting.adjacency', 'stats.data-from-conditions',
    ),
}

if __name__ == '__main__':
    assert [len(v) for v in OWN.values()] == [35, 35, 35, 35]
    apply([('math.' + uid, f'A-NET ({sitting}/{n})') for sitting, units in OWN.items()
           for n, joined in enumerate(units, 1) for uid in joined.split('+')], {}, {}, {})
