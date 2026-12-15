# Espacios publicitarios — Raíces y Surcos v2 mejorada (multipágina)

La versión multipágina trae **7 espacios publicitarios únicos**
(11 apariciones en total: el de cierre se repite en las 5 páginas),
con altura reservada para no mover el layout al cargar (sin CLS).
Cada espacio es un `<div class="ad-body" data-ad-slot="...">`: para
activarlo se reemplaza su texto por el código del anunciante.

## Inventario

| `data-ad-slot` | Dónde va | Tamaño sugerido |
|---|---|---|
| `leaderboard-superior` | Portada, tras el hero | 970×90 / 728×90 |
| `portafolio-medio` | Portafolio, entre «En escena» y «Detalles» | 970×90 / 728×90 |
| `productos-infeed-1` … `4` | Productos, cada 15 trajes del catálogo | 300×250 responsive |
| `leaderboard-final` | Cierre de **todas** las páginas, antes del footer | 970×90 / 728×90 — ideal **negocios locales** («Tu negocio aquí») |

## Activación

1. Editá `tools/build_v2.py` (fuente de verdad: los espacios se generan
   desde `header()`/`footer()`/`ad_card()`), reemplazá el texto del
   `data-ad-slot` por el código del anunciante (AdSense `<ins>` o imagen
   enlazada para venta directa) y regenerá con `python tools/build_v2.py`.
2. Los in-feed de productos los inserta el generador cada 15 productos
   (`ad_card()`); no cuentan como trajes y no hay filtro que los oculte
   (esta versión navega por categorías con anclas, sin filtro JS).

## Reglas aplicadas

- Todos etiquetados «PUBLICIDAD» / «PUBLICIDAD LOCAL».
- Alturas mínimas reservadas en CSS (`.ad-leaderboard .ad-body` 90px,
  `.ad-card .ad-body` 250px) — la publicidad no empuja el contenido.
- Sin popups ni anuncios fijos: el único flotante es el botón de
  WhatsApp (conversión del negocio).
- OG/Twitter/JSON-LD ya apuntan a la URL pública de GitHub Pages
  (ver `README-VENTA.md`); si se muda a dominio propio, actualizarlos.

> El tráfico depende del hosting/dominio y el SEO posterior; esta
> versión deja el inventario listo para vender, no garantiza visitas.
