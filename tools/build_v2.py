#!/usr/bin/env python3
"""
Dev-time builder for v2 (PAGINA_WEB template adaptation).
Generates the 5 static pages of Raíces y Surcos with the PAGINA_WEB
multi-page structure (Portada / Dueño / Productos / Portafolio / Contacto),
reusing the WebP photos already converted for v1 (assets/img).
Run:  python tools/build_v2.py
"""
import html
import pathlib
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
WA = "51995783959"
GENERAL_WA = "https://wa.me/51995783959?text=Hola%2C%20quiero%20informaci%C3%B3n%20sobre%20alquiler%20de%20trajes%20en%20Ra%C3%ADces%20y%20Surcos."

def wa_link(name: str) -> str:
    msg = f"Hola, Raíces y Surcos. Quiero alquilar: {name}. ¿Está disponible?"
    return f"https://wa.me/{WA}?text=" + urllib.parse.quote(msg)

CATEGORIES = [
    ("alegoricos", "Alegóricos", "TRAJES ALEGÓRICOS"),
    ("danzas", "Danzas y típicos", "DANZAS Y TÍPICOS"),
    ("patrioticos", "Patrióticos y uniformes", "PATRIÓTICOS Y UNIFORMES"),
    ("infantiles", "Infantiles y personajes", "INFANTILES Y PERSONAJES"),
]
CAT_LABEL = {k: v for k, v, _ in CATEGORIES}

# (slug, display name, category) — same selection/photos as v1
CATALOG = [
    ("alegorico-plumas-rojas", "Traje alegórico de plumas rojas", "alegoricos"),
    ("alegorico-capa-ilustrada", "Traje alegórico con capa ilustrada", "alegoricos"),
    ("alegorico-rosa-fucsia", "Traje alegórico rosa y fucsia", "alegoricos"),
    ("alegorico-tigre-dorado", "Traje alegórico de tigre dorado", "alegoricos"),
    ("alegorico-penacho-verde", "Traje alegórico verde con penacho grande", "alegoricos"),
    ("alegorico-geometrico-escenario", "Traje alegórico geométrico de escenario", "alegoricos"),
    ("alegorico-tigre-escenario", "Traje alegórico de tigre en escenario", "alegoricos"),
    ("alegorico-capa-paisaje", "Traje alegórico con capa de paisaje", "alegoricos"),
    ("alegorico-capa-roja", "Traje alegórico con capa roja", "alegoricos"),
    ("alegorico-panel-rosa", "Traje alegórico rosado con panel", "alegoricos"),
    ("alegorico-pasarela-azul", "Traje alegórico azul de pasarela", "alegoricos"),
    ("alegorico-verde-amarillo", "Traje alegórico verde y amarillo", "alegoricos"),
    ("alegorico-panel-multicolor", "Panel alegórico multicolor", "alegoricos"),
    ("alegorico-azul-verde", "Traje alegórico azul y verde", "alegoricos"),
    ("alegorico-escudo-geometrico", "Traje alegórico con escudo geométrico", "alegoricos"),
    ("alegorico-alas-doradas", "Traje alegórico de alas doradas", "alegoricos"),
    ("alegorico-capa-roja-rio", "Traje alegórico con capa roja junto al río", "alegoricos"),
    ("alegorico-penacho-rojo", "Traje alegórico de penacho rojo junto al río", "alegoricos"),
    ("alegorico-cascada", "Traje alegórico rojo junto a la cascada", "alegoricos"),
    ("alegorico-dorado", "Traje alegórico dorado de presentación", "alegoricos"),
    ("danza-penachos-plateados", "Danza con penachos plateados en grupo", "danzas"),
    ("danza-vestidos-rojos", "Vestidos rojos de danza en grupo", "danzas"),
    ("danza-naranja-negro", "Traje de danza naranja y negro en grupo", "danzas"),
    ("danza-grupo-colorido", "Grupo de danza con trajes coloridos", "danzas"),
    ("danza-blanco-rojo", "Traje blanco y rojo de danza en grupo", "danzas"),
    ("danza-dorada-grupo", "Traje dorado de danza en grupo", "danzas"),
    ("danza-verde-neon", "Traje verde neón de carnaval en grupo", "danzas"),
    ("danza-tribal-roja", "Traje tribal de danza en grupo", "danzas"),
    ("danza-fogata", "Danza junto a la fogata", "danzas"),
    ("danza-paja", "Traje de paja de danza en grupo", "danzas"),
    ("danza-verde-plaza", "Danza verde en la plaza", "danzas"),
    ("danza-verde-fiesta", "Danza verde en fiesta", "danzas"),
    ("vestido-turquesa-flores", "Vestido turquesa bordado de flores", "danzas"),
    ("traje-rojo-blanco", "Traje rojo y blanco de danza", "danzas"),
    ("pollera-rosada", "Pollera rosada con blusa floreada", "danzas"),
    ("traje-andino", "Traje andino en presentación nocturna", "danzas"),
    ("comando-militar", "Comando / militar infantil", "patrioticos"),
    ("policia-reflectivo", "Policía reflectivo infantil", "patrioticos"),
    ("virrey", "Virrey", "patrioticos"),
    ("bombero-reflectivo", "Bombero reflectivo infantil", "patrioticos"),
    ("fap", "FAP · Fuerza Aérea del Perú infantil", "patrioticos"),
    ("jose-san-martin", "José de San Martín infantil", "patrioticos"),
    ("marina", "Marina infantil", "patrioticos"),
    ("simon-bolivar", "Simón Bolívar infantil", "patrioticos"),
    ("policia", "Policía infantil", "patrioticos"),
    ("husares-junin", "Húsares de Junín infantil", "patrioticos"),
    ("usarina", "Usarina infantil", "patrioticos"),
    ("inka", "Inka infantil", "patrioticos"),
    ("madre-patria", "Madre Patria infantil", "patrioticos"),
    ("miguel-grau", "Miguel Grau infantil", "patrioticos"),
    ("spiderman-nino", "Spider-Man (niño)", "infantiles"),
    ("dinosaurio-nino", "Dinosaurio verde (niño)", "infantiles"),
    ("mono-nino", "Mono (niño)", "infantiles"),
    ("vaca-nino", "Vaca (niño)", "infantiles"),
    ("sonic-nino", "Sonic (niño)", "infantiles"),
    ("elsa-nina", "Vestido azul de Elsa (niña)", "infantiles"),
    ("hulk-nino", "Hulk (niño)", "infantiles"),
    ("batman-nino", "Batman (niño)", "infantiles"),
    ("capitan-america-nino", "Capitán América (niño)", "infantiles"),
    ("mujer-maravilla", "Mujer Maravilla", "infantiles"),
    ("princesa-sofia", "Vestido de princesa Sofía", "infantiles"),
    ("vestido-azul-elsa", "Vestido azul de Elsa", "infantiles"),
    ("princesa-rosa", "Vestido rosado de princesa", "infantiles"),
    ("tutu-lunares", "Tutú rosado de lunares", "infantiles"),
    ("enfermera", "Disfraz de enfermera", "infantiles"),
    ("vaca-bebe", "Enterizo de vaca", "infantiles"),
    ("uniforme-patrulla", "Uniforme de patrulla canina", "infantiles"),
    ("minnie", "Minnie Mouse", "infantiles"),
    ("jazmin", "Jazmín", "infantiles"),
    ("ladybug", "Ladybug", "infantiles"),
    ("vaca-lola", "Vaca Lola con tutú", "infantiles"),
]

PORTFOLIO_SCENE = [
    "alegorico-geometrico-escenario", "danza-verde-plaza", "alegorico-capa-roja-rio",
    "danza-fogata", "alegorico-plumas-rojas", "danza-verde-neon", "danza-dorada-grupo",
    "grupo-aguaytia", "alegorico-tigre-escenario", "danza-grupo-colorido",
    "alegorico-pasarela-azul", "danza-tribal-roja",
]
PORTFOLIO_DETAIL = [
    "jose-san-martin", "inka", "policia-reflectivo", "virrey", "miguel-grau",
    "mujer-maravilla", "princesa-sofia", "vestido-azul-elsa", "jazmin",
    "ladybug", "uniforme-patrulla", "enfermera",
]

NAV = [
    ("portada", "Portada", "index.html"),
    ("dueno", "Dueño", "dueno.html"),
    ("productos", "Productos", "productos.html"),
    ("portafolio", "Portafolio", "portafolio.html"),
    ("contacto", "Contacto", "contacto.html"),
]

WA_SVG = ('<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false">'
          '<path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.2 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.4-.7-2.9-1.2-4.7-4.1-4.9-4.3-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.4.5c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.4 2.4 1.5.3.1.5.1.7-.1l1-1.2c.2-.3.4-.2.7-.1l2.1 1c.3.2.5.3.6.4 0 .1 0 .7-.2 1.3z"/></svg>')
FB_URL = "https://www.facebook.com/julio.sotoquijano"
FB_SVG = ('<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false">'
          '<path fill="currentColor" d="M13.5 21.9v-7.9h2.65l.4-3.07H13.5V8.98c0-.89.25-1.5 1.52-1.5h1.63V4.74c-.28-.04-1.25-.12-2.37-.12-2.35 0-3.96 1.43-3.96 4.06v2.25H7.67V14h2.65v7.9a12 12 0 0 0 3.18 0z"/></svg>')
MAIL_SVG = ('<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false">'
            '<path fill="currentColor" d="M2 5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5zm2.3.3L12 11l7.7-5.7H4.3zM20 7.2l-8 5.9-8-5.9V19h16V7.2z"/></svg>')


def header(active: str, title: str, description: str, preload: str = "") -> str:
    links = []
    for key, label, href in NAV:
        cur = ' class="active" aria-current="page"' if key == active else ""
        links.append(f'        <a href="{href}"{cur}>{label}</a>')
    preload_html = ""
    if preload:
        preload_html = f'\n  <link rel="preload" as="image" href="assets/img/{preload}.webp?v=20261214" fetchpriority="high">'
    jsonld_html = ""
    if active == "portada":
        jsonld_html = """
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "Store",
    "name": "Raíces y Surcos",
    "url": "https://ggerlimrivera.github.io/raices-y-surcos-web-v2/",
    "description": "Alquiler de disfraces, vestimentas típicas, trajes alegóricos, patrióticos e infantiles en Aguaytía.",
    "image": "https://ggerlimrivera.github.io/raices-y-surcos-web-v2/assets/img/alegorico-geometrico-escenario.webp",
    "telephone": "+51 995 783 959",
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "Jr. Aguaytía 126",
      "addressLocality": "Aguaytía",
      "addressRegion": "Ucayali",
      "addressCountry": "PE"
    },
    "founder": { "@type": "Person", "name": "Julio César Soto Quijano" },
    "sameAs": ["https://www.facebook.com/julio.sotoquijano"]
  }
  </script>"""
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#2b3340">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="es_PE">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:image" content="https://ggerlimrivera.github.io/raices-y-surcos-web-v2/assets/img/alegorico-geometrico-escenario.webp">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="https://ggerlimrivera.github.io/raices-y-surcos-web-v2/assets/img/alegorico-geometrico-escenario.webp">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap">{preload_html}
  <link rel="stylesheet" href="styles.css?v=20261216">{jsonld_html}
</head>
<body>
  <a class="skip-link" href="#contenido">Saltar al contenido</a>
  <header class="header" id="site-header">
    <a href="index.html" class="logo">Raíces <span>y</span> Surcos</a>
    <button class="menu-btn" id="menu-btn" type="button" aria-label="Abrir menú" aria-expanded="false" aria-controls="navbar">
      <span></span><span></span><span></span>
    </button>
    <nav class="navbar" id="navbar" aria-label="Principal">
{chr(10).join(links)}
    </nav>
  </header>
  <main id="contenido">
"""


def footer() -> str:
    return f"""
  </main>
  <div class="container ad-wrap">
    <aside class="ad-slot ad-leaderboard" aria-label="Espacio publicitario disponible para negocios locales">
      <span class="ad-label">Publicidad local · Tu negocio aquí</span>
      <div class="ad-body" data-ad-slot="leaderboard-final">Espacio para tu negocio en Aguaytía · 970×90 / 728×90</div>
    </aside>
  </div>
  <footer class="footer">
    <div class="container container-footer">
      <div class="menu-footer">
        <div class="contact-info">
          <p class="title-footer">Información de contacto</p>
          <ul>
            <li>Dirección: Jr. Aguaytía 126, Aguaytía</li>
            <li>Teléfono / WhatsApp: <a href="{GENERAL_WA}" target="_blank" rel="noopener">995 783 959</a></li>
            <li>Prof. Julio César Soto Quijano</li>
          </ul>
          <div class="social-media">
            <a href="{GENERAL_WA}" target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp">{WA_SVG}</a>
            <a href="{FB_URL}" target="_blank" rel="noopener" aria-label="Facebook de Julio Cesar Soto Quijano, dueño de Raíces y Surcos">{FB_SVG}</a>
            <a href="contacto.html" aria-label="Ir a la página de contacto">{MAIL_SVG}</a>
          </div>
        </div>
        <div class="information">
          <p class="title-footer">Información</p>
          <ul>
            <li><a href="dueno.html">Acerca de nosotros</a></li>
            <li><a href="productos.html">Catálogo de productos</a></li>
            <li><a href="portafolio.html">Portafolio en escena</a></li>
            <li><a href="contacto.html#como-alquilar">Información de pedidos</a></li>
            <li><a href="contacto.html">Contáctanos</a></li>
          </ul>
        </div>
        <div class="footer-cta">
          <p class="title-footer">Reserva tu fecha</p>
          <p>Cuéntanos qué traje necesitas y para qué fecha, y te atendemos por WhatsApp.</p>
          <a class="btn" href="contacto.html">Ir al formulario</a>
        </div>
      </div>
      <div class="copyright">
        <p>© <span id="year">2026</span> Raíces y Surcos · Alquiler de disfraces y trajes alegóricos</p>
        <p>Plantilla PAGINA_WEB adaptada</p>
      </div>
    </div>
  </footer>
  <a class="wa-float" href="{GENERAL_WA}" target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp">{WA_SVG}<span>WhatsApp</span></a>
  <script defer src="lib/gsap.min.js"></script>
  <script defer src="lib/ScrollTrigger.min.js"></script>
  <script defer src="lib/manifest.js?v=20261214"></script>
  <script defer src="main.js?v=20261216"></script>
</body>
</html>
"""


def page_index() -> str:
    boxes = ""
    blurbs = {
        "alegoricos": "Creaciones de festival con plumas, paneles y brillo, inspiradas en la Ducha del Diablo y el puente Aguaytía.",
        "danzas": "Trajes para elencos de danza, carnaval y presentaciones folklóricas en grupo.",
        "patrioticos": "Uniformes y trajes cívicos para desfiles, fechas patrias y actuaciones escolares.",
        "infantiles": "Personajes y disfraces para niños: héroes, princesas, animalitos y más.",
    }
    for key, label, _ in CATEGORIES:
        n = sum(1 for *_, c in CATALOG if c == key)
        boxes += f"""          <article class="services-box reveal">
            <span class="box-icon" aria-hidden="true">◆</span>
            <h3>{label}</h3>
            <p>{blurbs[key]}</p>
            <a class="btn btn-small" href="productos.html#{key}">Ver trajes ({n})</a>
          </article>
"""
    preview_slugs = ["alegorico-geometrico-escenario", "danza-verde-plaza",
                     "alegorico-capa-roja-rio", "danza-fogata"]
    name_of = {s: n for s, n, _ in CATALOG}
    preview = ""
    for slug in preview_slugs:
        preview += (f'          <figure class="preview-box"><a href="portafolio.html" aria-label="Ver portafolio: {html.escape(name_of[slug], quote=True)}">'
                    f'<img src="assets/img/{slug}.webp?v=20261214" alt="{html.escape(name_of[slug], quote=True)}" loading="lazy" decoding="async" width="900"></a></figure>\n')
    body = f"""
    <section class="hero" id="portada">
      <img class="hero-bg" src="assets/img/alegorico-geometrico-escenario.webp?v=20261214" alt="Traje alegórico geométrico presentado en un escenario" fetchpriority="high" decoding="sync" width="900">
      <div class="hero-overlay" aria-hidden="true"></div>
      <div class="hero-content">
        <h1 class="hero-anim">Raíces <span>y Surcos</span></h1>
        <p class="hero-lead hero-anim">Alquiler de disfraces, vestimentas típicas y trajes alegóricos en Aguaytía.</p>
        <p class="hero-anim">Para festivales, actuaciones escolares, desfiles cívicos y fiestas. Elige tu traje en Productos y reserva tu fecha por WhatsApp sin complicaciones.</p>
        <div class="hero-actions hero-anim">
          <a class="btn" href="productos.html">Ver productos</a>
          <a class="btn btn-outline" href="{GENERAL_WA}" target="_blank" rel="noopener">Reservar por WhatsApp</a>
        </div>
        <div class="social-media hero-social hero-anim">
          <a href="{GENERAL_WA}" target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp">{WA_SVG}</a>
          <a href="#categorias" aria-label="Ver categorías"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12 16.5 3.5 8l1.8-1.8L12 13l6.7-6.8L20.5 8 12 16.5z"/></svg></a>
        </div>
      </div>
    </section>

    <div class="container ad-wrap">
      <aside class="ad-slot ad-leaderboard" aria-label="Espacio publicitario disponible">
        <span class="ad-label">Publicidad</span>
        <div class="ad-body" data-ad-slot="leaderboard-superior">Espacio publicitario disponible · 970×90 / 728×90</div>
      </aside>
    </div>

    <section class="section" id="categorias">
      <div class="container">
        <h2 class="heading reveal">Nuestras <span>categorías</span></h2>
        <p class="section-intro reveal">Cuatro familias de trajes, todas listas para tu próxima actuación. Toca una categoría para ver sus modelos en Productos.</p>
        <div class="services-container">
{boxes}        </div>
      </div>
    </section>

    <section class="section section-darkband" id="adelanto">
      <div class="container">
        <h2 class="heading reveal">En escena, un <span>adelanto</span></h2>
        <p class="section-intro reveal">Así se ven nuestros trajes puestos, en plazas y escenarios de Aguaytía y Padre Abad.</p>
        <div class="preview-grid">
{preview}        </div>
        <p class="center-actions reveal"><a class="btn" href="portafolio.html">Ver el portafolio completo</a></p>
      </div>
    </section>
"""
    return (header("portada", "Raíces y Surcos · Alquiler de disfraces y trajes alegóricos en Aguaytía",
                   "Alquiler de disfraces, vestimentas típicas, trajes alegóricos, patrióticos e infantiles en Aguaytía. Reserva por WhatsApp.",
                   preload="alegorico-geometrico-escenario")
            + body + footer())


def page_dueno() -> str:
    body = f"""
    <section class="home section" id="dueno">
      <div class="container home-grid">
        <div class="home-content reveal">
          <h3>Soy el Prof.</h3>
          <h1>Julio César Soto Quijano</h1>
          <h3>Diseñador de <span class="multiple-text" data-words="trajes alegóricos|danzas típicas|vestimentas típicas|personajes infantiles">trajes alegóricos</span></h3>
          <p>Fundador de la <strong>Asociación Cultural Raíces y Surcos</strong>, de Aguaytía. Diseño y elaboro vestimentas típicas alegóricas para que colegios, elencos de danza y familias celebren cada fecha con el traje correcto, desde el uniforme patriótico del desfile hasta el gran traje alegórico del festival.</p>
          <div class="bio-blocks">
            <div class="bio-block">
              <h4>Misión</h4>
              <p>Que cada actuación en Aguaytía y Padre Abad tenga un traje digno de escenario, con precio claro y atención cercana en tienda.</p>
            </div>
            <div class="bio-block">
              <h4>Visión</h4>
              <p>Ser la casa de trajes referente de la provincia, donde las historias de nuestra tierra —la Ducha del Diablo, el puente Aguaytía— se sigan vistiendo y contando.</p>
            </div>
            <div class="bio-block">
              <h4>Valores</h4>
              <p>Compromiso, responsabilidad, respeto y confianza, para dar confianza al cliente en cada alquiler.</p>
            </div>
            <div class="bio-block">
              <h4>Lema</h4>
              <p>“Pasión por la cultura de nuestra tierra”.</p>
            </div>
          </div>
          <div class="social-media">
            <a href="{GENERAL_WA}" target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp">{WA_SVG}</a>
            <a href="{FB_URL}" target="_blank" rel="noopener" aria-label="Facebook de Julio Cesar Soto Quijano, dueño de Raíces y Surcos">{FB_SVG}</a>
            <a href="productos.html" aria-label="Ver productos"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false"><path fill="currentColor" d="M5 12h14M13 5l7 7-7 7-1.8-1.8 5.2-5.2H5z"/></svg></a>
          </div>
        </div>
        <div class="home-img reveal">
          <img class="float-slow" src="assets/img/tienda-raices.webp?v=20261214" alt="Tienda Raíces y Surcos en Jr. Aguaytía 126, Aguaytía" loading="lazy" decoding="async" width="1200">
          <p class="img-caption">Nuestra tienda en Jr. Aguaytía 126, Aguaytía</p>
        </div>
      </div>
    </section>

    <section class="section section-alt" id="reconocimientos">
      <div class="container">
        <h2 class="heading reveal">Reconocimientos <span>y trayectoria</span></h2>
        <p class="section-intro reveal">La Asociación Cultural Raíces y Surcos ha recibido reconocimientos de la Municipalidad Provincial de Padre Abad por difundir el folclore y la cultura de la provincia.</p>
        <div class="photos recognition-grid">
          <figure class="reco-box reveal"><img src="assets/img/diploma.webp?v=20261214" alt="Diploma de reconocimiento a la Asociación Cultural Raíces y Surcos" loading="lazy" decoding="async" width="1200"><figcaption>Reconocimiento provincial al folclore</figcaption></figure>
          <figure class="reco-box reveal"><img src="assets/img/trofeo.webp?v=20261214" alt="Trofeo por participación en la Velada Literaria de Aguaytía 2024" loading="lazy" decoding="async" width="1200"><figcaption>Velada Literaria · Aguaytía 2024</figcaption></figure>
        </div>
      </div>
    </section>

    <section class="section" id="creaciones">
      <div class="container">
        <h2 class="heading reveal">Mis creaciones <span>alegóricas</span></h2>
        <p class="section-intro reveal">Dos trajes alegóricos de mi autoría, inspirados en las historias de nuestra tierra. Puedes preguntar por ellos en Productos.</p>
        <div class="story-grid">
          <article class="story-box reveal">
            <img src="assets/img/alegorico-cascada.webp?v=20261214" alt="Traje alegórico rojo junto a la cascada" loading="lazy" decoding="async" width="900">
            <h3>La Guardiana de la Ducha del Diablo</h3>
            <p>Cuenta la historia que una guardiana vive en las alturas de la catarata y baja de noche para proteger su flora y fauna. Este traje le rinde homenaje con plumas, brillo y presencia de escenario.</p>
            <a class="btn btn-small" href="productos.html#alegoricos">Ver trajes alegóricos</a>
          </article>
          <article class="story-box reveal">
            <img src="assets/img/alegorico-capa-paisaje.webp?v=20261214" alt="Traje alegórico con capa de paisaje junto al río" loading="lazy" decoding="async" width="900">
            <h3>La Princesa del Puente Aguaytía</h3>
            <p>El puente Aguaytía, construido entre 1939 y 1942, fue en su momento el más largo del Perú y de Sudamérica. La leyenda cuenta que en las noches de luna llena su princesa salía a buscar incautos junto al río. Este traje lleva esa historia al escenario.</p>
            <a class="btn btn-small" href="productos.html#alegoricos">Ver trajes alegóricos</a>
          </article>
        </div>
      </div>
    </section>
"""
    return (header("dueno", "Dueño · Prof. Julio César Soto Quijano | Raíces y Surcos",
                   "Conoce al Prof. Julio César Soto Quijano, fundador y diseñador de trajes alegóricos de Raíces y Surcos, en Aguaytía.")
            + body + footer())


def product_card(slug: str, name: str) -> str:
    e = html.escape(name, quote=True)
    return f"""          <article class="product-card reveal">
            <figure><img src="assets/img/{slug}.webp?v=20261214" alt="{e}" loading="lazy" decoding="async" width="900"></figure>
            <div class="product-body">
              <h3>{e}</h3>
              <p>Alquiler · Consulta precio y disponibilidad</p>
              <a class="btn btn-small" href="{wa_link(name)}" target="_blank" rel="noopener">Consultar</a>
            </div>
          </article>
"""


def ad_card(no: int) -> str:
    return f"""          <article class="product-card ad-card reveal">
            <div class="ad-card-body">
              <span class="ad-label">Publicidad</span>
              <div class="ad-body" data-ad-slot="productos-infeed-{no}">Espacio publicitario · 300×250</div>
            </div>
          </article>
"""


def page_productos() -> str:
    chips = " ".join(
        f'<a href="#{k}">{label} ({sum(1 for *_, c in CATALOG if c == k)})</a>'
        for k, label, _ in CATEGORIES)
    groups = ""
    seen = 0
    ad_no = 0
    for key, label, title in CATEGORIES:
        cards = ""
        for s, n, c in CATALOG:
            if c != key:
                continue
            cards += product_card(s, n)
            seen += 1
            # Publicidad in-feed vendible: un espacio cada 15 productos (ver PUBLICIDAD.md)
            if seen % 15 == 0 and seen < len(CATALOG):
                ad_no += 1
                cards += ad_card(ad_no)
        groups += f"""
        <section class="product-group" id="{key}" aria-labelledby="titulo-{key}">
          <h2 class="group-title" id="titulo-{key}"><span>{title}</span></h2>
          <div class="photos product-grid">
{cards}          </div>
        </section>
"""
    body = f"""
    <section class="section" id="productos">
      <div class="container">
        <h1 class="heading reveal">Nuestros <span>productos</span></h1>
        <p class="section-intro reveal">Trajes en alquiler, con fotos reales de nuestra tienda. Toca «Consultar» en el traje que te guste y te confirmamos precio y disponibilidad para tu fecha por WhatsApp.</p>
        <nav class="chip-row reveal" aria-label="Categorías de productos">{chips}</nav>
{groups}
        <p class="section-intro reveal" style="margin-top:3rem">¿No ves el traje que buscas? Tenemos más modelos en tienda y también elaboramos vestimentas alegóricas a pedido. <a href="contacto.html"><strong>Contáctanos →</strong></a></p>
      </div>
    </section>
"""
    return (header("productos", "Productos · Trajes en alquiler | Raíces y Surcos",
                   "Catálogo de trajes en alquiler: alegóricos, de danza, patrióticos e infantiles. Consulta precio y disponibilidad por WhatsApp.")
            + body + footer())


def portfolio_box(slug: str, note: str) -> str:
    entry = next(((n, c) for s, n, c in CATALOG if s == slug), None)
    if slug == "grupo-aguaytia":
        title, cat = "Niños con trajes verdes de danza", "danzas"
    else:
        title, cat = entry
    e = html.escape(title, quote=True)
    return f"""          <figure class="portfolio-box reveal">
            <img src="assets/img/{slug}.webp?v=20261214" alt="{e}" loading="lazy" decoding="async" width="900">
            <figcaption class="portfolio-layer"><h3>{e}</h3><p>{CAT_LABEL[cat]} · {note}</p></figcaption>
          </figure>
"""


# Videos promocionales (carpeta agregar/): assets/video/<slug>.mp4 + póster .webp
VIDEOS = [
    ("papa-noel-grinch", "Papá Noel y el Grinch — venta y alquiler"),
    ("mascaras-1", "Máscaras — venta y alquiler"),
    ("osito-romantico", "El Osito Romántico — detalles en venta"),
    ("botargas", "Botargas — venta y alquiler"),
    ("mascaras-2", "Máscaras de personajes — venta y alquiler"),
    ("ojotas-llaquis", "Ojotas o llaquis — venta y alquiler"),
    ("detalles-tienda", "Detalles Raíces y Surcos en tienda"),
    ("trajes-alegoricos", "Alquiler de trajes alegóricos"),
    ("cuy-loquillo", "El Cuy Loquillo — sorpresa en venta"),
    ("collage-tienda", "Nuestra tienda y eventos"),
    ("conjunto-tipico", "Conjunto típico — bombo baile"),
]
SELL_WA = "https://wa.me/51995783959?text=Hola%2C%20quiero%20informaci%C3%B3n%20sobre%20los%20productos%20en%20venta%20de%20Ra%C3%ADces%20y%20Surcos."


def video_box(slug: str, caption: str) -> str:
    e = html.escape(caption, quote=True)
    return f"""          <figure class="video-box reveal">
            <video muted loop playsinline preload="none" data-autoplay poster="assets/img/{slug}-poster.webp?v=20261216" aria-label="{e}"><source src="assets/video/{slug}.mp4?v=20261216" type="video/mp4"></video>
            <figcaption>{e}</figcaption>
          </figure>
"""


def page_portafolio() -> str:
    scene = "".join(portfolio_box(s, "En escena") for s in PORTFOLIO_SCENE)
    detail = "".join(portfolio_box(s, "Detalle del traje") for s in PORTFOLIO_DETAIL)
    videos = "".join(video_box(s, c) for s, c in VIDEOS)
    body = f"""
    <section class="section" id="portafolio">
      <div class="container">
        <h1 class="heading reveal">Galería de <span>trajes en escena</span></h1>
        <p class="section-intro reveal">Fotos reales de nuestros trajes en festivales, plazas y escenarios de Aguaytía y Padre Abad, y detalles de los productos que alquilamos.</p>

        <h2 class="group-title"><span>PRESENTACIONES Y ESCENARIOS</span></h2>
        <div class="portfolio-container">
{scene}        </div>

        <aside class="ad-slot ad-leaderboard" aria-label="Espacio publicitario disponible">
          <span class="ad-label">Publicidad</span>
          <div class="ad-body" data-ad-slot="portafolio-medio">Espacio publicitario disponible · 970×90 / 728×90</div>
        </aside>

        <h2 class="group-title"><span>DETALLES DE LOS PRODUCTOS</span></h2>
        <div class="portfolio-container">
{detail}        </div>

        <h2 class="group-title"><span>VIDEOS PROMOCIONALES</span></h2>
        <p class="section-intro reveal">Clips de venta y alquiler en movimiento: máscaras y botargas, ojotas o llaquis, detalles sorpresa, Papá Noel y el Grinch, trajes alegóricos y el conjunto típico al ritmo del bombo baile. Toca un video para pausarlo o seguirlo.</p>
        <div class="video-grid">
{videos}        </div>
        <p class="section-intro reveal">Todos estos también están <strong>en venta</strong> en tienda (Jr. Aguaytía 126): máscaras, botargas, ojotas o llaquis, detalles sorpresa y disfraces navideños. Consulta precio y disponibilidad por WhatsApp: <a href="{SELL_WA}" target="_blank" rel="noopener"><strong>995 783 959</strong></a>.</p>

        <p class="center-actions reveal"><a class="btn" href="productos.html">Ver todos los productos</a> <a class="btn btn-outline-dark" href="{GENERAL_WA}" target="_blank" rel="noopener">Reservar por WhatsApp</a></p>
      </div>
    </section>
"""
    return (header("portafolio", "Portafolio · Trajes en escena | Raíces y Surcos",
                   "Galería de fotos de trajes alegóricos, danzas y disfraces infantiles en presentaciones y escenarios de Aguaytía.")
            + body + footer())


def page_contacto() -> str:
    options = "\n".join(
        f'            <option value="{html.escape(n, quote=True)}">' for _s, n, _c in CATALOG)
    body = f"""
    <section class="contact section" id="contact">
      <div class="container contact-wrap">
        <h1 class="heading reveal">Contácta<span>nos</span></h1>
        <p class="contact-line reveal">WhatsApp y celular: <a href="{GENERAL_WA}" target="_blank" rel="noopener"><strong>995 783 959</strong></a></p>
        <p class="contact-line reveal">Facebook del dueño: <a href="{FB_URL}" target="_blank" rel="noopener"><strong>Julio Cesar Soto Quijano</strong></a></p>
        <p class="contact-line reveal">Dirección: Jr. Aguaytía 126, Aguaytía · Padre Abad · Ucayali</p>
        <p class="contact-line reveal">Prof. Julio César Soto Quijano — diseñador y atención en tienda</p>
        <p class="center-actions reveal"><a class="btn btn-small" href="https://www.google.com/maps/search/?api=1&query=Jr.+Aguayt%C3%ADa+126%2C+Aguayt%C3%ADa%2C+Padre+Abad" target="_blank" rel="noopener">Cómo llegar</a></p>

        <ol class="steps-mini reveal" id="como-alquilar">
          <li><strong>1.</strong> Elige tu traje en <a href="productos.html">Productos</a>.</li>
          <li><strong>2.</strong> Envía el formulario de abajo con tu fecha.</li>
          <li><strong>3.</strong> Pruébatelo en Jr. Aguaytía 126 y listo.</li>
        </ol>

        <h2 class="heading heading-sub reveal">Envíanos <span>un mensaje</span></h2>
        <form class="booking-form reveal" id="booking-form" novalidate>
          <div class="input-box">
            <div class="field">
              <label for="f-nombre">Nombre completo *</label>
              <input id="f-nombre" name="nombre" type="text" placeholder="Nombre completo" required autocomplete="name">
            </div>
            <div class="field">
              <label for="f-celular">Número de WhatsApp *</label>
              <input id="f-celular" name="celular" type="tel" placeholder="Número de WhatsApp" required autocomplete="tel">
            </div>
          </div>
          <div class="input-box">
            <div class="field">
              <label for="f-fecha">Fecha del evento</label>
              <input id="f-fecha" name="fecha" type="date">
            </div>
            <div class="field">
              <label for="f-traje">Traje que quieres</label>
              <input id="f-traje" name="traje" type="text" list="datalist-trajes" placeholder="Asunto: nombre del traje">
              <datalist id="datalist-trajes">
{options}
              </datalist>
            </div>
          </div>
          <div class="field">
            <label for="f-mensaje">Mensaje</label>
            <textarea id="f-mensaje" name="mensaje" rows="5" placeholder="Mensaje: para quién es (niño, joven o adulto) y cualquier detalle de tu evento"></textarea>
          </div>
          <button class="btn btn-block" type="submit">Enviar mensaje por WhatsApp</button>
          <p class="form-note" id="form-note">Al enviar se abrirá WhatsApp con tu mensaje listo. Solo dale enviar.</p>
        </form>
      </div>
    </section>
"""
    return (header("contacto", "Contacto | Raíces y Surcos",
                   "Contáctanos: WhatsApp 995 783 959 · Jr. Aguaytía 126, Aguaytía. Reserva tu traje alegórico, de danza, patriótico o infantil.")
            + body + footer())


def main() -> None:
    pages = [
        ("index.html", page_index()),
        ("dueno.html", page_dueno()),
        ("productos.html", page_productos()),
        ("portafolio.html", page_portafolio()),
        ("contacto.html", page_contacto()),
    ]
    assert len(CATALOG) == 71, len(CATALOG)
    for slug, *_ in [(s,) for s, _, _ in CATALOG]:
        assert (ROOT / "assets" / "img" / f"{slug}.webp").exists(), f"Missing image for {slug}"
    for name, content in pages:
        (ROOT / name).write_text(content, encoding="utf-8")
        print(f"{name}: {len(content.encode('utf-8'))/1024:.0f} KB")
    print(f"Catalog: {len(CATALOG)} | Portafolio: {len(PORTFOLIO_SCENE) + len(PORTFOLIO_DETAIL)}")


if __name__ == "__main__":
    main()
