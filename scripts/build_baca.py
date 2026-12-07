#!/usr/bin/env python3
"""Bangun Markdown bacaan per surat (baca/) dari data/ar dan data/id.

  python scripts/build_baca.py [--out baca] [--max-kb 350]

Surat kecil -> baca/NNN-nama.md. Surat besar dipecah per rentang ayat (di bawah batas tampil
GitHub) -> baca/NNN-nama/AAA-BBB.md plus index.md. Keluaran deterministik.
"""
import os, sys, re, json, shutil, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mdlib import *

ap = argparse.ArgumentParser()
ap.add_argument('--out', default=os.path.join(ROOT, 'baca'))
ap.add_argument('--max-kb', type=int, default=350, help='batas ukuran per berkas (KB)')
a = ap.parse_args()

cfg = json.load(open(os.path.join(ROOT, 'config/project.json'), encoding='utf-8'))
nt = json.load(open(os.path.join(ROOT, 'config/notice.json'), encoding='utf-8'))
VERSION = open(os.path.join(ROOT, 'VERSION')).read().strip()
surahs, juz = load_meta()
data = load_dataset()
REPO = cfg['repo_url']
LIMIT = a.max_kb * 1024

ATTR = nt['attribution'].format(name=cfg['name'], repo_url=REPO, data_version=VERSION)
DISCLAIMER = f"> **Penafian.** {nt['disclaimer']}\n> {ATTR} Lihat [TERMS.md]({REPO}/blob/main/{nt['terms_path']}).\n"


def slug(name):
    s = re.sub(r"[^a-z0-9]+", '-', name.lower().replace("'", '')).strip('-')
    return s


def ayat_label(b):
    s, x, es, ex = parse_ayat(b['ayat'])
    return f'QS {s}:{x}' if (s, x) == (es, ex) else f'QS {s}:{x}-{ex}'


def render_block(b):
    out = [f"### Blok {b['id']} · {ayat_label(b)}", '']
    out += ['<div dir="rtl" lang="ar">', '', b['ar'].strip(), '', '</div>', '']
    idn = b.get('idn')
    out += [idn['text'].strip() if idn else '_(terjemahan belum tersedia)_', '']
    links = []
    if idn:
        links.append(f"[Koreksi terjemahan]({REPO}/blob/main/data/id/{idn['file']})")
    if b.get('ar_file'):
        links.append(f"[Koreksi teks Arab]({REPO}/blob/main/data/ar/{b['ar_file']})")
    links.append(f"[Laporkan kesalahan]({REPO}/issues/new?title=Blok+{b['id']}")
    links[-1] += ')'
    note = ' · '.join(links)
    meta = f"_Terjemahan: {idn['model']}, status {idn['status']}; tinjauan: machine._" if idn else ''
    out += [f'<sub>{note}</sub>', '', meta, '', '---', '']
    return '\n'.join(out)


by_surah = {n: [] for n in range(1, 115)}
for bid in sorted(data):
    s = parse_ayat(data[bid]['ayat'])[0]
    by_surah[s].append(data[bid])

if os.path.isdir(a.out):
    shutil.rmtree(a.out)
os.makedirs(a.out)

toc = []
files = 0
for sm in surahs:
    n = sm['number']
    blocks = by_surah[n]
    base = f"{n:03d}-{slug(sm['name_latin'])}"
    rendered = [(b, render_block(b)) for b in blocks]
    title = f"# Surat {n}. {sm['name_latin']} ({sm['name_ar']})"
    head = f"{title}\n\n{DISCLAIMER}\n"
    total = sum(len(r.encode('utf-8')) for _, r in rendered) + len(head.encode('utf-8'))
    if total <= LIMIT:
        path = os.path.join(a.out, base + '.md')
        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(head + '\n' + ''.join(r + '\n' for _, r in rendered))
        files += 1
        toc.append((sm, [(base + '.md', blocks)]))
        continue
    # pecah per ukuran
    chunks, cur, size = [], [], 0
    for b, r in rendered:
        rs = len(r.encode('utf-8'))
        if cur and size + rs > LIMIT - 4096:
            chunks.append(cur); cur, size = [], 0
        cur.append((b, r)); size += rs
    if cur: chunks.append(cur)
    os.makedirs(os.path.join(a.out, base))
    entries = []
    for i, ch in enumerate(chunks):
        a1 = parse_ayat(ch[0][0]['ayat'])[1]
        a2 = parse_ayat(ch[-1][0]['ayat'])[3]
        name = f'{a1:03d}-{a2:03d}.md'
        prev_l = f'[« sebelumnya]({entries_name})' if False else ''
        entries.append((name, a1, a2, [b for b, _ in ch], ch))
    for i, (name, a1, a2, bl, ch) in enumerate(entries):
        nav = ['[Daftar bagian](index.md)']
        if i > 0: nav.insert(0, f'[« {entries[i-1][0][:-3]}]({entries[i-1][0]})')
        if i < len(entries) - 1: nav.append(f'[{entries[i+1][0][:-3]} »]({entries[i+1][0]})')
        h = f"{title} — ayat {a1}–{a2}\n\n{DISCLAIMER}\n{' · '.join(nav)}\n"
        with open(os.path.join(a.out, base, name), 'w', encoding='utf-8', newline='\n') as f:
            f.write(h + '\n' + ''.join(r + '\n' for _, r in ch))
        files += 1
    idx = [title, '', DISCLAIMER, f"Surat ini dipecah menjadi {len(entries)} bagian agar tampil utuh di GitHub.", '']
    for name, a1, a2, bl, ch in entries:
        idx.append(f"- [Ayat {a1}–{a2}]({name}) (blok {bl[0]['id']}–{bl[-1]['id']})")
    with open(os.path.join(a.out, base, 'index.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(idx) + '\n')
    files += 1
    toc.append((sm, [(f'{base}/index.md', blocks)]))

lines = ['# Bacaan per surat', '', DISCLAIMER,
         'Daftar 114 surat. Setiap berkas berisi teks Arab dan terjemahan Indonesia per blok, dengan tautan koreksi.', '',
         '| No | Surat | Blok | Berkas |', '| --- | --- | --- | --- |']
for sm, ent in toc:
    bl = ent[0][1]
    lines.append(f"| {sm['number']} | {sm['name_latin']} ({sm['name_ar']}) | {bl[0]['id']}–{bl[-1]['id']} | [{ent[0][0]}]({ent[0][0]}) |")
with open(os.path.join(a.out, 'README.md'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(lines) + '\n')
files += 1
mx = max(os.path.getsize(os.path.join(dp, fn)) for dp, _, fs in os.walk(a.out) for fn in fs)
print(f'{files} berkas -> {a.out}; berkas terbesar {mx/1024:.0f} KB')
