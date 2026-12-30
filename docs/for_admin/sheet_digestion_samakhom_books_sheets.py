"""Write ``sheet.json`` for the Mathematical Association's yearly contest books, upper secondary (re-runnable).

The rest of each record comes from the bank digest, the solver's docstring (title) and the unit that claims the item's
tag (topic).

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_samakhom_books_sheets.py``
"""
import importlib
import json

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level/upper-secondary'
# bank number -> (year, first item, last item, PDF pages of the worked solutions), newest year first
PAPERS = {
    10089: ((2545, 1, 30, '124–144'), (2544, 31, 60, '99–118'), (2543, 61, 96, '69–92'), (2542, 97, 131, '42–60'),
            (2541, 132, 166, '14–34')),
    9475: ((2540, 95, 129, '95–120'), (2539, 48, 94, '59–86'), (2538, 1, 47, '18–47')),
}
EXTRA = {
    (10089, 137): 'โจทย์ขัดแย้งในตัวเอง: 3A² − 5A − 2I = 0 ให้ det(A) = 80 ไม่ได้ คำตอบได้จาก B = (3/2)A',
    (9475, 49): 'ต้นฉบับพิมพ์ช่วงเป็น −2 ≤ x ≤ 23 แก้เป็น −2 ≤ x ≤ 2',
    (9475, 93): 'มีสองคำตอบ และเฉลยให้ไว้ทั้งสองค่า',
}


def build(number):
    sheet_id = f'samakhom{number}_math'
    pdf, = (base.BANK / FOLDER).glob(f'{number}-*.pdf')
    rel = pdf.relative_to(base.BANK).as_posix()
    digest = json.loads((base.BANK / '_digest' / rel).with_suffix('.json').read_text())
    pkg = base.ROOT / 'otk' / 'sheets' / sheet_id
    years = f'พ.ศ. {PAPERS[number][-1][0]}–{PAPERS[number][0][0]}'
    topics, items = base.topics_by_tag(), []
    for it in digest['items']:
        n = it['number']
        choices = '  '.join(f'({k}) {v}' for k, v in it.get('choices', {}).items())
        year, first, _, pages = next(row for row in PAPERS[number] if row[1] <= n <= row[2])
        source = f'ข้อ {n - first + 1} ของปี {year}; เฉลยในเล่ม (PDF หน้า {pages}) ตรงกับตัวแก้'
        extra = f'; {EXTRA[number, n]}' if (number, n) in EXTRA else ''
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
        'title': f'ข้อสอบแข่งขันคณิตศาสตร์ สมาคมคณิตศาสตร์แห่งประเทศไทยฯ ระดับมัธยมศึกษาตอนปลาย ({years})',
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
