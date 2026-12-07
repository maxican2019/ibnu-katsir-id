#!/usr/bin/env bash
# Contoh memanggil API dengan curl. Ubah BASE bila memakai salinan lokal atau mirror.
BASE="${BASE:-https://maxican2019.github.io/ibnu-katsir-id/api/v1}"

echo "== Info dataset"
curl -s "$BASE/meta.json" | head -c 600; echo

echo "== Ayat 2:255 -> blok (dua langkah: ayat lalu blok)"
curl -s "$BASE/all/ayah/2/255.json"; echo
curl -s "$BASE/all/block/166.json" | head -c 400; echo " ..."

echo "== Surat Al-Fatihah, terjemahan saja"
curl -s "$BASE/id/surah/1.json" | head -c 400; echo " ..."
