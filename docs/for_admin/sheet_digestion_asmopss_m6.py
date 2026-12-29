"""Knowledge claims for the ASMOPSS Thailand ม.6 mathematics papers, national round (re-runnable, idempotent).

``mathematics/level/secondary-6/{3545,3548,3568}-ASMOPSS-{2567,2568,2569}-.6-A.pdf``, 25 questions each. Set B of each year
(``3546``, ``3547``, ``3574``) is the same paper in English, and ``29884`` and ``29885`` are second copies of the 2569 files.
Every question is claimed by its exam tag, ``ASMOPSS คณิตศาสตร์ ม.6 (พ.ศ. 25yy/n)``; no new units.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_asmopss_m6.py``
"""
from sheet_digestion_pat1_wave1 import apply

# year -> the unit(s) of each question, without ``math.``
OWN = {
    'พ.ศ. 2567': (
        'radical.equations', 'complex.powers-of-i+complex.polar-roots', 'sequence.terms', 'trig.product-sum',
        'calculus.limits-continuity', 'log.mixed-bases', 'counting.binomial-theorem', 'circle.basics',
        'sequence.geometric-word', 'entrance.two-observer-elevation', 'entrance.pipe-fill-rates',
        'sequence.geometric', 'calculus.tangent-conditions', 'trig.right-triangle-ratios', 'conic.standard-forms',
        'probability.classical+real.remainders', 'probability.independent-trials',
        'stats.position+stats.quartile-deviation', 'random.binomial', 'entrance.weighted-average',
        'trig.inverse-compose+log.basics', 'expeq.advanced', 'trig.right-triangle-ratios', 'counting.stars-bars',
        'counting.combination',
    ),
    'พ.ศ. 2568': (
        'radical.denest', 'matrix.det-properties', 'sequence.terms', 'expeq.advanced', 'derivative.composite',
        'trig.unit-circle-values', 'probability.draw-together', 'series.telescoping',
        'log.equation-advanced+trig.equation-substitution', 'complex.polar-roots',
        'derivative.rules+calculus.derivative-definition',
        'calculus.extrema-basics+calculus.definite-integral-properties', 'trig.equation-substitution',
        'counting.addition-cases+counting.combination', 'probability.complement', 'finance.compound',
        'sequence.arithmetic-word', 'parabola.from-features', 'probability.classical+counting.addition-cases',
        'probability.independent-trials', 'complex.polar-roots', 'log.mixed-bases+series.infinite-geometric',
        'vector.cross-product+vector.dot-angle', 'probability.union', 'probability.draw-together',
    ),
    'พ.ศ. 2569': (
        'set.basics+entrance.units-digit-power', 'sequence.arithmetic+sequence.geometric', 'matrix.arithmetic',
        'vector.cross-product+vector.dot-angle', 'poly.division-algorithm', 'log.basics+radical.denest',
        'probability.independent-trials', 'circle.basics+line.distance-midpoint', 'trig.identity-reduce',
        'function.domain-range', 'calculus.area-between+calculus.tangent-conditions',
        'calculus.derivative-definition', 'vector.points', 'random.normal-table', 'stats.central',
        'matrix.det-properties', 'logic.evaluate-compound+logic.quantifier-real',
        'conic.standard-forms+entrance.divisor-count-formula', 'stats.data-from-conditions', 'stats.transform-sums',
        'poly.rational-roots+entrance.divisor-count-formula+trig.equation-count', 'complex.polar-roots',
        'calculus.related-rates', 'stats.transform-sums+stats.spread', 'random.expected-value',
    ),
}

if __name__ == '__main__':
    assert [len(v) for v in OWN.values()] == [25, 25, 25]
    apply([('math.' + uid, f'ASMOPSS คณิตศาสตร์ ม.6 ({year}/{n})') for year, units in OWN.items()
           for n, joined in enumerate(units, 1) for uid in joined.split('+')], {}, {}, {})
