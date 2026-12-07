#!/usr/bin/env python3
"""Uji hasil build API: struktur, cakupan, dan keberadaan `notice` di setiap berkas JSON.
  python scripts/check_api.py dist"""
import os, sys, json, glob
root = sys.argv[1] if len(sys.argv) > 1 else 'dist'
B = os.path.join(root, 'api/v1')
fails = []
def need(c, m):
    if not c: fails.append(m)
def J(rel): return json.load(open(os.path.join(B, rel), encoding='utf-8'))

meta = J('meta.json'); N = meta['counts']['blocks']; PAGES = meta['counts']['total_pages']
need(N == 1911 and meta['counts']['ayah'] == 6236, 'jumlah di meta.json salah')
need(meta.get('notice', {}).get('disclaimer'), 'meta tanpa disclaimer')
need(len(J('surah.json')['surahs']) == 114 and len(J('juz.json')['juz']) == 30, 'daftar surat/juz salah')

# notice di setiap berkas
nofile = 0; total = 0
for p in glob.glob(os.path.join(B, '**/*.json'), recursive=True):
    total += 1
    d = json.load(open(p, encoding='utf-8'))
    if 'notice' not in d: nofile += 1; fails.append(f'tanpa notice: {os.path.relpath(p, B)}') if nofile < 5 else None
print('berkas JSON diperiksa:', total)

for lang in meta['langs']:
    # blok
    seen = set()
    for p in range(1, PAGES + 1):
        pg = J(f'{lang}/blocks/page-{p}.json')
        need(pg['total_pages'] == PAGES and pg['page'] == p, f'{lang} page {p} metadata')
        need((pg['next'] is None) == (p == PAGES) and (pg['prev'] is None) == (p == 1), f'{lang} page {p} tautan')
        for b in pg['blocks']:
            seen.add(b['id'])
            need('ar' in b if lang != 'id' else 'ar' not in b, f'{lang} blok {b["id"]} kolom ar')
            need('indonesia' in b if lang != 'ar' else 'indonesia' not in b, f'{lang} blok {b["id"]} kolom indonesia')
    need(seen == set(range(1, N + 1)), f'{lang}: paging tidak mencakup semua blok')
    # surat: semua ayat tertutup
    for n in (1, 2, 36, 114):
        s = J(f'{lang}/surah/{n}.json'); cnt = s['surah']['ayah_count']
        cov = set()
        for b in s['blocks']:
            for x in range(b['ayah_from'], b['ayah_to'] + 1):
                if b['surah'] == n: cov.add(x)
        need(cov == set(range(1, cnt + 1)), f'{lang} surat {n}: ayat tidak tercakup penuh')
    # ayat -> blok
    for (s, a_) in [(1, 1), (2, 255), (2, 286), (114, 6), (36, 1)]:
        ay = J(f'{lang}/ayah/{s}/{a_}.json')
        need(ay['ayah_from'] <= a_ <= ay['ayah_to'], f'{lang} ayat {s}:{a_} di luar rentang blok')
        blk = J(ay['block_url'])['block']
        need(blk['id'] == ay['block_id'], f'{lang} ayat {s}:{a_} penunjuk blok salah')
    # juz
    j30 = J(f'{lang}/juz/30.json'); need(j30['blocks'][0]['surah'] == 78 and j30['blocks'][-1]['surah'] == 114, f'{lang} juz 30')
    allb = set()
    for k in range(1, 31): allb |= {b['id'] for b in J(f'{lang}/juz/{k}.json')['blocks']}
    need(allb == set(range(1, N + 1)), f'{lang}: juz tidak mencakup semua blok')
print('GAGAL' if fails else 'OK', len(fails))
for f in fails[:30]: print(' -', f)
sys.exit(1 if fails else 0)
