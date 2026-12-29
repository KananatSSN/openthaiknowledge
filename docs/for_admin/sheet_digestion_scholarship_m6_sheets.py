"""Write ``sheet.json`` for the government-scholarship ม.ปลาย mathematics sheets (re-runnable).

Solvers: ``otk/sheets/scholar<bank number>_math/qNN.py``. The rest of each record comes from the bank digest, the solver's
docstring (title) and the unit that claims the item's tag (topic). The papers have no key.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_scholarship_m6_sheets.py``
"""
import importlib
import json

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level/secondary-6'
# bank number -> year of the scholarship
PAPERS = {30662: 'พ.ศ. 2568', 29093: 'พ.ศ. 2569'}
EXTRA = {
    (30662, 3): 'เงื่อนไขที่พิมพ์ไม่พอให้ได้คำตอบเดียว (P = kx² + 5 − 25k ใช้ได้ทุก k < 5/9); คำตอบใช้ P(x) เป็นกำลังสองของพหุนามดีกรีหนึ่ง',
    (29093, 12): 'ตัวถูกบวกในสัญลักษณ์ Σ พิมพ์ p^k; ใช้ผลบวกที่เขียนกระจาย p^k + … + p^(2k)',
}


def build(number):
    year = PAPERS[number]
    sheet_id = f'scholar{number}_math'
    pdf, = (base.BANK / FOLDER).glob(f'{number}-*.pdf')
    rel = pdf.relative_to(base.BANK).as_posix()
    digest = json.loads((base.BANK / '_digest' / rel).with_suffix('.json').read_text())
    pkg = base.ROOT / 'otk' / 'sheets' / sheet_id
    topics, items = base.topics_by_tag(), []
    for it in digest['items']:
        n = it['number']
        choices = '  '.join(f'({k}) {v}' for k, v in it.get('choices', {}).items())
        extra = f'; {EXTRA[number, n]}' if (number, n) in EXTRA else ''
        source = f'ข้อ {(n + 2) // 3}.{(n - 1) % 3 + 1} ในเอกสาร; ไม่มีเฉลย คำตอบมาจากการคำนวณสองทางที่ตรงกัน'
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
            'note': source + extra,
        })
    sheet = {
        'sheet_id': sheet_id,
        'title': f'การสอบแข่งขันเพื่อรับทุนรัฐบาล วิชาคณิตศาสตร์ ระดับมัธยมศึกษาตอนปลาย ({year})',
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ม.6',
        'note': base.NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items')


if __name__ == '__main__':
    for number in PAPERS:
        build(number)
