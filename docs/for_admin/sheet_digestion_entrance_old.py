"""Knowledge claims for the old Entrance mathematics papers (re-runnable, idempotent).

``mathematics/level/secondary-6/{15359,15374}-Entrance-2548-{1,2}.pdf`` (มี.ค. 2548) and
``{15360,15375}-Entrance-2547-{1,2}.pdf`` (ต.ค. 2547), 35 questions each: คณิตศาสตร์ 1 (รหัส 04) and
คณิตศาสตร์ 2 (รหัส 09). Every question is claimed by its exam tag, ``Entrance คณิตศาสตร์ 1 (<sitting>/n)``. The second
part is numbered 1–25 again in print; the transcripts and the tags count on, 11–35.

Three new units: the standard score (its sets were in the registry already), and the median of a grouped table and the
coefficient of range, each with one new set.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_entrance_old.py``
"""
from sheet_digestion_pat1_wave1 import apply

NEW_UNITS = {'stats-position': [{
    'id': 'math.stats.standard-score', 'kind': 'procedure',
    'title': 'ค่ามาตรฐาน (z) กับค่าเฉลี่ยและส่วนเบี่ยงเบนมาตรฐาน',
    'statement': 'z = (x − x̄)/s บอกว่า x อยู่ห่างจากค่าเฉลี่ยกี่เท่าของส่วนเบี่ยงเบนมาตรฐาน; รู้สามค่าใน z, x, x̄, s หาค่าที่สี่ได้; '
                 'ผลรวมของค่ามาตรฐานของข้อมูลทั้งชุดเป็น 0 ค่าเฉลี่ยเป็น 0 และส่วนเบี่ยงเบนมาตรฐานเป็น 1',
    'steps': ['แทนค่าที่รู้ใน z = (x − x̄)/s', 'แก้สมการหาค่าที่เหลือ', 'ถ้าให้ผลรวมของค่ามาตรฐานบางส่วน ใช้ผลรวมทั้งชุดเป็น 0'],
    'sources': [],
    'covered_by': ['math.z_score', 'math.z_score_from_value', 'math.z_score_compare', 'math.z_score_word_m6',
                   'math.mean_from_z_m6', 'math.sd_from_z_m6', 'math.z_properties_m6'],
}], 'stats-central': [{
    'id': 'math.stats.grouped-median', 'kind': 'procedure',
    'title': 'มัธยฐานของข้อมูลที่แจกแจงเป็นอันตรภาคชั้น',
    'statement': 'มัธยฐาน = L + w((n/2 − F)/f) เมื่อ L คือขอบล่างของชั้นที่ความถี่สะสมถึง n/2, w คือความกว้างของชั้น, '
                 'F คือความถี่สะสมก่อนชั้นนั้น และ f คือความถี่ของชั้นนั้น',
    'steps': ['หาความถี่ที่หายไปและความถี่สะสม', 'เลือกชั้นที่ความถี่สะสมถึง n/2 เป็นชั้นแรก', 'แทนค่าในสูตรโดยใช้ขอบล่างของชั้น'],
    'sources': [], 'covered_by': ['math.median_grouped_table_m6'],
}], 'stats-spread': [{
    'id': 'math.stats.coefficient-of-range', 'kind': 'procedure',
    'title': 'สัมประสิทธิ์ของพิสัย',
    'statement': 'สัมประสิทธิ์ของพิสัย = (ค่าสูงสุด − ค่าต่ำสุด)/(ค่าสูงสุด + ค่าต่ำสุด); รู้ผลบวกของสองค่านี้กับสัมประสิทธิ์ก็หาพิสัยได้',
    'steps': ['หาค่าสูงสุดและค่าต่ำสุด หรือผลบวกของสองค่านี้', 'แทนในสูตรแล้วแก้หาค่าที่ถาม'],
    'sources': [], 'covered_by': ['math.coefficient_of_range_m6'],
}]}

# (paper, sitting) -> the unit of each item, without the 'math.' prefix ('+' joins two units)
OWN = {
    (1, 'มี.ค. 2548'): (
        'counting.binomial-theorem', 'expeq.advanced', 'sequence.arithmetic-word', 'counting.multiplication', 'vector.dot-angle',
        'conic.focal-definition', 'stats.transform-sums', 'conic.standard-forms+line.slope-equation',
        'entrance.remainder-conditions', 'complex.modulus-rules',
        'line.slope-equation+line.point-distance', 'set.identities', 'calculus.accumulation', 'poly.rational-roots',
        'derivative.rules',
        'trig.sum-double-formulas', 'trig.inverse-compose', 'complex.polynomial-solve+complex.polar-roots',
        'line.linear-programming', 'log.inequality',
        'matrix.matrix-equation', 'matrix.row-operations', 'function.composition-inverse', 'logic.deduce-values',
        'logic.quantifier-real+logic.negation',
        'calculus.limits-continuity', 'series.sequence-limit', 'calculus.accumulation', 'circle.basics', 'real.remainders',
        'counting.addition-cases', 'probability.digit-numbers', 'probability.draw-together', 'random.normal-table',
        'stats.presentation+stats.position',
    ),
    (2, 'มี.ค. 2548'): (
        'set.basics', 'function.composition-inverse', 'line.point-distance', 'matrix.det-properties', 'stats.standard-score',
        'circle.basics+line.slope-equation', 'calculus.extrema-basics', 'real.intervals-inequalities', 'expeq.advanced',
        'counting.combination',
        'set.two-set-word', 'function.relation-pairs', 'function.domain-range', 'abs.inequality', 'logic.quantifier-real',
        'logic.deduce-values+logic.quantifier-real', 'trig.equation-count', 'trig.equation-substitution', 'trig.sine-rule',
        'conic.standard-forms+circle.basics',
        'conic.standard-forms', 'expeq.advanced', 'log.inequality', 'matrix.det-properties', 'matrix.matrix-equation',
        'calculus.limits-continuity', 'derivative.rules', 'calculus.accumulation', 'calculus.cubic-critical-points',
        'counting.permutation',
        'probability.independent-trials', 'stats.transform-sums', 'stats.central', 'stats.position', 'stats.standard-score',
    ),
    (1, 'ต.ค. 2547'): (
        'log.equation-advanced', 'trig.sine-rule+trig.sum-double-formulas', 'conic.focal-definition', 'matrix.row-operations',
        'line.linear-programming',
        'entrance.gcd-with-remainders', 'counting.complement', 'counting.binomial-theorem', 'complex.modulus-rules',
        'counting.combination',
        'real.gcd-lcm-product', 'poly.remainder-theorem+complex.conjugate-root', 'vector.basics+trig.cosine-rule',
        'conic.focal-definition+trig.cosine-rule', 'derivative.composite',
        'function.composition-inverse', 'logic.deduce-values+logic.negation', 'logic.quantifier-real',
        'calculus.tangent-conditions', 'ineq.integer-count',
        'poly.unknown-coefficients+derivative.rules', 'calculus.limits-continuity', 'expeq.advanced',
        'trig.sum-double-formulas', 'series.infinite-geometric',
        'matrix.adjugate', 'calculus.accumulation', 'stats.grouped-median', 'stats.transform-sums',
        'stats.regression-line',
        'probability.union', 'probability.classical', 'complex.polar-roots', 'calculus.definite-integral-properties',
        'vector.basics',
    ),
    (2, 'ต.ค. 2547'): (
        'set.basics', 'trig.unit-circle-values', 'calculus.accumulation', 'calculus.accumulation', 'stats.coefficient-of-range',
        'stats.transform-sums+stats.spread', 'function.composition-inverse', 'matrix.det-properties', 'log.inequality',
        'counting.multiplication',
        'function.domain-range', 'function.relation-pairs', 'set.basics', 'real.intervals-inequalities+abs.inequality',
        'logic.deduce-values',
        'stats.transform-sums', 'conic.standard-forms', 'calculus.limits-continuity', 'matrix.det-properties',
        'counting.multiplication',
        'log.basics', 'log.inequality', 'expeq.advanced', 'line.distance-midpoint', 'calculus.tangent-conditions',
        'line.point-distance', 'probability.random-arrangement', 'matrix.det-properties', 'real.intervals-inequalities',
        'function.composition-inverse',
        'conic.standard-forms', 'derivative.composite', 'probability.draw-together', 'entrance.mean-correction',
        'stats.standard-score',
    ),
}

if __name__ == '__main__':
    assert [len(v) for v in OWN.values()] == [35, 35, 35, 35]
    apply([('math.' + uid, f'Entrance คณิตศาสตร์ {paper} ({sitting}/{n})') for (paper, sitting), units in OWN.items()
           for n, joined in enumerate(units, 1) for uid in joined.split('+')], {}, NEW_UNITS, {})
