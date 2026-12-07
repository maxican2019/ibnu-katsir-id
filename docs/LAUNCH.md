# Daftar periksa peluncuran v1.0.0 (M5)

## 1. Syarat sebelum repo diumumkan

- [ ] **Lisensi Arab terverifikasi.** Baca lisensi QUL resource #22 dan asal catatan kaki Arab, lalu perbarui `LICENSE-DATA.md`. Bila hak atas teks Arab tidak jelas, jangan umumkan dulu.
- [ ] **Lisensi terjemahan Indonesia dipilih** (usulan: CC BY-SA 4.0 atau CC BY 4.0) dan ditulis di `LICENSE-DATA.md` dan `TERMS.md`.
- [ ] Teks lisensi dan `TERMS.md` ditinjau orang yang paham lisensi.
- [ ] Repo berstatus **Public**; GitHub Pages: Source = **GitHub Actions**.
- [ ] Settings → Actions → General → Workflow permissions = **Read and write** (bot `baca/`).
- [ ] `config/project.json` berisi URL repo dan Pages yang benar (sudah diisi).
- [ ] Label dibuat: `koreksi`, `perlu-tinjauan-arab`.
- [ ] Proteksi cabang `main`: wajib `Validasi` lulus dan 1 persetujuan.

## 2. Uji otomatis dan manual

- [ ] Workflow **Terbitkan** hijau (validate, build, pages, baca, smoke).
- [ ] `python scripts/smoke_live.py https://maxican2019.github.io/ibnu-katsir-id` lulus (CORS, gzip, ayat → blok, demo).
- [ ] Buka `https://maxican2019.github.io/ibnu-katsir-id/demo/` di browser desktop dan HP: pilih Al-Baqarah ayat 255, tombol Blok « » berfungsi, penafian tampil.
- [ ] Buka `baca/002-al-baqarah/index.md` dan `baca/001-al-fatihah.md` di GitHub: teks Arab rata kanan, tidak terpotong.
- [ ] PR uji dari akun lain: ubah satu kata di `data/id/`, pastikan CI berjalan dan PR yang menyentuh `data/ar/` dan `data/id/` sekaligus ditolak.
- [ ] Contoh klien jalan: `node examples/client.mjs 2 255`, `python examples/client.py 2 255`.

## 3. Merilis

```bash
echo 1.0.0 > VERSION
# edit CHANGELOG.md: ubah "[Belum dirilis]" menjadi "[1.0.0] - AAAA-BB-HH"
git commit -am "Rilis v1.0.0"
git tag v1.0.0
git push origin main --tags
```

Tag `v1.0.0` memicu Release yang melampirkan `api-v1.tar.gz` dan `ibnu_katsir_id_full.db.gz`. Tulis catatan rilis dengan penafian di bagian atas.

## 4. Mirror jsDelivr (cadangan)

jsDelivr hanya melayani berkas yang ada di cabang atau tag Git. Hasil build API (±360 MB, 25 ribu berkas) **tidak** di-commit, jadi API JSON **tidak** bisa dicerminkan lewat jsDelivr. Yang bisa:

| Isi | URL |
|---|---|
| Markdown bacaan | `https://cdn.jsdelivr.net/gh/maxican2019/ibnu-katsir-id@v1.0.0/baca/001-al-fatihah.md` |
| Sumber Indonesia | `https://cdn.jsdelivr.net/gh/maxican2019/ibnu-katsir-id@v1.0.0/data/id/` (nama berkas sesuai folder) |
| Metadata | `https://cdn.jsdelivr.net/gh/maxican2019/ibnu-katsir-id@v1.0.0/data/meta/surah.json` |

Pakai tag (`@v1.0.0`), bukan `@main`, karena `@main` di-cache lama. Cadangan untuk API: unduh `api-v1.tar.gz` dari Releases dan sajikan sendiri; basis URL klien dapat diganti lewat `BASE`.

## 5. Pengumuman (draf)

> **Tafsir Ibnu Katsir Terbuka (Arab + Indonesia)** kini tersedia di GitHub: 1.911 blok tafsir, 6.236 ayat, 114 surat. Bisa dibaca langsung di GitHub, diunduh sebagai database SQLite, atau ditarik aplikasi lewat API JSON statis tanpa server dan tanpa kunci API.
>
> Penting: terjemahan Indonesia dibuat dengan bantuan AI dan penyuntingan manual, **belum diverifikasi ulama**. Mohon dikoreksi lewat Isu atau pull request. Siapa pun yang memakai ulang data wajib menyertakan penafian dan atribusi.
>
> Repo: https://github.com/maxican2019/ibnu-katsir-id · Demo: https://maxican2019.github.io/ibnu-katsir-id/demo/ · API: https://maxican2019.github.io/ibnu-katsir-id/api/v1/meta.json

## 6. Setelah peluncuran

- Pantau Issues; tinjau koreksi pertama dari luar.
- Pantau lalu lintas Pages (batas lunak ±100 GB/bulan). Bila mendekati batas, arahkan aplikasi besar ke unduhan di Releases.
