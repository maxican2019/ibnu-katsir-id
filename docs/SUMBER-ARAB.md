# Sumber teks Arab (eksternal)

Repositori ini **tidak** menyimpan atau menyajikan teks Arab Tafsir Ibnu Katsir. Alasannya: hak atas edisi digital dan catatan kaki tahqiq pada sumber yang umum dipakai belum jelas. Halaman resource QUL tidak mencantumkan lisensi, dan dua isu terbuka di repo QUL (#716 dan #905) menanyakan edisi dan izin distribusinya. Teks Arab diambil langsung oleh aplikasi dari sumber di bawah ini, bukan lewat repositori ini.

## Sumber yang dipakai pemilik untuk melihat teks Arab

| Hal | Isi |
|---|---|
| Proyek | [`spa5k/tafsir_api`](https://github.com/spa5k/tafsir_api): kumpulan tafsir sebagai JSON statis (kode berlisensi MIT) |
| Edisi | `ar-tafsir-ibn-kathir` ("Tafsir Ibn Kathir", Arab), ID 22 |
| Hulu data | Quranic Universal Library (QUL, Tarteel), resource 22: https://qul.tarteel.ai/resources/tafsir/22 |
| Versi saat dokumen ini ditulis | v1.2.3 (15 November 2026) |

Lisensi MIT milik `spa5k/tafsir_api` hanya mencakup kodenya, bukan isi teks tafsir. Status hak isi teks mengikuti sumber hulunya (QUL) dan edisi cetak yang didigitalkan.

## Pola URL

```
https://cdn.jsdelivr.net/gh/spa5k/tafsir_api@v1.2.3/tafsir/{endpoint}
```

| Kebutuhan | Endpoint |
|---|---|
| Daftar edisi | `editions.json` |
| Satu surat | `ar-tafsir-ibn-kathir/{surat}.json` |
| Satu ayat | `ar-tafsir-ibn-kathir/{surat}/{ayat}.json` |
| Ayat tanpa teks | `ar-tafsir-ibn-kathir/{surat}/empty_ayahs.json` |

Catatan dari pengelola sumber:

- Gunakan tag versi yang dipin (misalnya `@v1.2.3`) atau `@main`. Jangan memakai alias `@v1` di jsDelivr karena bisa menyajikan berkas lama sampai setahun.
- Ayat tanpa teks tidak punya berkas, sehingga permintaannya 404.
- Untuk aplikasi produksi, pengelola menyarankan menyalin folder `tafsir/` dan `data/` ke hosting sendiri. Itu keputusan Anda dan tunduk pada syarat sumber.
- CDN lain yang disebut README mereka: GitHack, Statically, dan `raw.githubusercontent.com` (pola jalurnya sama).

## Memadukan dengan API terjemahan ini

Pengelompokan ayat pada blok di sini mengikuti pengelompokan sumber di atas. Cara pakai:

1. Ambil blok terjemahan: `id/ayah/{surat}/{ayat}.json`, lalu `block_url`.
2. Dari blok itu ambil `surah` dan `ayah_from`.
3. Ambil teks Arab dari sumber eksternal untuk `ayah_from`.

```javascript
const ID  = "https://maxican2019.github.io/ibnu-katsir-id/api/v1/";
const AR  = "https://cdn.jsdelivr.net/gh/spa5k/tafsir_api@v1.2.3/tafsir/ar-tafsir-ibn-kathir/";

async function tafsirAyat(surat, ayat) {
  const a = await (await fetch(`${ID}id/ayah/${surat}/${ayat}.json`)).json();
  const b = await (await fetch(ID + a.block_url)).json();
  const blok = b.block;
  let arab = null;
  try {
    const r = await fetch(`${AR}${blok.surah}/${blok.ayah_from}.json`);
    if (r.ok) {
      const j = await r.json();
      arab = j.text ?? j.ayahs?.[0]?.text ?? null;   // bentuk JSON: periksa langsung
    }
  } catch (_) { /* tampilkan terjemahan saja bila sumber Arab tidak terjangkau */ }
  return { indonesia: blok.indonesia.text, arab, notice: b.notice };
}
```

```python
import requests
ID = "https://maxican2019.github.io/ibnu-katsir-id/api/v1/"
AR = "https://cdn.jsdelivr.net/gh/spa5k/tafsir_api@v1.2.3/tafsir/ar-tafsir-ibn-kathir/"

def tafsir_ayat(surat, ayat):
    a = requests.get(f"{ID}id/ayah/{surat}/{ayat}.json").json()
    b = requests.get(ID + a["block_url"]).json()
    blok = b["block"]
    r = requests.get(f"{AR}{blok['surah']}/{blok['ayah_from']}.json")
    arab = None
    if r.ok:
        j = r.json()
        arab = j.get("text") or (j.get("ayahs") or [{}])[0].get("text")
    return blok["indonesia"]["text"], arab, b["notice"]
```

**Belum terverifikasi di sini:** nama kunci teks pada JSON sumber (`text`) dan apakah ayat pertama sebuah kelompok selalu mengembalikan teks kelompoknya. Uji di aplikasi Anda; kode contoh sengaja defensif.

## Hal yang perlu diperhatikan

- Dokumen ini hanya menunjuk ke sumber. Repositori ini tidak menjamin ketersediaan, kebenaran, atau lisensi sumber eksternal. Baca syarat QUL dan pengelola sumber sebelum aplikasi Anda dirilis.
- Jangan menyalin teks Arab dari sumber itu ke repositori ini (lihat [CONTRIBUTING.md](../CONTRIBUTING.md)).
- Tampilkan atribusi sumber Arab di aplikasi Anda. Usulan kalimat: "Teks Arab: Quranic Universal Library (QUL, Tarteel), melalui spa5k/tafsir_api" (sesuaikan bila QUL meminta redaksi lain).
- Dokumen ini bukan nasihat hukum.
