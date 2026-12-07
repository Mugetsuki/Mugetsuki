#!/bin/bash
# Telifsiz ambient altlık + çan + whoosh üretir. Kullanım: bash muzik-uret.sh <klasör (WSL yolu)>
set -e; cd "$1"
FF="/mnt/c/Users/YAKIN EVREN/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.0.2-full_build/bin/ffmpeg.exe"
note(){ echo "(sin(2*PI*$1*t)+0.7*sin(2*PI*$1*1.004*t))"; }
A="$(note 110)+$(note 164.81)+0.8*$(note 220)+0.7*$(note 261.63)+0.5*$(note 329.63)+0.35*$(note 493.88)"   # Am9
B="$(note 87.31)+$(note 130.81)+0.8*$(note 174.61)+0.7*$(note 220)+0.5*$(note 261.63)+0.35*$(note 329.63)"  # Fmaj7
EXPR="0.045*((0.5+0.5*cos(2*PI*t/16))*($A)+(0.5-0.5*cos(2*PI*t/16))*($B))*(0.85+0.15*sin(2*PI*t/5))"
"$FF" -v error -y -f lavfi -i "aevalsrc='$EXPR':s=44100:d=${SURE:-59}" -af "lowpass=f=1600,aecho=0.8:0.85:120|260:0.35|0.25,afade=t=in:d=2.5,afade=t=out:st=$(( ${SURE:-59} - 4 )):d=3" -ac 2 muzik-pad.wav
"$FF" -v error -y -f lavfi -i "aevalsrc='0.25*(sin(2*PI*1318.5*t)+0.6*sin(2*PI*1975.5*t)+0.3*sin(2*PI*2637*t))*exp(-3.2*t)':s=44100:d=2.2" -af "aecho=0.7:0.6:180:0.3" -ac 2 can.wav
"$FF" -v error -y -f lavfi -i "aevalsrc='0.25*(sin(2*PI*987.8*t)+0.6*sin(2*PI*1480*t)+0.3*sin(2*PI*1975.5*t))*exp(-2.6*t)':s=44100:d=2.4" -ac 2 can2.wav
"$FF" -v error -y -f lavfi -i "anoisesrc=c=pink:d=1.1:a=0.35:r=44100" -af "highpass=f=400,lowpass=f=5000,afade=t=in:d=0.7:curve=exp,afade=t=out:st=0.7:d=0.4" -ac 2 whoosh.wav
