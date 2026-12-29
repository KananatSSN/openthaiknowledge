"""Knowledge claims for the ม.6 O-NET mathematics papers of ก.พ. 2560, มี.ค. 2561 and มี.ค. 2564 (re-runnable, idempotent).

``mathematics/level/secondary-6/103114-O-NET-.6-2559.pdf``, ``103096-O-NET-.6-2560.pdf`` and
``20012-O-NET-.6-2563-32-The-Progress.pdf`` (the file names give the school year). Every question is claimed by its exam tag, ``O-NET คณิตศาสตร์ ม.6 (<sitting>/n)``.

34 of the 40 questions of the first two papers, and all 32 of the third, also stand in the Rathcenter chapter
worksheets (``O-NET (<sitting>/n)``) and go to the units that claim those; ``OWN`` maps the others. The machinery is that of the วิชาสามัญ wave 3.
"""
import sheet_digestion_wichasaman_wave3 as base

SITTINGS = {'ก.พ. 2560': 40, 'มี.ค. 2561': 40, 'มี.ค. 2564': 32}  # sitting -> questions


def tag(k, sitting, n):
    return f'O-NET คณิตศาสตร์ ม.6 ({sitting}/{n})'


def twin(k, sitting, n):
    return f'O-NET ({sitting}/{n})'


base.PAPERS = [('onet', s) for s in SITTINGS]
base.COUNT = {('onet', s): n for s, n in SITTINGS.items()}
base.tag, base.twin = tag, twin
base.COVER, base.NEW_UNITS = {}, {}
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
}

if __name__ == '__main__':
    base.main()
