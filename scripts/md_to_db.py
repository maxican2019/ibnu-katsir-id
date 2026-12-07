#!/usr/bin/env python3
"""Bangun file SQLite dari data Markdown.

Pemakaian:
  python scripts/md_to_db.py --out ibnu_katsir_id_full.db
  python scripts/md_to_db.py --out hasil.db --ar data/ar --id data/id
  python scripts/md_to_db.py --db lama.db --out hasil.db   # salin db lama lalu UPSERT

Tabel: editions, blocks, ayah_block, translations (kompatibel dengan skema lama)."""
import os, sys, sqlite3, shutil, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mdlib import *

ap = argparse.ArgumentParser()
ap.add_argument('--db'); ap.add_argument('--out', required=True)
ap.add_argument('--ar', default=os.path.join(ROOT, 'data/ar'))
ap.add_argument('--id', default=os.path.join(ROOT, 'data/id'))
a = ap.parse_args()
cfg = json.load(open(os.path.join(ROOT, 'config/project.json'), encoding='utf-8'))
EDITION = cfg['edition']
surahs, juz = load_meta()
SZ = [s['ayah_count'] for s in surahs]

if a.db:
    shutil.copyfile(a.db, a.out); c = sqlite3.connect(a.out)
else:
    if os.path.exists(a.out): os.remove(a.out)
    c = sqlite3.connect(a.out)
    c.executescript("""
    CREATE TABLE editions(slug TEXT PRIMARY KEY, lang TEXT, name TEXT, ayah_count INT, block_count INT, total_chars INT);
    CREATE TABLE blocks(id INTEGER PRIMARY KEY, edition TEXT, text TEXT, chars INT, UNIQUE(edition, id));
    CREATE TABLE ayah_block(edition TEXT, surah INT, ayah INT, block_id INT, PRIMARY KEY(edition,surah,ayah));
    CREATE TABLE translations(block_id INT PRIMARY KEY, lang TEXT DEFAULT 'id', text TEXT, model TEXT, status TEXT DEFAULT 'pending', updated_at TEXT);
    CREATE INDEX ix_ab_block ON ayah_block(block_id);""")

nar = 0; ab = []
for at, text, p, ln in parse_many(a.ar):
    bid = int(at['id'])
    if int(at['chars']) != len(text):
        raise SystemExit(f"Blok Arab {bid}: jumlah karakter tidak cocok ({at['chars']} vs {len(text)})")
    c.execute("INSERT INTO blocks(id,edition,text,chars) VALUES(?,?,?,?) ON CONFLICT(id) DO UPDATE SET text=excluded.text, chars=excluded.chars",
              (bid, at.get('edition', EDITION), text, len(text)))
    s, x, e_s, e_x = parse_ayat(at['ayat'])
    while (s, x) <= (e_s, e_x):
        ab.append((at.get('edition', EDITION), s, x, bid))
        x += 1
        if x > SZ[s - 1]: s, x = s + 1, 1
        if s > 114: break
    nar += 1
c.executemany("INSERT OR REPLACE INTO ayah_block VALUES(?,?,?,?)", ab)
c.execute("INSERT OR REPLACE INTO editions VALUES(?,?,?,?,?,(SELECT SUM(chars) FROM blocks WHERE edition=?))",
          (EDITION, 'ar', 'Tafsir Ibnu Katsir (Arab)', 6236, nar, EDITION))

nid = nskip = 0
for at, text, p, ln in parse_many(a.id):
    if not text.strip():
        nskip += 1; continue
    c.execute("INSERT INTO translations(block_id,lang,text,model,status,updated_at) VALUES(?,?,?,?,?,?) "
              "ON CONFLICT(block_id) DO UPDATE SET lang=excluded.lang,text=excluded.text,model=excluded.model,status=excluded.status,updated_at=excluded.updated_at",
              (int(at['id']), at.get('lang', 'id'), text, at.get('model', 'manual'), at.get('status', 'done'),
               (at['updated'].replace('T', ' ') if 'updated' in at else None)))
    nid += 1
c.commit(); c.execute("VACUUM"); c.close()
print(f"Arab: {nar} blok | ayah_block: {len(ab)} | Indonesia: {nid} diimpor, {nskip} dilewati -> {a.out}")
