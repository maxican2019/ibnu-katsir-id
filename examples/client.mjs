// Klien contoh (Node 18+ dan browser). Jalankan: node examples/client.mjs 2 255
// Hanya terjemahan; teks Arab: lihat docs/SUMBER-ARAB.md.
// Penafian dan atribusi dari `notice` WAJIB ditampilkan bila isi dipublikasikan ulang.
const BASE = (globalThis.process?.env?.BASE) || 'https://maxican2019.github.io/ibnu-katsir-id/api/v1/';

const get = async (path) => {
  const r = await fetch(new URL(path, BASE));
  if (!r.ok) throw new Error(`${r.status} ${r.statusText}: ${path}`);
  return r.json();
};

/** Ambil tafsir untuk satu ayat. Mengembalikan { blok, notice }. */
export async function getAyah(surah, ayah, lang = 'id') {
  const a = await get(`${lang}/ayah/${surah}/${ayah}.json`);
  const b = await get(a.block_url);
  return { blok: b.block, rentang: [a.ayah_from, a.ayah_to], notice: b.notice };
}

/** Ambil semua blok satu surat (terjemahan). */
export const getSurah = (n, lang = 'id') => get(`${lang}/surah/${n}.json`);

// CLI
if (globalThis.process?.argv?.[1]?.endsWith('client.mjs')) {
  const [s = 1, a = 1] = process.argv.slice(2).map(Number);
  const { blok, rentang, notice } = await getAyah(s, a);
  console.log(`QS ${s}:${a} (blok ${blok.id}, ayat ${rentang[0]}-${rentang[1]}, tinjauan: ${blok.review})`);
  console.log(blok.indonesia.text.slice(0, 400), '...');
  console.log('\n' + notice.disclaimer + '\n' + notice.attribution);
}
