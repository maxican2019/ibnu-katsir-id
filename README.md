<h1 align="center">بِسْمِ اللَّهِ الرَّحْمَنِ الرَّحِيمِ</h1>

# Tafsir Ibnu Katsir Terbuka (Arab + Indonesia)

> **Penafian.** Terjemahan Indonesia pada data ini dihasilkan dengan bantuan kecerdasan buatan (AI) dan penyuntingan manual, dan **belum diverifikasi sepenuhnya oleh ahli tafsir atau ahli bahasa Arab**. Teks dapat mengandung kesalahan; rujuklah kitab asli dan ulama untuk hal yang penting.
> Siapa pun yang memakai ulang data ini wajib mencantumkan penafian dan atribusi di atas; lihat [TERMS.md](TERMS.md).

Repositori ini menyimpan **Tafsir Ibnu Katsir** lengkap: 1.911 blok tafsir yang mencakup 6.236 ayat dalam 114 surat, dengan teks Arab dan terjemahan Indonesia. Data bisa dibaca langsung di GitHub, diunduh sebagai database, atau ditarik oleh aplikasi apa pun lewat **API JSON statis** (tanpa server dan tanpa kunci API).

## Untuk pembaca

- Teks tersimpan dalam berkas Markdown sehingga bisa dibaca langsung di GitHub:
  - Terjemahan Indonesia: folder [`data/id/`](data/id) (10 blok per berkas).
  - Teks Arab: folder [`data/ar/`](data/ar).
- Satu **blok** adalah satu bagian tafsir yang membahas satu ayat atau beberapa ayat berurutan. Judul tiap blok memuat rujukan ayatnya, misalnya `QS 2:255`.
- Versi bacaan per surat (Arab + Indonesia): [`baca/`](baca/README.md), dibangun otomatis dari data.
- Menemukan kesalahan? Lihat [Cara berkontribusi](CONTRIBUTING.md); tersedia jalur yang tidak memerlukan keahlian teknis.

## Untuk pengembang: API

Basis URL (setelah situs terbit): `https://maxican2019.github.io/ibnu-katsir-id/api/v1/`

| Kebutuhan | Endpoint |
|---|---|
| Info dataset | `meta.json` |
| Daftar surat / juz | `surah.json`, `juz.json` |
| Per surat | `{lang}/surah/{1-114}.json` |
| Per ayat | `{lang}/ayah/{surat}/{ayat}.json` |
| Per juz | `{lang}/juz/{1-30}.json` |
| Per blok | `{lang}/block/{1-1911}.json` |
| Paging per blok | `{lang}/blocks/page-{1-96}.json` |

`{lang}` bisa `ar` (Arab), `id` (Indonesia), atau `all` (keduanya). Contoh:

```bash
curl https://maxican2019.github.io/ibnu-katsir-id/api/v1/id/surah/1.json
```

Dokumentasi lengkap, bentuk respons, dan contoh kode ada di [API.md](API.md). Setiap respons memuat objek `notice` (penafian dan atribusi) yang **wajib** ikut ditampilkan bila Anda mempublikasikan ulang isinya.

## Unduh data

Database SQLite (`ibnu_katsir_id_full.db`) dan dump JSON penuh tersedia di halaman **Releases**.

## Membangun sendiri

```bash
python scripts/validate.py                        # periksa data
python scripts/md_to_db.py --out ibnu_katsir_id_full.db
python scripts/build_api.py --out dist            # hasil: dist/api/v1/
python scripts/check_api.py dist                  # uji hasil build
python scripts/build_baca.py                      # hasil: baca/
```

Hanya butuh Python 3.9 atau lebih baru, tanpa paket tambahan.

## Sumber dan lisensi

- Teks Arab: **sumber dan lisensi sedang diverifikasi** (dugaan: QUL / Tarteel resource #22). Lihat [LICENSE-DATA.md](LICENSE-DATA.md).
- Terjemahan Indonesia: dibuat dengan bantuan AI dan penyuntingan manual; lisensi menyusul.
- Kode: MIT, lihat [LICENSE](LICENSE).

## Struktur repositori

```
data/ar/      teks Arab (sumber kebenaran)
data/id/      terjemahan Indonesia (sumber kebenaran)
data/meta/    nama surat dan batas juz
baca/         Markdown bacaan per surat (dibuat bot)
scripts/      validasi dan pembangun API / database / bacaan
.github/      workflow CI, templat isu dan pull request
config/       pengaturan proyek dan teks penafian
```
