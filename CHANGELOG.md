# Riwayat Perubahan

Format mengikuti [Keep a Changelog](https://keepachangelog.com/id-ID/1.1.0/); versi data memakai semver.

## [Belum dirilis]
- **Teks Arab dihapus** dari repositori (`data/ar/`, `fix_chars.py`). API hanya varian `id/` (varian `ar/` dan `all/` dihapus; kunci `ar` tidak ada lagi). Skema SQLite: tanpa teks Arab (`blocks`, `ayah_block`, `translations`). Sumber Arab eksternal didokumentasikan di `docs/SUMBER-ARAB.md`.
- Lisensi terjemahan Indonesia ditetapkan CC BY-SA 4.0; `meta.json` memuat kunci `license`.
- Contoh klien (curl, JavaScript, Python, Dart), demo browser di `/demo/`, `scripts/smoke_live.py`, dan daftar periksa peluncuran (`docs/LAUNCH.md`).
- Workflow Terbitkan menjalankan uji asap setelah deploy Pages.

## [0.1.0] - belum dirilis
- Data awal: 1.911 blok terjemahan Indonesia (6.236 ayat, 114 surat).
- Skrip validasi, pembangun database, dan pembangun API statis.
- Pembangun Markdown bacaan per surat (`baca/`), workflow CI (validasi, Pages, Release), templat isu dan pull request.
