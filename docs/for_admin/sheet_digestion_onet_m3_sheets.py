"""Write ``sheet.json`` for the O-NET mathematics papers of ม.3 (re-runnable).

The rest of each record comes from the bank digest, the solver's docstring (title) and the unit that claims the item's
tag (topic).

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_onet_m3_sheets.py``
"""
import importlib
import json

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level/secondary-3'
# bank number -> (school year, month and year of the exam)
PAPERS = {928428: (2558, 'ก.พ. 2559'), 103109: (2559, 'ก.พ. 2560'), 103091: (2560, 'ก.พ. 2561'), 27072: (2562, 'ก.พ. 2563'),
          2944899: (2561, 'ก.พ. 2562'), 27076: (2563, 'มี.ค. 2564'), 2944950: (2564, 'ก.พ. 2565'), 27082: (2565, 'ก.พ. 2566'),
          13143: (2566, 'ก.พ. 2567'), 7726: (2567, 'ก.พ. 2568'), 7730: (2568, 'ไม่ระบุวันสอบ'), 26752: (2552, 'ก.พ. 2553')}
# papers with a filled-in answer sheet
KEYED = {103109, 103091, 27072, 2944899, 27076, 2944950, 27082, 13143, 7726, 7730}
# (bank number, item) -> how the item is read
NOTES = {
    (13143, 4): 'โจทย์ไม่ได้ให้สมการของพาราโบลา; อ่านว่าพาราโบลาทั้งสองมีรูปทรงเดียวกับ y = h − x² จึงได้ 2 ฟุต ตรงกับเฉลยท้ายเอกสาร',
    (7730, 6): 'ข้อเลือกใช่/ไม่ใช่สี่ข้อความ; ANSWER คือข้อความเดียวที่ถูก (6.3) ตรงกับเฉลยท้ายเอกสาร',
    (26752, 2): 'ถูกสองข้อความ: ข้อ 2 ถูกเมื่ออ่าน "ใด ๆ" ว่าทุกจำนวน และข้อ 3 เป็นสมบัติของจำนวนอตรรกยะ',
    (2944950, 5): 'ข้อ 1 ขาดทุนทั้งสองวัน จึงไม่มีกำไรให้เปรียบเทียบ; ข้อ 3 ถูกตรงกับเฉลยท้ายเอกสาร',
}


def build(number):
    sheet_id = f'onet{number}_math'
    pdf, = (base.BANK / FOLDER).glob(f'{number}-*.pdf')
    rel = pdf.relative_to(base.BANK).as_posix()
    digest = json.loads((base.BANK / '_digest' / rel).with_suffix('.json').read_text())
    pkg = base.ROOT / 'otk' / 'sheets' / sheet_id
    topics, items = base.topics_by_tag(), []
    for it in digest['items']:
        n = it['number']
        choices = '  '.join(f'({k}) {v}' for k, v in it.get('choices', {}).items())
        source = 'ต้นฉบับไม่มีเฉลย คำตอบได้จากตัวแก้และการตรวจอิสระ'
        if number in KEYED:
            source = 'คำตอบได้จากตัวแก้และการตรวจอิสระ' if (number, n) in NOTES else 'เฉลยท้ายเอกสารตรงกับตัวแก้'
        if (number, n) in NOTES:
            source += '; ' + NOTES[number, n]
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
            'note': source,
        })
    sheet = {
        'sheet_id': sheet_id,
        'title': 'O-NET คณิตศาสตร์ ม.3 ปีการศึกษา {} (สอบ {})'.format(*PAPERS[number]),
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ม.3',
        'note': base.NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items')


if __name__ == '__main__':
    for number in PAPERS:
        build(number)
