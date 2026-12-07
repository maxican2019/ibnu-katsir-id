# Lisensi Data

Dokumen ini menjelaskan asal-usul sumber data, status hak cipta, serta ketentuan lisensi yang berlaku untuk setiap komponen data dalam repositori ini.

---

## 1. Teks Arab (*Tafsir al-Qur'an al-'Azhim*)

* **Nama Sumber:** Tafsir Ibn Kathir - Arabic (`ar-tafsir-ibn-kathir`)
* **Repositori Digital Hulu:** [Quranic Universal Library (QUL) — Resource #22](https://qul.tarteel.ai/resources/tafsir/22) (dikelola oleh Tarteel AI), yang juga dicerminkan melalui repositori JSON statis [`spa5k/tafsir_api`](https://github.com/spa5k/tafsir_api) *(catatan: lisensi MIT pada `spa5k/tafsir_api` hanya mencakup kode perangkat lunak dan skrip pembuatannya, bukan isi teks tafsir)*.
* **Tujuan Penyertaan Data:** Teks berbahasa Arab yang tersimpan di dalam repositori ini disertakan semata-mata sebagai **data sumber rujukan proses penerjemahan (*translation source data*)** serta bahan verifikasi keakuratan alih bahasa, bukan ditujukan sebagai distribusi ulang publikasi mandiri atas edisi kitab berbahasa Arab tersebut.
* **Status Hak Cipta Matan Utama:** Karya asli kitab *Tafsir al-Qur'an al-'Azhim* oleh Al-Hafiz Imaduddin Abul Fida' Isma'il bin Umar bin Katsir (wafat 774 H / 1373 M) berstatus **Domain Publik (*Public Domain*)** secara internasional maupun berdasarkan Undang-Undang Hak Cipta. Matan asli tafsir bebas digunakan, dirujuk, dan diterjemahkan tanpa memerlukan izin khusus.

---

## 2. Catatan Kaki & Tahqiq Edisi Modern

* **Sumber Edisi Cetak:** *Tafsir al-Qur'an al-'Azhim*, ditahqiq oleh **Sami bin Muhammad Salamah**, diterbitkan oleh **Dar Taybah** (Riyadh).
* **Identifikasi pada Teks:** Seluruh catatan tambahan penyunting modern diapit oleh penanda kurung siku ganda `[[...]]`, yang mencakup:
  * Perbandingan variasi manuskrip dengan kode naskah **أ، ب، جـ، ط، و** (*J, Th, B, A, W*).
  * Rujukan sumber hadis (*takhrij*) dan penilaian derajat sanad.
  * Catatan redaksional peringkasan digital (seperti `[[اختُصِرَ كلام المؤلف لشدة طوله]]`).
* **Status Hak Cipta & Ketentuan Penggunaan:**
  * Hak cipta atas susunan catatan kaki, tahqiq, dan rujukan hadis di dalam penanda `[[...]]` melekat pada pentahqiq dan penerbit edisi cetak modern tersebut.
  * Keberadaan penanda `[[...]]` di dalam berkas sumber hanya berfungsi menjaga keutuhan struktur blok data dari repositori hulu selama alur kerja penerjemahan, bukan untuk didistribusikan ulang secara terpisah.
  * Apabila pihak lain mengekstrak atau menerjemahkan teks dari repositori ini tanpa menyertakan isi di dalam `[[...]]`, teks matan murni tersebut sepenuhnya bebas dari pembatasan hak cipta penyunting modern. Jika menyertakan penanda `[[...]]`, wajib mencantumkan atribusi kepada pentahqiq (**Sami bin Muhammad Salamah**) dan penerbit (**Dar Taybah**).

---

## 3. Terjemahan Bahasa Indonesia

* **Lisensi:** [Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)](https://creativecommons.org/licenses/by-sa/4.0/)
* **Proses Pembuatan:** Terjemahan bahasa Indonesia disusun secara kolaboratif melalui penyuntingan manual (`manual`) serta bantuan model kecerdasan buatan (**ChatGPT**, **Claude**, dan **Gemini**), yang tercatat pada metadata kolom `model`.
* **Legalitas Penggunaan AI:** Berdasarkan ketentuan layanan (*Terms of Use*) dari masing-masing penyedia—OpenAI (ChatGPT), Anthropic (Claude), dan Google (Gemini)—penyedia layanan tidak mengklaim hak kepemilikan atas keluaran teks (*output*) yang dihasilkan pengguna, sehingga hasil terjemahan dan suntingannya sah untuk dilisensikan secara terbuka oleh pemilik repositori.
* **Ketentuan Bagi Pengguna:** Anda bebas menyalin, menyebarluaskan, mengadaptasi, dan membangun karya turunan dari teks terjemahan bahasa Indonesia ini untuk tujuan apa pun (termasuk komersial), dengan syarat:
  1. **Atribusi (*Attribution*):** Mencantumkan kredit sumber repositori ini dan tautan ke lisensi CC BY-SA 4.0.
  2. **Berbagi Serupa (*ShareAlike*):** Jika Anda mengubah, menerjemahkan ulang, atau membuat karya turunan dari terjemahan ini, Anda wajib menyebarluaskan kontribusi Anda di bawah lisensi yang sama (**CC BY-SA 4.0**).

---

## Catatan Tambahan

* Sebelum membuka repositori ke publik, pastikan kembali halaman [QUL Resource #22](https://qul.tarteel.ai/resources/tafsir/22) tidak mencantumkan pembatasan khusus (*Non-Commercial* atau *No-Derivatives*) yang bertentangan dengan penyimpanan data sumber teks Arab di repositori terbuka.
* Ketentuan atribusi umum dan penafian (*disclaimer*) pada [TERMS.md](TERMS.md) tetap berlaku.
