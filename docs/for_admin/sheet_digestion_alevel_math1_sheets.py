"""Write ``sheet.json`` for the A-Level คณิตศาสตร์ประยุกต์ 1 sheets (re-runnable).

Solvers: ``otk/sheets/alevel<bank number>_math/qNN.py``. The rest of each record comes from the
bank digest, the solver's docstring (title) and the unit that claims the item's tag (topic), as
in ``sheet_digestion_wichasaman_sheets.py``.

These OneClickMath papers print no key. ``COPIES`` holds the keys printed in other copies of the
same sittings in the bank, read from their answer pages. Copies with the same numbering are
compared here and the build stops if one disagrees; the 2566 and 2567 copies have another order
(and some other options), so their items were matched and compared by value by hand. The keys of
the Rathcenter worksheets are also compared here.

Usage: ``python docs/for_admin/sheet_digestion_alevel_math1_sheets.py``
"""
import importlib
import json
import re

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level/secondary-6'
YEARS = {19982: 2566, 19983: 2567, 19984: 2568, 19985: 2569}

# year -> (files, {our item: item in the copy})
MOVED = {
    2566: ('12-A-Level-1-2566-PDF.pdf',
           [4, 1, 2, 3, 6, 8, 9, 5, 10, 17, 18, 19, 13, 14, 11, 12, 7, 15, 16, 23, 24, 25, 21, 20, 22, 26, 27, 28, 29, 30]),
    2567: ('7-A-Level-1-2567-PDF.pdf',
           [3, 2, 13, 12, 23, 1, 8, 7, 18, 17, 19, 15, 16, 9, 10, 14, 22, 24, 5, 4, 6, None, 11, 20, 21, 27, 26, 28, 29, 30]),
}
# year -> (files, option numbers of items 1-25, answers of items 26-30)
COPIES = {
    2568: ('23521-A-Level-1-2568-30.pdf และ 4-A-Level-1-2568.pdf',
           '3444342523143214152515213', ['0.75', '25', '29', '2', '192']),
    2569: ('1-A-Level-1-2569.pdf',
           '3155454121515224313442323', ['2', '4220', '1674', '9.6', '3250']),
}
EXTRA = {
    (2566, 18): 'นับผู้เข้าพักแต่ละคนเป็นคนที่ต่างกัน',
    (2566, 21): 'ข้อความ ค สรุปไม่ได้จากแผนภาพกล่อง',
    (2566, 23): 'กราฟในฉบับนี้ไม่มีตัวเลขกำกับ อ่านพิกัดจากสัดส่วนของรูป',
    (2566, 24): 'กราฟในฉบับนี้ไม่มีตัวเลขกำกับ อ่านพิกัดจากสัดส่วนของรูป',
    (2567, 2): 'ตัวเลือกของสองฉบับต่างกัน: ฉบับนั้นเป็น (p ∧ q) → (∼q → r) ซึ่งใช้เหตุผลเดียวกัน',
    (2567, 5): 'ใช้ความแปรปรวนของประชากร',
    (2567, 10): 'ฉบับนี้พิมพ์ "x = −4, 1" ที่ถูกคือ x ≠ −4, 1 ตามฉบับอื่น',
    (2568, 25): 'ใช้เส้นสัมผัสประที่ผ่าน (1, 3) และ (7, 0); เส้นโค้งในรูปวาดมีมุมที่จุดสัมผัส',
    (2568, 30): 'ถือว่าครึ่งวันหนึ่งอ่านได้ไม่เกินหนึ่งวิชา',
}


def worksheet_keys(year):
    """``{item: (keyed answer, worksheet)}``; an answer the text layer lost is skipped."""
    out = {}
    for p in sorted((base.BANK / '_digest' / 'mathematics').rglob('*.json')):
        text = p.read_text()
        if f'A-level 1 (มี.ค. {year}/' not in text:
            continue
        for it in json.loads(text)['items']:
            m = re.fullmatch(rf'A-level 1 \(มี\.ค\. {year}/(\d+)\)', it.get('tag') or '')
            key = re.match(r'\(?(\d+(?:\.\d+)?)\b', it.get('answer') or '')
            if m and key:
                assert out.setdefault(int(m[1]), (key[1], p.stem))[0] == key[1], (year, m[1], p.stem)
    return out


def note(year, it, keys):
    n, choices = it['number'], it.get('choices')

    def same(key):
        ours = it['answer'] if choices else it['answer'].split()[0]
        assert ours == (choices[key] if choices else key), (it['tag'], ours, key)
        return f'ตัวเลือก ({key}) {choices[key]}' if choices else key
    parts = []
    if year in COPIES:
        name, options, fill_in = COPIES[year]
        parts.append(f'ฉบับ {name} เฉลยว่า {same(options[n - 1] if n <= 25 else fill_in[n - 26])}')
    elif MOVED[year][1][n - 1]:
        name, order = MOVED[year]
        parts.append(f'ฉบับ {name} ข้อ {order[n - 1]} เฉลยตรงกัน')
    if n in keys:
        parts.append(f'ใบงาน Rathcenter "{keys[n][1]}" เฉลยว่า {same(keys[n][0])}')
    assert parts, it['tag']
    out = 'เอกสารไม่มีเฉลย; ' + '; '.join(parts) + '; ตัวแก้ให้คำตอบเดียวกัน'
    return out + (f"; {EXTRA[year, n]}" if (year, n) in EXTRA else '')


def build(number, year):
    sheet_id = f'alevel{number}_math'
    pdf = next((base.BANK / FOLDER).glob(f'{number}-*-PDF-30.pdf'))
    rel = pdf.relative_to(base.BANK).as_posix()
    digest = json.loads((base.BANK / '_digest' / rel).with_suffix('.json').read_text())
    pkg = base.ROOT / 'otk' / 'sheets' / sheet_id
    topics, keys = base.topics_by_tag(), worksheet_keys(year)
    items = []
    for it in digest['items']:
        n = it['number']
        choices = '  '.join(f'({k}) {v}' for k, v in it.get('choices', {}).items())
        items.append({
            'number': n,
            'solver': f'q{n:02d}',
            'title': base.title_of(pkg / f'q{n:02d}.py', n),
            'source': it['stem'] + ('\n' + choices if choices else ''),
            'page': it['pages'][0] if it.get('pages') else 0,
            'figure': 'อ่านค่าจากรูปหรือตาราง; ดู docstring ของตัวแก้' if it.get('figure') else '',
            'figure_asset': '',
            'topic': topics[it['tag']],
            'answer': str(importlib.import_module(f'otk.sheets.{sheet_id}.q{n:02d}').ANSWER),
            'generator': '',
            'note': note(year, it, keys),
        })
    sheet = {
        'sheet_id': sheet_id,
        'title': f'A-Level คณิตศาสตร์ประยุกต์ 1 (มี.ค. {year}) ฉบับเรียบเรียงใหม่โดย OneClickMath',
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ม.6',
        'note': base.NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items, {len(keys)} keyed in worksheets')


if __name__ == '__main__':
    for number, year in YEARS.items():
        build(number, year)
