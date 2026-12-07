#!/usr/bin/env bash
# "Bizim gördüğümüz / Onun gördüğü" dizisinin Pikora sürümlerini Codex'e ürettirir (WSL'den codex-sor ile).
# Codex görseli kendi klasörüne kaydeder; betik oradan kit klasörüne kopyalar.
# Kullanım: bash pikora-sosyal-kit/kaynak/codex-gorsel.sh [numara ...]   (boşsa 2–6 arası hepsi)
set -uo pipefail
HEDEF="/mnt/c/Users/YAKIN EVREN/Documents/Picora/sosyal-kit-2026-11-15/8-bizim-gordugumuz"
HEDEF_WIN='C:\Users\YAKIN EVREN\Documents\Picora\sosyal-kit-2026-11-15\8-bizim-gordugumuz'

ORTAK="Bu klasördeki referans/ altında dört örnek görsel ve ornek-1-bandana.png var ('Bizim gördüğümüz / Onun gördüğü' dizisi). Onlara bak ve AYNI tarzda tek bir yeni görsel üret. Görsel üretim aracını kullan. Biçim: dikey 4:5, iki panel alt alta, arada ince beyaz çizgi, düz pastel tek renk zemin, parlak yumuşak ışıklı 3B karikatür tarzı, el çizimi vurgu çizgileri. Yazılar kalın, yuvarlak hatlı, koyu lacivert, yumuşak renkli etiket kutuları içinde; Türkçe harfler (ğ, ü, ö, ş, ı, İ) doğru olmalı. Sağ alt köşeye küçük '@pikora.pati' yaz. Hayvan ipi, yumağı ya da ürünü ısırmıyor, çiğnemiyor, yutmuyor. Başka dosyaya dokunma. Bitince üretilen dosyanın yolunu ve görselde yazan metinleri bildir."

declare -A AD ISTEM
AD[2]="ornek-2-yumak"
ISTEM[2]="Zemin şeftali. Üst panel yazısı harfi harfine: 'Bizim gördüğümüz:' ve altında 'Bir yumak ip'. Üst panelde sade, turuncu bir örgü ipi yumağı. Alt panel yazısı harfi harfine: 'Onun gördüğü:' ve altında 'Yakalanması gereken dev bir av'. Alt panelde aynı yumağın dev, yaramaz gözleri olan, yuvarlanarak kaçan hali; tekir bir kedi arkasında avcı pozunda çömelmiş, gözleri kocaman, kalçasını sallıyor."
AD[3]="ornek-3-kutu"
ISTEM[3]="Zemin sarı. Üst panel yazısı harfi harfine: 'Bizim gördüğümüz:' ve altında 'Sipariş kutusu'. Üst panelde küçük, sade bir karton koli. Alt panel yazısı harfi harfine: 'Onun gördüğü:' ve altında 'Beş yıldızlı saray'. Alt panelde aynı kolinin kuleleri, bayrağı ve kırmızı halısı olan görkemli karton saray hali; siyah beyaz smokin bir kedi içinde tahtta kurulmuş, çok memnun."
AD[4]="ornek-4-papyon"
ISTEM[4]="Zemin nane yeşili. Üst panel yazısı harfi harfine: 'Bizim gördüğümüz:' ve altında 'Papyonlu bir kolye'. Üst panelde düz zeminde duran, krem örgü ipte bordo tığ işi papyonlu kedi kolyesi; ipin uçları uzun. Alt panel yazısı harfi harfine: 'Onun gördüğü:' ve altında 'Kırmızı halı davetiyesi'. Alt panelde simsiyah bir kedi boynunda aynı papyonla kırmızı halıda yürüyor, kendinden emin; arkada fotoğraf makinesi flaşları patlıyor."
AD[5]="ornek-5-pay"
ISTEM[5]="Zemin pembe. Üst panel yazısı harfi harfine: 'Bizim gördüğümüz:' ve altında 'Bir kolye'. Üst panelde krem örgü ipte pembe tığ işi çiçekli kedi kolyesi; ipin uçları uzun. Alt panel yazısı harfi harfine: 'Onun gördüğü:' ve altında 'Barınaktaki dostlara bir kap mama'. Alt panelde dolu bir mama kabının başında mutlu bir sarman kedi ve küçük bir köpek; sıcak, sevgi dolu bir hava, korku ya da üzüntü yok."
AD[6]="ornek-6-ip"
ISTEM[6]="Zemin lavanta. Üst panel yazısı harfi harfine: 'Bizim gördüğümüz:' ve altında 'Uzun bırakılmış bir ip'. Üst panelde çiçekli örgü kolyenin uzun, bağlanmamış iki ip ucu yakın planda. Alt panel yazısı harfi harfine: 'Onun gördüğü:' ve altında 'Tam bana göre dikilmiş'. Alt panelde küçük, tüylü bir köpek boynunda aynı kolye fiyonkla bağlanmış, aynada kendine hayranlıkla bakıyor; yanında bir kedi onaylar gibi bakıyor."

[ $# -gt 0 ] && SIRA="$*" || SIRA="2 3 4 5 6"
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
