#!/usr/bin/env python3
"""Bangun API JSON statis dari data Markdown.

  python scripts/build_api.py --out dist            # menulis dist/api/v1/...
  python scripts/build_api.py --out dist --ayah inline    # berkas ayat memuat teks blok (±670 MB total)

Keluaran deterministik (kunci terurut, UTF-8, tanpa cap waktu kecuali --stamp / SOURCE_DATE_EPOCH)."""
import os, sys, json, shutil, argparse, math, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mdlib import *

ap = argparse.ArgumentParser()
ap.add_argument('--out', default=os.path.join(ROOT, 'dist'))
ap.add_argument('--ayah', choices=['inline', 'pointer'], default='pointer',
                help='inline: berkas ayat memuat teks blok; pointer: hanya id blok + tautan')
ap.add_argument('--langs', default='ar,id,all')
a = ap.parse_args()

cfg = json.load(open(os.path.join(ROOT, 'config/project.json'), encoding='utf-8'))
nt = json.load(open(os.path.join(ROOT, 'config/notice.json'), encoding='utf-8'))
VERSION = open(os.path.join(ROOT, 'VERSION')).read().strip()
surahs, juz = load_meta()
data = load_dataset()
TOTAL = len(data)
PER = cfg['per_page']
LANGS = a.langs.split(',')
BASE = os.path.join(a.out, cfg['api_base_path'])
if os.path.isdir(BASE): shutil.rmtree(BASE)
written = {'files': 0, 'bytes': 0}

NOTICE = {
    'disclaimer': nt['disclaimer'],
    'attribution': nt['attribution'].format(name=cfg['name'], repo_url=cfg['repo_url'], data_version=VERSION),
    'terms': f"{cfg['repo_url']}/blob/main/{nt['terms_path']}",
}

def dump(rel, obj, pretty=False):
    p = os.path.join(BASE, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    s = json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=1 if pretty else None,
                   separators=None if pretty else (',', ':'))
    with open(p, 'w', encoding='utf-8', newline='\n') as f: f.write(s + '\n')
    written['files'] += 1; written['bytes'] += len(s.encode('utf-8')) + 1

def rng(b):
    s, x, es, ex = parse_ayat(b['ayat'])
    return s, x, es, ex

def block_obj(b, lang):
    s, x, es, ex = rng(b)
    j1, j2 = juz_of(juz, s, x), juz_of(juz, es, ex)
    o = {'id': b['id'], 'surah': s, 'ayah_from': x, 'ayah_to': ex,
         'juz': j1 if j1 == j2 else [j1, j2], 'crosses_juz': j1 != j2, 'ayat': b['ayat']}
    if lang in ('ar', 'all'):
        o['ar'] = {'text': b['ar'], 'chars': len(b['ar'])}
    if lang in ('id', 'all'):
        i = b['idn']
        o['id_text'] = {'text': i['text'], 'status': i['status'], 'model': i['model'], 'updated': i['updated']}
        o['review'] = 'machine'
    if lang == 'id':
        o['id'] = b['id']
    return o

# 'id' dipakai untuk nomor blok DAN (varian all) untuk teks Indonesia -> pisahkan agar tidak bentrok
def finalize(o, lang):
    if 'id_text' in o:
        o['indonesia'] = o.pop('id_text')
    return o

def B(bid, lang): return finalize(block_obj(data[bid], lang), lang)

def blk_link(bid, lang): return f'{lang}/block/{bid}.json'

ids = sorted(data)
by_surah = {n: [] for n in range(1, 115)}
by_juz = {k: [] for k in range(1, 31)}
ayah_to_block = {}
for bid in ids:
    s, x, es, ex = rng(data[bid])
    cur = (s, x)
    sz = {t['number']: t['ayah_count'] for t in surahs}
    while cur <= (es, ex):
        ayah_to_block[cur] = bid
        n, y = cur
        y += 1
        if y > sz[n]: n, y = n + 1, 1
        cur = (n, y)
        if n > 114: break
    for sn in range(s, es + 1): by_surah[sn].append(bid)
    j1, j2 = juz_of(juz, s, x), juz_of(juz, es, ex)
    for k in range(j1, j2 + 1): by_juz[k].append(bid)
assert len(ayah_to_block) == 6236, len(ayah_to_block)

total_pages = math.ceil(TOTAL / PER)
for lang in LANGS:
    for bid in ids:
        o = B(bid, lang)
        o['links'] = {'prev': blk_link(bid - 1, lang) if bid > 1 else None,
                      'next': blk_link(bid + 1, lang) if bid < TOTAL else None,
                      'surah': f'{lang}/surah/{o["surah"]}.json',
                      'page': f'{lang}/blocks/page-{(bid - 1) // PER + 1}.json'}
        if data[bid].get('idn'):
            o['links']['edit_id'] = f"{cfg['repo_url']}/blob/main/data/id/{data[bid]['idn']['file']}"
        if data[bid].get('ar_file'):
            o['links']['edit_ar'] = f"{cfg['repo_url']}/blob/main/data/ar/{data[bid]['ar_file']}"
        dump(f'{lang}/block/{bid}.json', {'block': o, 'notice': NOTICE})
    for n in range(1, 115):
        sm = surahs[n - 1]
        dump(f'{lang}/surah/{n}.json', {'surah': sm, 'blocks': [B(b, lang) for b in by_surah[n]], 'notice': NOTICE})
    for k in range(1, 31):
        jm = juz[k - 1]
        dump(f'{lang}/juz/{k}.json', {'juz': jm, 'blocks': [B(b, lang) for b in by_juz[k]], 'notice': NOTICE})
    for p in range(1, total_pages + 1):
        chunk = ids[(p - 1) * PER:p * PER]
        dump(f'{lang}/blocks/page-{p}.json', {
            'page': p, 'per_page': PER, 'total_pages': total_pages, 'total_blocks': TOTAL,
            'prev': f'{lang}/blocks/page-{p - 1}.json' if p > 1 else None,
            'next': f'{lang}/blocks/page-{p + 1}.json' if p < total_pages else None,
            'blocks': [B(b, lang) for b in chunk], 'notice': NOTICE})
    for (s, x), bid in sorted(ayah_to_block.items()):
        bo = B(bid, lang)
        shared = bo['ayah_from'] != bo['ayah_to'] or bo['surah'] != bo['surah']
        o = {'surah': s, 'ayah': x, 'block_id': bid, 'shared_block': shared,
             'ayah_from': bo['ayah_from'], 'ayah_to': bo['ayah_to'], 'block_url': blk_link(bid, lang), 'notice': NOTICE}
        if a.ayah == 'inline': o['block'] = bo
        dump(f'{lang}/ayah/{s}/{x}.json', o)

# daftar dan meta
for s in surahs:
    s['block_ids'] = [by_surah[s['number']][0], by_surah[s['number']][-1]]
dump('surah.json', {'surahs': surahs, 'notice': NOTICE}, pretty=True)
dump('juz.json', {'juz': [dict(j, block_ids=[by_juz[j['juz']][0], by_juz[j['juz']][-1]]) for j in juz], 'notice': NOTICE}, pretty=True)
stamp = os.environ.get('SOURCE_DATE_EPOCH')
meta = {'name': cfg['name'], 'api_version': 'v1', 'data_version': VERSION,
        'generated_at': (datetime.datetime.fromtimestamp(int(stamp), datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ') if stamp else None),
        'edition': cfg['edition'], 'counts': {'blocks': TOTAL, 'ayah': 6236, 'surah': 114, 'juz': 30, 'per_page': PER, 'total_pages': total_pages},
        'langs': LANGS, 'ayah_mode': a.ayah, 'repo_url': cfg['repo_url'],
        'endpoints': {'surah_list': 'surah.json', 'juz_list': 'juz.json',
                      'surah': '{lang}/surah/{1-114}.json', 'ayah': '{lang}/ayah/{surah}/{ayah}.json',
                      'juz': '{lang}/juz/{1-30}.json', 'block': '{lang}/block/{1-%d}.json' % TOTAL,
                      'page': '{lang}/blocks/page-{1-%d}.json' % total_pages},
        'review_levels': ['machine', 'reviewed', 'verified'], 'notice': NOTICE}
dump('meta.json', meta, pretty=True)
print(f"{written['files']} berkas, {written['bytes']/1e6:.1f} MB (tanpa kompresi) -> {BASE}")
