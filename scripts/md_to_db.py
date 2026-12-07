#!/usr/bin/env python3
"""Bangun file SQLite dari data terjemahan Markdown (tanpa teks Arab).

Pemakaian:
  python scripts/md_to_db.py --out ibnu_katsir_id_full.db

Tabel: blocks (peta blok -> ayat), ayah_block (ayat -> blok), translations (teks Indonesia).
Untuk teks Arab, gunakan sumber eksternal: lihat docs/SUMBER-ARAB.md."""
import os, sys, sqlite3, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mdlib import *

ap = argparse.ArgumentParser()
ap.add_argument('--out', required=True)
ap.add_argument('--id', default=os.path.join(ROOT, 'data/id'))
a = ap.parse_args()
surahs, juz = load_meta()
SZ = [s['ayah_count'] for s in surahs]

if os.path.exists(a.out): os.remove(a.out)
c = sqlite3.connect(a.out)
c.executescript("""
CREATE TABLE blocks(id INTEGER PRIMARY KEY, ayat TEXT, surah INT, ayah_from INT, ayah_to INT);
CREATE TABLE ayah_block(surah INT, ayah INT, block_id INT, PRIMARY KEY(surah, ayah));
CREATE TABLE translations(block_id INT PRIMARY KEY, lang TEXT DEFAULT 'id', text TEXT, model TEXT, status TEXT DEFAULT 'pending', updated_at TEXT);
CREATE INDEX ix_ab_block ON ayah_block(block_id);""")

n = nskip = 0; ab = []
for at, text, p, ln in parse_many(a.id):
    if not text.strip():
        nskip += 1; continue
    bid = int(at['id'])
    s, x, es, ex = parse_ayat(at['ayat'])
    c.execute("INSERT INTO blocks VALUES(?,?,?,?,?)", (bid, at['ayat'], s, x, ex))
    while (s, x) <= (es, ex):
        ab.append((s, x, bid))
        x += 1
        if x > SZ[s - 1]: s, x = s + 1, 1
        if s > 114: break
    c.execute("INSERT INTO translations VALUES(?,?,?,?,?,?)",
              (bid, at.get('lang', 'id'), text, at.get('model', 'manual'), at.get('status', 'done'),
               (at['updated'].replace('T', ' ') if 'updated' in at else None)))
    n += 1
c.executemany("INSERT OR REPLACE INTO ayah_block VALUES(?,?,?)", ab)
c.commit(); c.execute("VACUUM"); c.close()
print(f"{n} blok | ayah_block: {len(ab)} | dilewati: {nskip} -> {a.out}")
