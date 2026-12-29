"""Knowledge claims for the ม.6 O-NET mathematics papers of school years 2559, 2560, 2562–2564 and 2568 (re-runnable, idempotent).

``mathematics/level/secondary-6/103114-O-NET-.6-2559.pdf``, ``103096-O-NET-.6-2560.pdf``,
``103073-O-NET-.6-2562.pdf``, ``20012-O-NET-.6-2563-32-The-Progress.pdf``, ``27103-O-NET-.6-2564-04.pdf`` and
``7783-O-NET-.6-2568-.6-MathM6-68.pdf`` (the file names give the school year; the last one prints no date). Every question is claimed by its exam tag, ``O-NET คณิตศาสตร์ ม.6 (<sitting>/n)``.

Most questions up to ก.พ. 2565 also stand in the Rathcenter chapter worksheets (``O-NET (<sitting>/n)``) and go to the units that claim those; ``OWN`` maps the others. The machinery is that of the วิชาสามัญ wave 3.
"""
import sheet_digestion_wichasaman_wave3 as base

SITTINGS = {'ก.พ. 2560': 40, 'มี.ค. 2561': 40, 'มี.ค. 2564': 32,
            'ก.พ. 2563': 40, 'ก.พ. 2565': 25, 'ปีการศึกษา 2568': 25}  # sitting -> questions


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
}

if __name__ == '__main__':
    base.main()
