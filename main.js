(function () {
  "use strict";

  /* Progressive enhancement: without JS everything stays visible
     (the mobile menu is only hidden when this class is present). */
  document.documentElement.classList.add("js");

  var data = window.__BRAND__ || {};
  var WA_NUMBER = (data.contact && data.contact.whatsapp) || "51995783959";
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function $(sel, scope) { return (scope || document).querySelector(sel); }
  function $$(sel, scope) { return Array.prototype.slice.call((scope || document).querySelectorAll(sel)); }
  function safe(fn, name) {
    try { fn(); } catch (e) { if (window.console) console.warn("[" + name + "] failed:", e); }
  }

  /* Sticky header shadow on scroll (template: header.sticky) */
  function initHeader() {
    var header = $("#site-header");
    if (!header) return;
    function onScroll() { header.classList.toggle("is-scrolled", window.scrollY > 100); }
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* Hamburger menu (template: #menu-icon toggles .navbar.active) */
  function initMenu() {
    var btn = $("#menu-btn");
    var nav = $("#navbar");
    if (!btn || !nav) return;
    function setOpen(open) {
      nav.classList.toggle("active", open);
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      btn.setAttribute("aria-label", open ? "Cerrar menú" : "Abrir menú");
    }
    btn.addEventListener("click", function () {
      setOpen(!nav.classList.contains("active"));
    });
    $$("a", nav).forEach(function (link) {
      link.addEventListener("click", function () { setOpen(false); });
    });
  }

  /* Scroll reveals: threshold <= 0.05 + 6s safety net (skill gotcha A.8) */
  function initReveals() {
    var items = $$(".reveal");
    if (!items.length) return;
    function showAll() { items.forEach(function (el) { el.classList.add("is-visible"); }); }
    if (!("IntersectionObserver" in window)) { showAll(); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.05, rootMargin: "0px 0px -6% 0px" });
    items.forEach(function (el) { io.observe(el); });
    window.setTimeout(showAll, 6000);
  }

  /* Typed text (template: Typed.js on .multiple-text), vanilla version.
     This is a continuous loop, so it stays static with reduced motion. */
  function initTyped() {
    var el = $(".multiple-text");
    if (!el || reduced) return;
    var words = (el.getAttribute("data-words") || "").split("|")
      .map(function (w) { return w.trim(); })
      .filter(Boolean);
    if (words.length < 2) return;
    var wordIndex = 0;
    var charIndex = words[0].length;
    var deleting = true;
    function tick() {
      var word = words[wordIndex];
      if (deleting) {
        charIndex -= 1;
        el.textContent = word.slice(0, Math.max(charIndex, 0));
        if (charIndex <= 0) {
          deleting = false;
          wordIndex = (wordIndex + 1) % words.length;
          window.setTimeout(tick, 400);
          return;
        }
        window.setTimeout(tick, 45);
      } else {
        var next = words[wordIndex];
        charIndex += 1;
        el.textContent = next.slice(0, charIndex);
        if (charIndex >= next.length) {
          deleting = true;
          window.setTimeout(tick, 1600);
          return;
        }
        window.setTimeout(tick, 85);
      }
    }
    window.setTimeout(tick, 1600);
  }

  /* Booking form -> WhatsApp (fields visible without JS; direct
     WhatsApp links on the page still work as fallback). */
  function initBookingForm() {
    var form = $("#booking-form");
    if (!form) return;
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var note = $("#form-note");
      function val(id) { var el = $(id); return el && el.value ? el.value.trim() : ""; }
      var nombre = val("#f-nombre");
      var celular = val("#f-celular");
      if (!nombre || !celular) {
        if (note) {
          note.textContent = "Por favor escribe tu nombre y tu número de WhatsApp.";
          note.classList.add("is-error");
        }
        return;
      }
      var traje = val("#f-traje");
      var fecha = val("#f-fecha");
      var mensaje = val("#f-mensaje");
      var lines = [
        "Hola, Raíces y Surcos. Quiero reservar un traje.",
        "Nombre: " + nombre,
        "Celular: " + celular
      ];
      if (traje) lines.push("Traje: " + traje);
      if (fecha) {
        var parts = fecha.split("-");
        lines.push("Fecha del evento: " + (parts.length === 3 ? parts[2] + "/" + parts[1] + "/" + parts[0] : fecha));
      }
      if (mensaje) lines.push("Mensaje: " + mensaje);
      var url = "https://wa.me/" + WA_NUMBER + "?text=" + encodeURIComponent(lines.join("\n"));
      window.open(url, "_blank", "noopener");
      if (note) {
        note.textContent = "Se abrió WhatsApp con tu mensaje listo. Solo dale enviar.";
        note.classList.remove("is-error");
      }
    });
  }

  function initYear() {
    var el = $("#year");
    if (el) el.textContent = String(new Date().getFullYear());
  }

  /* GSAP polish (local, feature-detected): portada entrance + soft
     parallax on the hero photo. Parallax is intrusive: gated by
     reduced-motion. Everything is visible without it. */
  function initGsap() {
    if (!window.gsap) return;
    try {
      window.gsap.from(".hero-anim", { y: 24, autoAlpha: 0, duration: .9, ease: "power3.out", stagger: .09, clearProps: "transform" });
    } catch (e) { /* content stays visible */ }
    if (reduced || !window.ScrollTrigger) return;
    try {
      window.gsap.registerPlugin(window.ScrollTrigger);
      var bg = $(".hero-bg");
      if (bg) {
        window.gsap.set(bg, { scale: 1.15 });
        window.gsap.fromTo(bg, { y: -24 }, {
          y: 24, ease: "none",
          scrollTrigger: { trigger: ".hero", start: "top top", end: "bottom top", scrub: true }
        });
      }
      window.addEventListener("load", function () { window.ScrollTrigger.refresh(); });
    } catch (e) { /* optional polish */ }
  }

  /* Videos promocionales: autoplay silencioso al entrar en pantalla;
     pausa al salir. El click alterna pausa respetando la bandera. */
  function initVideos() {
    var videos = $$("video[data-autoplay]");
    if (!videos.length) return;
    videos.forEach(function (video) {
      video.addEventListener("click", function () {
        if (video.paused) {
          delete video.dataset.userPaused;
          video.play().catch(function () {});
        } else {
          video.dataset.userPaused = "1";
          video.pause();
        }
      });
    });
    if (reduced || !("IntersectionObserver" in window)) return;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        var video = entry.target;
        if (entry.isIntersecting) {
          if (!video.dataset.userPaused) video.play().catch(function () {});
        } else {
          video.pause();
        }
      });
    }, { threshold: 0.35 });
    videos.forEach(function (video) { io.observe(video); });
  }

  function boot() {
    safe(initHeader, "initHeader");
    safe(initMenu, "initMenu");
    safe(initReveals, "initReveals");
    safe(initTyped, "initTyped");
    safe(initBookingForm, "initBookingForm");
    safe(initYear, "initYear");
    safe(initGsap, "initGsap");
    safe(initVideos, "initVideos");
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
