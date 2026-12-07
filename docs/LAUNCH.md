# Daftar periksa peluncuran v1.0.0

## 1. Syarat sebelum diumumkan

- [x] Teks Arab dihapus dari repositori; API dan `baca/` hanya memuat terjemahan. Sumber eksternal didokumentasikan di `docs/SUMBER-ARAB.md`.
- [x] Lisensi terjemahan: **CC BY-SA 4.0** (`LICENSE-DATA.md`, `README.md`, `TERMS.md`, `meta.json`).
- [ ] Putuskan perlakuan terjemahan catatan kaki tahqiq `[[...]]` (ada di sebagian besar blok); lihat `LICENSE-DATA.md` bagian 2. Opsi: pertahankan dengan atribusi, atau hapus dari data publik.
- [ ] Bila ingin riwayat Git bersih dari teks Arab: buat ulang repositori dengan satu commit awal, atau bersihkan riwayat dengan `git filter-repo --path data/ar --invert-paths`. Menghapus berkas di commit baru tidak menghapusnya dari riwayat.
- [ ] Hapus artefak lama di tab Actions (run sebelumnya menyimpan artefak yang memuat teks Arab).
- [x] Pemegang hak cipta di `LICENSE` (kode MIT): icandomore.
- [x] Repo Public; Pages dari GitHub Actions; izin tulis bot untuk `baca/`.
- [ ] Label dibuat: `koreksi`.
- [ ] Proteksi cabang `main`: wajib `Validasi` lulus dan 1 persetujuan.

## 2. Uji

- [ ] Workflow **Terbitkan** hijau, termasuk job `smoke` (memastikan `ar/` dan `all/` kini 404 dan respons tanpa teks Arab).
- [ ] `python scripts/smoke_live.py https://maxican2019.github.io/ibnu-katsir-id` lulus.
- [ ] Demo `/demo/` berfungsi di desktop dan HP; aplikasi Anda sudah memakai awalan `id/` dan mengambil Arab dari sumber eksternal.
- [ ] Contoh klien jalan: `node examples/client.mjs 2 255`, `python examples/client.py 2 255`.

## 3. Merilis

```bash
echo 1.0.0 > VERSION
# edit CHANGELOG.md: ubah "[Belum dirilis]" menjadi "[1.0.0] - AAAA-BB-HH"
git commit -am "Rilis v1.0.0"
git tag v1.0.0
git push origin main --tags
```

Tag memicu Release yang melampirkan `api-v1.tar.gz` dan `ibnu_katsir_id_full.db.gz`.

## 4. Mirror jsDelivr (cadangan)

jsDelivr hanya melayani berkas yang ada di Git. Hasil build API tidak di-commit, jadi API JSON tidak bisa dicerminkan lewat jsDelivr. Yang bisa: `baca/`, `data/id/`, dan `data/meta/`, misalnya `https://cdn.jsdelivr.net/gh/maxican2019/ibnu-katsir-id@v1.0.0/baca/001-al-fatihah.md`. Pakai tag, bukan `@main`.

## 5. Pengumuman (draf)

> **Tafsir Ibnu Katsir Terbuka (Terjemahan Indonesia)** kini tersedia di GitHub: 1.911 blok tafsir, 6.236 ayat, 114 surat. Bisa dibaca di GitHub, diunduh sebagai database SQLite, atau ditarik aplikasi lewat API JSON statis tanpa server dan tanpa kunci API.
>
> Terjemahan dibuat dengan bantuan AI dan penyuntingan manual dan **belum diverifikasi ulama**. Mohon dikoreksi lewat Isu atau pull request. Teks Arab tidak disertakan. Pemakaian ulang wajib menyertakan penafian dan atribusi.
>
> Repo: https://github.com/maxican2019/ibnu-katsir-id · Demo: https://maxican2019.github.io/ibnu-katsir-id/demo/ · API: https://maxican2019.github.io/ibnu-katsir-id/api/v1/meta.json

## 6. Setelah peluncuran

- Pantau Issues; tinjau koreksi pertama dari luar.
- Pantau lalu lintas Pages (batas lunak ±100 GB/bulan); arahkan aplikasi besar ke unduhan di Releases.
