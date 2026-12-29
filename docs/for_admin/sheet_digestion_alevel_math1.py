"""Knowledge claims for the A-Level คณิตศาสตร์ประยุกต์ 1 papers, 2566–2569 (re-runnable, idempotent).

The OneClickMath re-typesets ``mathematics/level/secondary-6/{19982,19983,19984,19985}-*-PDF-30.pdf``.
Every question is claimed by its exam tag, ``A-Level คณิตศาสตร์ประยุกต์ 1 (<sitting>/n)``.

59 of the 60 questions of 2566 and 2567 also stand in the Rathcenter chapter worksheets
(``A-level 1 (มี.ค. 256x/n)``) and go to the units that claim those; ``OWN`` maps 2566 item 2
and the papers of 2568 and 2569. The machinery is that of the วิชาสามัญ wave 3.
"""
import json

import sheet_digestion_wichasaman_wave3 as base

SITTINGS = ['มี.ค. 2566', 'มี.ค. 2567', 'มี.ค. 2568', 'มี.ค. 2569']


def tag(k, sitting, n):
    return f'A-Level คณิตศาสตร์ประยุกต์ {k} ({sitting}/{n})'


def twin(k, sitting, n):
    return f'A-level {k} ({sitting}/{n})'


SINE_RULE = {
    'id': 'math.trig.sine-rule', 'kind': 'formula', 'title': 'กฎของไซน์',
    'statement': 'a/sin A = b/sin B = c/sin C = 2R เมื่อ R เป็นรัศมีของวงกลมล้อมรอบรูปสามเหลี่ยม '
                 'ดังนั้นอัตราส่วนของด้าน a : b : c เท่ากับ sin A : sin B : sin C; ใช้หาด้านหรือมุมเมื่อรู้ด้านหนึ่งกับมุมตรงข้าม '
                 'และเมื่อหามุมจากค่า sin ต้องตรวจทั้งมุมแหลมและมุมป้าน',
    'variables': [{'name': 'a, b, c', 'meaning': 'ความยาวด้านตรงข้ามมุม A, B, C'},
                  {'name': 'R', 'meaning': 'รัศมีของวงกลมล้อมรอบ'}],
    'sources': [],
    'covered_by': ['math.sine_rule_side_m5', 'math.sine_rule_angle_m5', 'math.sine_rule_circumradius_m5',
                   'math.sine_rule_area_from_angles_m5', 'math.sine_rule_ambiguous_case_m5'],
}

base.PAPERS = [('1', s) for s in SITTINGS]
base.tag, base.twin = tag, twin
base.COVER = {}
base.NEW_UNITS = {
    'logic': [
        dict(id='math.logic.argument-validity', kind='procedure', title='การอ้างเหตุผลที่สมเหตุสมผล',
             statement='การอ้างเหตุผลที่มีเหตุ P₁, P₂, …, Pₙ และผล C สมเหตุสมผลเมื่อ (P₁ ∧ P₂ ∧ … ∧ Pₙ) → C เป็นสัจนิรันดร์ '
                       'คือไม่มีกรณีที่เหตุทุกข้อเป็นจริงแต่ผลเป็นเท็จ',
             steps=['สมมติให้ผลเป็นเท็จ แล้วหาค่าความจริงของประพจน์ย่อย',
                    'ตรวจว่าเหตุทุกข้อเป็นจริงพร้อมกันในกรณีนั้นได้หรือไม่',
                    'ถ้าได้ การอ้างเหตุผลไม่สมเหตุสมผล ถ้าเกิดข้อขัดแย้งทุกกรณี การอ้างเหตุผลสมเหตุสมผล'],
             sources=[], covered_by=['math.valid_argument']),
    ],
}

UNITS = {
    'มี.ค. 2568': '''
set.basics logic.tautology poly.remainder-theorem quadratic.max-min log.basics
function.domain-range trig.identity-reduce matrix.row-operations matrix.det-properties sequence.patterns
abs.inequality finance.compound line.point-distance conic.focal-definition vector.dot-angle
vector.points counting.permutation probability.independent-trials stats.data-from-conditions probability.digit-numbers
random.binomial random.normal-table calculus.definite-integral-properties calculus.limits-continuity calculus.tangent-conditions
trig.cosine-rule complex.modulus-rules series.infinite-geometric set.three-set-formula counting.complement''',
    'มี.ค. 2569': '''
quad.word-problems set.region-algebra logic.argument-validity function.domain-range function.transformations
quadratic.max-min expeq.advanced log.inequality trig.reduction trig.sine-rule
matrix.det-properties complex.modulus-rules complex.polar-roots series.infinite-geometric circle.tangency
conic.general-form conic.standard-forms vector.identities counting.addition-cases probability.ordered-pairs
random.binomial random.normal-table stats.central calculus.limits-continuity calculus.accumulation
vector.dot-angle sequence.arithmetic counting.complement stats.data-from-conditions derivative.rules''',
}
base.OWN = {('1', 'มี.ค. 2566', 2): 'math.abs.inequality'}
for _sitting, _block in UNITS.items():
    _names = _block.split()
    assert len(_names) == 30, _sitting
    base.OWN |= {('1', _sitting, n): f'math.{name}' for n, name in enumerate(_names, 1)}

if __name__ == '__main__':
    path = base.KNOW / 'law-of-sines.json'
    if not path.exists():
        data = {'subject': 'คณิตศาสตร์', 'topic': 'กฎของไซน์', 'level': 'ม.5', 'units': [SINE_RULE]}
        path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n')
    base.main()
