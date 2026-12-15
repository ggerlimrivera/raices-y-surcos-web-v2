# Raíces y Surcos v2 (multipágina) — versión mejorada y publicada

Copia mejorada de `raices-y-surcos-web-v2` (5 páginas: Portada, Dueño,
Productos, Portafolio, Contacto), con el mismo tratamiento vendible de
la v5 de una sola página. La carpeta original v2 queda intacta.

**Enlace público:** https://ggerlimrivera.github.io/raices-y-surcos-web-v2/
**Repositorio:** https://github.com/ggerlimrivera/raices-y-surcos-web-v2

## Qué cambió respecto a la v2 original

- **Publicidad vendible:** 7 espacios únicos (11 apariciones) —
  leaderboard en portada, uno en portafolio, 4 in-feed cada 15
  productos y uno de cierre para negocios locales repetido en las
  5 páginas. Inventario y activación en `PUBLICIDAD.md`.
- **SEO/redes:** Open Graph y Twitter en las 5 páginas, `theme-color`,
  favicon (`favicon.svg`) y JSON-LD de negocio local (Store) en la
  portada, con la URL pública de GitHub Pages ya aplicada.
- **Caché:** versión de assets `?v=20261214`.
- Todo se aplicó en el generador (`tools/build_v2.py`): header/footer
  compartidos y `ad_card()` para productos, así que regenerar las
  páginas conserva los anuncios.

## Publicar / actualizar

```powershell
cd C:\Users\USER\Downloads\raices-y-surcos-web-v2-mejorada
python tools/build_v2.py   # regenera las 5 páginas desde el generador
git add -A; git commit -m "mensaje"; git push
```

GitHub Pages publica solo en 1–2 minutos. El número de WhatsApp vive
en la constante `WA` de `tools/build_v2.py` (línea 14) — cambialo ahí
y regenerá. Los precios se cotizan por WhatsApp (sin precios
inventados en las tarjetas).

## Verificación realizada

- Generador: 5 páginas, catálogo de 71 productos, chequeo
  determinístico de la skill `diseno-web`: PASS en las 5 páginas.
- Capturas reales (Chrome CDP con espera de animaciones) de portada,
  anuncio in-feed en productos y mobile, en `evidencia/`.
- URL pública verificada en vivo (HTTP 200 con anuncios y `og:image`
  absoluta) tras activar GitHub Pages.

**Límites honestos:** capturas mobile a 500px (mínimo del headless;
layout fluido sin anchos fijos); el volumen de visitas dependerá del
dominio/SEO que se trabaje después.
