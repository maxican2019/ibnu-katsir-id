#!/usr/bin/env python3
"""Uji asap terhadap API yang sudah terbit (atau salinan lokal).

  python scripts/smoke_live.py https://maxican2019.github.io/ibnu-katsir-id
  python scripts/smoke_live.py http://localhost:8000 --no-cors
"""
import sys, json, gzip, argparse, urllib.request, urllib.error

ap = argparse.ArgumentParser()
ap.add_argument('site')
ap.add_argument('--no-cors', action='store_true')
a = ap.parse_args()
site = a.site.rstrip('/')
B = site + '/api/v1/'
fails = []


def fetch(url, gz=False):
    headers = {'User-Agent': 'smoke-live/1.0'}
    if gz:
        headers.update({'Accept-Encoding': 'gzip', 'Origin': 'https://contoh.invalid'})
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.headers, r.read()


def need(c, m):
    print(('  ok  ' if c else ' GAGAL'), m)
    if not c:
        fails.append(m)


try:
    st, h, body = fetch(B + 'meta.json', gz=True)
    raw = gzip.decompress(body) if h.get('Content-Encoding') == 'gzip' else body
    meta = json.loads(raw)
    need(st == 200 and meta['counts']['blocks'] == 1911, 'meta.json: 1.911 blok')
    need('<repo>' not in json.dumps(meta) and '<pengguna>' not in json.dumps(meta), 'meta.json tanpa placeholder')
    need(bool(meta.get('notice', {}).get('disclaimer')), 'meta.json memuat penafian')
    if not a.no_cors:
        need(h.get('Access-Control-Allow-Origin') in ('*', 'https://contoh.invalid'), 'header CORS terbuka')
    print('  info data_version =', meta['data_version'], '| ayah_mode =', meta['ayah_mode'])

    for lang in ('ar', 'id', 'all'):
        s, _, b = fetch(B + f'{lang}/ayah/2/255.json')
        ay = json.loads(b)
        block_rel = ay['block_url'].lstrip('/')
        if block_rel.startswith('api/v1/'):
            block_rel = block_rel[len('api/v1/'):]
        s2, _, b2 = fetch(B + block_rel)
        blk = json.loads(b2)
        need(blk['block']['id'] == ay['block_id'] and 'notice' in blk, f'{lang}: ayat 2:255 -> blok {ay["block_id"]} + notice')

    s, h, b = fetch(B + 'id/surah/2.json', gz=True)
    if not a.no_cors:
        need(h.get('Content-Encoding') == 'gzip', f'id/surah/2.json dikirim gzip ({len(b)//1024} KB di kabel)')

    s, _, b = fetch(site + '/demo/index.html')
    need(s == 200 and b'Tafsir Ibnu Katsir' in b, 'halaman demo /demo/ tersedia')
except urllib.error.HTTPError as e:
    need(False, f'HTTP {e.code} pada {e.url}')
except (urllib.error.URLError, KeyError, ValueError) as e:
    need(False, f'galat: {e}')

print('GAGAL' if fails else 'OK', len(fails))
sys.exit(1 if fails else 0)
