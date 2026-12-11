# Reels kurgu rehberi: Filya, Skyra Astro, Pikora

Hazırlanış: 2026-12-05 (Claude, video editörü). Kaynaklar: marka kitleri (aşağıda branch'leri yazılı).
Ortak teknik: 9:16, 1080×1920, 30 fps, H.264 + AAC, -14 LUFS. Yazılar üst %12 ve alt %20'lik alana girmez (Instagram arayüzü). İlk 2 saniyede kanca yazısı.
Araç: Windows ffmpeg 9 (`makine/tuzaklar.md`). Teslim klasörü: kaynak klasörün içinde `final/`.

## Filya: çocuklar için felsefe ve aile danışmanlığı
- Kaynak: `office/byte-991c` → `felsefe/kaesu-film-atolyesi/filya-marka/project/`
- Renk: koyu #202B23, krem #F3EEC8, sarı #FFD85F, turuncu #F47A3C (ekranda tek vurgu). Sarı ve turuncu küçük öğelerde yan yana gelmez.
- Font: başlık Literata, altyazı Albert Sans.
- Ses ve ritim: sakin, meraklı. Akustik ya da piyano altlığı, yavaş geçişler. P4C videoları biraz daha oyunlu olabilir.
- Metin: "siz" dili, emoji yok, vaat yok ("garanti", "%40 zeki" gibi ifadeler kullanılmaz). Soru ile aç. Kapanış: "Sorunu soruya çevirmek."
- Logo: yalnızca dosyadan alınır (`C:\Users\YAKIN EVREN\Desktop\Filya-logo-png\`). Fotoğraf üstüne düz zemin olmadan konmaz.

## Skyra Astro: astroloji, dijital keşif
- Kaynak: `office/pixel-0d8b` → `skyra-astro/docs/02-brand-kit.md`, logo `skyra-astro/assets/skyra-logo-original.png`
- Renk: gece #211B30, mor #665080 / açık mor #CDB8E7, pembe vurgu #A45C74 (en fazla %5), krem #F8F5EF.
- Font: başlık Quicksand, altyazı DM Sans.
- Ses ve ritim: sakin, ambient, yumuşak geçişler. Neon galaksi, korkutan müzik ya da "fal" havası yok.
- Metin: "sen" dili, kısa, olasılık dili ("…isteyebilirsin"). Kesin kehanet yok. Slogan: "Gökyüzünü anla. Kendine alan aç."

## Pikora: el örgüsü kedi kolyesi ve bandanası, sosyal girişim
- Kaynak: `office/dot-b899` → `pikora-site/tokens.css`, `pikora-sosyal-kit/`. Instagram @pikora.pati.
- Renk: krem #F7EEDD, bordo #8A2335 (ana), hardal #E3A72F, mercan #F07A5E, nane #A6DCC9, lacivert #1E2A4F.
- Font: başlık Baloo 2, altyazı Nunito.
- Ses ve ritim: neşeli, hızlı kesmeler, sese oturan geçişler, kedi sesi efektleri.
- İçerik teması: müşteri kedi ve köpeklermiş gibi konuşulur, espri görselde olur. Yazı ağırlıklı kart sevilmedi. Kadro: Kuytu, Smokin, Köpük, Karam, Peri, Chika.
- Kurallar: boyun ölçüsü sorulmaz, iplik uzun bırakılır. "Büyük cins köpekler için henüz ürünümüz yok." Fiyat: kolye 300 TL, bandana 390 TL. Pay cümlesi kurucu onayı bekliyor; videoya yazılmadan önce sorulacak.

## Müzik kuralı
Telifli şarkı dosyaya gömülmez. Ya telifsiz altlık kullanılır ya da video sessiz/altlıklı teslim edilir ve trend şarkı Instagram içinden eklenir.

## Kim ne yapar (2026-12-07 kuralı)
- **Gemini** (`gemini-sor --klasor <video klasörü>`, varsayılan Gemini 4 Neon; yerel mp4/mp3 izleyip dinler): ham videoyu izler. En iyi anları zaman koduyla listeler, konuşmayı Türkçe döker (altyazı taslağı), güncel trend ses/format araştırması yapar.
- **Codex** (`codex-sor`): kapak görseli (thumbnail), videoda eksik kalan ara görseller (ör. Pikora 3B karikatür tarzı), ikinci göz kontrolü.
- **Seslendirme (11 Aralık 2026'dan itibaren)**: Gemini ekler (Google AI Pro). ElevenLabs yalnızca kullanıcı özellikle isterse kullanılır. Videoyu Claude üretir/kurgular; `kurgu.py` ve miks zinciri ses kaynağından bağımsız, aynen kullanılır.
- **Claude**: kurgu planı, ffmpeg ile kesim, ses, altyazı, marka yazıları; sonucu kontrol eder ve teslim eder. Teslimde kimin ne yaptığı yazılır.
