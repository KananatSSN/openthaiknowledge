"""Knowledge claims for the ม.6 O-NET mathematics papers of school years 2551–2553, 2558–2564 and 2568 (re-runnable, idempotent).

``mathematics/level/secondary-6/103114-O-NET-.6-2559.pdf``, ``103096-O-NET-.6-2560.pdf``,
``103073-O-NET-.6-2562.pdf``, ``20012-O-NET-.6-2563-32-The-Progress.pdf``, ``27103-O-NET-.6-2564-04.pdf`` and
``7783-O-NET-.6-2568-.6-MathM6-68.pdf``, and the older ``103154-O-NET-.6-2551.pdf``, ``103143-O-NET-.6-2552.pdf`` and
``103128-O-NET-.6-2553.pdf``, and the scans ``939934-6-2558.pdf`` and
``2944650-O-NET-.6-100-2-.-.-2562.pdf`` (school year 2561) (the file names give the school year; the last one prints no date). Every question is claimed by its exam tag, ``O-NET คณิตศาสตร์ ม.6 (<sitting>/n)``.

Most questions up to ก.พ. 2565 also stand in the Rathcenter chapter worksheets (``O-NET (<sitting>/n)``) and go to the units that claim those; ``OWN`` maps the others. The machinery is that of the วิชาสามัญ wave 3.
"""
import sheet_digestion_wichasaman_wave3 as base

SITTINGS = {'ก.พ. 2560': 40, 'มี.ค. 2561': 40, 'มี.ค. 2564': 32,
            'ก.พ. 2563': 40, 'ก.พ. 2565': 25, 'ปีการศึกษา 2568': 25,
            'ก.พ. 2552': 40, 'ก.พ. 2553': 40, 'ก.พ. 2554': 40,
            'ก.พ. 2559': 40, 'มี.ค. 2562': 40}  # sitting -> questions


def tag(k, sitting, n):
    return f'O-NET คณิตศาสตร์ ม.6 ({sitting}/{n})'


def twin(k, sitting, n):
    return f'O-NET ({sitting}/{n})'


base.PAPERS = [('onet', s) for s in SITTINGS]
base.COUNT = {('onet', s): n for s, n in SITTINGS.items()}
base.tag, base.twin = tag, twin
base.COVER = {}
base.NEW_UNITS = {'logic': [{
    'id': 'math.logic.simple-proposition', 'kind': 'concept',
    'title': 'ประพจน์เชิงเดียวและประพจน์เชิงประกอบ',
    'statement': 'ประพจน์เชิงเดียวมีข้อความเดียว แยกเป็นประพจน์ย่อยไม่ได้; ประพจน์เชิงประกอบเกิดจากการเชื่อมประพจน์ด้วย '
                 'และ (∧) หรือ (∨) ถ้า…แล้ว (→) หรือ ก็ต่อเมื่อ (↔)',
    'sources': [], 'covered_by': ['math.simple_proposition_m4'],
}], 'stats-central': [{
    'id': 'math.stats.skew', 'kind': 'concept',
    'title': 'ลักษณะการกระจาย: สมมาตร เบ้ซ้าย เบ้ขวา',
    'statement': 'เส้นโค้งความถี่ยอดเดียว: สมมาตรเมื่อค่าเฉลี่ยเลขคณิต = มัธยฐาน = ฐานนิยม; เบ้ทางขวาเมื่อ ฐานนิยม < มัธยฐาน < '
                 'ค่าเฉลี่ยเลขคณิต; เบ้ทางซ้ายเมื่อ ค่าเฉลี่ยเลขคณิต < มัธยฐาน < ฐานนิยม (ค่าเฉลี่ยถูกดึงไปทางหาง)',
    'sources': [], 'covered_by': ['math.skew_from_averages_m6'],
}], 'probability': [{
    'id': 'math.probability.random-experiment', 'kind': 'concept',
    'title': 'การทดลองสุ่มและปริภูมิตัวอย่าง',
    'statement': 'การทดลองสุ่มคือการทดลองที่รู้ว่าผลลัพธ์อาจเป็นอะไรได้บ้าง แต่บอกล่วงหน้าไม่ได้ว่าจะได้ผลใด '
                 'และผลลัพธ์แต่ละตัวไม่จำเป็นต้องมีโอกาสเท่ากัน; ปริภูมิตัวอย่างคือเซตของผลลัพธ์ที่เป็นไปได้ทั้งหมด',
    'sources': [], 'covered_by': ['math.random_experiment_m4', 'math.sample_space_m4'],
}], 'stats-presentation': [{
    'id': 'math.stats.decision-process', 'kind': 'concept',
    'title': 'การใช้สถิติเพื่อตัดสินใจและวางแผน',
    'statement': 'กำหนดปัญหาและข้อมูลที่ต้องใช้ → เลือกวิธีเก็บ → เก็บรวบรวมข้อมูล → วิเคราะห์ → ตัดสินใจ; '
                 'การตัดสินใจอาศัยข้อมูล ข่าวสาร และสารสนเทศ ไม่ใช่ความเชื่อ',
    'sources': [], 'covered_by': ['math.statistics_steps_m6'],
}]}
base.OWN = {
    ('onet', 'ก.พ. 2560', 8): 'math.trig.figure-chasing',
    ('onet', 'ก.พ. 2560', 9): 'math.trig.right-triangle-ratios',
    ('onet', 'ก.พ. 2560', 10): 'math.trig.figure-chasing',
    ('onet', 'ก.พ. 2560', 12): 'math.set.venn-read',
    ('onet', 'ก.พ. 2560', 18): 'math.logic.argument-validity',
    ('onet', 'ก.พ. 2560', 33): 'math.trig.figure-chasing',
    ('onet', 'มี.ค. 2561', 6): 'math.trig.right-triangle-ratios',
    ('onet', 'มี.ค. 2561', 7): 'math.trig.figure-chasing',
    ('onet', 'มี.ค. 2561', 14): 'math.set.venn-read',
    ('onet', 'มี.ค. 2561', 28): 'math.probability.table',
    ('onet', 'มี.ค. 2561', 30): 'math.trig.figure-chasing',
    ('onet', 'มี.ค. 2561', 32): 'math.sequence.patterns',
    ('onet', 'ก.พ. 2563', 6): 'math.trig.figure-chasing',
    ('onet', 'ก.พ. 2563', 7): 'math.trig.figure-chasing',
    ('onet', 'ก.พ. 2563', 11): 'math.logic.argument-validity',
    ('onet', 'ก.พ. 2563', 12): 'math.logic.argument-validity',
    ('onet', 'ก.พ. 2563', 34): 'math.trig.right-triangle-ratios',
    ('onet', 'ก.พ. 2563', 37): 'math.sequence.patterns',
    ('onet', 'ก.พ. 2565', 24): 'math.probability.draw-together',
    **{('onet', 'ปีการศึกษา 2568', n): f'math.{unit}' for n, unit in enumerate((
        'set.identities', 'logic.verbal-deduction', 'logic.simple-proposition', 'radical.simplify', 'power.laws',
        'function.exponential-models', 'function.linear-models', 'sequence.geometric-word',
        'sequence.geometric-tricks', 'sequence.arithmetic-word', 'finance.compounding-periods', 'stats.position',
        'stats.central', 'stats.position', 'stats.spread', 'stats.presentation', 'stats.position',
        'counting.labelled-groups', 'probability.independent-trials', 'probability.table', 'set.three-set-formula',
        'expeq.same-base', 'sequence.arithmetic-word', 'stats.spread', 'counting.multiplication'), 1)},
    **{('onet', 'ก.พ. 2552', n): f'math.{unit}' for n, unit in enumerate((
        'real.field-properties', 'radical.simplify', 'real.order-properties', 'real.field-properties',
        'real.field-properties', 'abs.piecewise-equation', 'trig.right-triangle-relations',
        'trig.right-triangle-ratios', 'trig.figure-chasing', 'set.basics', 'sequence.patterns',
        'function.relation-pairs', 'function.is-function', 'function.is-function', 'function.domain-range',
        'function.exponential-models', 'sequence.arithmetic', 'sequence.geometric', 'set.two-set-word',
        'logic.argument-validity', 'quad.word-problems', 'quad.discriminant', 'sequence.geometric',
        'sequence.arithmetic', 'stats.data-types', 'stats.data-from-conditions', 'stats.central',
        'stats.central', 'stats.central', 'stats.skew', 'stats.position', 'stats.presentation',
        'stats.central', 'stats.decision-process', 'probability.random-experiment',
        'probability.independent-trials', 'counting.multiplication', 'counting.addition-cases',
        'probability.classical', 'probability.sequential-no-replacement'), 1)},
    **{('onet', 'ก.พ. 2553', n): f'math.{unit}' for n, unit in enumerate((
        'set.operations', 'logic.argument-validity', 'real.field-properties', 'real.order-properties',
        'abs.piecewise-equation', 'quad.roots-coefficients', 'power.rational-evaluate', 'abs.definition',
        'power.root-signs', 'quadratic.max-min', 'function.is-function', 'function.domain-range',
        'function.piecewise', 'quad.word-problems', 'quad.word-problems', 'entrance.pythagoras-figures',
        'trig.right-triangle-ratios', 'trig.right-triangle-ratios', 'trig.figure-chasing',
        'sequence.arithmetic', 'sequence.terms', 'sequence.geometric', 'probability.classical',
        'probability.sequential-no-replacement', 'probability.random-experiment',
        'probability.sequential-no-replacement', 'stats.data-types', 'stats.central', 'stats.central',
        'stats.central', 'stats.central', 'stats.position', 'stats.position', 'stats.presentation',
        'stats.presentation', 'stats.decision-process', 'set.three-set-formula', 'sequence.arithmetic-word',
        'counting.complement', 'counting.adjacency'), 1)},
    **{('onet', 'ก.พ. 2554', n): f'math.{unit}' for n, unit in enumerate((
        'set.identities', 'set.region-expression', 'logic.argument-validity', 'radical.simplify',
        'real.order-properties', 'real.order-properties', 'quad.discriminant', 'function.is-function',
        'function.relation-pairs', 'function.domain-range', 'function.composition-inverse',
        'quadratic.max-min', 'secondary3.circle-triangle-angle-chain', 'entrance.similar-triangles-ratio',
        'trig.right-triangle-relations', 'sequence.geometric-tricks', 'sequence.arithmetic',
        'probability.draw-together', 'probability.draw-together', 'stats.central', 'set.operations',
        'set.three-set-formula', 'radical.simplify', 'power.laws', 'poly.unknown-coefficients',
        'real.equations', 'abs.inequality', 'trig.equation-substitution', 'trig.right-triangle-relations',
        'entrance.similar-triangles-ratio', 'sequence.arithmetic', 'sequence.geometric',
        'counting.permutation', 'counting.permutation', 'probability.table', 'stats.central',
        'stats.data-from-conditions', 'stats.central', 'stats.presentation', 'stats.position'), 1)},
    **{('onet', 'ก.พ. 2559', n): f'math.{u}' for n, u in enumerate((
        'set.venn-read', 'real.order-properties', 'radical.denest', 'power.laws', 'series.sigma', 'power.laws',
        'abs.inequality', 'logic.argument-validity', 'abs.definition', 'function.transformations',
        'quadratic.max-min', 'abs.definition', 'trig.right-triangle-ratios', 'trig.figure-chasing',
        'trig.figure-chasing', 'real.intervals-inequalities', 'quadratic.max-min', 'entrance.chase-catch-up-time',
        'linear.word-inequality', 'sequence.patterns', 'sequence.arithmetic', 'sequence.geometric',
        'function.exponential-models', 'sequence.patterns', 'sequence.geometric', 'sequence.arithmetic-word',
        'stats.central', 'stats.position', 'stats.central', 'stats.transform-sums', 'probability.classical',
        'probability.random-experiment', 'set.two-set-word', 'real.field-properties', 'expeq.same-base',
        'trig.right-triangle-ratios', 'sequence.terms', 'stats.data-from-conditions', 'stats.spread',
        'probability.classical'), 1)},
    ('onet', 'มี.ค. 2562', 6): 'math.trig.right-triangle-ratios',
    ('onet', 'มี.ค. 2562', 7): 'math.trig.right-triangle-ratios',
    ('onet', 'มี.ค. 2562', 11): 'math.logic.argument-validity',
    ('onet', 'มี.ค. 2562', 12): 'math.logic.argument-validity',
    ('onet', 'มี.ค. 2562', 34): 'math.trig.figure-chasing',
}

if __name__ == '__main__':
    base.main()
