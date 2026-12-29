"""Knowledge claims for the A-Level คณิตศาสตร์ประยุกต์ 2 papers, 2566–2569 (re-runnable, idempotent).

``mathematics/level/secondary-6/{19992,19993,19994}-*-PDF-30.pdf`` (OneClickMath) and
``23413-A-Level-2-2569-1.pdf`` (the TCAS paper). Every question is claimed by its exam tag,
``A-Level คณิตศาสตร์ประยุกต์ 2 (<sitting>/n)``.

54 of the 60 questions of 2566 and 2567 also stand in the Rathcenter chapter worksheets
(``A-level 2 (มี.ค. 256x/n)``) and go to the units that claim those; ``OWN`` maps the other six
and the papers of 2568 and 2569. The machinery is that of the วิชาสามัญ wave 3.
"""
import sheet_digestion_wichasaman_wave3 as base

SITTINGS = ['มี.ค. 2566', 'มี.ค. 2567', 'มี.ค. 2568', 'มี.ค. 2569']


def tag(k, sitting, n):
    return f'A-Level คณิตศาสตร์ประยุกต์ {k} ({sitting}/{n})'


def twin(k, sitting, n):
    return f'A-level {k} ({sitting}/{n})'


base.PAPERS = [('2', s) for s in SITTINGS]
base.tag, base.twin = tag, twin
base.COVER = {}
base.NEW_UNITS = {
    'stats-presentation': [
        dict(id='math.stats.population-inference', kind='concept',
             title='ประชากร ตัวอย่าง และสถิติเชิงพรรณนา–เชิงอนุมาน',
             statement='ประชากรคือกลุ่มทั้งหมดที่สนใจศึกษา ตัวอย่างคือส่วนของประชากรที่เก็บข้อมูลจริง; พารามิเตอร์คือค่าที่คำนวณจากข้อมูล'
                       'ทั้งหมดของประชากร ค่าสถิติคือค่าที่คำนวณจากตัวอย่าง; สถิติเชิงพรรณนาสรุปลักษณะของข้อมูลที่มีอยู่ เช่น ค่าเฉลี่ย '
                       'ค่าต่ำสุด ค่าสูงสุด ตาราง และแผนภาพ ทั้งข้อมูลเชิงปริมาณและเชิงคุณภาพ ส่วนสถิติเชิงอนุมานใช้ข้อมูลของตัวอย่าง'
                       'สรุปหรือประมาณสิ่งที่เกี่ยวกับประชากร',
             steps=[], sources=[],
             covered_by=['math.population_or_sample_m6', 'math.descriptive_or_inferential_m6']),
    ],
}

UNITS = {
    'มี.ค. 2568': '''
set.two-set-word set.compound-expressions logic.deduce-values logic.tautology power.laws
power.rational-evaluate quad.roots-coefficients function.piecewise function.piecewise sequence.geometric
sequence.arithmetic finance.compound finance.compounding-periods stats.central counting.combination
counting.coloring probability.draw-together counting.addition-cases counting.combination probability.draw-together
stats.central stats.presentation stats.position stats.presentation stats.position
sequence.geometric function.composition-inverse stats.central counting.permutation stats.spread''',
    'มี.ค. 2569': '''
set.operations set.identities logic.connectives logic.verbal-deduction logic.verbal-deduction
power.laws power.rational-evaluate function.domain-range function.linear-models quadratic.max-min
sequence.geometric sequence.geometric-word finance.compound finance.compound stats.position
stats.presentation stats.presentation stats.data-types stats.presentation probability.table
stats.data-from-conditions stats.spread counting.addition-cases probability.ordered-pairs probability.independent-trials
function.exponential-models sequence.geometric stats.position counting.complement probability.draw-together''',
}
base.OWN = {
    ('2', 'มี.ค. 2566', 6): 'math.set.basics',
    ('2', 'มี.ค. 2566', 17): 'math.stats.data-types',
    ('2', 'มี.ค. 2566', 18): 'math.stats.presentation',
    ('2', 'มี.ค. 2566', 19): 'math.stats.presentation',
    ('2', 'มี.ค. 2567', 18): 'math.stats.population-inference',
    ('2', 'มี.ค. 2567', 21): 'math.stats.population-inference',
}
for _sitting, _block in UNITS.items():
    _names = _block.split()
    assert len(_names) == 30, _sitting
    base.OWN |= {('2', _sitting, n): f'math.{name}' for n, name in enumerate(_names, 1)}

if __name__ == '__main__':
    base.main()
