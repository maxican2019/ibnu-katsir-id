// Klien contoh Dart/Flutter. Tambahkan `http` di pubspec.yaml.
// Penafian dan atribusi dari `notice` WAJIB ditampilkan bila isi dipublikasikan ulang.
import 'dart:convert';
import 'package:http/http.dart' as http;

const base = 'https://maxican2019.github.io/ibnu-katsir-id/api/v1/';

Future<Map<String, dynamic>> _get(String path) async {
  final r = await http.get(Uri.parse(base).resolve(path));
  if (r.statusCode != 200) throw Exception('${r.statusCode}: $path');
  return jsonDecode(utf8.decode(r.bodyBytes)) as Map<String, dynamic>;
}

/// Ambil tafsir untuk satu ayat (dua permintaan: ayat lalu blok).
Future<Map<String, dynamic>> getAyah(int surah, int ayah, {String lang = 'all'}) async {
  final a = await _get('$lang/ayah/$surah/$ayah.json');
  return _get(a['block_url'] as String); // {block: {...}, notice: {...}}
}

Future<void> main() async {
  final res = await getAyah(2, 255);
  print(res['block']['indonesia']['text']);
  print(res['notice']['disclaimer']);
}
