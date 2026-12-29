"""Knowledge claims for the government-scholarship ม.ปลาย mathematics papers (re-runnable, idempotent).

``mathematics/level/secondary-6/``: ``30662-6-2568.pdf`` and ``29093-2569-.6-20-2568.pdf``, five questions of three parts
each, numbered 1–15 (1.1 = 1, …, 5.3 = 15). Every part is claimed by its exam tag,
``ทุนรัฐบาล คณิตศาสตร์ ม.ปลาย (พ.ศ. 25yy/n)``; no new units.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_scholarship_m6.py``
"""
from sheet_digestion_pat1_wave1 import apply

# year -> the unit(s) of each part, without ``math.``
OWN = {
    'พ.ศ. 2568': (
        'set.operations+counting.addition-cases', 'logic.deduce-values', 'entrance.factor-theorem-conditions',
        'log.basics+function.composition-inverse', 'log.equation-advanced+expeq.advanced',
        'entrance.coordinate-region-area+conic.standard-forms', 'trig.product-sum+trig.equation-count',
        'vector.dot-angle', 'matrix.power-cycle+matrix.matrix-equation', 'complex.modulus-rules',
        'series.infinite-geometric', 'calculus.extrema-basics', 'probability.draw-together',
        'stats.position+stats.data-from-conditions', 'random.normal-table+stats.standard-score',
    ),
    'พ.ศ. 2569': (
        'logic.deduce-values', 'abs.inequality+function.composition-inverse', 'counting.combination',
        'function.composition-inverse', 'log.equation-advanced', 'conic.standard-forms', 'trig.inverse-compose',
        'matrix.matrix-equation', 'vector.cross-product+vector.triple-product', 'calculus.extrema-basics',
        'complex.polar-roots', 'series.infinite-geometric', 'probability.digit-numbers+counting.addition-cases',
        'probability.independent-trials', 'random.normal-table',
    ),
}

if __name__ == '__main__':
    assert [len(v) for v in OWN.values()] == [15, 15]
    apply([('math.' + uid, f'ทุนรัฐบาล คณิตศาสตร์ ม.ปลาย ({year}/{n})') for year, units in OWN.items()
           for n, joined in enumerate(units, 1) for uid in joined.split('+')], {}, {}, {})
