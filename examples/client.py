#!/usr/bin/env python3
"""Klien contoh tanpa dependensi. Pakai: python examples/client.py 2 255
Penafian dan atribusi dari `notice` WAJIB ditampilkan bila isi dipublikasikan ulang."""
import json, os, sys
from urllib.parse import urljoin
from urllib.request import urlopen

BASE = os.environ.get('BASE', 'https://maxican2019.github.io/ibnu-katsir-id/api/v1/')
if not BASE.endswith('/'):
    BASE += '/'


def get(path):
    with urlopen(urljoin(BASE, path)) as r:
        return json.load(r)


def get_ayah(surah, ayah, lang='all'):
    a = get(f'{lang}/ayah/{surah}/{ayah}.json')
    b = get(a['block_url'])
    return b['block'], b['notice']


if __name__ == '__main__':
    s, a = (int(x) for x in (sys.argv[1:3] or [1, 1]))
    blok, notice = get_ayah(s, a)
    print(f"QS {s}:{a} (blok {blok['id']}, tinjauan: {blok['review']})")
    print(blok['indonesia']['text'][:400], '...')
    print('\n' + notice['disclaimer'] + '\n' + notice['attribution'])
