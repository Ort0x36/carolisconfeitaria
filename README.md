# Site da Carolis Confeitaria (prévia)

- Gerar: `python3 assets-src/build.py` (dentro de `site/`). Fonte em `assets-src/index.src.html`; o logo em vetor (potrace do logo de 1600 px do cardápio Delivery Direto) está em `assets-src/logo_path.txt`.
- Fotos: `python3 assets-src/prep_img.py` gera `img/` a partir de `../docs/deliverydireto` (fotos de produto do cardápio online da Carolis) e `../docs/ig` (posts HD de novembro de 2026 do @carolis_confeitaria). Fotos usadas só na prévia.
- Imagem do link: `python3 assets-src/make_og.py`.
- WhatsApp: `WHATSAPP_NUMBER` no começo do script do `index.src.html` (vazio na prévia; formato 5511XXXXXXXXX).
- Preços: tabela `BOLOS`, `EXTRAS` e `CAIXAS` no script, copiada do cardápio Delivery Direto em 30/11/2026.
- Testes de horário: `?t=HH:MM&d=N` (0 = domingo) e `?data=AAAA-MM-DD` (a faixa de Natal some depois de 25/12).
