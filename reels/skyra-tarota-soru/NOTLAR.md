# Skyra "Tarota nasıl soru sorulur?" reels (2026-12-07)
- Çalışma klasörü: `E:\Reels\skyra-2026-12-07-soru\`. Teslim: `final\skyra-tarota-soru-seslendirmeli.mp4` (58,5 sn, 1080×1920, -14,7 LUFS).
- Ses: ElevenLabs v3 "Melek", `seslendirme-tek-parca.txt` tek seferde üretildi (`tam.mp3`). Kesim noktaları (sn): 3.65 9.34 15.93 21.9 28.5 33.84 40.7 46.9 51.1. Gemini 10 parçayı dinleyip doğruladı.
- Yöntem: Gemini satır başlarını ~1 sn geç veriyor; sessizlik ölçümüyle (10 ms RMS) en yakın duraklamaya oturt, sonra Gemini'ye parçaları dinletip doğrula.
- Müzik: `../muzik-uret.sh` (ffmpeg ambient, telifsiz). Kurgu: `../kurgu.py` + `kurgu.json`. Gemini son puanı 9/10.
