"""Knowledge claims for the วิชาสามัญ คณิตศาสตร์ 1 papers, wave 3 (re-runnable, idempotent).

The Rathcenter re-typesets of the January 2558, 2557, 2556 and 2555 papers:
``mathematics/level/upper-secondary/{20005,…,20008}-*-PDF-30-Rathcenter.pdf``.
Every question is claimed by its exam tag, ``วิชาสามัญ คณิตศาสตร์ 1 (<sitting>/n)``.

The Rathcenter chapter worksheets carry no January twins (``กสพท คณิต1 (ม.ค. …)``),
so ``OWN`` maps all 120 questions; the twin lookup is kept as in waves 1 and 2.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KNOW = ROOT / 'otk' / 'knowledge' / 'math'

PAPERS = [  # (subject number, sitting) — 30 questions each
    ('1', 'ม.ค. 2558'), ('1', 'ม.ค. 2557'),
    ('1', 'ม.ค. 2556'), ('1', 'ม.ค. 2555'),
]

COUNT = {}  # (subject number, sitting) -> questions, for papers that do not have 30


def tag(k, sitting, n):
    return f'วิชาสามัญ คณิตศาสตร์ {k} ({sitting}/{n})'


def twin(k, sitting, n):
    return f'กสพท คณิต{k} ({sitting}/{n})'


NEW_UNITS = {}

# Sets written for this wave's uncovered units (unit -> keys)
COVER = {}

# Questions with no claimed กสพท twin: (subject, sitting, number) -> unit
OWN = {
    ('1', 'ม.ค. 2558', 1): 'math.poly.remainder-theorem',
    ('1', 'ม.ค. 2558', 2): 'math.real.gcd-lcm-pair-recovery',
    ('1', 'ม.ค. 2558', 3): 'math.conic.focal-definition',
    ('1', 'ม.ค. 2558', 4): 'math.vector.identities',
    ('1', 'ม.ค. 2558', 5): 'math.log.mixed-bases',
    ('1', 'ม.ค. 2558', 6): 'math.matrix.det-properties',
    ('1', 'ม.ค. 2558', 7): 'math.stats.spread',
    ('1', 'ม.ค. 2558', 8): 'math.probability.draw-together',
    ('1', 'ม.ค. 2558', 9): 'math.calculus.extrema-basics',
    ('1', 'ม.ค. 2558', 10): 'math.series.sequence-limit',
    ('1', 'ม.ค. 2558', 11): 'math.real.remainders',
    ('1', 'ม.ค. 2558', 12): 'math.abs.integer-solutions',
    ('1', 'ม.ค. 2558', 13): 'math.complex.polar-roots',
    ('1', 'ม.ค. 2558', 14): 'math.vector.identities',
    ('1', 'ม.ค. 2558', 15): 'math.conic.focal-definition',
    ('1', 'ม.ค. 2558', 16): 'math.trig.cosine-rule',
    ('1', 'ม.ค. 2558', 17): 'math.log.equation-advanced',
    ('1', 'ม.ค. 2558', 18): 'math.matrix.cramer',
    ('1', 'ม.ค. 2558', 19): 'math.matrix.arithmetic',
    ('1', 'ม.ค. 2558', 20): 'math.counting.permutation',
    ('1', 'ม.ค. 2558', 21): 'math.random.normal-table',
    ('1', 'ม.ค. 2558', 22): 'math.stats.data-from-conditions',
    ('1', 'ม.ค. 2558', 23): 'math.calculus.tangent-conditions',
    ('1', 'ม.ค. 2558', 24): 'math.sequence.arithmetic',
    ('1', 'ม.ค. 2558', 25): 'math.series.telescoping',
    ('1', 'ม.ค. 2558', 26): 'math.probability.classical',
    ('1', 'ม.ค. 2558', 27): 'math.calculus.parabola-area',
    ('1', 'ม.ค. 2558', 28): 'math.poly.remainder-theorem',
    ('1', 'ม.ค. 2558', 29): 'math.series.infinite-geometric',
    ('1', 'ม.ค. 2558', 30): 'math.complex.powers-of-i',
    ('1', 'ม.ค. 2557', 1): 'math.complex.powers-of-i',
    ('1', 'ม.ค. 2557', 2): 'math.entrance.gcd-with-remainders',
    ('1', 'ม.ค. 2557', 3): 'math.trig.inverse-values',
    ('1', 'ม.ค. 2557', 4): 'math.vector.identities',
    ('1', 'ม.ค. 2557', 5): 'math.matrix.row-operations',
    ('1', 'ม.ค. 2557', 6): 'math.log.basics',
    ('1', 'ม.ค. 2557', 7): 'math.stats.central',
    ('1', 'ม.ค. 2557', 8): 'math.counting.binomial-theorem',
    ('1', 'ม.ค. 2557', 9): 'math.calculus.limits-continuity',
    ('1', 'ม.ค. 2557', 10): 'math.series.infinite-geometric',
    ('1', 'ม.ค. 2557', 11): 'math.poly.rational-roots',
    ('1', 'ม.ค. 2557', 12): 'math.complex.polar-roots',
    ('1', 'ม.ค. 2557', 13): 'math.real.gcd-lcm-product',
    ('1', 'ม.ค. 2557', 14): 'math.vector.identities',
    ('1', 'ม.ค. 2557', 15): 'math.trig.sum-double-formulas',
    ('1', 'ม.ค. 2557', 16): 'math.conic.standard-forms',
    ('1', 'ม.ค. 2557', 17): 'math.expeq.advanced',
    ('1', 'ม.ค. 2557', 18): 'math.log.equation-advanced',
    ('1', 'ม.ค. 2557', 19): 'math.matrix.matrix-equation',
    ('1', 'ม.ค. 2557', 20): 'math.stats.position',
    ('1', 'ม.ค. 2557', 21): 'math.probability.ordered-pairs',
    ('1', 'ม.ค. 2557', 22): 'math.random.normal-table',
    ('1', 'ม.ค. 2557', 23): 'math.derivative.composite',
    ('1', 'ม.ค. 2557', 24): 'math.calculus.accumulation',
    ('1', 'ม.ค. 2557', 25): 'math.series.infinite-geometric',
    ('1', 'ม.ค. 2557', 26): 'math.sequence.arithmetic',
    ('1', 'ม.ค. 2557', 27): 'math.real.remainders',
    ('1', 'ม.ค. 2557', 28): 'math.probability.classical',
    ('1', 'ม.ค. 2557', 29): 'math.abs.definition',
    ('1', 'ม.ค. 2557', 30): 'math.calculus.extrema-basics',
    ('1', 'ม.ค. 2556', 1): 'math.ineq.integer-count',
    ('1', 'ม.ค. 2556', 2): 'math.complex.conjugate-root',
    ('1', 'ม.ค. 2556', 3): 'math.trig.sum-double-formulas',
    ('1', 'ม.ค. 2556', 4): 'math.vector.triple-product',
    ('1', 'ม.ค. 2556', 5): 'math.matrix.row-operations',
    ('1', 'ม.ค. 2556', 6): 'math.log.mixed-bases',
    ('1', 'ม.ค. 2556', 7): 'math.stats.presentation',
    ('1', 'ม.ค. 2556', 8): 'math.counting.adjacency',
    ('1', 'ม.ค. 2556', 9): 'math.series.sequence-limit',
    ('1', 'ม.ค. 2556', 10): 'math.calculus.extrema-basics',
    ('1', 'ม.ค. 2556', 11): 'math.log.inequality',
    ('1', 'ม.ค. 2556', 12): 'math.real.gcd-lcm-pair-recovery',
    ('1', 'ม.ค. 2556', 13): 'math.complex.conjugate-root',
    ('1', 'ม.ค. 2556', 14): 'math.conic.standard-forms',
    ('1', 'ม.ค. 2556', 15): 'math.vector.identities',
    ('1', 'ม.ค. 2556', 16): 'math.trig.product-sum',
    ('1', 'ม.ค. 2556', 17): 'math.expeq.advanced',
    ('1', 'ม.ค. 2556', 18): 'math.expeq.advanced',
    ('1', 'ม.ค. 2556', 19): 'math.matrix.row-operations',
    ('1', 'ม.ค. 2556', 20): 'math.probability.complement',
    ('1', 'ม.ค. 2556', 21): 'math.random.normal-table',
    ('1', 'ม.ค. 2556', 22): 'math.stats.central',
    ('1', 'ม.ค. 2556', 23): 'math.calculus.accumulation',
    ('1', 'ม.ค. 2556', 24): 'math.calculus.limits-continuity',
    ('1', 'ม.ค. 2556', 25): 'math.series.telescoping',
    ('1', 'ม.ค. 2556', 26): 'math.matrix.det-properties',
    ('1', 'ม.ค. 2556', 27): 'math.conic.focal-definition',
    ('1', 'ม.ค. 2556', 28): 'math.sequence.arithmetic',
    ('1', 'ม.ค. 2556', 29): 'math.probability.classical',
    ('1', 'ม.ค. 2556', 30): 'math.calculus.extrema-basics',
    ('1', 'ม.ค. 2555', 1): 'math.abs.inequality',
    ('1', 'ม.ค. 2555', 2): 'math.real.gcd-lcm-pair-recovery',
    ('1', 'ม.ค. 2555', 3): 'math.trig.inverse-compose',
    ('1', 'ม.ค. 2555', 4): 'math.vector.points',
    ('1', 'ม.ค. 2555', 5): 'math.expeq.advanced',
    ('1', 'ม.ค. 2555', 6): 'math.log.basics',
    ('1', 'ม.ค. 2555', 7): 'math.counting.binomial-theorem',
    ('1', 'ม.ค. 2555', 8): 'math.stats.central',
    ('1', 'ม.ค. 2555', 9): 'math.calculus.tangent-conditions',
    ('1', 'ม.ค. 2555', 10): 'math.calculus.definite-integral-properties',
    ('1', 'ม.ค. 2555', 11): 'math.poly.unknown-coefficients',
    ('1', 'ม.ค. 2555', 12): 'math.complex.polar-roots',
    ('1', 'ม.ค. 2555', 13): 'math.real.gcd-lcm-pair-recovery',
    ('1', 'ม.ค. 2555', 14): 'math.vector.identities',
    ('1', 'ม.ค. 2555', 15): 'math.conic.general-form',
    ('1', 'ม.ค. 2555', 16): 'math.trig.sum-double-formulas',
    ('1', 'ม.ค. 2555', 17): 'math.matrix.cramer',
    ('1', 'ม.ค. 2555', 18): 'math.matrix.matrix-equation',
    ('1', 'ม.ค. 2555', 19): 'math.log.inequality',
    ('1', 'ม.ค. 2555', 20): 'math.counting.multiplication',
    ('1', 'ม.ค. 2555', 21): 'math.stats.transform-sums',
    ('1', 'ม.ค. 2555', 22): 'math.random.normal-table',
    ('1', 'ม.ค. 2555', 23): 'math.calculus.parabola-area',
    ('1', 'ม.ค. 2555', 24): 'math.calculus.limits-continuity',
    ('1', 'ม.ค. 2555', 25): 'math.sequence.arithmetic',
    ('1', 'ม.ค. 2555', 26): 'math.matrix.det-properties',
    ('1', 'ม.ค. 2555', 27): 'math.series.infinite-geometric',
    ('1', 'ม.ค. 2555', 28): 'math.calculus.limits-continuity',
    ('1', 'ม.ค. 2555', 29): 'math.stats.central',
    ('1', 'ม.ค. 2555', 30): 'math.probability.classical',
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
        for n in range(1, COUNT.get((k, sitting), 30) + 1):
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
