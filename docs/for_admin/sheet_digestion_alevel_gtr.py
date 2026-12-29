"""Knowledge claims for the A-Level Math 1 paper at the back of a GTRmath collection (re-runnable, idempotent).

``mathematics/level/secondary-6/23548-…-GTRmath.pdf``, pages 186–205: 30 items, claimed by their exam tag
``A-Level คณิตศาสตร์ประยุกต์ 1 (ชุดท้ายเล่ม GTRmath/n)``; no new units. The rest of the file repeats digested sittings.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_alevel_gtr.py``
"""
from sheet_digestion_pat1_wave1 import apply

# the unit(s) of items 1–30, without ``math.``
OWN = (
    'set.extremal', 'logic.tautology+logic.quantifier-real', 'logic.deduce-values',
    'set.operations+abs.piecewise-equation', 'linear.word-inequality', 'function.composition-inverse',
    'log.inequality+log.equation-advanced', 'trig.cosine-rule', 'series.infinite-geometric+trig.inverse-compose',
    'complex.polar-roots', 'complex.conjugate-root', 'matrix.det-properties', 'sequence.geometric',
    'finance.compound', 'conic.focal-definition', 'vector.basics', 'vector.dot-angle', 'stats.presentation',
    'stats.position', 'stats.standard-score', 'probability.independent-trials', 'counting.permutation',
    'probability.random-arrangement', 'derivative.rules', 'calculus.accumulation', 'function.exponential-models',
    'series.sigma', 'conic.standard-forms', 'counting.multiplication', 'calculus.limits-continuity',
)

if __name__ == '__main__':
    assert len(OWN) == 30
    apply([('math.' + uid, f'A-Level คณิตศาสตร์ประยุกต์ 1 (ชุดท้ายเล่ม GTRmath/{n})') for n, joined in enumerate(OWN, 1)
           for uid in joined.split('+')], {}, {}, {})
