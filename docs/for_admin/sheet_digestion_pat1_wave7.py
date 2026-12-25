"""Knowledge claims for the PAT 1 papers, wave 7 (re-runnable, idempotent).

The Rathcenter re-typesets of March, July and October 2552:
``mathematics/level/upper-secondary/{71,72,73}-PAT1-*.pdf``, 50 questions each,
claimed by exam tag, ``PAT 1 (<sitting>/n)``. The second part of the October paper
is numbered 1–25 again in print; the transcript and the tags count on, 26–50.
No new units and no new sets.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_pat1_wave7.py``
"""
from sheet_digestion_pat1_wave1 import apply

# Sitting -> the unit of each item, without the 'math.' prefix ('+' joins two units)
OWN = {
    'มี.ค. 2552': (  # items 1–50
        'logic.equivalence', 'logic.quantifier-finite', 'set.basics', 'set.divisibility-counting', 'set.basics',
        'poly.rational-roots', 'abs.inequality', 'function.composition-inverse', 'function.relation-pairs', 'function.domain-range',
        'trig.sum-double-formulas', 'trig.cosine-rule', 'trig.arcsin-arccos-complement', 'function.relation-pairs', 'parabola.from-features',
        'circle.tangency', 'conic.standard-forms', 'entrance.exponential-system-substitution', 'log.equation-advanced', 'expeq.advanced',
        'matrix.det-properties', 'matrix.adjugate', 'entrance.small-integer-system', 'vector.points', 'vector.dot-angle',
        'complex.polar-roots', 'complex.modulus-rules', 'line.linear-programming', 'series.infinite-geometric+series.sequence-limit',
        'sequence.terms',
        'series.infinite-geometric+quadratic.max-min', 'calculus.parabola-area', 'calculus.curve-sketching', 'derivative.rules',
        'counting.addition-cases',
        'counting.adjacency', 'probability.draw-together', 'probability.sequential-no-replacement', 'probability.solve-for-count',
        'stats.central',
        'stats.spread', 'stats.central', 'stats.transform-sums', 'random.normal-table', 'stats.regression-line',
        'sequence.patterns', 'entrance.congruence-arithmetic', 'poly.remainder-theorem', 'logic.verbal-deduction',
        'logic.verbal-deduction',
    ),
    'ก.ค. 2552': (  # items 1–50
        'logic.equivalence', 'logic.quantifier-finite', 'set.two-set-word', 'set.basics', 'real.intervals-inequalities',
        'real.intervals-inequalities', 'real.intervals-inequalities', 'function.composition-inverse', 'function.composition-inverse',
        'function.relation-pairs',
        'trig.sum-double-formulas', 'trig.cosine-rule', 'trig.inverse-compose', 'circle.tangency', 'conic.standard-forms',
        'parabola.from-features+line.point-distance', 'conic.standard-forms', 'log.equation-advanced', 'expeq.advanced', 'log.mixed-bases',
        'matrix.det-properties', 'entrance.small-integer-system', 'matrix.matrix-equation', 'vector.dot-angle', 'vector.identities',
        'complex.polar-roots', 'complex.modulus-rules', 'line.linear-programming', 'sequence.arithmetic', 'series.sequence-limit',
        'series.telescoping', 'calculus.definite-integral-properties', 'derivative.rules', 'calculus.tangent-conditions',
        'counting.addition-cases',
        'set.divisibility-counting', 'probability.draw-together', 'probability.draw-together', 'probability.draw-together', 'stats.spread',
        'stats.position', 'stats.position', 'random.normal-table', 'stats.transform-sums', 'stats.regression-line',
        'function.is-function', 'sequence.terms', 'entrance.integer-bounds-inequalities', 'logic.verbal-deduction', 'logic.verbal-deduction',
    ),
    'ต.ค. 2552': (  # items 1–50 (26–50 are printed as 1–25 of part 2)
        'logic.quantifier-finite', 'logic.deduce-values', 'set.basics', 'poly.rational-roots', 'real.intervals-inequalities',
        'function.domain-range', 'trig.cosine-rule', 'expeq.advanced', 'circle.basics', 'conic.standard-forms',
        'matrix.matrix-equation', 'matrix.det-properties', 'vector.dot-angle', 'analysis.series-convergence', 'complex.arithmetic',
        'probability.sequential-no-replacement', 'probability.draw-together', 'entrance.dice-sum-probability', 'random.normal-table',
        'stats.transform-sums',
        'logic.verbal-deduction', 'entrance.clock-hands', 'real.intervals-inequalities', 'logic.verbal-deduction', 'logic.verbal-deduction',
        'set.three-set-formula', 'real.gcd-lcm-product', 'function.composition-inverse', 'function.composition-inverse',
        'trig.sum-double-formulas',
        'trig.sum-double-formulas+trig.inverse-compose', 'circle.tangency', 'parabola.from-features', 'log.mixed-bases',
        'log.equation-advanced',
        'matrix.adjugate', 'vector.points', 'complex.equation-parts', 'line.linear-programming', 'sequence.arithmetic',
        'series.sequence-limit', 'calculus.accumulation', 'derivative.rules', 'calculus.extrema-basics', 'counting.labelled-groups',
        'counting.combination', 'stats.data-from-conditions', 'stats.position', 'entrance.grouped-mean-unknown-frequency',
        'stats.regression-line',
    ),
}

if __name__ == '__main__':
    assert [len(v) for v in OWN.values()] == [50, 50, 50]
    apply([('math.' + uid, f'PAT 1 ({sitting}/{n})') for sitting, units in OWN.items()
           for n, joined in enumerate(units, 1) for uid in joined.split('+')], {}, {}, {})
