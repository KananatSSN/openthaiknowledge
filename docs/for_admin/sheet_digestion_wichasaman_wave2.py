"""Knowledge claims for the วิชาสามัญ คณิตศาสตร์ 1/2 papers, wave 2 (re-runnable, idempotent).

The Rathcenter re-typesets of the March 2561, December 2559 and December 2558
papers: ``mathematics/level/upper-secondary/{19999,20000,…,20004}-*-PDF-30-Rathcenter.pdf``.
Every question is claimed by its exam tag, ``วิชาสามัญ คณิตศาสตร์ k (<sitting>/n)``.

As in wave 1 (``sheet_digestion_wichasaman_wave1.py``), a question whose
``กสพท คณิตk (<sitting>/n)`` twin from the Rathcenter chapter worksheets is
claimed gets the same units; ``OWN`` maps the rest.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KNOW = ROOT / 'otk' / 'knowledge' / 'math'

PAPERS = [  # (subject number, sitting) — 30 questions each
    ('1', 'มี.ค. 2561'), ('2', 'มี.ค. 2561'),
    ('1', 'ธ.ค. 2559'), ('2', 'ธ.ค. 2559'),
    ('1', 'ธ.ค. 2558'), ('2', 'ธ.ค. 2558'),
]


def tag(k, sitting, n):
    return f'วิชาสามัญ คณิตศาสตร์ {k} ({sitting}/{n})'


def twin(k, sitting, n):
    return f'กสพท คณิต{k} ({sitting}/{n})'


NEW_UNITS = {}

# Sets written for this wave's uncovered units (unit -> keys)
COVER = {
    'math.entrance.divisor-count-formula': ['math.count_divisors'],
    'math.entrance.divisor-condition-sum': ['math.divisor_quotient_p6'],
}

# Questions with no claimed กสพท twin: (subject, sitting, number) -> unit
OWN = {
    ('1', 'มี.ค. 2561', 10): 'math.series.infinite-geometric',
    ('1', 'มี.ค. 2561', 12): 'math.entrance.divisor-count-formula',
    ('1', 'มี.ค. 2561', 18): 'math.expeq.advanced',
    ('1', 'มี.ค. 2561', 24): 'math.stats.central',
    ('1', 'มี.ค. 2561', 27): 'math.stats.central',
    ('1', 'มี.ค. 2561', 29): 'math.probability.classical',
    ('1', 'มี.ค. 2561', 30): 'math.trig.unit-circle-values',
    ('2', 'มี.ค. 2561', 17): 'math.entrance.row-pattern-position',
    ('1', 'ธ.ค. 2559', 2): 'math.entrance.gcd-with-remainders',
    ('1', 'ธ.ค. 2559', 13): 'math.entrance.gcd-with-remainders',
    ('1', 'ธ.ค. 2559', 16): 'math.vector.cross-product',
    ('1', 'ธ.ค. 2559', 19): 'math.matrix.det-properties',
    ('1', 'ธ.ค. 2559', 22): 'math.stats.data-from-conditions',
    ('1', 'ธ.ค. 2559', 26): 'math.stats.central',
    ('1', 'ธ.ค. 2559', 28): 'math.entrance.divisor-condition-sum',
    ('1', 'ธ.ค. 2559', 30): 'math.probability.classical',
    ('2', 'ธ.ค. 2559', 8): 'math.probability.table',
    ('2', 'ธ.ค. 2559', 15): 'math.expeq.same-base',
    ('2', 'ธ.ค. 2559', 17): 'math.trig.right-triangle-ratios',
    ('2', 'ธ.ค. 2559', 19): 'math.entrance.periodic-schedule-total',
    ('1', 'ธ.ค. 2558', 7): 'math.stats.central',
    ('1', 'ธ.ค. 2558', 12): 'math.real.remainders',
    ('1', 'ธ.ค. 2558', 20): 'math.probability.draw-together',
    ('1', 'ธ.ค. 2558', 22): 'math.random.normal-table',
    ('1', 'ธ.ค. 2558', 23): 'math.stats.central',
    ('1', 'ธ.ค. 2558', 24): 'math.series.telescoping',
    ('1', 'ธ.ค. 2558', 29): 'math.matrix.power-cycle',
    ('1', 'ธ.ค. 2558', 30): 'math.poly.remainder-theorem',
    ('2', 'ธ.ค. 2558', 10): 'math.stats.central',
}


def layout(text, data):
    for indent in (1, 2):
        for end in ('\n', ''):
            if text == json.dumps(data, ensure_ascii=False, indent=indent) + end:
                return indent, end
    return None


def splice(text, uid, new_tag):
    """Insert a tag at the head of one unit's sources in a hand-laid-out file."""
    at = text.index(f'"id": "{uid}"')
    head = text.index('"sources": [', at) + len('"sources": [')
    rest = text[head:]
    item = json.dumps({'tag': new_tag}, ensure_ascii=False)
    if rest.lstrip().startswith(']'):
        return text[:head] + item + rest.lstrip()
    m = re.match(r'\s*', rest)
    return text[:head] + m.group(0) + item + ',' + rest


def main():
    files = {}
    for p in sorted(KNOW.glob('*.json')):
        text = p.read_text()
        files[p.stem] = [p, text, json.loads(text), False]
    for stem, units in NEW_UNITS.items():
        entry = files[stem]
        have = {u['id'] for u in entry[2]['units']}
        for u in units:
            if u['id'] not in have:
                entry[2]['units'].append(dict(u))
                entry[3] = True
    owner = {u['id']: stem for stem, e in files.items() for u in e[2]['units']}
    claimed_by = {}
    for stem, e in files.items():
        for u in e[2]['units']:
            for s in u.get('sources', []):
                if 'tag' in s:
                    claimed_by.setdefault(s['tag'], []).append(u['id'])

    plan = []  # (unit id, tag)
    for k, sitting in PAPERS:
        for n in range(1, 31):
            units = claimed_by.get(twin(k, sitting, n)) or [OWN[(k, sitting, n)]]
            plan += [(uid, tag(k, sitting, n)) for uid in units]
    stray = [key for key in OWN if claimed_by.get(twin(*key))]
    if stray:
        raise SystemExit(f'OWN maps questions that have a claimed twin: {stray}')

    for uid, t in plan:
        stem = owner[uid]
        p, text, data, dirty = files[stem]
        unit = next(u for u in data['units'] if u['id'] == uid)
        if {'tag': t} in unit['sources']:
            continue
        if layout(p.read_text(), json.loads(p.read_text())) is None:
            if dirty:
                raise SystemExit(f'{stem}: new units in a hand-laid-out file')
            unit['sources'].insert(0, {'tag': t})  # splice() puts it first
            files[stem][1] = splice(text, uid, t)
        else:
            unit['sources'].append({'tag': t})
            files[stem][3] = True

    for uid, keys in COVER.items():
        stem = owner[uid]
        unit = next(u for u in files[stem][2]['units'] if u['id'] == uid)
        add = [k for k in keys if k not in unit['covered_by']]
        if add:
            unit['covered_by'] += add
            if layout(files[stem][1], json.loads(files[stem][1])) is None:
                raise SystemExit(f'{stem}: covered_by in a hand-laid-out file')
            files[stem][3] = True

    written = 0
    for stem, (p, text, data, dirty) in files.items():
        original = p.read_text()
        if dirty:
            indent, end = layout(original, json.loads(original))
            p.write_text(json.dumps(data, ensure_ascii=False, indent=indent) + end)
            written += 1
        elif text != original:
            assert json.loads(text) == data, stem
            p.write_text(text)
            written += 1
    tags = {t for _, t in plan}
    print(f'{len(tags)} questions, {len(plan)} claims, '
          f'{sum(1 for key in OWN)} without a twin; {written} files written')


if __name__ == '__main__':
    main()
