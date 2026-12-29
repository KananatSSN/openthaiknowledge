"""Knowledge claims for the old Entrance mathematics papers (re-runnable, idempotent).

``mathematics/level/secondary-6/{15359,15374}-Entrance-2548-{1,2}.pdf`` (มี.ค. 2548) and
``{15360,15375}-Entrance-2547-{1,2}.pdf`` (ต.ค. 2547), 35 questions each, and ``{15361,15376}-Entrance-2547-{1,2}.pdf``
(มี.ค. 2547), ``{15362,15377}-Entrance-2546-{1,2}.pdf`` (ต.ค. 2546), ``{15363,15378}-Entrance-2546-{1,2}.pdf``
(มี.ค. 2546) and ``{15364,15379}-Entrance-2545-{1,2}.pdf`` (ต.ค. 2545), 36 questions each: คณิตศาสตร์ 1 (รหัส 04) and
คณิตศาสตร์ 2 (รหัส 09). Every question is claimed by its exam tag, ``Entrance คณิตศาสตร์ 1 (<sitting>/n)``. The second
part is numbered from 1 again in print; the transcripts and the tags count on, 11–35 or 9–36.

Three new units: the standard score (its sets were in the registry already), and the median of a grouped table and the
coefficient of range, each with one new set. Four more for the 2546–2547 papers: quartile deviation, simple price index
and real income, each with one new set, and mean deviation, whose set was in the registry already.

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
}, {
    'id': 'math.stats.quartile-deviation', 'kind': 'procedure',
    'title': 'ส่วนเบี่ยงเบนควอร์ไทล์และสัมประสิทธิ์ของส่วนเบี่ยงเบนควอร์ไทล์',
    'statement': 'ส่วนเบี่ยงเบนควอร์ไทล์ = (Q₃ − Q₁)/2; สัมประสิทธิ์ของส่วนเบี่ยงเบนควอร์ไทล์ = (Q₃ − Q₁)/(Q₃ + Q₁); '
                 'ข้อมูลเป็นอันตรภาคชั้นใช้ Qᵣ = L + w((rn/4 − F)/f)',
    'steps': ['หา Q₁ และ Q₃ จากตำแหน่ง r(n + 1)/4 หรือจากความถี่สะสม rn/4 ของตาราง', 'แทนในสูตร'],
    'sources': [], 'covered_by': ['math.quartile_deviation_m6'],
}, {
    'id': 'math.stats.mean-deviation', 'kind': 'procedure',
    'title': 'ส่วนเบี่ยงเบนเฉลี่ยและสัมประสิทธิ์ของส่วนเบี่ยงเบนเฉลี่ย',
    'statement': 'ส่วนเบี่ยงเบนเฉลี่ย = Σ|x − x̄|/n; สัมประสิทธิ์ของส่วนเบี่ยงเบนเฉลี่ย = ส่วนเบี่ยงเบนเฉลี่ย/x̄',
    'steps': ['หาค่าเฉลี่ย', 'เฉลี่ยระยะห่างจากค่าเฉลี่ยโดยไม่คิดเครื่องหมาย', 'ถ้าถามสัมประสิทธิ์ให้หารด้วยค่าเฉลี่ย'],
    'sources': [], 'covered_by': ['math.mean_absolute_deviation_m6'],
}], 'finance-everyday': [{
    'id': 'math.stats.simple-price-index', 'kind': 'procedure',
    'title': 'ดัชนีราคาอย่างง่าย',
    'statement': 'แบบใช้ราคารวม = 100·Σpₙ/Σp₀; แบบใช้ค่าเฉลี่ยราคาสัมพัทธ์ = (100/k)·Σ(pₙ/p₀) เมื่อ k คือจำนวนชนิดของสินค้า',
    'steps': ['ดูว่าโจทย์ใช้แบบราคารวมหรือแบบราคาสัมพัทธ์ และปีใดเป็นปีฐาน', 'ตั้งสมการจากดัชนีที่ให้มาเพื่อหาราคาที่ไม่ทราบ',
              'คำนวณดัชนีที่ถาม'],
    'sources': [], 'covered_by': ['math.simple_price_index_m6'], 'new_topic': True,
}, {
    'id': 'math.stats.real-income', 'kind': 'procedure',
    'title': 'รายได้ที่แท้จริงกับดัชนีราคาผู้บริโภค',
    'statement': 'รายได้ที่แท้จริง = รายได้เป็นตัวเงิน × 100/ดัชนีราคาผู้บริโภค; ค่าครองชีพสูงขึ้น r% ทำให้ดัชนีคูณด้วย (100 + r)/100',
    'steps': ['หาดัชนีราคาผู้บริโภคของปีที่ถาม', 'แทนในสูตรเพื่อหารายได้ที่แท้จริงหรือรายได้เป็นตัวเงิน'],
    'sources': [], 'covered_by': ['math.real_income_m6'], 'new_topic': True,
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
    (1, 'มี.ค. 2547'): (
        'function.composition-inverse+function.domain-range', 'trig.inverse-compose',
        'parabola.from-features+line.slope-equation', 'log.equation-advanced', 'matrix.adjugate',
        'vector.dot-angle',
        'calculus.accumulation', 'stats.regression-line', 'set.three-set-formula', 'abs.inequality',
        'poly.remainder-theorem', 'logic.deduce-values',
        'logic.tautology+logic.quantifier-real', 'function.domain-range', 'function.composition-inverse',
        'function.composition-inverse', 'trig.sine-rule', 'conic.general-form+line.distance-midpoint',
        'log.inequality', 'matrix.det-properties', 'line.linear-programming', 'vector.points',
        'complex.polar-roots', 'complex.arithmetic',
        'series.sequence-limit', 'calculus.limits-continuity+derivative.composite', 'calculus.extrema-basics',
        'derivative.composite+calculus.extrema-basics', 'calculus.accumulation', 'counting.multiplication',
        'probability.random-arrangement', 'probability.classical', 'stats.spread+stats.standard-score',
        'stats.mean-deviation+stats.position', 'random.normal-table', 'stats.simple-price-index',
    ),
    (2, 'มี.ค. 2547'): (
        'abs.inequality', 'function.composition-inverse', 'conic.focal-definition', 'matrix.det-properties',
        'derivative.rules', 'calculus.accumulation',
        'probability.union', 'stats.coefficient-of-range', 'set.basics', 'set.basics+set.two-set-word',
        'poly.unknown-coefficients', 'radical.equations+real.intervals-inequalities',
        'logic.deduce-values', 'logic.equivalence', 'logic.quantifier-finite', 'function.domain-range',
        'function.domain-range', 'function.composition-inverse',
        'function.composition-inverse', 'trig.unit-circle-values', 'trig.unit-circle-values', 'line.point-distance',
        'conic.standard-forms+circle.basics', 'log.basics',
        'expeq.advanced', 'matrix.det-properties', 'calculus.limits-continuity',
        'calculus.tangent-conditions+calculus.extrema-basics', 'calculus.accumulation+calculus.extrema-basics',
        'counting.addition-cases',
        'counting.permutation', 'probability.union', 'stats.quartile-deviation',
        'stats.mean-deviation+stats.spread', 'stats.standard-score', 'stats.simple-price-index',
    ),
    (1, 'ต.ค. 2546'): (
        'set.two-set-word+counting.combination', 'function.composition-inverse', 'poly.remainder-theorem',
        'trig.inverse-compose', 'vector.dot-angle', 'calculus.tangent-conditions+calculus.extrema-basics',
        'stats.regression-line', 'counting.multiplication', 'real.remainders+real.intervals-inequalities',
        'logic.argument-validity', 'logic.quantifier-real+log.inequality', 'function.composition-inverse',
        'function.piecewise+function.composition-inverse', 'function.domain-range', 'conic.general-form',
        'conic.standard-forms+circle.tangency', 'trig.identity-reduce', 'expeq.advanced',
        'log.inequality', 'matrix.det-properties', 'matrix.adjugate', 'line.linear-programming', 'vector.points',
        'complex.arithmetic',
        'complex.modulus-rules', 'calculus.limits-continuity', 'series.infinite-geometric', 'derivative.rules',
        'calculus.parabola-area', 'calculus.accumulation',
        'probability.draw-together', 'probability.random-arrangement',
        'stats.quartile-deviation+stats.grouped-median', 'stats.standard-score', 'random.normal-table+stats.spread',
        'stats.real-income',
    ),
    (2, 'ต.ค. 2546'): (
        'set.basics', 'poly.remainder-theorem', 'function.composition-inverse', 'matrix.det-properties',
        'conic.focal-definition', 'derivative.rules',
        'counting.complement', 'stats.position', 'set.operations', 'radical.equations', 'abs.inequality',
        'logic.deduce-values',
        'logic.equivalence', 'logic.negation+logic.quantifier-real', 'function.domain-range',
        'function.composition-inverse', 'function.composition-inverse', 'trig.unit-circle-values',
        'trig.equation-substitution', 'circle.basics+line.distance-midpoint', 'conic.standard-forms',
        'expeq.advanced+log.basics', 'logic.quantifier-real', 'matrix.det-properties',
        'calculus.limits-continuity', 'calculus.extrema-basics', 'calculus.accumulation+calculus.extrema-basics',
        'derivative.composite', 'counting.adjacency', 'probability.draw-together',
        'set.three-set-formula+probability.classical', 'stats.quartile-deviation', 'stats.grouped-median',
        'stats.standard-score', 'stats.spread', 'stats.real-income',
    ),
    (1, 'มี.ค. 2546'): (
        'abs.inequality+set.operations', 'trig.sine-rule+trig.sum-double-formulas',
        'log.equation-advanced+sequence.arithmetic', 'matrix.det-properties+matrix.arithmetic',
        'line.linear-programming', 'vector.dot-angle', 'probability.draw-together',
        'stats.quartile-deviation+stats.grouped-median', 'counting.addition-cases', 'logic.deduce-values',
        'logic.argument-validity', 'set.extremal', 'abs.integer-solutions', 'function.composition-inverse',
        'function.composition-inverse', 'function.domain-range', 'trig.inverse-compose', 'conic.focal-definition',
        'line.distance-midpoint+line.slope-equation', 'log.inequality+expeq.advanced', 'matrix.adjugate',
        'line.point-distance', 'complex.polar-roots', 'complex.conjugate-root', 'calculus.limits-continuity',
        'calculus.limits-continuity', 'calculus.accumulation+calculus.extrema-basics', 'calculus.optimization',
        'calculus.accumulation', 'calculus.parabola-area', 'counting.combination', 'probability.random-arrangement',
        'stats.regression-line', 'stats.standard-score+stats.spread', 'random.normal-table',
        'stats.simple-price-index',
    ),
    (2, 'มี.ค. 2546'): (
        'real.intervals-inequalities', 'function.composition-inverse', 'log.equation-advanced',
        'matrix.det-properties', 'calculus.limits-continuity', 'calculus.tangent-conditions+derivative.rules',
        'probability.random-arrangement', 'stats.quartile-deviation', 'set.operations', 'set.three-set-formula',
        'abs.inequality+radical.equations', 'poly.unknown-coefficients', 'logic.deduce-values', 'logic.equivalence',
        'logic.quantifier-real', 'function.domain-range', 'function.composition-inverse',
        'function.composition-inverse', 'trig.unit-circle-values', 'trig.equation-substitution',
        'circle.basics+line.distance-midpoint', 'circle.basics+line.slope-equation', 'conic.focal-definition',
        'expeq.advanced+log.equation-advanced', 'log.basics', 'matrix.det-properties',
        'calculus.cubic-critical-points', 'derivative.rules', 'calculus.accumulation', 'counting.addition-cases',
        'counting.permutation', 'probability.solve-for-count', 'stats.central', 'stats.spread',
        'stats.standard-score', 'stats.real-income',
    ),
    (1, 'ต.ค. 2545'): (
        'function.domain-range', 'trig.inverse-compose', 'log.equation-advanced', 'matrix.det-properties',
        'calculus.accumulation', 'counting.multiplication', 'stats.coefficient-of-range+stats.mean-deviation',
        'stats.simple-price-index', 'set.basics', 'abs.inequality', 'poly.remainder-theorem+real.remainders',
        'logic.tautology+logic.negation', 'logic.quantifier-real', 'function.is-function', 'function.piecewise',
        'function.monotonic', 'trig.right-triangle-ratios', 'conic.standard-forms',
        'circle.tangency+line.point-distance', 'log.inequality+expeq.advanced', 'matrix.adjugate',
        'line.linear-programming', 'vector.dot-angle', 'vector.identities', 'complex.modulus-rules',
        'complex.polar-roots', 'log.equation-advanced+sequence.arithmetic', 'calculus.limits-continuity',
        'poly.unknown-coefficients', 'derivative.composite', 'calculus.accumulation+calculus.tangent-conditions',
        'probability.solve-for-count', 'set.three-set-formula+probability.classical',
        'stats.regression-line+stats.transform-sums', 'random.normal-table', 'stats.standard-score+stats.spread',
    ),
    (2, 'ต.ค. 2545'): (
        'set.two-set-word', 'function.composition-inverse', 'trig.equation-substitution', 'conic.standard-forms',
        'matrix.det-properties', 'derivative.rules', 'counting.combination', 'stats.spread', 'set.basics',
        'real.remainders', 'abs.inequality', 'real.intervals-inequalities+poly.unknown-coefficients',
        'logic.deduce-values', 'logic.equivalence', 'logic.quantifier-real', 'function.domain-range',
        'function.relation-pairs+function.is-function', 'function.composition-inverse', 'trig.unit-circle-values',
        'conic.focal-definition', 'circle.basics+conic.standard-forms', 'radical.equations+radical.simplify',
        'log.equation-advanced', 'log.equation-advanced', 'matrix.det-properties', 'calculus.limits-continuity',
        'calculus.extrema-basics', 'calculus.accumulation+derivative.rules',
        'calculus.accumulation+function.composition-inverse', 'counting.permutation',
        'probability.independent-trials', 'probability.random-route', 'entrance.mean-correction',
        'stats.quartile-deviation', 'stats.standard-score+stats.spread', 'stats.simple-price-index',
    ),
}

if __name__ == '__main__':
    assert [len(v) for v in OWN.values()] == [35] * 4 + [36] * 8
    apply([('math.' + uid, f'Entrance คณิตศาสตร์ {paper} ({sitting}/{n})') for (paper, sitting), units in OWN.items()
           for n, joined in enumerate(units, 1) for uid in joined.split('+')], {}, NEW_UNITS, {})
