"""Knowledge claims for the วิชาสามัญ คณิตศาสตร์ 1/2 papers, wave 1 (re-runnable, idempotent).

The Rathcenter re-typesets of the March 2562 and March 2563 papers:
``mathematics/level/upper-secondary/1999[5-8]-*-PDF-30-Rathcenter.pdf``.
Every question is claimed by its exam tag, ``วิชาสามัญ คณิตศาสตร์ k (มี.ค. 25yy/n)``.

Most of these questions were already digested from the Rathcenter chapter
worksheets, which tag them by the exam's older name, ``กสพท คณิตk (มี.ค. 25yy/n)``.
A question whose twin is claimed is claimed by the same units, so the two
copies cannot drift apart. ``OWN`` maps the rest. Two new units cover the
HCF/LCM skills no ม.4 unit stated, and ``COVER`` points the units this wave
left uncovered at the sets written for them.

Files are written back in their own layout (indent 1 or 2; hand-compacted
files get the tag spliced in as text) so the diff shows only the claims.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KNOW = ROOT / 'otk' / 'knowledge' / 'math'

PAPERS = [  # (subject number, sitting) — 30 questions each
    ('1', 'มี.ค. 2563'), ('2', 'มี.ค. 2563'),
    ('1', 'มี.ค. 2562'), ('2', 'มี.ค. 2562'),
]


def tag(k, sitting, n):
    return f'วิชาสามัญ คณิตศาสตร์ {k} ({sitting}/{n})'


def twin(k, sitting, n):
    return f'กสพท คณิต{k} ({sitting}/{n})'


NEW_UNITS = {
    'real-numbers': [
        dict(id='math.real.gcd-lcm-product', kind='procedure',
             title='ห.ร.ม. × ค.ร.น. = ผลคูณของสองจำนวน',
             statement='สำหรับจำนวนเต็มบวก a, b: (a, b)·[a, b] = ab; ถ้ารู้ ห.ร.ม. ค.ร.น. และจำนวนหนึ่ง หาอีกจำนวนได้จาก ab = (a, b)[a, b]',
             steps=['เขียน ab = (a, b)·[a, b]', 'แทนค่าที่รู้แล้วหาจำนวนที่ไม่รู้',
                    'ตรวจว่า ห.ร.ม. และ ค.ร.น. ของคู่ที่ได้ตรงตามโจทย์'],
             sources=[], covered_by=['math.gcd_lcm_relation_p6']),
        dict(id='math.real.gcd-lcm-pair-recovery', kind='procedure',
             title='หาคู่จำนวนจาก ห.ร.ม. และ ค.ร.น.',
             statement='ให้ a = gm, b = gn โดย (m, n) = 1 และ [a, b] = gmn; แยก mn เป็นคู่ที่เป็นจำนวนเฉพาะสัมพัทธ์ แล้วเลือกคู่ที่ตรงเงื่อนไขอื่นของโจทย์ (จำนวนหลัก ผลคูณ ผลต่าง)',
             steps=['ให้ g = (a, b), a = gm, b = gn, (m, n) = 1', 'จาก ค.ร.น. (หรือ ab) ได้ค่า mn',
                    'ไล่คู่ m, n ที่เป็นจำนวนเฉพาะสัมพัทธ์ แล้วคัดด้วยเงื่อนไขที่เหลือ'],
             sources=[], covered_by=[]),
    ],
}

# Sets written for this wave's uncovered units (unit -> keys)
COVER = {
    'math.real.gcd-lcm-pair-recovery': ['math.gcd_lcm_pair_p6'],
    'math.entrance.magic-square': ['math.magic_square_m1'],
    'math.primary5.magic-square-centre': ['math.magic_square_m1'],
}

# Questions with no claimed กสพท twin: (subject, sitting, number) -> unit
OWN = {
    ('1', 'มี.ค. 2563', 2): 'math.real.gcd-lcm-pair-recovery',
    ('1', 'มี.ค. 2563', 8): 'math.series.infinite-geometric',
    ('1', 'มี.ค. 2563', 9): 'math.stats.position',
    ('1', 'มี.ค. 2563', 13): 'math.real.gcd-lcm-pair-recovery',
    ('1', 'มี.ค. 2563', 16): 'math.vector.identities',
    ('1', 'มี.ค. 2563', 17): 'math.expeq.advanced',
    ('1', 'มี.ค. 2563', 30): 'math.matrix.arithmetic',
    ('2', 'มี.ค. 2563', 18): 'math.entrance.magic-square',
    ('2', 'มี.ค. 2563', 24): 'math.stats.central',
    ('2', 'มี.ค. 2563', 25): 'math.stats.central',
    ('1', 'มี.ค. 2562', 1): 'math.real.gcd-lcm-product',
    ('1', 'มี.ค. 2562', 12): 'math.real.remainders',
    ('1', 'มี.ค. 2562', 18): 'math.expeq.advanced',
    ('1', 'มี.ค. 2562', 24): 'math.random.normal-table',
    ('1', 'มี.ค. 2562', 27): 'math.complex.powers-of-i',
    ('1', 'มี.ค. 2562', 28): 'math.series.infinite-geometric',
    ('1', 'มี.ค. 2562', 30): 'math.probability.classical',
    ('2', 'มี.ค. 2562', 27): 'math.stats.position',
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
