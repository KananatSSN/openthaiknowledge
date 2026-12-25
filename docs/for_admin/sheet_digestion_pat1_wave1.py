"""Knowledge claims for the PAT 1 papers, wave 1 (re-runnable, idempotent).

The Rathcenter re-typesets of the February 2561, 2562 and 2563 papers:
``mathematics/level/upper-secondary/{90,91,92}-PAT1-*.pdf``, 45 questions each.
Every question is claimed by its exam tag, ``PAT 1 (ก.พ. 25yy/n)``. The chapter
worksheets carry no questions from these sittings, so ``OWN`` maps all 135.

Four new units: quantifiers over the real numbers and the regression line (which
existing sets cover), linear programming and the adjugate (sets written for this
wave). ``COVER`` also points an older uncovered unit at the third new set.

Files are written back in their own layout (indent 1 or 2; hand-compacted
files get the tag spliced in as text) so the diff shows only the claims.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KNOW = ROOT / 'otk' / 'knowledge' / 'math'


def tag(year, n):
    return f'PAT 1 (ก.พ. {year}/{n})'


NEW_FILES = {
    'stats-regression': {'subject': 'คณิตศาสตร์', 'topic': 'การวิเคราะห์การถดถอย', 'level': 'ม.6', 'units': []},
}

NEW_UNITS = {
    'logic': [
        dict(id='math.logic.quantifier-real', kind='procedure',
             title='ค่าความจริงของตัวบ่งปริมาณบนช่วงของจำนวนจริง',
             statement='เมื่อเอกภพสัมพัทธ์เป็นช่วงหรือเซตคำตอบของอสมการ: แก้เงื่อนไข P(x) เป็นเซตคำตอบก่อน; ∀x[P(x)] จริงเมื่อเอกภพสัมพัทธ์เป็นสับเซตของเซตคำตอบ; ∃x[P(x)] จริงเมื่อสองเซตมีส่วนร่วม; ตัวอย่างค้านหนึ่งตัวทำให้ ∀ เป็นเท็จ',
             steps=['เขียนเอกภพสัมพัทธ์เป็นช่วง', 'แก้เงื่อนไขในวงเล็บเป็นเซตคำตอบ',
                    '∀: ตรวจว่าเอกภพสัมพัทธ์อยู่ในเซตคำตอบทั้งหมด; ∃: ตรวจว่ามีส่วนร่วม'],
             sources=[], covered_by=['math.quantifier_truth_m4']),
    ],
    'lines': [
        dict(id='math.line.linear-programming', kind='procedure', title='กำหนดการเชิงเส้น',
             statement='ฟังก์ชันจุดประสงค์ P = ax + by บนบริเวณที่ล้อมด้วยเส้นตรงมีค่าสูงสุดหรือต่ำสุดที่จุดมุม; ถ้ามีค่าสูงสุดเท่ากันที่จุดมุมสองจุด เส้น P คงที่ขนานกับขอบที่เชื่อมสองจุดนั้น',
             steps=['เขียนเส้นตรงของแต่ละอสมการและหาบริเวณที่สอดคล้องทุกข้อ',
                    'หาจุดมุมจากจุดตัดของเส้นที่อยู่บนขอบของบริเวณ', 'แทนจุดมุมใน P แล้วเลือกค่าที่มากหรือน้อยที่สุด'],
             sources=[], covered_by=[]),
    ],
    'matrices': [
        dict(id='math.matrix.adjugate', kind='formula', title='เมทริกซ์ผูกพัน',
             statement='A·adj(A) = adj(A)·A = det(A)·I ดังนั้น A⁻¹ = adj(A)/det(A) และสำหรับเมทริกซ์ n × n: det(adj A) = (det A)ⁿ⁻¹, det(k·adj A) = kⁿ(det A)ⁿ⁻¹',
             variables=[{'symbol': 'adj(A)', 'meaning': 'ทรานสโพสของเมทริกซ์ตัวประกอบร่วมเกี่ยวของ A'},
                        {'symbol': 'n', 'meaning': 'มิติของเมทริกซ์จัตุรัส A'}],
             sources=[], covered_by=[]),
    ],
    'stats-regression': [
        dict(id='math.stats.regression-line', kind='procedure', title='เส้นถดถอยเชิงเส้น',
             statement='เส้น ŷ = a + bx ผ่านจุด (x̄, ȳ) และ Σy = na + bΣx, Σxy = aΣx + bΣx²; b คือค่าที่ y เปลี่ยนโดยประมาณเมื่อ x เพิ่ม 1 หน่วย; ถ้าจะทำนาย x จาก y ต้องใช้เส้นที่ให้ x เป็นตัวแปรตาม',
             steps=['ดูว่าตัวแปรใดเป็นตัวแปรตาม', 'ใช้จุด (x̄, ȳ) กับความชันหรือข้อมูลอีกจุดหา a และ b',
                    'แทนค่าที่ต้องการทำนาย'],
             sources=[], covered_by=['math.linear_regression', 'math.regression_predict_m6', 'math.regression_slope',
                                     'math.regression_intercept_m6']),
    ],
}

# Sets written for this wave (unit -> keys)
COVER = {
    'math.line.linear-programming': ['math.linear_programming_m4'],
    'math.matrix.adjugate': ['math.adjugate_m5'],
    'math.entrance.linear-diophantine-count': ['math.linear_solution_count_m4'],
}

# Year -> the unit of each item, without the 'math.' prefix ('+' joins two units)
OWN = {
    2561: (  # items 1–45
        'logic.tautology', 'logic.quantifier-real', 'ineq.integer-count+radical.equations', 'trig.inverse-compose', 'function.domain-range',
        'trig.identity-reduce', 'trig.sum-double-formulas', 'conic.focal-definition', 'log.inequality', 'matrix.arithmetic',
        'vector.identities', 'line.linear-programming', 'probability.union', 'calculus.limits-continuity', 'calculus.accumulation',
        'trig.cosine-rule', 'line.point-distance', 'complex.modulus-rules', 'stats.regression-line', 'random.normal-table',
        'stats.data-from-conditions', 'log.equation-advanced', 'conic.general-form', 'sequence.geometric', 'set.compound-expressions',
        'matrix.matrix-equation', 'function.composition-inverse', 'sequence.terms', 'real.order-properties', 'function.relation-pairs',
        'set.region-algebra', 'abs.piecewise-equation', 'log.equation-advanced', 'log.equation-advanced', 'calculus.limits-continuity',
        'calculus.definite-integral-properties', 'derivative.rules', 'counting.adjacency', 'sequence.patterns', 'stats.transform-sums',
        'entrance.linear-diophantine-count', 'stats.position', 'series.sequence-limit', 'vector.dot-angle', 'sequence.arithmetic',
    ),
    2562: (  # items 1–45
        'logic.evaluate-compound', 'logic.quantifier-real', 'abs.integer-solutions', 'expeq.advanced', 'function.composition-inverse',
        'trig.inverse-values', 'log.equation-advanced', 'line.slope-equation', 'trig.product-sum', 'calculus.accumulation',
        'probability.solve-for-count', 'expeq.advanced', 'entrance.linear-diophantine-count', 'line.point-distance', 'trig.cosine-rule',
        'conic.standard-forms', 'matrix.matrix-equation', 'set.extremal', 'vector.dot-angle', 'complex.equation-parts',
        'series.infinite-geometric', 'calculus.definite-integral-properties', 'vector.identities', 'stats.position', 'stats.spread',
        'calculus.extrema-basics', 'sequence.terms', 'random.normal-table', 'line.linear-programming', 'stats.regression-line',
        'entrance.radical-substitution-equation', 'counting.addition-cases', 'sequence.arithmetic', 'trig.right-triangle-ratios', 'set.recover-set',
        'function.composition-inverse', 'log.equation-advanced', 'function.composition-inverse', 'calculus.limits-continuity', 'sequence.geometric-tricks',
        'stats.central', 'calculus.limits-continuity', 'function.piecewise', 'entrance.percent-after-adding', 'matrix.matrix-equation',
    ),
    2563: (  # items 1–45
        'logic.deduce-values', 'logic.quantifier-real', 'set.identities', 'function.relation-pairs', 'set.three-set-formula',
        'trig.reduction', 'trig.inverse-compose', 'trig.identity-reduce', 'log.inequality', 'line.linear-programming',
        'series.sequence-limit', 'function.composition-inverse', 'stats.data-from-conditions', 'expeq.advanced', 'stats.presentation',
        'function.composition-inverse', 'calculus.definite-integral-properties', 'conic.standard-forms', 'log.equation-advanced', 'line.point-distance',
        'vector.cross-product', 'vector.identities', 'ineq.integer-count', 'abs.inequality', 'complex.equation-parts',
        'probability.draw-together', 'counting.permutation', 'calculus.limits-continuity', 'real.order-properties', 'stats.spread',
        'series.infinite-geometric', 'matrix.det-properties', 'calculus.accumulation', 'calculus.limits-continuity', 'stats.regression-line',
        'log.equation-advanced', 'trig.unit-circle-values', 'sequence.arithmetic', 'function.piecewise', 'sequence.arithmetic',
        'calculus.extrema-basics', 'conic.general-form', 'matrix.adjugate', 'sequence.terms', 'random.normal-table',
    ),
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


def apply(plan, new_files, new_units, cover):
    """Add units and claims; ``plan`` holds (unit id, tag) pairs, ``cover`` unit -> set keys."""
    files = {}
    for stem, data in new_files.items():
        if not (KNOW / f'{stem}.json').exists():
            (KNOW / f'{stem}.json').write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n')
    for p in sorted(KNOW.glob('*.json')):
        text = p.read_text()
        files[p.stem] = [p, text, json.loads(text), False]
    for stem, units in new_units.items():
        entry = files[stem]
        have = {u['id'] for u in entry[2]['units']}
        for u in units:
            if u['id'] not in have:
                entry[2]['units'].append(dict(u))
                entry[3] = True
    owner = {u['id']: stem for stem, e in files.items() for u in e[2]['units']}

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

    for uid, keys in cover.items():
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
    print(f'{len(tags)} questions, {len(plan)} claims; {written} files written')


if __name__ == '__main__':
    apply([('math.' + uid, tag(year, n)) for year, units in OWN.items()
           for n, joined in enumerate(units, 1) for uid in joined.split('+')], NEW_FILES, NEW_UNITS, COVER)
