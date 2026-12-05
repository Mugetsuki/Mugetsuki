from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.comments import Comment
from openpyxl.formatting.rule import ColorScaleRule
import sys
out=sys.argv[1]
wb=Workbook()
F="Arial"
H=Font(name=F,bold=True,color="FFFFFF"); HF=PatternFill("solid",fgColor="1F4E78")
B=Font(name=F); BB=Font(name=F,bold=True); BLUE=Font(name=F,color="0000FF")
thin=Side(style="thin",color="BFBFBF"); BR=Border(left=thin,right=thin,top=thin,bottom=thin)
WR=Alignment(wrap_text=True,vertical="top")
YEL=PatternFill("solid",fgColor="FFFF00")

# ---------- Karşılaştırma ----------
ws=wb.active; ws.title="Karşılaştırma"
ws["A1"]="Ayaklı Projeksiyon Perdesi Karşılaştırması (ev + bahçe, İzmir) — 05.12.2026"; ws["A1"].font=Font(name=F,bold=True,size=14)
ws["A2"]="Fiyatlar araştırma anındaki en düşük bulunan pazaryeri fiyatıdır; almadan önce linkten kontrol edin. Mavi = girilen veri, siyah = formül."; ws["A2"].font=Font(name=F,italic=True,size=9)
hdr=["Sıra","Model","Tip","Perde ölçüsü (cm, G x Y)","Genişlik (cm)","Yükseklik (cm)","16:9 film için kullanılabilir boy (inç)","En düşük fiyat (TL)","Nerede","Ortalama puan (5)","Yorum sayısı","Bahçe/dayanıklılık (1-5)","Taşınabilirlik (1-5)","Yorumlarda öne çıkan artılar","Yorumlarda öne çıkan şikâyetler","Fiyat-Performans Skoru (100)","Link"]
r0=4
for i,h in enumerate(hdr,1):
    c=ws.cell(r0,i,h); c.font=H; c.fill=HF; c.alignment=Alignment(wrap_text=True,vertical="center",horizontal="center"); c.border=BR
rows=[
 ["Havit PS100 (100 inç, 16:9)","Alt barlı ayak + gergi çubuklu çerçeve, çantalı","220 x 125",220,125,3419.10,"Akakçe en düşük; idefix 3.149 (indirimli), n11 3.599, Pazarama 3.899",4.7,51,4,4,
  "Çubuklar perdeyi düz ve gergin tutuyor (kırışık yok); 16:9 film için ideal; taşıma çantası var","Amazon'da puan 4,3 (19 yorum) — HB'den düşük; çantalı hali biraz ağır","https://www.akakce.com/projeksiyon-perdesi/havit.html"],
 ["Codegen TX-20 (200x200)","Tripod (3 ayak), siyah fonlu","200 x 200",200,200,4813.90,"Amazon TR; Akakçe 4.887; İzmir'de Tekizmir'de de satılıyor",4.8,72,3,4,
  "En çok ve en yüksek puanlı tripod (HB 4,7/55, Amazon 4,9/17); arkası siyah fonlu (ışık geçirmez); ofisler arası taşımaya uygun","Boy ayarı biraz zorlayıcı; bir kullanıcıda film ortasında üst kanca kaydı; tripod rüzgârda devrilmeye yatkın","https://www.akakce.com/projeksiyon-perdesi/en-ucuz-codegen-tx-20-200x200-tripod-fiyati,465036.html"],
 ["Codegen TX-18 (180x180)","Tripod (3 ayak), siyah fonlu","180 x 180",180,180,3799.00,"Amazon TR; projeksiyon.com.tr 4.561",4.7,None,3,4,
  "TX-20 ile aynı yapı, daha küçük ve hafif","TX-20 ile aynı (boy ayarı, rüzgâr); bu ölçü için ayrı yorum sayısı bulunamadı","https://www.amazon.com.tr/s?k=codegen+tx-18"],
 ["LiteOut 180x180 Mat Beyaz","Tripod (3 ayak)","180 x 180",180,180,3499.00,"Hepsiburada (Trendyol'da 1.072 TL indirim görüldü — kontrol edin)",4.4,53,3,4,
  "Gündüz bile net görüntü (kullanıcı); dalgalanma yok; orta salon için uygun boy","Bazılarında eksik montaj/mekanizma yerinden çıkma; ayak vidaları gevşek gelebilir; plastik kokusu; 'açık havada rüzgâr varsa sıkıntı'","https://www.hepsiburada.com/liteout-tripod-ayakli-projeksiyon-perdesi-180x180-cm-mat-beyaz-4k-uhd-1-1-model-pm-ofislotri180180"],
 ["LiteOut 150x150","Tripod (3 ayak)","150 x 150",150,150,1899.00,"Hepsiburada",4.5,13,2,5,
  "Ucuz, hafif","Ayakları tutan plastik parça ilk söküp takmada kırılmış (1 kullanıcı); bahçe için küçük","https://www.hepsiburada.com/liteout-150x150-cm-tripod-ayakli-tasinabilir-projeksiyon-perdesi-pm-HB00000I6DTA"],
 ["Peak T100 (200x200)","Tripod (3 ayak)","200 x 200",200,200,1890.00,"Hepsiburada — STOK YOK görünüyordu",4.4,12,3,4,
  "Fiyat-performans yeterli; tripodu pratik, kurulumu kolay","Az yorum; stokta yok, takip edilmeli","https://www.hepsiburada.com/peak-t100-200x200-cm-tripod-projeksiyon-perdesi-pm-ofispeakt100"],
 ["Havit PS60 (60 inç)","Alt barlı ayak + gergi çubuklu, çantalı","133 x 75",133,75,2631.00,"Amazon TR / Hepsiburada",4.7,27,4,5,
  "Çubuklarla düz ve gergin; kurulumu basit; piknik/kamp/bahçe için yeterli","60 inç küçük kalır (kalabalık izleme için değil); çanta biraz ağır","https://www.hepsiburada.com/havit-ps60-tasinabilir-ayakli-projeksiyon-perdesi-60-inc-pm-HBC00006LAOLZ"],
 ["BYINTEK 100 inç 16:9 iç/dış mekan","Ayaklı katlanır çerçeve, tam aksesuarlı, çantalı","221 x 125",221,125,7995.90,"Çiçeksepeti / Amazon TR",None,None,4,4,
  "Açıkça iç/dış mekan için satılıyor; tam aksesuar","Türkiye'de yorum bulunamadı; Havit PS100'ün iki katından pahalı","https://www.ciceksepeti.com/byintek-100-inc-16-9-ayakli-tasinabilir-katlanir-cantali-tam-aksesuarli-ic-dis-mekan-projeksiyon-fim-perdesi-kcm5996283"],
]
for k,rw in enumerate(rows):
    r=r0+1+k
    name,tip,olc,w,h,fiyat,ner,puan,yorum,bahce,tas,arti,eksi,link=rw
    ws.cell(r,2,name).font=BB; ws.cell(r,3,tip); ws.cell(r,4,olc)
    for col,v in [(5,w),(6,h),(8,fiyat),(10,puan),(11,yorum),(12,bahce),(13,tas)]:
        c=ws.cell(r,col,v); c.font=BLUE
    ws.cell(r,9,ner); ws.cell(r,14,arti); ws.cell(r,15,eksi)
    ws.cell(r,7,f"=ROUND(MIN(E{r},F{r}*16/9)*SQRT(1+(9/16)^2)/2.54,0)")
    ws.cell(r,17,link).hyperlink=link; ws.cell(r,17).font=Font(name=F,color="0563C1",underline="single")
last=r0+len(rows)
# weights block
wr=last+3
ws.cell(wr,2,"Skor ağırlıkları (değiştirebilirsiniz — sarı hücreler)").font=BB
W=[("Kullanıcı puanı",0.30),("Bahçe/dayanıklılık",0.30),("Fiyat (en ucuza göre)",0.25),("Yorum sayısı güveni (50+ yorum = tam)",0.15)]
for i,(n,v) in enumerate(W):
    ws.cell(wr+1+i,2,n).font=B; c=ws.cell(wr+1+i,3,v); c.font=BLUE; c.fill=YEL; c.number_format="0%"
ws.cell(wr+5,2,"Toplam (100% olmalı)").font=BB; ws.cell(wr+5,3,f"=SUM(C{wr+1}:C{wr+4})").number_format="0%"
ws.cell(wr+6,2,"Puanı/yorumu bulunamayan üründe o kalem 0 sayılır (BYINTEK bu yüzden geride). 'Bahçe/dayanıklılık' ve 'Taşınabilirlik' benim değerlendirmem: barlı/çubuklu gergi sistemi tripoddan daha stabil ve kırışıksız kabul edildi.").font=Font(name=F,italic=True,size=9)
w1,w2,w3,w4=[f"$C${wr+1+i}" for i in range(4)]
for r in range(r0+1,last+1):
    ws.cell(r,16,f"=ROUND(100*({w1}*N(J{r})/5+{w2}*L{r}/5+{w3}*MIN($H${r0+1}:$H${last})/H{r}+{w4}*MIN(1,N(K{r})/50)),1)").font=BB
    ws.cell(r,1,f"=RANK(P{r},$P${r0+1}:$P${last})")
    ws.cell(r,8).number_format='#,##0.00 "TL"'; ws.cell(r,10).number_format="0.0"
    for col in range(1,18):
        c=ws.cell(r,col); c.border=BR; c.alignment=WR
        if c.font.name!=F: c.font=Font(name=F,bold=c.font.bold,color=c.font.color)
ws.conditional_formatting.add(f"P{r0+1}:P{last}",ColorScaleRule(start_type="min",start_color="F8696B",mid_type="percentile",mid_value=50,mid_color="FFEB84",end_type="max",end_color="63BE7B"))
ws.cell(r0,7).comment=Comment("Kare (1:1) perdede 16:9 film yalnızca perde genişliği x (genişlik*9/16) alanını kullanır. Örn. 200x200 perdede film ~90 inç görünür.","Claude")
ws.cell(r0,11).comment=Comment("Codegen TX-20: Hepsiburada 55 + Amazon 17 = 72 değerlendirme toplandı. Diğerleri tek platform.","Claude")
widths=[6,26,26,13,10,10,13,14,30,10,10,12,12,45,45,14,30]
for i,wd in enumerate(widths,1): ws.column_dimensions[ws.cell(1,i).column_letter].width=wd
ws.freeze_panes="C5"
ws.auto_filter.ref=f"A{r0}:Q{last}"

# Yurt dışı referans
yr=wr+9
ws.cell(yr,2,"Yurt dışı referans (Türkiye'de fiyat/stok doğrulanamadı — skorlanmadı)").font=BB
ref=[["VEVOR 120 inç 16:9, bar ayaklı, çantalı","~61,90 USD (ABD, vevor.com / Best Buy)","4,6 / 88 yorum","Kırışıksız, kolay kurulum (2 kişiyle ~20 dk); şikâyet: ayaklar hafif, rüzgârda endişe","https://www.vevor.com/projector-screens-c_11533/vevor-projector-screen-with-stand-120-inch-16-9-4k-1080-hd-outdoor-movie-screen-with-stand-wrinkle-free-projection-screen-with-bar-feet-and-carry-bag-for-home-theater-cinema-backyard-movie-night-p_010381634941"],
     ["Elite Screens Yard Master 2 (100 inç, katlanır çerçeve)","~396 USD (Crutchfield); Avrupa'da 299 EUR'dan başlıyor","Premium sınıf","Gerçek dış mekan çerçeveli perde; en sağlam ama bütçenin çok üstünde","https://elitescreens.eu/collections/yard-master-2"]]
for i,h in enumerate(["Model","Fiyat","Puan","Not","Link"],2):
    c=ws.cell(yr+1,i,h); c.font=H; c.fill=HF
for k,rw in enumerate(ref):
    for i,v in enumerate(rw,2):
        c=ws.cell(yr+2+k,i,v); c.font=B; c.alignment=WR; c.border=BR
    ws.cell(yr+2+k,6).hyperlink=rw[4]

# ---------- Öneri ----------
o=wb.create_sheet("Öneri",0)
o.column_dimensions["A"].width=24; o.column_dimensions["B"].width=95
o["A1"]="Kısa Sonuç"; o["A1"].font=Font(name=F,bold=True,size=16)
lines=[
("1. TERCİH","Havit PS100 — 100 inç 16:9, ~3.400–3.900 TL. Hem ev hem bahçe için en iyi denge: alt barlı ayak + gergi çubukları sayesinde tripoddan daha stabil ve kırışıksız; film formatına (16:9) birebir uygun, çantalı. Hepsiburada 4,7 / 51 yorum."),
("2. TERCİH","Codegen TX-20 — 200x200 tripod, ~4.800–4.900 TL. En çok ve en yüksek puanlı tripod (toplam ~72 yorum, 4,7–4,9). İzmir'de Tekizmir mağazasında da var (yerinde görmek/iade kolaylığı). Kare perde: 16:9 filmde ~90 inç kullanılır; sunum/slayt için ise çok iyi."),
("BÜTÇE","Peak T100 200x200 (1.890 TL, stokta yok görünüyordu) ya da LiteOut 180x180 (~3.500 TL, kampanyada çok daha ucuz düşebiliyor). Ucuz ama montaj/parça kalitesi şikâyetleri var."),
("KÜÇÜK/MOBİL","Havit PS60 — 60 inç, ~2.630 TL, 4,7 puan. Piknik, kamp, küçük bahçe için; kalabalık izleme için küçük."),
("BAHÇE İÇİN UYARI","Hiçbir ayaklı perde gerçek anlamda su geçirmez değil: yağmurda bırakmayın, kullanım sonrası çantaya kaldırın. Rüzgâr en büyük sorun (İzmir'de akşam imbatı!): ayakları kum torbası/ağırlıkla sabitleyin ya da ipli kazıkla gerin. Tripodlar barlı ayaklılardan daha kolay devrilir."),
("ALMADAN ÖNCE","Fiyatlar 05.12.2026 araması; Akakçe/Cimri'den güncel en ucuzu kontrol edin. Yorumlarda kargo hasarı/eksik parça şikâyetleri olduğu için kutu açılışında videolu kontrol ve iade süresi olan satıcı seçin."),
("SKOR NASIL?","'Karşılaştırma' sayfasındaki skor: %30 kullanıcı puanı + %30 bahçe/dayanıklılık + %25 fiyat + %15 yorum sayısı güveni. Sarı hücrelerden ağırlıkları değiştirince sıralama kendiliğinden güncellenir."),
]
for i,(a,b) in enumerate(lines):
    r=3+i; o.cell(r,1,a).font=BB; c=o.cell(r,2,b); c.font=B; c.alignment=WR
    o.row_dimensions[r].height=48
o.cell(3,1).fill=PatternFill("solid",fgColor="C6EFCE"); o.cell(4,1).fill=PatternFill("solid",fgColor="DDEBF7")

# ---------- Kaynaklar ----------
k=wb.create_sheet("Kaynaklar")
k["A1"]="Kaynaklar (05.12.2026 tarihli web araması)"; k["A1"].font=BB
src=["https://www.hepsiburada.com/ayakli-tripod-projeksiyon-perdeleri-c-271967",
"https://www.trendyol.com/ayakli-projeksiyon-perdesi-y-s66425",
"https://www.akakce.com/projeksiyon-perdesi/havit.html",
"https://www.pazarama.com/havit-220x125cm-ayarlanabilir-100inc-ayakli-projeksiyon-perdesi-p-6939119065010",
"https://www.idefix.com/havit-220x125cm-ayarlanabilir-100inc-169-boyut-ayakli-projeksiyon-perdesi-p-1090186",
"https://www.amazon.com.tr/Havit-220x125cm-Ayarlanabilir-100in%C3%A7-Projeksiyon/dp/B0CJF8RS8T",
"https://www.amazon.com.tr/Codegen-200X200cm-Ta%C5%9F%C4%B1nabilir-Projeksiyon-perdesi/dp/B0074V4H84",
"https://www.hepsiburada.com/codegen-tx-20-200x200-cm-tripod-ayakli-tasinabilir-manuel-projeksiyon-perdesi-arkasi-siyah-fonlu-pm-HB00000F7Y3B",
"https://www.tekizmir.com/codegen-tx-20-200x200-tripod-projeksiyon-perdesi-10338.html",
"https://www.projeksiyon.com.tr/tasinabilir-projeksiyon-perdesi",
"https://www.hepsiburada.com/peak-t100-200x200-cm-tripod-projeksiyon-perdesi-pm-ofispeakt100",
"https://www.hepsiburada.com/liteout-tripod-ayakli-projeksiyon-perdesi-180x180-cm-mat-beyaz-4k-uhd-1-1-model-pm-ofislotri180180",
"https://www.hepsiburada.com/liteout-150x150-cm-tripod-ayakli-tasinabilir-projeksiyon-perdesi-pm-HB00000I6DTA",
"https://www.hepsiburada.com/havit-ps60-tasinabilir-ayakli-projeksiyon-perdesi-60-inc-pm-HBC00006LAOLZ",
"https://www.ciceksepeti.com/byintek-100-inc-16-9-ayakli-tasinabilir-katlanir-cantali-tam-aksesuarli-ic-dis-mekan-projeksiyon-fim-perdesi-kcm5996283",
"https://www.vevor.com/projector-screens-c_11533/vevor-projector-screen-with-stand-120-inch-16-9-4k-1080-hd-outdoor-movie-screen-with-stand-wrinkle-free-projection-screen-with-bar-feet-and-carry-bag-for-home-theater-cinema-backyard-movie-night-p_010381634941",
"https://www.crutchfield.com/p_651OMS100H/Elite-Screens-Yard-Master-2-Dual-100.html",
"https://www.rollingstone.com/product-recommendations/lifestyle/best-projector-screen-tripod-1054057/"]
for i,s in enumerate(src):
    c=k.cell(3+i,1,s); c.hyperlink=s; c.font=Font(name=F,color="0563C1",underline="single")
k.column_dimensions["A"].width=120
wb.save(out)
