#!/usr/bin/env python3
"""Validasi data sumber. Keluar dengan kode 1 bila ada kesalahan.
Pemakaian: python scripts/validate.py [--ar data/ar] [--id data/id] [--max 50]"""
import re, os, sys, argparse, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mdlib import *

ap = argparse.ArgumentParser()
ap.add_argument('--ar', default=os.path.join(ROOT, 'data/ar'))
ap.add_argument('--id', default=os.path.join(ROOT, 'data/id'))
ap.add_argument('--max', type=int, default=50)
ap.add_argument('--total', type=int, default=1911)
a = ap.parse_args()

errs = []
def E(where, msg): errs.append(f'{where}: {msg}')

FOREIGN = re.compile(r'[\u0400-\u04FF\u4e00-\u9fff\ufffd\u200b\u200e\u200f\ufeff]')
SPELL = [
    (re.compile(r"Ta[’‘`]ala|Taala|Ta ala"), "tulis `Ta'ala`"),
    (re.compile(r"Fir[’‘`]aun|Firaun"), "tulis `Fir'aun`"),
    (re.compile(r"(?<=[^\W\d_])’(?=[^\W\d_])"), "apostrof di dalam kata harus lurus `'`"),
]

def depth_ok(t, o, c, maxd):
    d = 0
    for m in re.finditer(re.escape(o) + '|' + re.escape(c), t):
        d += 1 if m.group() == o else -1
        if d < 0 or d > maxd:
            return False
    return d == 0

def check_dir(path, kind):
    seen = {}
    for p in md_files(path):
        base = os.path.basename(p)
        raw = open(p, encoding='utf-8', newline='').read()
        if '\r' in raw: E(base, 'berisi CRLF; gunakan LF')
        nh = len(re.findall(r'^<!--BLOCK ', raw, re.M)); ne = len(re.findall(r'^<!--/BLOCK-->', raw, re.M))
        if nh != ne: E(base, f'penanda tidak seimbang ({nh} buka, {ne} tutup)')
        for ln, line in enumerate(raw.split('\n'), 1):
            if line.startswith('<!--') and line != line.rstrip(): E(f'{base}:{ln}', 'spasi di ujung penanda')
        m = re.search(r'blok(\d+)-(\d+)', base)
        lo, hi = (int(m[1]), int(m[2])) if m else (None, None)
        errors = []
        items = parse_file(p, errors)
        for pp, ln, msg in errors: E(f'{base}:{ln}', msg)
        ids = [int(at['id']) for at, _, _ in items]
        if lo is not None and ids != list(range(lo, hi + 1)):
            E(base, f'id blok {ids[:1]}..{ids[-1:]} tidak sesuai nama file ({lo}-{hi})')
        for at, text, ln in items:
            bid = int(at['id']); w = f'{base}:{ln} (blok {bid})'
            if bid in seen: E(w, f'id ganda (juga di {seen[bid]})')
            seen[bid] = base
            if 'ayat' not in at: E(w, 'atribut ayat hilang')
            else:
                try: parse_ayat(at['ayat'])
                except ValueError as ex: E(w, str(ex))
            if not text.strip(): E(w, 'teks kosong')
            if kind == 'ar' and int(at.get('chars', -1)) != len(text):
                E(w, f"chars={at.get('chars')} tetapi panjang teks {len(text)} (jalankan scripts/fix_chars.py)")
            if kind == 'id' and at.get('status') == 'pending': E(w, 'status pending')
            if not depth_ok(text, '[[', ']]', 2): E(w, 'kurung [[ ]] tidak seimbang')
            if not depth_ok(text, '﴿', '﴾', 1): E(w, 'kurung ayat ﴿ ﴾ tidak seimbang')
            if FOREIGN.search(text): E(w, 'ada aksara asing atau karakter tak terlihat (Cyrillic/CJK/U+FFFD/zero-width)')
            if re.search(r'[ \t]+\n', text): E(w, 'spasi di ujung baris')
            if kind == 'id':
                for rx, msg in SPELL:
                    mm = rx.search(text)
                    if mm: E(w, f"ejaan: '{mm.group()}' -> {msg}")
    return seen

ar = check_dir(a.ar, 'ar'); idn = check_dir(a.id, 'id')
for name, s in (('Arab', ar), ('Indonesia', idn)):
    miss = sorted(set(range(1, a.total + 1)) - set(s))
    if miss: E(name, f'blok hilang: {miss[:20]}{"..." if len(miss) > 20 else ""} (total {len(miss)})')
# ayat Arab == ayat Indonesia
arat = {int(at['id']): at['ayat'] for at, _, _, _ in parse_many(a.ar)}
for at, _, p, ln in parse_many(a.id):
    if 'ayat' in at and arat.get(int(at['id'])) not in (None, at['ayat']):
        E(f"{os.path.basename(p)}:{ln}", f"ayat {at['ayat']} != Arab {arat[int(at['id'])]}")

if errs:
    print(f'GAGAL: {len(errs)} masalah')
    for e in errs[:a.max]: print(' -', e)
    if len(errs) > a.max: print(f' ... dan {len(errs) - a.max} lainnya')
    sys.exit(1)
print(f'OK: {len(ar)} blok Arab, {len(idn)} blok Indonesia')
