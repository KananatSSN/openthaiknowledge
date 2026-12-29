"""Write ``sheet.json`` for the A-Level คณิตศาสตร์ประยุกต์ 2 sheets (re-runnable).

Solvers: ``otk/sheets/alevel<bank number>_math/qNN.py``. The rest of each record comes from the
bank digest, the solver's docstring (title) and the unit that claims the item's tag (topic), as
in ``sheet_digestion_wichasaman_sheets.py``.

``KEYS`` holds the printed answer keys, read from their pages: other copies of the same sitting
for the OneClickMath papers of 2566–2568, which print none, and the key inside the TCAS paper of
2569. The build stops if a key, or one of the Rathcenter worksheets, disagrees with a solver.

Usage: ``python docs/for_admin/sheet_digestion_alevel_math2_sheets.py``
"""
import importlib
import json
import re

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level/secondary-6'
YEARS = {19992: 2566, 19993: 2567, 19994: 2568, 23413: 2569}
OCM = 'ฉบับเรียบเรียงใหม่โดย OneClickMath'

# year -> (where, option numbers of items 1-25 ('-' = free marks), answers of items 26-30)
KEYS = {
    2566: ('ฉบับ 409661-A-Level-2-2566.pdf', '1514452232133414313542355', ['9', '351', '60', '0.25', '26']),
    2567: ('ฉบับ 4242573-2-A-Level-2567.pdf', '3445132434233441334452321', ['90', '0.5', '22', '193', '54']),
    2568: ('ฉบับ 5436-A-Level-2-2568.pdf', '112-5414-5211353321454332', ['511', '156', '3.25', '120', '5']),
    2569: ('เฉลยท้ายเอกสาร (PDF หน้า 27)', '4135151522521133244354243', ['0.75', '2187', '6.75', '465', '2140']),
}
# Item numbers of the 2567 copy, where its fill-in items stand in another order
MOVED = {2567: {27: 30, 28: 27, 30: 28}}
FREE = 'เฉลยของ ทปอ. ให้คะแนนฟรีทุกคน แต่ตามที่พิมพ์มีตัวเลือกที่ถูกเพียงข้อเดียว'
EXTRA = {
    (2566, 12): 'ตัวเลือกเป็นกราฟ จึงบันทึกเป็นคำบรรยาย',
    (2566, 24): 'ใช้ตำแหน่งเปอร์เซ็นไทล์ k(n + 1)/100',
    (2566, 30): 'ใช้ความแปรปรวนของประชากร (ถ้าใช้ของตัวอย่างจะได้ 39)',
    (2567, 10): 'เส้นในรูปที่พิมพ์ไม่จดกัน อ่านว่าต่อถึงกันจนแบ่งเป็น 4 ส่วนตามโจทย์',
    (2567, 14): 'คิดดอกเบี้ยทบต้นของเงินแต่ละส่วนแยกกันตามรูปแบบของตัวเลือก',
    (2567, 20): 'ถือว่านักเรียนทุกคนตอบครบทั้ง 5 ข้อ',
    (2567, 26): 'ใช้ความแปรปรวนของประชากร (ถ้าใช้ของตัวอย่างจะได้ 99)',
    (2567, 27): 'ถือว่าการโยนทั้ง 10 ครั้งทำให้โน้ตได้เหรียญครั้งละ 1 เหรียญ',
    (2568, 12): 'ฝากต้นเดือน',
    (2568, 14): 'ใช้เกณฑ์ค่าเฉลี่ย < มัธยฐาน < ฐานนิยม; ค่าความเบ้จากโมเมนต์ที่สามเป็นบวกเล็กน้อย',
    (2568, 25): 'ใช้ตำแหน่งควอร์ไทล์ r(n + 1)/4',
    (2568, 30): 'ใช้ส่วนเบี่ยงเบนมาตรฐานของประชากร',
    (2569, 2): 'ถือว่า ⊂ รวมกรณีที่เท่ากัน',
    (2569, 14): 'ตั้งแต่ปีที่ 21 ฝาก 10,000 บาทแทน 6,000 บาท',
    (2569, 28): 'ใช้ตำแหน่งควอร์ไทล์ r(n + 1)/4',
}


def worksheet_keys(year):
    """``{item: (keyed answer, worksheet)}``; an answer the text layer lost is skipped."""
    out = {}
    for p in sorted((base.BANK / '_digest' / 'mathematics').rglob('*.json')):
        text = p.read_text()
        if f'A-level 2 (มี.ค. {year}/' not in text:
            continue
        for it in json.loads(text)['items']:
            m = re.fullmatch(rf'A-level 2 \(มี\.ค\. {year}/(\d+)\)', it.get('tag') or '')
            key = re.match(r'\(?(\d+(?:\.\d+)?)', it.get('answer') or '')
            if m and key:
                assert out.setdefault(int(m[1]), (key[1], p.stem))[0] == key[1], (year, m[1], p.stem)
    return out


def note(year, it, keys):
    n, choices = it['number'], it.get('choices')

    def same(key):
        ours = it['answer'] if choices else it['answer'].split()[0]
        assert ours == (choices[key] if choices else key), (it['tag'], ours, key)
        return f'ตัวเลือก ({key}) {choices[key]}' if choices else key
    where, options, fill_in = KEYS[year]
    key = options[n - 1] if n <= 25 else fill_in[n - 26]
    at = f' ข้อ {MOVED[year][n]}' if n in MOVED.get(year, {}) else ''
    parts = [f'{where} ระบุว่าให้คะแนนฟรี' if key == '-' else f'{where}{at} เฉลยว่า {same(key)}']
    if n in keys:
        parts.append(f'ใบงาน Rathcenter "{keys[n][1]}" เฉลยว่า {same(keys[n][0])}')
    out = ('' if year == 2569 else 'เอกสารไม่มีเฉลย; ') + '; '.join(parts)
    out += f'; {FREE}' if key == '-' else '; ตัวแก้ให้คำตอบเดียวกัน'
    return out + (f"; {EXTRA[year, n]}" if (year, n) in EXTRA else '')


def build(number, year):
    sheet_id = f'alevel{number}_math'
    pdf, = (base.BANK / FOLDER).glob(f'{number}-*.pdf')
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
        'title': f'A-Level คณิตศาสตร์ประยุกต์ 2 (มี.ค. {year}) ' + ('ฉบับของ ทปอ.' if year == 2569 else OCM),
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
