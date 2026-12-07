# Cara Berkontribusi

Terima kasih sudah ingin membantu. Koreksi dari siapa pun diterima, mulai dari salah ketik sampai perbaikan terjemahan. Pilih jalur yang paling nyaman.

> Ingat: terjemahan Indonesia dibuat dengan bantuan AI dan belum ditinjau ahli. Koreksi dari yang paham bahasa Arab dan tafsir sangat berharga. Repositori ini hanya memuat terjemahan; teks Arab tidak disimpan di sini.

## Jalur 1: laporkan lewat Isu (tanpa teknis)

1. Buka tab **Issues** lalu klik **New issue** dan pilih **Laporkan kesalahan**.
2. Isi nomor blok (ada di judul `### Blok N · QS …`), teks yang salah, usulan perbaikan, dan rujukan (kitab, jilid, halaman) bila ada.
3. Pemelihara atau relawan akan menindaklanjuti.

## Jalur 2: edit langsung di situs GitHub

1. Buka berkas yang berisi blok tersebut: terjemahan ada di [`data/id/`](data/id). Nama berkas memuat rentang blok, misalnya `…_blok0251-0260.md`.
2. Klik ikon pensil (**Edit this file**). GitHub otomatis membuatkan *fork* untuk Anda.
3. Ubah teks, lalu klik **Commit changes…** dan pilih **Create a new branch and start a pull request**.
4. Isi templat pull request, lalu kirim.

## Jalur 3: lokal

```bash
git clone https://github.com/<pengguna-anda>/<repo>.git
cd <repo>
git checkout -b koreksi/blok-255
# sunting berkas di data/id/
python scripts/validate.py          # wajib lulus
git commit -am "Koreksi blok 255: <ringkasan>"
git push -u origin koreksi/blok-255
```

Lalu buka pull request di GitHub.

## Aturan penyuntingan

- Ubah hanya teks **di antara** `<!--BLOCK …-->` dan `<!--/BLOCK-->`. Jangan mengubah baris penanda itu, `id`, atau urutan blok.
- Jangan menyisipkan spasi di ujung penanda atau di ujung baris.
- Ejaan baku proyek: `Ta'ala`, `Fir'aun`, dan apostrof lurus `'` di dalam kata (bukan `’`). Nama dan istilah Arab lain mengikuti pola yang sudah dipakai di sekitarnya.
- Jaga pasangan kurung: ayat dengan `﴿ … ﴾`, catatan kaki dengan `[[ … ]]`.
- Jangan menambahkan teks Arab panjang (salinan dari kitab atau edisi digital) ke repositori ini. Kutipan Al-Qur'an dan frasa Arab pendek yang sudah ada di dalam terjemahan boleh dipertahankan.
- Satu pull request, satu topik, paling banyak 10 blok.

## Isi pull request

Templat akan muncul otomatis. Cantumkan: nomor blok, jenis koreksi (salah ketik, terjemahan, format), alasan, dan rujukan.

## Pemeriksaan otomatis dan tinjauan

- Setiap pull request menjalankan `scripts/validate.py` (penanda, urutan id, keseimbangan kurung, aksara asing, ejaan, dan lainnya). Pull request yang gagal tidak dapat digabung.
- Minimal satu pemelihara menyetujui.
- Setelah digabung, API dan basis data dibangun ulang otomatis, `CHANGELOG.md` diperbarui, dan nama Anda dicatat di `CONTRIBUTORS.md`.
- Status tinjauan terjemahan per blok (`machine`, `reviewed`, `verified`) hanya dinaikkan pemelihara.

## Etika

Hormati sumber dan sesama kontributor. Jangan mengirim teks hak cipta dari luar tanpa izin, dan jangan mengubah makna demi pandangan tertentu tanpa rujukan.
