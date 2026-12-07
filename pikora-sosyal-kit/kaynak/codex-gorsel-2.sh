#!/usr/bin/env bash
# "Bizim gördüğümüz / Onun gördüğü" dizisinin Pikora sürümlerini Codex'e ürettirir (WSL'den codex-sor ile).
# Codex görseli kendi klasörüne kaydeder; betik oradan kit klasörüne kopyalar.
# Kullanım: bash pikora-sosyal-kit/kaynak/codex-gorsel.sh [numara ...]   (boşsa 7–14 arası hepsi; ikinci parti)
set -uo pipefail
HEDEF="/mnt/c/Users/YAKIN EVREN/Documents/Picora/sosyal-kit-2026-11-15/8-bizim-gordugumuz"
HEDEF_WIN='C:\Users\YAKIN EVREN\Documents\Picora\sosyal-kit-2026-11-15\8-bizim-gordugumuz'

ORTAK="Bu klasördeki referans/ altında dört örnek görsel ve ornek-1-bandana.png var ('Bizim gördüğümüz / Onun gördüğü' dizisi). Onlara bak ve AYNI tarzda tek bir yeni görsel üret. Görsel üretim aracını kullan. Biçim: dikey 4:5, iki panel alt alta, arada ince beyaz çizgi, düz pastel tek renk zemin, parlak yumuşak ışıklı 3B karikatür tarzı, el çizimi vurgu çizgileri. Yazılar kalın, yuvarlak hatlı, koyu lacivert, yumuşak renkli etiket kutuları içinde; Türkçe harfler (ğ, ü, ö, ş, ı, İ) doğru olmalı. Sağ alt köşeye küçük '@pikora.pati' yaz. Hayvan ipi, yumağı ya da ürünü ısırmıyor, çiğnemiyor, yutmuyor. Başka dosyaya dokunma. Bitince üretilen dosyanın yolunu ve görselde yazan metinleri bildir."

declare -A AD ISTEM
AD[7]="ornek-7-gece-hilali"
ISTEM[7]="Zemin açık lacivert-mavi pastel. Üst panel yazısı harfi harfine: 'Bizim gördüğümüz:' ve altında 'Hilalli bir bandana'. Üst panelde siyah tığ işi üçgen kedi bandanası, ortasında açık mavi örgü hilal, mor kenar. Alt panel yazısı harfi harfine: 'Onun gördüğü:' ve altında 'Gece nöbetçisi üniforması'. Alt panelde simsiyah bir kedi boynunda aynı bandanayla gece pencere pervazında dimdik nöbet tutuyor, arkada büyük bir ay; çok ciddi ve gururlu."
AD[8]="ornek-8-portakal"
ISTEM[8]="Zemin şeftali. Üst panel yazısı harfi harfine: 'Bizim gördüğümüz:' ve altında 'Portakallı bir bandana'. Üst panelde krem tığ işi üçgen bandana, ortasında örgü portakal ve yeşil yaprak, turuncu kenar. Alt panel yazısı harfi harfine: 'Onun gördüğü:' ve altında 'Yaz tatili bileti'. Alt panelde sarman (turuncu) bir kedi boynunda aynı bandanayla minik bir şezlongda uzanmış, güneş gözlüklü, yanında şemsiye ve portakal suyu; tam tatil keyfi."
AD[9]="ornek-9-balik"
ISTEM[9]="Zemin nane yeşili. Üst panel yazısı harfi harfine: 'Bizim gördüğümüz:' ve altında 'Balıklı bir bandana'. Üst panelde nane yeşili tığ işi üçgen bandana, ortasında mercan yüzgeçli küçük örgü balık. Alt panel yazısı harfi harfine: 'Onun gördüğü:' ve altında 'Hayatının avı'. Alt panelde siyah beyaz smokin bir kedi boynunda aynı bandanayla balıkçı şapkası takmış, elinde olta, kupa kazanmış gibi gururla poz veriyor; bandanadaki balık örgü olarak boynunda duruyor."
AD[10]="ornek-10-kargo"
ISTEM[10]="Zemin sarı. Üst panel yazısı harfi harfine: 'Bizim gördüğümüz:' ve altında 'Kargo paketi'. Üst panelde iple bağlanmış küçük, sade bir kargo paketi. Alt panel yazısı harfi harfine: 'Onun gördüğü:' ve altında 'Adına gelmiş kraliyet hediyesi'. Alt panelde aynı paket kadife yastık üstünde, altın kurdeleli ve ışıltılı; tekir bir kedi minik bir taçla paketin başında, patisini göğsüne koymuş, çok duygulanmış."
AD[11]="ornek-11-sepet"
ISTEM[11]="Zemin pembe. Üst panel yazısı harfi harfine: 'Bizim gördüğümüz:' ve altında 'Örgü sepeti'. Üst panelde içinde renkli ip yumakları olan hasır bir örgü sepeti. Alt panel yazısı harfi harfine: 'Onun gördüğü:' ve altında 'Dünyanın en rahat yatağı'. Alt panelde tekir bir kedi aynı sepetin içine kıvrılmış, yumakların üstünde mışıl mışıl uyuyor; sepet bulut gibi yumuşak ve ışıltılı görünüyor."
AD[12]="ornek-12-telefon"
ISTEM[12]="Zemin lavanta. Üst panel yazısı harfi harfine: 'Bizim gördüğümüz:' ve altında 'İnsanının telefonu'. Üst panelde masada duran sade bir akıllı telefon. Alt panel yazısı harfi harfine: 'Onun gördüğü:' ve altında 'Sipariş merkezi'. Alt panelde sarman (turuncu) bir kedi minik bir kulaklık takmış, telefonun başında çağrı merkezi çalışanı gibi oturuyor, patisiyle ekrana basıyor; ekranda bir sohbet balonu ve pati izi var."
AD[13]="ornek-13-madalya"
ISTEM[13]="Zemin açık mavi. Üst panel yazısı harfi harfine: 'Bizim gördüğümüz:' ve altında 'Çiçekli bir kolye'. Üst panelde krem örgü ipte bordo tığ işi çiçek, ortası hardal sarısı; ipin uçları uzun. Alt panel yazısı harfi harfine: 'Onun gördüğü:' ve altında 'Birincilik madalyası'. Alt panelde simsiyah bir kedi boynunda aynı kolyeyle birincilik kürsüsünün 1 numarasında, göğsünü kabartmış; etrafta konfeti."
AD[14]="ornek-14-serif"
ISTEM[14]="Zemin sarı-hardal pastel. Üst panel yazısı harfi harfine: 'Bizim gördüğümüz:' ve altında 'Güneşli bir bandana'. Üst panelde lacivert tığ işi üçgen bandana, ortasında sarı-turuncu örgü güneş. Alt panel yazısı harfi harfine: 'Onun gördüğü:' ve altında 'Mahallenin şerif rozeti'. Alt panelde küçük, tüylü bir köpek boynunda aynı bandanayla minik bir şerif şapkası takmış, sokağın ortasında kendinden emin duruyor; arkasında ona hayranlıkla bakan bir kedi."

[ $# -gt 0 ] && SIRA="$*" || SIRA="7 8 9 10 11 12 13 14"
for n in $SIRA; do
  cikti="$(codex-sor --klasor "$HEDEF_WIN" "$ORTAK ${ISTEM[$n]}" 2>&1)"
  # Codex yolu /C:/..., C:\... ya da backtick içinde verebiliyor; exec kimliğinden bul.
  kimlik="$(printf '%s' "$cikti" | grep -oE 'exec-[0-9a-f-]{36}\.png' | tail -1)"
  yol=""; [ -n "$kimlik" ] && yol="$(find "/mnt/c/Users/YAKIN EVREN/.codex/generated_images" -name "$kimlik" | head -1)"
  if [ -n "$yol" ] && [ -f "$yol" ]; then
    cp "$yol" "$HEDEF/${AD[$n]}.png" && echo "TAMAM $n ${AD[$n]}.png"
  else
    echo "OLMADI $n: $(printf '%s' "$cikti" | tail -c 400)"
  fi
done
