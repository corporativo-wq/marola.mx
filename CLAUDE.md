# marolasushi.mx — sitio de Marola Sushi (Playa del Carmen)

Dominio: marolasushi.mx (registrado en Wix, DNS apuntando a GitHub; marola.mx no estaba disponible). Repo: corporativo-wq/marola.mx. Publica con **GitHub Pages** desde `main` (raíz), igual que ambymu.mx, muburgers.mx y papayaslice.com.
Sigue el "Estándar SEO GMBH 2.0" (Drive, aprobado por Fernando el 29 oct 2026).

## Cómo cambiar algo
1. Edita **`src/index.html`** (fuente única: diseño, carta en `MENU`/`COCT`/`BEB`, textos EN/JA en `EN`/`JA`).
2. Corre `python3 tools/build.py`: genera `index.html` (es), `en/index.html`, `ja/index.html` y `sitemap.xml`.
   Nunca edites a mano los HTML generados.
3. Revisa en celular (390 px) y compu, en los 3 idiomas. Publica solo con el OK de Fernando.

## Reglas de marca
- Nombre oficial: **Marola Sushi** (Google, IG, web). "Sushi & Raw Bar" es frase secundaria, nunca parte del nombre.
- Nada de negro ni gris (fondos, logos, letras). Paleta: crema #F6F0E2, papel #FBF8F1, verde #2C6E63, verde profundo #245A51, coral #E58A7E, verde noche #173830.
- Fotos reales de la sesión de mayo 2026; nunca IA.
- El japonés dice "técnica japonesa", nunca que Marola es de origen japonés; pendiente revisión de un nativo.
- Precios vienen de Drive 40 — Marola / 01 — BUSINESS TRUTH (doc más reciente).

## URLs
- `/` español, `/en/` inglés, `/ja/` japonés (un idioma por URL, hreflang).
- `?mesa` abre directo en la carta (QR de las mesas). El QR de calle abre la portada.
