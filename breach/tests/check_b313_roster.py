"""Check saved sheets without a browser and export the resume index to stdout."""
import csv
import hashlib
import json
import sys
from pathlib import Path

from PIL import Image

root = Path(__file__).resolve().parents[1]
evidence = root / 'evidence/b313-roster'
version = hashlib.sha256((root/'index.html').read_bytes() +
                         Path(__file__).with_name('browser_b313_roster.py').read_bytes()).hexdigest()
writer = csv.writer(sys.stdout, lineterminator='\n')
writer.writerow(['number','slug','ko','button','PC_tick','cover_tick','inner_tick','source'])
seen = set()
for n in range(1,71):
    records = []
    for width in [1280,360,656]:
        for folder in (['', 'bow'] if n == 16 else ['', 'close'] if n in (17,23) else ['']):
            path = evidence / folder / str(width) / f'{n:02}.json'
            d = json.loads(path.read_text())
            assert d['version'] == version and d['number'] == n and d['width'] == width, path
            assert list(d['casts']) == list('BSEQ'), path
            with Image.open(path.with_suffix('.jpg')) as im:
                im.load()
                assert im.size == (2458,612), (path,im.size)
            for button, cast in d['casts'].items():
                assert cast['ok'] == (n != 16 or button != 'B' or folder == 'bow'), (path,button)
            if not folder:
                records.append(d)
            elif folder == 'bow':
                records[-1]['casts']['B'] = d['casts']['B']
            else:
                assert d['casts']['B']['hit'] is not None, path
    assert len({(x['slug'],x['ko']) for x in records}) == 1
    assert d['slug'] not in seen
    seen.add(d['slug'])
    for button in 'BSEQ':
        writer.writerow([n,d['slug'],d['ko'],button,*[x['casts'][button]['hit'] for x in records],
                         'bow' if n == 16 and button == 'B' else 'base'])
