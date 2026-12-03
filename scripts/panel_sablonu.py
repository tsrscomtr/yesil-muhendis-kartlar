"""Yeşil Mühendis Eğitim Paneli – panel ekran görüntüsü şablonları (Instagram).
Kullanım (depo kökünden):
  python3 scripts/panel_sablonu.py paneller/icerik/<slug>.json            -> varsayılan: A (kurumsal çerçeve)
  SABLON=A_kurumsal_cerceve,E_soru_karti python3 scripts/panel_sablonu.py ...  -> seçili şablonlar
Çıktı: paneller/<slug>_<sablon>.png
Şablonlar: A_kurumsal_cerceve (4:5, VARSAYILAN) · B_vaka_karti (4:5) · C_kare_muhur (1:1) · D_hikaye (9:16) · E_soru_karti (4:5)
Not: Playwright + Chrome, Inter Display ve Gelasio yazı tipleri gerekir.
"""
import json, sys, base64, pathlib, html
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
cfg = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
E = html.escape

def data_uri(p):
    return "data:image/png;base64," + base64.b64encode((ROOT / p).read_bytes()).decode()

EKRAN, K1, K2 = data_uri(cfg["ekran"]), data_uri(cfg["kesit1"]), data_uri(cfg["kesit2"])

# --- Ortak marka parçaları -------------------------------------------------
LEAF = """<svg viewBox="0 0 40 40" width="{s}" height="{s}"><circle cx="20" cy="20" r="19" fill="{bg}"/>
<path d="M12 27c0-9 6-15 17-16-1 11-7 17-16 17" fill="none" stroke="{fg}" stroke-width="2.4" stroke-linecap="round"/>
<path d="M12 28l9-9" stroke="{fg}" stroke-width="2.4" stroke-linecap="round"/></svg>"""

def leaf(s=44, bg="#d8b56a", fg="#0f3b2e"):
    return LEAF.format(s=s, bg=bg, fg=fg)

def marka(koyu=True, s=46):
    c1 = "#f3eedf" if koyu else "#0f3b2e"
    c2 = "#a9c3b6" if koyu else "#4d6b5f"
    return f"""<div class="marka">{leaf(s)}<div><div class="m1" style="color:{c1}">Yeşil Mühendis Eğitim Paneli</div>
<div class="m2" style="color:{c2}">KSRU &amp; Sürdürülebilirlik Denetimi sınavlarına hazırlık</div></div></div>"""

def vaka_cipleri(koyu=False):
    out = []
    for v in cfg["vakalar"]:
        neg = v["fark"].startswith("−")
        out.append(f"""<div class="cip {'k' if koyu else ''}"><div class="ck">{E(v['kod'])}</div>
<div class="cad">{E(v['ad'])}</div>
<div class="cdeg"><span class="eski">{v['once']}</span><span class="ok">→</span><b>{v['sonra']}</b></div>
<div class="cfark {'neg' if neg else 'poz'}">{v['fark']} {cfg['birim']}</div></div>""")
    return "".join(out)

def tarayici(src, url="tsrs.com.tr/uye"):
    return f"""<div class="tar"><div class="tbar"><i></i><i></i><i></i><div class="url">🔒 {url}</div></div>
<img src="{src}"></div>"""

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'Inter Display','Inter',sans-serif;-webkit-font-smoothing:antialiased}
.sayfa{position:relative;overflow:hidden}
.serif{font-family:'Gelasio','Crimson Text',serif}
.marka{display:flex;align-items:center;gap:14px}
.m1{font-weight:700;font-size:23px;letter-spacing:.2px}
.m2{font-size:15px;margin-top:2px}
.chip{display:inline-block;padding:8px 16px;border-radius:99px;font-size:17px;font-weight:600;letter-spacing:.3px}
.tar{background:#fff;border-radius:14px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.35)}
.tbar{height:40px;background:#e9ece9;display:flex;align-items:center;gap:8px;padding:0 16px}
.tbar i{width:12px;height:12px;border-radius:50%;background:#c9cfcb;display:block}
.tbar i:first-child{background:#e46f5f}.tbar i:nth-child(2){background:#e7b84f}.tbar i:nth-child(3){background:#62b56e}
.url{margin-left:18px;flex:1;background:#fff;border-radius:7px;height:26px;font-size:14px;color:#4b5a53;display:flex;align-items:center;padding-left:12px}
.tar img{display:block;width:100%}
.cip{flex:1;background:#fff;border:1px solid #dfe6df;border-radius:14px;padding:16px 16px 14px}
.cip.k{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.14)}
.ck{font-weight:800;font-size:15px;color:#1f6b52}.cip.k .ck{color:#d8b56a}
.cad{font-size:15px;color:#4b5a53;margin:4px 0 10px;line-height:1.3;min-height:39px}.cip.k .cad{color:#b9cdc3}
.cdeg{font-size:25px;color:#0f3b2e;white-space:nowrap}.cip.k .cdeg{color:#f3eedf}
.eski{text-decoration:line-through;opacity:.5;font-size:20px}.ok{margin:0 6px;opacity:.6}
.cfark{margin-top:6px;font-size:15px;font-weight:700}
.neg{color:#1f8a5b}.poz{color:#c0612b}.cip.k .neg{color:#7fd6a6}.cip.k .poz{color:#f0a070}
.not{font-size:14px;opacity:.75}
.rd{font-size:34px;font-weight:800;color:#0f3b2e;margin-top:8px}.rd small{font-size:15px;font-weight:600;opacity:.7}
.rd.gri{color:#7d8a84}.rd.yesil{color:#1f8a5b}
.cip.k .rd{color:#f3eedf}.cip.k .rd.gri{color:#9fb3a9}.cip.k .rd.yesil{color:#7fd6a6}
.cip.mini{flex:none;padding:12px 14px;border-radius:12px}.cip.mini .ck{font-size:13px}.cip.mini .cad{font-size:13px;margin:3px 0 4px;min-height:0}.cip.mini .rd{font-size:28px;margin-top:0}
.sec{background:#fff;border:1.5px solid #d6dfd8;border-radius:12px;padding:15px 20px;font-size:21px;color:#1d2f28}
"""

def sayfa(w, h, ic, bg):
    return f"""<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>{CSS}</style></head>
<body><div class="sayfa" style="width:{w}px;height:{h}px;background:{bg}">{ic}</div>
<script>
// Sığdır: ekran görüntüsü alana sığmıyorsa tarayıcı penceresini oranını koruyarak daralt
function sigdir(){{document.querySelectorAll('[data-sigdir]').forEach(function(al){{
  var kap=al.firstElementChild, tar=al.querySelector('.tar'), img=tar&&tar.querySelector('img'); if(!img) return;
  var cs=getComputedStyle(al), ic=al.clientHeight-parseFloat(cs.paddingTop)-parseFloat(cs.paddingBottom);
  if(tar.offsetHeight>ic){{var bar=tar.offsetHeight-img.offsetHeight; var gen=(ic-bar)*img.naturalWidth/img.naturalHeight; kap.style.width=gen+'px';}}
}});}}
window.addEventListener('load',sigdir);
</script></body></html>"""

# --- Rakam kartları (tek vaka) ----------------------------------------------
def rakam_kartlari(koyu=False):
    if "rakamlar" not in cfg:
        return vaka_cipleri(koyu)
    out = []
    for r in cfg["rakamlar"]:
        out.append(f"""<div class="cip {'k' if koyu else ''}"><div class="ck">{E(r['etiket'])}</div>
<div class="cad" style="min-height:0">{E(r['alt'])}</div>
<div class="rd {r.get('renk','')}">{r['deger']} <small>{cfg['birim']}</small></div></div>""")
    return "".join(out)

KOL = "position:absolute;inset:0;display:flex;flex-direction:column"

# --- A: Kurumsal çerçeve (4:5) ---------------------------------------------
def sablon_a():
    if cfg.get("panel_odak"):
        return sablon_a_odak()
    ic = f"""
<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:54px 54px"></div>
<div style="{KOL};padding:58px 70px 0">
 <div style="display:flex;justify-content:space-between;align-items:center">{marka(True)}<span class="chip" style="background:#d8b56a;color:#0f3b2e">{E(cfg['konu'])}</span></div>
 <div class="serif" style="margin-top:40px;color:#f3eedf;font-size:54px;line-height:1.12;font-weight:700">{E(cfg['baslik'])}</div>
 <div style="margin-top:20px;color:#b9cdc3;font-size:20px;line-height:1.5">{E(cfg['ozet'])}</div>
 <div data-sigdir style="flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:26px 0 20px">
   <div style="width:100%">{tarayici(EKRAN)}</div></div>
 <div style="display:flex;gap:14px;margin-bottom:22px">{rakam_kartlari(True)}</div>
 <div class="not" style="text-align:center;color:#a9c3b6;margin-bottom:16px">{E(cfg['not'])}</div>
 <div style="margin:0 -70px;height:96px;background:#d8b56a;display:flex;align-items:center;justify-content:space-between;padding:0 70px">
  <div style="color:#0f3b2e;font-size:19px;font-weight:600">Bu örnek, panelin <b>{E(cfg['bolum'])}</b> bölümünden</div>
  <div style="color:#0f3b2e;font-size:30px;font-weight:800;letter-spacing:.5px">tsrs.com.tr</div></div>
</div>"""
    return 1080, 1350, sayfa(1080, 1350, ic, "linear-gradient(160deg,#134a39 0%,#0b2f24 100%)")

# --- A (panel odaklı): büyük panel, küçük başlık, yanda mini rakam kartları --
def sablon_a_odak():
    kartlar = "".join(f"""<div class="cip k mini"><div class="ck">{E(r['etiket'])}</div>
<div class="cad">{E(r['alt'])}</div><div class="rd {r.get('renk','')}">{r['deger']}</div></div>""" for r in cfg.get("rakamlar", []))
    ic = f"""
<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.035) 1px,transparent 1px);background-size:54px 54px"></div>
<div style="{KOL};padding:44px 56px 0">
 <div style="display:flex;justify-content:space-between;align-items:center">{marka(True, 40)}<span class="chip" style="background:#d8b56a;color:#0f3b2e;font-size:15px">{E(cfg['konu'])}</span></div>
 <div class="serif" style="margin-top:26px;color:#f3eedf;font-size:40px;line-height:1.14;font-weight:700">{E(cfg['baslik'])}</div>
 <div style="margin-top:10px;color:#b9cdc3;font-size:17px;line-height:1.45">{E(cfg.get('ozet_kisa', cfg['ozet']))}</div>
 <div style="flex:1;min-height:0;display:flex;gap:26px;margin:24px 0 20px">
  <div data-sigdir style="flex:1;min-width:0;min-height:0;display:flex;align-items:center;justify-content:center">
   <div style="width:100%">{tarayici(EKRAN)}</div></div>
  <div style="flex:none;width:236px;display:flex;flex-direction:column;justify-content:center;gap:12px">
   <div style="color:#d8b56a;font-weight:800;font-size:13px;letter-spacing:1.5px">ÖRNEK ÜYE SONUÇLARI</div>
   {kartlar}
   <div class="not" style="color:#a9c3b6;font-size:12px;line-height:1.4">{E(cfg['not'])}</div></div>
 </div>
 <div style="margin:0 -56px;height:76px;background:#d8b56a;display:flex;align-items:center;justify-content:space-between;padding:0 56px">
  <div style="color:#0f3b2e;font-size:17px;font-weight:600">Bu ekran, panelin <b>{E(cfg['bolum'])}</b> bölümünden</div>
  <div style="color:#0f3b2e;font-size:28px;font-weight:800;letter-spacing:.5px">tsrs.com.tr</div></div>
</div>"""
    return 1080, 1350, sayfa(1080, 1350, ic, "linear-gradient(160deg,#134a39 0%,#0b2f24 100%)")

# --- B: Vaka kartı (4:5, açık zemin + köşe kurdelesi) -----------------------
def sablon_b():
    ic = f"""
<div style="{KOL};padding:60px 70px 0">
 {marka(False)}
 <div style="margin-top:34px;padding-right:50px"><span class="chip" style="background:#e3ece6;color:#1f6b52">{E(cfg['konu'])}</span></div>
 <div class="serif" style="margin-top:20px;color:#0f3b2e;font-size:52px;line-height:1.12;font-weight:700">{E(cfg['baslik'])}</div>
 <div style="margin-top:18px;color:#4b5a53;font-size:20px;line-height:1.5">{E(cfg['ozet'])}</div>
 <div style="flex:1;display:flex;align-items:center;margin:0 -12px">
  <div style="width:100%;transform:rotate(-1.2deg);background:#fff;padding:10px;border-radius:12px;box-shadow:0 24px 50px rgba(15,59,46,.22)"><img src="{K1}" style="width:100%;display:block;border-radius:6px"></div></div>
 <div style="display:flex;gap:14px">{rakam_kartlari()}</div>
 <div style="margin:26px 0 30px;border-left:5px solid #d8b56a;padding:6px 0 6px 20px;color:#0f3b2e;font-size:22px;font-weight:600;line-height:1.4">{E(cfg['kural'])}</div>
 <div style="margin:0 -70px;height:90px;background:#0f3b2e;display:flex;align-items:center;justify-content:space-between;padding:0 70px">
  <div class="not" style="color:#a9c3b6">{E(cfg['not'])}</div>
  <div style="color:#f3eedf;font-size:27px;font-weight:800">tsrs.com.tr <span style="color:#d8b56a">→</span></div></div>
</div>
<div style="position:absolute;top:44px;right:-62px;transform:rotate(45deg);background:#0f3b2e;color:#d8b56a;font-weight:800;font-size:16px;letter-spacing:2px;padding:10px 80px">PANELDEN</div>"""
    return 1080, 1350, sayfa(1080, 1350, ic, "#f4f1e8")

# --- C: Kare (1:1, iki kesit + mühür rozet) --------------------------------
def muhur(s=190):
    return f"""<svg viewBox="0 0 200 200" width="{s}" height="{s}"><defs><path id="c" d="M100,100 m-74,0 a74,74 0 1,1 148,0 a74,74 0 1,1 -148,0"/></defs>
<circle cx="100" cy="100" r="96" fill="#d8b56a"/><circle cx="100" cy="100" r="88" fill="none" stroke="#0f3b2e" stroke-width="2"/>
<text font-family="Inter Display" font-weight="800" font-size="17.5" letter-spacing="3" fill="#0f3b2e"><textPath href="#c">YEŞİL MÜHENDİS · EĞİTİM PANELİ ·</textPath></text>
<text x="100" y="96" text-anchor="middle" font-family="Gelasio" font-weight="700" font-size="22" fill="#0f3b2e">tsrs</text>
<text x="100" y="120" text-anchor="middle" font-family="Inter Display" font-weight="700" font-size="14" fill="#0f3b2e">.com.tr</text></svg>"""

def sablon_c():
    ic = f"""
<div style="{KOL}">
 <div style="background:#0f3b2e;padding:52px 300px 40px 64px">
  {marka(True, 40)}
  <div class="serif" style="margin-top:26px;color:#f3eedf;font-size:48px;font-weight:700;line-height:1.1">{E(cfg['kisa_baslik'])}</div>
  <div style="margin-top:14px;color:#b9cdc3;font-size:19px;line-height:1.4">{E(cfg['kural'])}</div></div>
 <div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:24px;padding:28px 54px 10px">
  <img src="{K2}" style="width:100%;border-radius:10px;box-shadow:0 14px 34px rgba(15,59,46,.18);background:#fff">
  <img src="{K1}" style="width:100%;border-radius:10px;box-shadow:0 14px 34px rgba(15,59,46,.18)"></div>
 <div style="padding:0 64px 32px;display:flex;justify-content:space-between;align-items:center">
  <div class="not" style="color:#4b5a53">{E(cfg['not'])}</div>
  <div style="color:#0f3b2e;font-weight:800;font-size:22px">{E(cfg['bolum'])}</div></div>
</div>
<div style="position:absolute;right:50px;top:90px;transform:rotate(-12deg)">{muhur()}</div>"""
    return 1080, 1080, sayfa(1080, 1080, ic, "#f4f1e8")

# --- D: Hikâye (9:16) -------------------------------------------------------
def sablon_d():
    ic = f"""
<div style="{KOL};padding:100px 70px 70px">
 {marka(True, 54)}
 <div style="margin-top:60px"><span class="chip" style="background:rgba(216,181,106,.15);color:#d8b56a;border:1px solid rgba(216,181,106,.5)">{E(cfg['konu'])}</span></div>
 <div class="serif" style="margin-top:26px;color:#f3eedf;font-size:66px;line-height:1.1;font-weight:700">{E(cfg['baslik'])}</div>
 <div style="flex:1;display:flex;align-items:center;margin:0 -10px"><div style="width:100%">{tarayici(EKRAN)}</div></div>
 <div style="display:flex;gap:14px">{rakam_kartlari(True)}</div>
 <div style="margin-top:40px;height:104px;border-radius:99px;background:#d8b56a;display:flex;align-items:center;justify-content:center;gap:18px;color:#0f3b2e;font-size:32px;font-weight:800">
  Paneli incele <span style="font-weight:600">·</span> tsrs.com.tr <span>→</span></div>
 <div class="not" style="margin-top:22px;text-align:center;color:#a9c3b6">{E(cfg['not'])}</div>
</div>"""
    return 1080, 1920, sayfa(1080, 1920, ic, "radial-gradient(120% 70% at 20% 0%,#1d5c47 0%,#0b2f24 60%,#08261d 100%)")

# --- E: Soru kartı (4:5, sınav formatı + bulanık panel önizleme) -----------
def sablon_e():
    q = cfg.get("soru")
    if not q: return None
    secs = "".join(f'<div class="sec">{E(x)}</div>' for x in q["secenekler"])
    ic = f"""
<div style="{KOL};padding:60px 70px 0">
 <div style="display:flex;justify-content:space-between;align-items:center">{marka(False)}
  <span class="chip" style="background:#0f3b2e;color:#d8b56a">SINAV TİPİ SORU</span></div>
 <div style="margin-top:44px;color:#1f6b52;font-weight:700;font-size:19px;letter-spacing:.5px">{E(q.get('konu', cfg['konu']))}</div>
 <div class="serif" style="margin-top:14px;color:#0f3b2e;font-size:33px;line-height:1.32;font-weight:700">{E(q['metin'])}</div>
 <div style="margin-top:30px;display:flex;flex-direction:column;gap:12px">{secs}</div>
 <div style="flex:1;position:relative;margin:30px -70px 0;overflow:hidden">
  <img src="{EKRAN}" style="position:absolute;left:70px;right:70px;top:0;width:940px;filter:blur(5px);opacity:.55">
  <div style="position:absolute;inset:0;background:linear-gradient(#f4f1e8 0%,rgba(244,241,232,.35) 45%,rgba(15,59,46,.0) 100%)"></div>
  <div style="position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);text-align:center">
   <div style="display:inline-block;background:#0f3b2e;color:#f3eedf;font-size:25px;font-weight:700;padding:20px 38px;border-radius:99px;box-shadow:0 16px 36px rgba(15,59,46,.3)">
    Cevap ve gerekçesi panelde <span style="color:#d8b56a">· tsrs.com.tr →</span></div></div></div>
 <div style="margin:0 -70px;height:64px;background:#0f3b2e;display:flex;align-items:center;justify-content:center">
  <div class="not" style="color:#a9c3b6">{E(cfg['not'])}</div></div>
</div>"""
    return 1080, 1350, sayfa(1080, 1350, ic, "#f4f1e8")

SABLONLAR = {"A_kurumsal_cerceve": sablon_a, "B_vaka_karti": sablon_b, "C_kare_muhur": sablon_c, "D_hikaye": sablon_d, "E_soru_karti": sablon_e}

out = ROOT / "paneller"; out.mkdir(exist_ok=True)
with sync_playwright() as p:
    exe = "/usr/bin/google-chrome" if pathlib.Path("/usr/bin/google-chrome").exists() else None
    b = p.chromium.launch(executable_path=exe)
    import os
    sec = os.environ.get('SABLON', 'A_kurumsal_cerceve')
    for ad, f in SABLONLAR.items():
        if sec and ad not in sec.split(','): continue
        r = f()
        if not r: continue
        w, h, doc = r
        pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
        pg.set_content(doc); pg.wait_for_timeout(300)
        fn = out / f"{cfg['slug']}_{ad}.png"
        pg.screenshot(path=str(fn)); print(fn)
    b.close()
