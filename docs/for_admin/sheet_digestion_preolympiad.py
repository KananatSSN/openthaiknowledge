"""Knowledge claims for the pre-Olympiad camp selection papers (re-runnable, idempotent).

The southern border provinces' selection exams, maths, 2565–2568:
``mathematics/level/upper-secondary/{30891-2565-4,30890-2566-5,30886-2567-6,30894-2568-7}.pdf``.
Every question is claimed by its exam tag, ``สช. พรีโอลิมปิก คณิตศาสตร์ (<year>/n)``.

``MAP`` gives one unit per question, in the order of the paper (no other sheet holds these
questions). ``NEW_FILES`` holds units for skills that had problem sets but no unit, and for
the skills whose sets were written with this wave; ``COVER`` links new sets to an older unit.
The machinery for hand-laid-out files is that of the วิชาสามัญ wave 3.
"""
import json

import sheet_digestion_wichasaman_wave3 as base

KNOW = base.KNOW


def tag(year, n):
    return f'สช. พรีโอลิมปิก คณิตศาสตร์ ({year}/{n})'


# The units that are a way of working; the others state a fact
STEPS = {
    'factorial-prime-power': ['นับพหุคูณของ p ตั้งแต่ 1 ถึง n ด้วย ⌊n/p⌋', 'นับพหุคูณของ p², p³, … ที่ไม่เกิน n ต่อไปจนได้ศูนย์',
                              'รวมทุกจำนวนที่นับได้เป็นเลขชี้กำลัง'],
    'line-intercepts': ['แทน x = 0 หาจุดตัดแกน Y', 'แทน y = 0 หาจุดตัดแกน X', 'ใช้จุดตัดทั้งสองหาความชัน สมการ หรือพื้นที่'],
    'grouping': ['จัดพจน์เป็นกลุ่มและดึงตัวร่วมของแต่ละกลุ่ม', 'ดึงวงเล็บที่เหมือนกันออกมาเป็นตัวร่วม', 'กระจายกลับเพื่อตรวจ'],
    'which-factor': ['แยกตัวประกอบของพหุนามให้ครบ หรือหารากของแต่ละตัวเลือก', 'แทนรากในพหุนาม ถ้าได้ศูนย์แสดงว่าเป็นตัวประกอบ'],
    'triangle-angles': ['ทำเครื่องหมายด้านและมุมที่เท่ากัน', 'ใช้มุมภายนอกหรือผลบวก 180° ตั้งสมการของมุมที่ไม่รู้', 'แก้สมการแล้วตรวจผลบวกมุม'],
    'cylinder-volume': ['หารัศมีและความสูงจากข้อมูลที่ให้', 'แทนในสูตรปริมาตรหรือพื้นที่ผิวข้าง'],
}


def unit(name, title, statement, *keys):
    steps = STEPS.get(name, [])
    return {'id': f'math.preolympiad.{name}', 'kind': 'procedure' if steps else 'concept',
            'title': title, 'statement': statement, 'steps': steps, 'sources': [], 'covered_by': [f'math.{k}' for k in keys]}


NEW_FILES = {
    'preolympiad-integers': ('จำนวนเต็ม', 'ม.1', [
        unit('integer-facts', 'ข้อเท็จจริงเกี่ยวกับจำนวนเต็มและจำนวนนับ',
             'จำนวนนับเริ่มที่ 1 จำนวนเต็มลบที่มากที่สุดคือ −1 ไม่มีจำนวนเต็มที่น้อยที่สุด; ผลบวก ผลต่าง และผลคูณของจำนวนเต็ม'
             'เป็นจำนวนเต็ม แต่ผลหารอาจไม่เป็น; 2 เป็นจำนวนเฉพาะคู่จำนวนเดียว และ 1 ไม่เป็นจำนวนเฉพาะ',
             'integer_properties_m1', 'integer_order_m1'),
        unit('factorial-prime-power', 'กำลังสูงสุดของจำนวนเฉพาะที่หาร n! ลงตัว',
             'เลขชี้กำลังมากที่สุดของจำนวนเฉพาะ p ที่หาร 1 × 2 × … × n ลงตัวคือ ⌊n/p⌋ + ⌊n/p²⌋ + ⌊n/p³⌋ + … '
             'เพราะพหุคูณของ p² ให้ p เพิ่มอีกหนึ่งตัว', 'factorial_prime_power_m1'),
    ]),
    'preolympiad-linear-graphs': ('กราฟความสัมพันธ์เชิงเส้น', 'ม.1', [
        unit('line-intercepts', 'จุดตัดแกนและความชันของเส้นตรง',
             'แทน x = 0 หาจุดตัดแกน Y และ y = 0 หาจุดตัดแกน X; เขียนสมการจากจุดตัด บอกเครื่องหมายของความชัน '
             'และหาพื้นที่สามเหลี่ยมที่เส้นตรงล้อมกับแกน',
             'axis_intercepts_m1', 'intercept_triangle_m1', 'rising_line_m1', 'point_on_axis_m1'),
    ]),
    'preolympiad-numbers': ('จำนวนจริง', 'ม.2', [
        unit('number-classes', 'จำแนกจำนวนเต็ม จำนวนตรรกยะ และจำนวนอตรรกยะ',
             'จำนวนตรรกยะเขียนเป็นเศษส่วนของจำนวนเต็มได้ รวมจำนวนเต็ม ทศนิยมรู้จบ และทศนิยมซ้ำ; รากที่ถอดไม่ลงตัว'
             'และทศนิยมที่ไม่ซ้ำเป็นอตรรกยะ; ผลบวกของอตรรกยะสองจำนวนอาจเป็นตรรกยะ',
             'classify_real_number', 'pick_irrational', 'real_number_facts_m2'),
    ]),
    'preolympiad-factorising': ('การแยกตัวประกอบของพหุนามดีกรีสอง', 'ม.2', [
        unit('special-products', 'ผลคูณที่เป็นรูปแบบ: กำลังสองของผลบวกและผลต่างของกำลังสอง',
             '(a ± b)² = a² ± 2ab + b² และ a² − b² = (a − b)(a + b) ใช้ได้ทั้งกระจาย แยกตัวประกอบ และคิดเลขเร็ว',
             'expand_formula', 'factor_difference_squares_m2', 'factor_perfect_square_m2', 'mental_product_m3'),
        unit('grouping', 'แยกตัวประกอบโดยจัดกลุ่มพจน์',
             'จัดพจน์เป็นกลุ่มที่มีตัวประกอบร่วมเหมือนกัน แล้วดึงวงเล็บที่ซ้ำกันออกมา',
             'factor_grouping_m2', 'factor_four_terms_m2'),
        unit('which-factor', 'ตรวจว่าพหุนามใดเป็นหรือไม่เป็นตัวประกอบ',
             'แยกตัวประกอบให้ครบทุกตัว หรือแทนรากของแต่ละตัวเลือกในพหุนาม แล้วดูว่าได้ศูนย์หรือไม่',
             'which_factor_m3', 'factor_identify_m2', 'factor_cubic_grouping_m3'),
    ]),
    'preolympiad-triangle-angles': ('การให้เหตุผลทางเรขาคณิต', 'ม.2', [
        unit('triangle-angles', 'หามุมจากสามเหลี่ยมหน้าจั่ว มุมภายนอก และผลบวกมุมภายใน',
             'มุมที่ฐานของสามเหลี่ยมหน้าจั่วเท่ากัน มุมภายนอกเท่ากับผลบวกมุมภายในที่ไม่ประชิด '
             'และมุมภายในของสามเหลี่ยมรวมกันได้ 180°',
             'isosceles_triangle_angle_m2', 'exterior_angle_m2', 'triangle_angle_algebra_m2'),
    ]),
    'preolympiad-cylinders': ('พื้นที่ผิวและปริมาตร', 'ม.2', [
        unit('cylinder-volume', 'ปริมาตรและพื้นที่ผิวข้างของทรงกระบอก',
             'ปริมาตร = πr²h พื้นที่ผิวข้าง = 2πrh; ถ้ารู้พื้นที่ผิวข้างกับความสูงให้หารัศมีก่อน',
             'cylinder_volume', 'cylinder_surface_area_m2', 'cylinder_dimension_m2'),
    ]),
    'preolympiad-circles': ('วงกลม', 'ม.3', [
        unit('cyclic-quad-angles', 'มุมตรงข้ามของสี่เหลี่ยมแนบในวงกลมรวมกันได้ 180°',
             'สี่เหลี่ยมที่จุดยอดทั้งสี่อยู่บนวงกลมเดียวกันมีมุมตรงข้ามรวมกันได้ 180° และมุมภายนอกเท่ากับมุมภายในที่อยู่ตรงข้าม',
             'cyclic_quadrilateral', 'circle_angle_picture_m3'),
        unit('tangent-secant', 'เส้นสัมผัสกับเส้นตัดวงกลมจากจุดเดียวกัน',
             'ถ้า PT สัมผัสวงกลมที่ T และเส้นตรงจาก P ตัดวงกลมที่ A และ B แล้ว PT² = PA × PB '
             'เพราะสามเหลี่ยม PTA คล้ายกับสามเหลี่ยม PBT', 'tangent_secant_length_m3'),
    ]),
}

COVER = {'math.entrance.incircle-right-triangle': ['math.incircle_right_triangle_m3']}

# E = entrance, S = secondary3, P = preolympiad; other ids are written after ``math.``
MAP = {
    2565: '''
P.number-classes E.roots-arithmetic P.number-classes P.integer-facts E.gcd-lcm-statements
P.integer-facts real.gcd-lcm-product E.gcd-lcm-statements real.gcd-lcm-product E.gcd-lcm-statements
E.sum-of-squares-zero E.fraction-order-of-operations E.compare-fraction-expressions E.fraction-order-of-operations E.repeating-decimal-fraction
E.ceiling-division-units E.divisor-count-formula E.gcd-lcm-statements E.factor-quadratic-conditions E.gcd-with-remainders
P.number-classes real.rational-expressions E.integer-expression E.roots-arithmetic E.roots-arithmetic
P.integer-facts E.digit-position-sequence E.polynomial-operations E.factor-quadratic-conditions S.quadratic-standard-form
E.polynomial-operations P.special-products P.special-products P.which-factor S.expand-solve-inequality
real.intervals-inequalities S.fraction-both-sides-inequality S.fraction-both-sides-inequality abs.inequality E.exponent-laws-compare
real.order-properties E.exponent-laws-statements E.exponent-laws-m2 power.laws power.rational-evaluate
E.solve-linear-equation E.solve-linear-equation E.solve-linear-equation E.solve-linear-equation E.solve-linear-equation
S.solve-factor-quadratic quad.roots-coefficients E.polynomial-operations quad.discriminant S.solve-factor-quadratic
S.exact-linear-system expeq.same-base expeq.same-base P.special-products E.factor-theorem-conditions
E.polynomial-operations quad.discriminant P.grouping P.special-products real.rational-expressions
E.solve-linear-equation real.rational-expressions real.equations real.rational-expressions real.rational-expressions
real.rational-expressions E.line-through-point S.system-solution-count S.exact-linear-system S.number-story-system
E.solve-linear-equation S.rectangle-perimeter-gap-area E.symmetric-sum-product E.symmetric-sum-product S.circle-triangle-angle-chain''',
    2566: '''
E.decimal-expanded-form E.decimal-expression E.fraction-order-of-operations E.fraction-of-remainder primary5.mixed-weight-remaining-kg
primary6.equivalent-ratio E.tank-volume-fraction primary6.equivalent-ratio E.percent-after-adding E.fraction-change-system
E.exponent-laws-m2 E.exponent-laws-statements E.exponent-laws-compare expeq.same-base power.laws
S.exact-linear-system S.number-story-system primary5.two-coin-types E.pythagoras-figures E.pythagoras-figures
quad.roots-coefficients P.special-products S.cube-identity-substitution E.polynomial-operations P.which-factor
real.equations S.expand-solve-inequality S.expand-solve-inequality real.intervals-inequalities E.solve-linear-equation
E.solve-linear-equation S.irrational-quadratic-roots poly.division-algorithm E.inequality-bounds S.quadratic-geometric-dimension
S.quadratic-geometric-dimension E.integer-bounds-inequalities P.special-products S.solve-factor-quadratic E.count-multiples-either
P.number-classes abs.properties radical.simplify P.number-classes S.number-story-system
E.compare-fraction-expressions E.divisor-count-formula probability.independent-trials probability.union trig.figure-chasing
trig.right-triangle-ratios probability.ordered-pairs real.order-properties trig.right-triangle-ratios trig.right-triangle-ratios
E.trig-ratio-expressions E.two-event-union E.divisor-condition-sum P.special-products P.integer-facts
E.parallel-angle-chase P.triangle-angles E.similar-triangles-ratio E.polygon-diagonals-angle-sum P.cylinder-volume
E.pythagoras-figures E.similar-triangles-ratio E.similar-triangles-ratio E.similar-triangles-ratio S.pyramid-lateral-area
E.shaded-area-circles S.cone-radius-height-volume S.sphere-area-from-volume S.circle-triangle-angle-chain S.semicircle-angle
S.circle-triangle-angle-chain E.incircle-right-triangle P.tangent-secant P.cyclic-quad-angles E.similar-right-triangles-parallel''',
    2567: '''
E.integer-expression real.order-properties P.number-classes P.integer-facts E.factor-quadratic-conditions
E.triple-count-constraint real.field-properties real.field-properties E.distinct-prime-factors E.powers-evaluate
E.gcd-lcm-statements E.exponent-laws-statements power.root-signs E.divisor-count-formula E.exponent-laws-m2
P.number-classes E.gcd-lcm-statements E.gcd-with-remainders E.gcd-lcm-statements real.remainders
real.field-properties P.factorial-prime-power E.compare-fraction-expressions E.repeating-decimal-fraction E.divisor-condition-sum
primary6.other-part primary6.other-part E.solve-linear-equation E.solve-linear-equation S.solve-factor-quadratic
E.polynomial-operations E.polynomial-operations poly.unknown-coefficients real.rational-expressions quadratic.max-min
E.parabola-parameters E.parabola-from-vertex-point S.expand-solve-inequality real.intervals-inequalities P.line-intercepts
S.exact-linear-system E.whole-from-percent E.mean-total-parts S.solve-factor-quadratic S.irrational-quadratic-roots
S.quadratic-geometric-dimension E.symmetric-sum-product primary6.ratio-from-difference quad.discriminant real.rational-expressions
E.polynomial-operations P.which-factor P.grouping S.cube-identity-substitution P.grouping
E.reciprocal-power-identity real.rational-expressions E.symmetric-sum-product S.exact-linear-system S.system-solution-count
S.system-solution-count S.exact-linear-system S.graph-system-solution P.line-intercepts S.past-ratio-age-sum
S.number-story-system primary6.profit-loss-percent E.pythagoras-figures E.pythagoras-figures E.pythagoras-figures
E.pythagoras-figures E.pythagoras-figures E.similar-triangles-ratio E.pythagoras-figures E.pythagoras-figures
E.parallel-angle-chase primary6.circumference-distance E.parallel-angle-chase E.similar-right-triangles-parallel E.similar-triangles-ratio
S.sphere-surface S.cone-radius-height-volume P.cylinder-volume E.similar-triangles-ratio E.similar-triangles-ratio
P.triangle-angles E.congruence-reasoning E.shaded-area-circles E.composite-solid-surface E.prism-pyramid-volume
P.cyclic-quad-angles P.cyclic-quad-angles S.semicircle-angle P.cyclic-quad-angles S.circle-tangent-chord-facts
S.circle-tangent-chord-facts S.circle-tangent-chord-facts P.triangle-angles P.triangle-angles S.central-to-inscribed''',
    2568: '''
E.integer-bounds-inequalities E.distinct-prime-factors E.markup-then-discount E.solve-linear-equation E.polynomial-operations
primary5.whole-from-remaining S.solve-factor-quadratic quad.roots-coefficients quad.discriminant P.special-products
real.equations real.rational-expressions real.rational-expressions poly.unknown-coefficients E.radical-substitution-equation
poly.unknown-coefficients E.line-through-point P.line-intercepts E.parabola-parameters abs.inequality
E.continued-fraction radical.simplify E.rationalize-surds radical.equations E.triple-count-constraint
E.exponent-laws-m2 E.power-remainder-and-expansion-coefficient E.powers-evaluate E.exponent-laws-compare expeq.same-base
real.gcd-lcm-product E.gcd-lcm-statements real.gcd-lcm-product P.integer-facts expeq.same-base
primary5.percent-of-amount primary6.equivalent-ratio E.whole-from-percent primary6.ratio-from-difference set.two-set-word
P.special-products P.which-factor poly.remainder-theorem P.special-products real.rational-expressions
S.system-solution-count S.exact-linear-system S.system-solution-count P.line-intercepts S.reversed-digit-system
E.pythagoras-figures trig.right-triangle-ratios E.pythagoras-figures E.event-certainty probability.solve-for-count
probability.digit-numbers probability.ordered-pairs trig.right-triangle-ratios trig.right-triangle-ratios E.similar-triangles-ratio
S.semicircle-angle S.central-to-inscribed S.circle-triangle-angle-chain P.cyclic-quad-angles P.cyclic-quad-angles
S.tangent-chord-angles P.cyclic-quad-angles S.circle-tangent-chord-facts E.triangle-area-ratio E.similar-triangles-ratio
trig.figure-chasing E.similar-right-triangles-parallel E.similar-triangles-ratio E.incircle-right-triangle E.similar-triangles-ratio
E.circle-scale-area E.shaded-area-circles S.semicircle-angle trig.figure-chasing E.congruence-reasoning''',
}
COUNTS = {2565: 80, 2566: 80, 2567: 100, 2568: 80}
PREFIX = {'E.': 'entrance.', 'S.': 'secondary3.', 'P.': 'preolympiad.'}


def full(name):
    head = PREFIX.get(name[:2])
    return 'math.' + (head + name[2:] if head else name)


def dump(path, data, indent=1, end='\n'):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=indent) + end)


def main():
    for stem, (topic, level, units) in NEW_FILES.items():
        path = KNOW / f'{stem}.json'
        if not path.exists():
            dump(path, {'subject': 'คณิตศาสตร์', 'topic': topic, 'level': level, 'units': units})
    files = {p: p.read_text() for p in sorted(KNOW.glob('*.json'))}
    before = dict(files)
    owner = {u['id']: p for p, text in files.items() for u in json.loads(text)['units']}

    def edit(uid, change, new_tag=None):
        """Change one unit in its file, keeping the file's layout."""
        path = owner[uid]
        data = json.loads(files[path])
        found = next(u for u in data['units'] if u['id'] == uid)
        style = base.layout(files[path], data)
        if not change(found):
            return
        if style:
            files[path] = json.dumps(data, ensure_ascii=False, indent=style[0]) + style[1]
        elif new_tag:
            files[path] = base.splice(files[path], uid, new_tag)
        else:
            raise SystemExit(f'{path.stem}: a hand-laid-out file; edit {uid} by hand')

    def claim(t):
        def change(u):
            if {'tag': t} in u['sources']:
                return False
            u['sources'].append({'tag': t})
            return True
        return change

    def cover(keys):
        def change(u):
            new = [k for k in keys if k not in u['covered_by']]
            u['covered_by'] += new
            return bool(new)
        return change

    total = 0
    for year, block in MAP.items():
        names = block.split()
        assert len(names) == COUNTS[year], (year, len(names))
        for n, name in enumerate(names, 1):
            assert full(name) in owner, (year, n, name)
            edit(full(name), claim(tag(year, n)), tag(year, n))
            total += 1
    for uid, keys in COVER.items():
        edit(uid, cover(keys))
    written = [p for p in files if files[p] != before[p]]
    for p in written:
        json.loads(files[p])
        p.write_text(files[p])
    print(f'{total} questions claimed; {len(written)} files written')


if __name__ == '__main__':
    main()
