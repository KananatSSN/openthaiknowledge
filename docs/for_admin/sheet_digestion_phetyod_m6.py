"""Knowledge claims for the เพชรยอดมงกุฎ ม.ปลาย mathematics contest papers (re-runnable, idempotent).

``mathematics/level/secondary-6/``: ``9960-6-2547.pdf`` (60 questions), ``9592-6-2550.pdf`` (40).
Every question is claimed by its exam tag, ``เพชรยอดมงกุฎ คณิตศาสตร์ ม.ปลาย (พ.ศ. 25yy/n)``; no new units.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_phetyod_m6.py``
"""
from sheet_digestion_pat1_wave1 import apply

# year -> the unit(s) of each question, without ``math.``
OWN = {
    'พ.ศ. 2547': (
        'set.operations+set.basics', 'set.basics+set.recover-set', 'entrance.linear-diophantine-count',
        'set.divisibility-counting', 'parabola.from-features+line.distance-midpoint', 'function.domain-range',
        'function.composition-inverse', 'vector.dot-angle+trig.unit-circle-values', 'expeq.same-base',
        'expeq.advanced+radical.equations', 'matrix.matrix-equation', 'complex.arithmetic+expeq.same-base',
        'complex.powers-of-i+complex.modulus-rules', 'calculus.limits-continuity+function.composition-inverse',
        'calculus.limits-continuity', 'derivative.rules', 'series.sigma', 'series.telescoping',
        'series.infinite-geometric+sequence.geometric', 'stats.central', 'entrance.congruence-arithmetic',
        'entrance.divisor-count-formula+entrance.integer-fraction-pairs', 'radical.equations+set.basics',
        'function.piecewise+log.basics', 'quadratic.max-min+line.distance-midpoint', 'poly.unknown-coefficients',
        'function.composition-inverse', 'trig.sum-double-formulas', 'matrix.arithmetic+matrix.matrix-equation',
        'matrix.det-properties+trig.sum-double-formulas', 'trig.product-sum+log.basics',
        'sequence.arithmetic+sequence.geometric', 'series.infinite-geometric+poly.rational-roots',
        'series.sequence-limit+series.infinite-geometric', 'derivative.rules+abs.definition',
        'derivative.rules+poly.unknown-coefficients', 'derivative.rules+calculus.basic-antiderivative-forms',
        'calculus.parabola-area+calculus.extrema-basics', 'derivative.rules', 'probability.union', 'set.two-set-word',
        'entrance.distinct-prime-factors+real.gcd-lcm-product', 'entrance.digit-pattern-sequence',
        'matrix.arithmetic+matrix.matrix-equation', 'sequence.patterns', 'matrix.power-cycle',
        'trig.sum-double-formulas', 'entrance.right-triangle-cevian-cosine', 'function.composition-inverse',
        'complex.polar-roots', 'poly.division-algorithm', 'function.composition-inverse+function.linear-models',
        'counting.binomial-theorem', 'derivative.composite', 'trig.sum-double-formulas+abs.inequality',
        'trig.cosine-rule+trig.area-sine', 'calculus.limits-continuity+abs.piecewise-equation',
        'calculus.basic-antiderivative-forms+derivative.rules', 'counting.addition-cases+counting.permutation',
        'stats.spread+stats.central',
    ),
    'พ.ศ. 2550': (
        'radical.simplify+series.telescoping', 'series.telescoping', 'entrance.continued-fraction',
        'entrance.divisor-count-formula', 'entrance.cube-root-sum-cubic', 'radical.denest',
        'entrance.coordinate-triangle-area', 'power.compare+trig.unit-circle-values', 'probability.draw-together',
        'power.laws+real.rational-expressions', 'quad.discriminant', 'line.distance-midpoint+line.slope-equation',
        'real.factoring', 'entrance.cubic-vieta-squared-roots', 'entrance.number-base-codes',
        'entrance.nested-tangent-circles', 'series.sigma', 'probability.classical',
        'entrance.conjugate-irrational-root', 'entrance.painted-cube-faces', 'entrance.nested-tangent-circles',
        'entrance.cubic-vieta-squared-roots', 'entrance.digit-condition-casework', 'entrance.rational-substitution',
        'sequence.arithmetic', 'sequence.arithmetic', 'log.mixed-bases',
        'function.composition-inverse+function.linear-models', 'log.mixed-bases+function.monotonic',
        'entrance.congruence-arithmetic', 'olympiad.cube-root-unity-divisibility',
        'complex.powers-of-i+trig.unit-circle-values', 'trig.sum-double-formulas',
        'olympiad.reciprocal-functional-equation', 'calculus.tangent-conditions',
        'logic.quantifier-finite+set.operations', 'calculus.definite-integral-properties', 'trig.equation-count',
        'function.piecewise', 'matrix.arithmetic+logic.simple-proposition',
    ),
}

if __name__ == '__main__':
    assert [len(v) for v in OWN.values()] == [60, 40]
    apply([('math.' + uid, f'เพชรยอดมงกุฎ คณิตศาสตร์ ม.ปลาย ({year}/{n})') for year, units in OWN.items()
           for n, joined in enumerate(units, 1) for uid in joined.split('+')], {}, {}, {})
