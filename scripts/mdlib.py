"""Pustaka bersama: baca file Markdown berpenanda blok, metadata surat/juz."""
import re, os, glob, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HDR = re.compile(r'^<!--BLOCK (.*?)-->$')
END = '<!--/BLOCK-->'
AYAT = re.compile(r'(\d+):(\d+)(?:-(?:(\d+):)?(\d+))?$')


def md_files(path):
    if os.path.isdir(path):
        return sorted(glob.glob(os.path.join(path, '*.md')))
    return sorted(glob.glob(path)) or [path]


def parse_file(path, errors=None):
    """Kembalikan daftar (atribut, teks, nomor_baris_header). Toleran terhadap CRLF dan spasi
    di ujung penanda. Blok tanpa penutup dicatat ke `errors` (bila diberikan) lalu dilewati."""
    with open(path, encoding='utf-8', newline='') as f:
        lines = f.read().replace('\r\n', '\n').split('\n')
    out, i = [], 0
    while i < len(lines):
        m = HDR.match(lines[i].rstrip())
        if m:
            attrs = dict(re.findall(r'(\w+)=(\S+)', m.group(1)))
            j = i + 1
            while j < len(lines) and lines[j].rstrip() != END and not lines[j].startswith('<!--BLOCK '):
                j += 1
            if j >= len(lines) or lines[j].rstrip() != END:
                if errors is not None:
                    errors.append((path, i + 1, f"blok {attrs.get('id')} tanpa {END}"))
                i += 1
                continue
            out.append((attrs, '\n'.join(lines[i + 1:j]), i + 1))
            i = j
        i += 1
    return out


def parse_many(path):
    res = []
    for p in md_files(path):
        for attrs, text, ln in parse_file(p):
            res.append((attrs, text, p, ln))
    return res


def parse_ayat(s):
    """'2:8-2:9' / '2:4' / '2:4-6' -> (surat_awal, ayat_awal, surat_akhir, ayat_akhir)"""
    m = AYAT.match(s)
    if not m:
        raise ValueError(f'format ayat tidak dikenal: {s}')
    a, b = int(m[1]), int(m[2])
    return a, b, int(m[3] or a), int(m[4] or b)


def load_meta():
    with open(os.path.join(ROOT, 'data/meta/surah.json'), encoding='utf-8') as f:
        surahs = json.load(f)['surahs']
    with open(os.path.join(ROOT, 'data/meta/juz.json'), encoding='utf-8') as f:
        juz = json.load(f)['juz']
    return surahs, juz


def juz_of(juz, s, a):
    r = 0
    for j in juz:
        if (s, a) >= (j['start']['surah'], j['start']['ayah']):
            r = j['juz']
    return r


def load_dataset(ar_dir=None, id_dir=None):
    """Gabungkan data Arab dan Indonesia per id blok."""
    ar_dir = ar_dir or os.path.join(ROOT, 'data/ar')
    id_dir = id_dir or os.path.join(ROOT, 'data/id')
    blocks = {}
    for attrs, text, p, ln in parse_many(ar_dir):
        bid = int(attrs['id'])
        blocks[bid] = {'id': bid, 'ayat': attrs['ayat'], 'ar': text, 'ar_file': os.path.basename(p),
                       'idn': None}
    for attrs, text, p, ln in parse_many(id_dir):
        bid = int(attrs['id'])
        b = blocks.setdefault(bid, {'id': bid, 'ayat': attrs.get('ayat'), 'ar': None})
        b['idn'] = {'text': text, 'status': attrs.get('status', 'done'),
                    'model': attrs.get('model', 'manual'),
                    'updated': (attrs['updated'].replace('T', ' ') if 'updated' in attrs else None),
                    'file': os.path.basename(p)}
    return blocks
