#!/usr/bin/env python3
"""Reels: seslendirme + ambient müzik + geçiş efektleri.
Kullanım: python3 -I kurgu.py <çalışma klasörü (WSL yolu)>
Klasörde: ham.mp4 (sessiz video), 01..NN.mp3 (satır sesleri), muzik-pad.wav, can.wav, can2.wav, whoosh.wav (muzik-uret.sh),
kurgu.json: {"cikti": "ad.mp4", "sure": 58.5, "slots": [[bas, bit], ...], "gecis": [t, ...], "can": {"t": "can.wav"}}
Çıktı: final/<cikti>
"""
import subprocess, sys, os, json
FF = "/mnt/c/Users/YAKIN EVREN/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.0.2-full_build/bin/"
W = sys.argv[1]
def win(p): return subprocess.check_output(["wslpath", "-w", p], text=True).strip()
def dur(p):
    out = subprocess.check_output([FF + "ffprobe.exe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", win(p)], text=True)
    return float(out)

CFG = json.load(open(f"{W}/kurgu.json"))
SLOTS = [tuple(x) for x in CFG["slots"]]   # sahne başına seslendirme penceresi (sn)
GECIS = CFG["gecis"]                       # sahne geçişleri: whoosh
SURE = CFG["sure"]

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
CAN = {float(k): v for k, v in CFG["can"].items()}
for j, t in enumerate(GECIS):
    inputs += ["-i", win(f"{W}/whoosh.wav")]
    filters.append(f"[{idx}:a]volume=0.4,adelay={int((t-0.6)*1000)}:all=1[w{j}]")
    labels.append(f"[w{j}]"); idx += 1
    if t in CAN:
        inputs += ["-i", win(f"{W}/{CAN[t]}")]
        filters.append(f"[{idx}:a]lowpass=f=5000,aecho=0.8:0.7:240|420:0.3|0.2,volume=0.2,adelay={int((t+0.1)*1000)}:all=1[c{j}]")
        labels.append(f"[c{j}]"); idx += 1
n = len(labels)
k = len(SLOTS)
filters.append(f"{''.join(labels[:k])}amix=inputs={k}:normalize=0,asplit=2[ses][sc]")
filters.append(f"{''.join(labels[k:])}amix=inputs={n-k}:normalize=0[efekt]")
# müzik konuşma varken kısılır (sidechain ducking)
filters.append("[1:a]volume=0.8[m];[m][sc]sidechaincompress=threshold=0.03:ratio=2.5:attack=40:release=500[mk]")
filters.append(f"[ses][mk][efekt]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9,afade=t=out:st={SURE-1.2:.2f}:d=1.2[out]")
fc = f"{W}/_filtre.txt"; open(fc, "w").write(";\n".join(filters))
os.makedirs(f"{W}/final", exist_ok=True)
cikti = f"{W}/final/{CFG['cikti']}"
subprocess.run([FF + "ffmpeg.exe", "-v", "error", "-y", *inputs, "-/filter_complex", win(fc),
    "-map", "0:v", "-map", "[out]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
    "-t", str(SURE), "-movflags", "+faststart", win(cikti)], check=True)
print("\n".join(rapor)); print("Çıktı:", cikti)
