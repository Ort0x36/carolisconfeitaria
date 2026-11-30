"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Regras: nome/logo grande e legível, frase que diz o que é, uma foto real ou o logo grande,
1 ou 2 selos verdadeiros (nota do Google, bairro). JPEG abaixo de 300 KB."""
import pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
import sys
sys.path.insert(0, str(HERE))
_src = (HERE / "build.py").read_text(encoding="utf-8")
_ns = {"__file__": str(HERE / "build.py")}
exec(_src.split("I = {")[0], _ns)   # pega MARCA e FORMINHA do build.py sem gerar o site
MARCA, FORMINHA = _ns["MARCA"], _ns["FORMINHA"]
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Red+Hat+Text:wght@500;700&family=Sorts+Mill+Goudy:ital@0;1&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:#424143;color:#fff;font-family:'Red Hat Text',sans-serif;position:relative}}
.esq{{position:absolute;left:70px;top:70px;width:580px}}
.marca{{width:430px;height:auto;color:#fff;display:block}}
.conf{{font-size:23px;letter-spacing:.42em;color:#d9a5ac;font-weight:700;margin:12px 0 0 4px}}
h1{{font-family:'Sorts Mill Goudy',serif;font-weight:400;font-size:50px;line-height:1.08;margin-top:44px}}
h1 em{{color:#d9a5ac}}
.selos{{display:flex;gap:12px;margin-top:30px}}
.selos span{{border:2px solid rgba(255,255,255,.35);border-radius:999px;padding:10px 20px;font-size:22px;font-weight:700}}
.selos span.r{{background:#d9a5ac;border-color:#d9a5ac;color:#2c2b2d}}
.foto{{position:absolute;right:-40px;top:45px;width:560px;height:560px;clip-path:{FORMINHA}}}
.foto img{{width:100%;height:100%;object-fit:cover;object-position:50% 60%}}
.b{{position:absolute;width:44px;fill:#d9a5ac}}
.base{{position:absolute;left:0;right:0;bottom:-1px;height:22px;background:radial-gradient(circle at 50% 100%,#f8f0ec 13px,transparent 13.6px) 0 0/30px 22px repeat-x}}
</style></head><body>
<div class="esq">{MARCA}<div class="conf">CONFEITARIA</div>
<h1>Uma <em>pausa doce</em> na Rua Purpurina, Vila Madalena.</h1>
<div class="selos"><span class="r">5,0 no Google (164)</span><span>Encomendas de festa</span></div></div>
<div class="foto"><img src="{IMG}/choux-bandeja.jpg"></div>
<svg class="b" style="left:640px;top:60px" viewBox="0 0 40 40"><path d="M20 0c1.2 10.6 4.4 15 20 20-15.6 5-18.8 9.4-20 20-1.2-10.6-4.4-15-20-20C15.6 15 18.8 10.6 20 0z"/></svg>
<svg class="b" style="left:1120px;top:520px;width:30px;fill:#fff" viewBox="0 0 40 40"><path d="M20 0c1.2 10.6 4.4 15 20 20-15.6 5-18.8 9.4-20 20-1.2-10.6-4.4-15-20-20C15.6 15 18.8 10.6 20 0z"/></svg>
<div class="base"></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
