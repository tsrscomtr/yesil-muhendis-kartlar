# Yeşil Mühendis – Günlük Bilgi Kartları

KGK Kurumsal Sürdürülebilirlik Raporlama Uzmanlığı sınavı adayları için günlük bilgi kartı görselleri (TSRS 1, TSRS 2, Kurul kararları).

- `kartlar/` – Instagram'da paylaşılan 1080×1350 PNG kartlar
- `scripts/render_card.py` – kart tasarımını PNG'ye çeviren betik
- `index.html` – kart izleyici sayfası (GitHub Pages: https://tsrscomtr.github.io/yesil-muhendis-kartlar/). Depoya eklenen yeni kartı kendiliğinden gösterir; dosya adı `kart-NN.png`, commit mesajı `Kart #NN – Konu` biçiminde olmalı.

## Panel ekran görüntüsü gönderileri (`paneller/`)

tsrs.com.tr panelinden alınan ekran görüntülerinin Instagram gönderisine dönüştürülmüş hâlleri.

- `paneller/kaynak/` – ham ekran görüntüleri ve kesitler
- `paneller/icerik/<slug>.json` – başlık, özet, rakam kartları, soru metni
- `paneller/<slug>_A_kurumsal_cerceve.png` – yayınlanan görsel (1080×1350)
- `scripts/panel_sablonu.py` – şablon betiği (varsayılan: A · kurumsal çerçeve)

```bash
python3 scripts/panel_sablonu.py paneller/icerik/panel-001-t1-kapsam3.json
SABLON=A_kurumsal_cerceve,E_soru_karti python3 scripts/panel_sablonu.py paneller/icerik/<slug>.json
```

Buffer'a verilen görsel adresi:
`https://raw.githubusercontent.com/tsrscomtr/yesil-muhendis-kartlar/main/paneller/<dosya>.png`
