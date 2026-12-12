import subprocess, os, json, sys
from PIL import Image, ImageDraw, ImageFont
FF='/mnt/c/Users/YAKIN EVREN/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe/ffmpeg-9.0.2-full_build/bin/ffmpeg.exe'
FP=FF.replace('ffmpeg.exe','ffprobe.exe')
D='/mnt/e/Users/pc/Kaesu-Felsefe-Atolyesi/Atolyeler-14-Aralik/gyges-video'
W,H=1920,1080
FONT=sys.argv[1]
T=[l for l in open(D+'/ses/metin.txt').read().split('\n') if l.strip()]
def w(p): return subprocess.check_output(['wslpath','-w',p]).decode().strip()
def dur(p): return float(subprocess.check_output([FP,'-v','error','-show_entries','format=duration','-of','csv=p=0',w(p)]).decode().strip())
os.makedirs(D+'/is',exist_ok=True)
parts=[]
for i,t in enumerate(T,1):
    img=Image.open(f'{D}/sahne-{i}.png').convert('RGB')
    # cover-crop to 16:9
    r=max(W/img.width,H/img.height); img=img.resize((int(img.width*r)+1,int(img.height*r)+1),Image.LANCZOS)
    l=(img.width-W)//2; u=(img.height-H)//2; img=img.crop((l,u,l+W,u+H)); img.save(f'{D}/is/k{i}.png')
    # caption
    cap=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(cap); f=ImageFont.truetype(FONT,44)
    words=t.replace('...','').split(); lines=[]; cur=''
    for x in words:
        if d.textlength(cur+' '+x,font=f)>W-360: lines.append(cur.strip()); cur=x
        else: cur+=' '+x
    lines.append(cur.strip())
    lh=60; bh=len(lines)*lh+40; y0=H-bh-50
    d.rounded_rectangle((140,y0,W-140,y0+bh),radius=24,fill=(32,43,35,205))
    for k,ln in enumerate(lines):
        tw=d.textlength(ln,font=f); d.text(((W-tw)/2,y0+20+k*lh),ln,font=f,fill=(243,238,200,255))
    cap.save(f'{D}/is/c{i}.png')
    a=f'{D}/ses/s{i}.mp3'; du=dur(a)+(2.0 if i==len(T) else 1.2); fr=int(du*30)
    z=f"zoompan=z='1+0.06*on/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s={W}x{H}:fps=30"
    out=f'{D}/is/p{i}.mp4'
    fc=f"[0:v]scale=2400:-1,{z},fade=t=in:st=0:d=0.6,fade=t=out:st={du-0.6:.2f}:d=0.6[v];[1:v]format=rgba,fade=t=in:st=0.3:d=0.4:alpha=1,fade=t=out:st={du-0.7:.2f}:d=0.4:alpha=1[c];[v][c]overlay=0:0,format=yuv420p[o];[2:a]apad,atrim=0:{du:.2f},afade=t=in:d=0.2[a]"
    subprocess.run([FF,'-y','-v','error','-loop','1','-i',w(f'{D}/is/k{i}.png'),'-loop','1','-i',w(f'{D}/is/c{i}.png'),'-i',w(a),'-filter_complex',fc,'-map','[o]','-map','[a]','-t',f'{du:.2f}','-c:v','libx264','-preset','medium','-crf','20','-c:a','aac','-b:a','160k','-ar','44100',w(out)],check=True)
    parts.append(out); print(i,round(du,1))
open(D+'/is/liste.txt','w').write(''.join(f"file '{w(p)}'\n" for p in parts))
subprocess.run([FF,'-y','-v','error','-f','concat','-safe','0','-i',w(D+'/is/liste.txt'),'-c','copy',w(D+'/gyges-yuzugu-hikaye.mp4')],check=True)
print('ok',dur(D+'/gyges-yuzugu-hikaye.mp4'))
