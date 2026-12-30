"""Write ``sheet.json`` for the O-NET mathematics papers of ป.6 (re-runnable).

The rest of each record comes from the bank digest, the solver's docstring (title) and the unit that claims the item's
tag (topic).

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_onet_p6_sheets.py``
"""
import importlib
import json

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level/primary-6'
# bank number -> (school year, month and year of the exam)
PAPERS = {928372: (2558, 'ก.พ. 2559'), 103102: (2559, 'ก.พ. 2560'), 103087: (2560, 'ก.พ. 2561'), 103077: (2561, 'ก.พ. 2562'),
          103064: (2562, 'ก.พ. 2563'), 3910: (2563, 'มี.ค. 2564'), 3906: (2564, 'ก.พ. 2565'), 13103: (2565, 'ก.พ. 2566'),
          3902: (2566, 'ก.พ. 2567'), 3898: (2567, 'ก.พ. 2568'), 3895: (2568, 'ม.ค. 2569')}
# papers with a filled-in answer sheet
KEYED = {103102, 103087, 103077, 103064, 3910, 3906, 13103, 3902, 3898, 3895}
# (bank number, item) -> how the item is read
NOTES = {
    (928372, 8): 'ต่อรูปโดยสะท้อนข้ามเส้นแนวตั้งที่ขอบขวาของรูปที่ระบายสี ซึ่งอยู่กลางตาราง',
    (3906, 14): 'กระดาษคำตอบระบาย 2.14 ไม่ได้ เฉลยท้ายเอกสารจึงเขียนคำตอบ 2.14 และให้คะแนนฟรี ค่าตรงกับตัวแก้',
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
        'title': 'O-NET คณิตศาสตร์ ป.6 ปีการศึกษา {} (สอบ {})'.format(*PAPERS[number]),
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ป.6',
        'note': base.NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items')


if __name__ == '__main__':
    for number in PAPERS:
        build(number)
