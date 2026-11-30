"""Gera site/img/ a partir de ../docs (fotos públicas da Carolis: cardápio Delivery Direto e posts do Instagram).
Uso: python3 assets-src/prep_img.py  (dentro de site/). Fotos usadas só na prévia."""
import pathlib
from PIL import Image
HERE = pathlib.Path(__file__).resolve().parent; SITE = HERE.parent; DOCS = SITE.parent / "docs"
OUT = SITE / "img"; OUT.mkdir(exist_ok=True)

def salvar(im, nome, lado, box=None):
    im = im.convert("RGB")
    if box: im = im.crop(box)
    im.thumbnail((lado, lado), Image.LANCZOS)
    im.save(OUT / nome, "JPEG", quality=84, progressive=True, optimize=True)
    print(nome, im.size, (OUT / nome).stat().st_size // 1024, "KB")

DD = DOCS / "deliverydireto"
for f in sorted(DD.iterdir()):
    if f.suffix.lower() in (".png", ".jpeg", ".jpg") and f.stem not in ("logo", "cover", "header"):
        im = Image.open(f)
        w, h = im.size
        if f.stem == "bolo-de-coco-com-doce-de-leite":   # faixa preta à esquerda no original
            im = im.crop((int(w * .03), 0, w, int(h * .97)))
        salvar(im, f.stem + ".jpg", 760)
# fileira de brigadeiros (capa do cardápio online), sem as faixas pretas
cv = Image.open(DD / "cover.png"); W, H = cv.size
salvar(cv, "brigadeiros.jpg", 1800, (int(W * .1), int(H * .25), int(W * .9), H))
IG = DOCS / "ig"
salvar(Image.open(IG / "12-hd.jpg"), "choux-bandeja.jpg", 1400)
salvar(Image.open(IG / "11-hd.jpg"), "loja-fatia.jpg", 1400)
salvar(Image.open(IG / "08-hd.jpg"), "choux-baunilha.jpg", 1300)
salvar(Image.open(IG / "02-hd.jpg"), "torta-fatias.jpg", 1300)
p = Image.open(IG / "03-hd.jpg"); w, h = p.size
salvar(p, "panetone.jpg", 1200)
