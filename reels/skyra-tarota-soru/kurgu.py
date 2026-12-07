#!/usr/bin/env python3
"""Skyra 'Tarota nasıl soru sorulur?' reels: seslendirme + ambient müzik + geçiş efektleri.
Kullanım: python3 -I kurgu.py <çalışma klasörü (WSL yolu)>
Klasörde: ham.mp4 (sessiz video), 01..10.mp3 (ElevenLabs), muzik-pad.wav, can.wav, whoosh.wav
Çıktı: final/skyra-tarota-soru-seslendirmeli.mp4
"""
import subprocess, sys, os, json
FF = "/mnt/c/Users/YAKIN EVREN/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.0.2-full_build/bin/"
W = sys.argv[1]
def win(p): return subprocess.check_output(["wslpath", "-w", p], text=True).strip()
def dur(p):
    out = subprocess.check_output([FF + "ffprobe.exe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", win(p)], text=True)
    return float(out)

# Sahne başına seslendirme penceresi (sn): video donma analizinden (freezedetect)
SLOTS = [(0.2, 4.6), (5.3, 10.0), (10.9, 16.6), (17.4, 23.1), (24.0, 29.6),
         (30.5, 36.0), (37.0, 42.8), (44.2, 49.6), (50.0, 54.0), (55.0, 58.3)]
# Sahne geçişleri: whoosh + çan
GECIS = [4.6, 10.2, 16.6, 23.0, 29.5, 36.0, 42.8, 49.4, 54.0]

inputs, filters, labels, rapor = [], [], [], []
inputs += ["-i", win(f"{W}/ham.mp4"), "-i", win(f"{W}/muzik-pad.wav")]
idx = 2
for i, (s, e) in enumerate(SLOTS, 1):
    p = f"{W}/{i:02d}.mp3"
    if not os.path.exists(p):
        sys.exit(f"Eksik: {p}")
    # baştaki/sondaki sessizliği kırp, süreyi ölç
    kirp = f"{W}/_k{i:02d}.wav"
    subprocess.run([FF + "ffmpeg.exe", "-v", "error", "-y", "-i", win(p), "-af",
        "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse",
        "-ar", "44100", "-ac", "2", win(kirp)], check=True)
    d = dur(kirp); slot = e - s
    tempo = max(1.0, d / slot)
    if tempo > 1.12:
        rapor.append(f"{i:02d}: {d:.2f} sn, pencere {slot:.2f} sn -> %{(tempo-1)*100:.0f} hızlandırma gerekir (sınır %12), satırı kısalt")
        tempo = 1.12
    # pencereye ortala (kısa satırlar biraz geç başlar, ama en fazla 0.4 sn)
    bas = s + min(0.4, max(0.0, (slot - d / tempo) / 2))
    inputs += ["-i", win(kirp)]
    filters.append(f"[{idx}:a]atempo={tempo:.3f},adelay={int(bas*1000)}:all=1[v{i}]")
    labels.append(f"[v{i}]"); rapor.append(f"{i:02d}: {d:.2f}s tempo {tempo:.3f} başlangıç {bas:.2f}")
    idx += 1
# Çan yalnızca ana geçişlerde (Gemini önerisi: tekrar etmesin): giriş, altın formül, kapanış
CAN = {4.6: "can.wav", 36.0: "can2.wav", 49.4: "can.wav"}
for j, t in enumerate(GECIS):
    inputs += ["-i", win(f"{W}/whoosh.wav")]
    filters.append(f"[{idx}:a]volume=0.4,adelay={int((t-0.6)*1000)}:all=1[w{j}]")
    labels.append(f"[w{j}]"); idx += 1
    if t in CAN:
        inputs += ["-i", win(f"{W}/{CAN[t]}")]
        filters.append(f"[{idx}:a]lowpass=f=5000,aecho=0.8:0.7:240|420:0.3|0.2,volume=0.2,adelay={int((t+0.1)*1000)}:all=1[c{j}]")
        labels.append(f"[c{j}]"); idx += 1
n = len(labels)
filters.append(f"{''.join(labels[:10])}amix=inputs=10:normalize=0,asplit=2[ses][sc]")
filters.append(f"{''.join(labels[10:])}amix=inputs={n-10}:normalize=0[efekt]")
# müzik konuşma varken kısılır (sidechain ducking)
filters.append("[1:a]volume=0.8[m];[m][sc]sidechaincompress=threshold=0.03:ratio=2.5:attack=40:release=500[mk]")
filters.append("[ses][mk][efekt]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,afade=t=out:st=57.3:d=1.2[out]")
fc = f"{W}/_filtre.txt"; open(fc, "w").write(";\n".join(filters))
os.makedirs(f"{W}/final", exist_ok=True)
cikti = f"{W}/final/skyra-tarota-soru-seslendirmeli.mp4"
subprocess.run([FF + "ffmpeg.exe", "-v", "error", "-y", *inputs, "-/filter_complex", win(fc),
    "-map", "0:v", "-map", "[out]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
    "-t", "58.5", "-movflags", "+faststart", win(cikti)], check=True)
print("\n".join(rapor)); print("Çıktı:", cikti)
