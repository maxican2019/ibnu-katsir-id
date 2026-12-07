# Dokumentasi API

API ini berupa **berkas JSON statis** yang disajikan GitHub Pages. Tidak ada server, kunci API, atau batas per pengguna dari proyek ini; hanya batas wajar milik GitHub.

- Basis URL: `https://maxican2019.github.io/ibnu-katsir-id/api/v1/`
- Semua endpoint adalah `GET`, hanya-baca, berformat JSON UTF-8.
- Header CORS terbuka, jadi bisa dipanggil dari browser.
- **Hanya terjemahan Indonesia.** Teks Arab tidak disertakan; lihat [docs/SUMBER-ARAB.md](docs/SUMBER-ARAB.md).
- **Wajib:** bila Anda menampilkan atau mempublikasikan ulang isinya, sertakan penafian dan atribusi dari objek `notice` (lihat [TERMS.md](TERMS.md)).

## Endpoint

Awalan `id/` adalah bahasa (satu-satunya nilai yang tersedia).

| Kebutuhan | Endpoint | Jumlah berkas |
|---|---|---|
| Info dataset | `meta.json` | 1 |
| Daftar surat | `surah.json` | 1 |
| Daftar juz | `juz.json` | 1 |
| Per surat | `id/surah/{1-114}.json` | 114 |
| Per ayat | `id/ayah/{surat}/{ayat}.json` | 6.236 |
| Per juz | `id/juz/{1-30}.json` | 30 |
| Per blok | `id/block/{1-1911}.json` | 1.911 |
| Paging per blok | `id/blocks/page-{1-96}.json` | 96 (20 blok per halaman) |

Semua tautan di dalam respons (`links`, `next`, `prev`, `block_url`) bersifat relatif terhadap basis URL.

## Konsep penting

- **Blok** adalah satuan tafsir. Satu blok membahas satu ayat atau beberapa ayat berurutan (`ayah_from` sampai `ayah_to`). Setiap ayat berada di tepat satu blok, dan tidak ada blok yang melintasi batas surat.
- **Endpoint ayat** mengembalikan penunjuk ke blok yang memuat ayat itu (`block_id`, `block_url`). Ambil teksnya dari `block_url`. Bila `shared_block` bernilai `true`, blok yang sama dipakai bersama ayat lain.
- **Juz** dapat memotong sebuah blok. Blok seperti itu tampil di kedua juz dengan `crosses_juz: true` dan `juz: [awal, akhir]`.
- `review` menunjukkan tingkat tinjauan terjemahan: `machine` (belum ditinjau), `reviewed`, `verified`. Saat ini semua `machine`.
- Terjemahan tetap memuat kutipan ayat Al-Qur'an dan frasa Arab pendek di dalam teksnya; itu bagian dari terjemahan, bukan teks Arab tafsir.

## Contoh respons

`GET id/block/255.json` (teks dipotong):

```json
{
  "block": {
    "id": 255,
    "surah": 4, "ayah_from": 12, "ayah_to": 12, "ayat": "4:12",
    "juz": 4, "crosses_juz": false,
    "indonesia": {"text": "Allah Ta'ala berfirman: …", "status": "done", "model": "manual", "updated": null},
    "review": "machine",
    "links": {"prev": "id/block/254.json", "next": "id/block/256.json",
              "surah": "id/surah/4.json", "page": "id/blocks/page-13.json",
              "edit_id": "https://github.com/maxican2019/ibnu-katsir-id/blob/main/data/id/…"}
  },
  "notice": {"disclaimer": "…", "attribution": "…", "terms": "…"}
}
```

`GET id/ayah/2/255.json`:

```json
{
  "surah": 2, "ayah": 255,
  "block_id": 166, "block_url": "id/block/166.json",
  "ayah_from": 255, "ayah_to": 255, "shared_block": false,
  "notice": {"disclaimer": "…", "attribution": "…", "terms": "…"}
}
```

`GET id/blocks/page-1.json`:

```json
{
  "page": 1, "per_page": 20, "total_pages": 96, "total_blocks": 1911,
  "prev": null, "next": "id/blocks/page-2.json",
  "blocks": [ { "id": 1, "…": "…" } ],
  "notice": {"disclaimer": "…", "attribution": "…", "terms": "…"}
}
```

## Contoh kode

```bash
curl -s https://maxican2019.github.io/ibnu-katsir-id/api/v1/meta.json
```

```javascript
const base = "https://maxican2019.github.io/ibnu-katsir-id/api/v1/";
const ayah = await (await fetch(base + "id/ayah/2/255.json")).json();
const block = await (await fetch(base + ayah.block_url)).json();
console.log(block.block.indonesia.text);
console.log(block.notice.disclaimer); // tampilkan bersama teks
```

```python
import requests
base = "https://maxican2019.github.io/ibnu-katsir-id/api/v1/"
a = requests.get(base + "id/ayah/2/255.json").json()
b = requests.get(base + a["block_url"]).json()["block"]
print(b["indonesia"]["text"])
```

```dart
final base = 'https://maxican2019.github.io/ibnu-katsir-id/api/v1/';
final a = jsonDecode((await http.get(Uri.parse('${base}id/ayah/2/255.json'))).body);
final b = jsonDecode((await http.get(Uri.parse(base + a['block_url']))).body);
print(b['block']['indonesia']['text']);
```

## Ukuran dan etika pemakaian

- Berkas surat besar bisa mencapai ratusan KB sampai beberapa MB (misalnya `id/surah/2.json`). GitHub mengirimnya dengan kompresi gzip. Untuk ukuran kecil gunakan paging.
- Aplikasi yang membutuhkan seluruh data sebaiknya mengunduh database atau dump JSON dari halaman **Releases**, bukan memanggil ribuan endpoint.
- Simpan hasil di cache dan periksa `meta.json` (`data_version`) untuk mengetahui pembaruan.

## Versi

Path `v1` tidak berubah bentuknya. Perubahan yang merusak klien hanya lewat `v2`. Koreksi isi teks menaikkan `data_version` di `meta.json` dan dicatat di [CHANGELOG.md](CHANGELOG.md).

> Catatan: varian `ar/` dan `all/` yang sempat ada pada versi awal sudah dihapus. Klien harus memakai awalan `id/` dan tidak lagi membaca kunci `ar`.
