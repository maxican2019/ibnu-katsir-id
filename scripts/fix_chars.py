#!/usr/bin/env python3
"""Perbarui atribut chars= pada file data/ar sesuai panjang teks (setelah menyunting teks Arab)."""
import re, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mdlib import ROOT, md_files
n = 0
for p in md_files(os.path.join(ROOT, 'data/ar')):
    s = open(p, encoding='utf-8', newline='').read()
    def fix(m):
        global n
        t = m.group(3)
        if int(m.group(2)) != len(t): n += 1
        return f"{m.group(1)}{len(t)}-->\n{t}\n<!--/BLOCK-->"
    new = re.sub(r'(<!--BLOCK id=\d+ edition=\S+ ayat=\S+ chars=)(\d+)-->\n(.*?)\n<!--/BLOCK-->', fix, s, flags=re.S)
    if new != s: open(p, 'w', encoding='utf-8', newline='').write(new)
print(f'{n} blok diperbarui')
