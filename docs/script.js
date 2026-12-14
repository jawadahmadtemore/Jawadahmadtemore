(function () {
  "use strict";

  var year = document.getElementById("year");
  if (year) year.textContent = String(new Date().getFullYear());

  var toggle = document.querySelector(".nav-toggle");
  var links = document.getElementById("nav-links");
  if (toggle && links) {
    toggle.addEventListener("click", function () {
      var open = links.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Close navigation menu" : "Open navigation menu");
    });
    links.addEventListener("click", function (event) {
      if (event.target.closest("a")) {
        links.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.setAttribute("aria-label", "Open navigation menu");
      }
    });
  }

  var revealItems = document.querySelectorAll(".reveal");
  var reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reducedMotion || !("IntersectionObserver" in window)) {
    revealItems.forEach(function (item) { item.classList.add("is-visible"); });
    return;
  }

  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) {
        entry.target.classList.add("is-visible");
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12 });

  revealItems.forEach(function (item) { observer.observe(item); });
})();

(function () {
  "use strict";
  var header = document.querySelector(".site-header");
  var topButton = document.querySelector(".back-to-top");
  function onScroll() {
    var y = window.scrollY || 0;
    if (header) header.classList.toggle("scrolled", y > 12);
    if (topButton) topButton.classList.toggle("visible", y > 520);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  if (topButton) topButton.addEventListener("click", function () {
    window.scrollTo({ top: 0, behavior: "smooth" });
  });

  var navLinks = Array.prototype.slice.call(document.querySelectorAll('.nav-links a[href^="#"]'));
  var sections = navLinks.map(function (a) { return document.querySelector(a.getAttribute("href")); }).filter(Boolean);
  if ("IntersectionObserver" in window && sections.length) {
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        navLinks.forEach(function (a) {
          var active = a.getAttribute("href") === "#" + entry.target.id;
          a.classList.toggle("active", active);
          if (active) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current");
        });
      });
    }, { rootMargin: "-38% 0px -55% 0px" });
    sections.forEach(function (section) { spy.observe(section); });
  }
})();

(function () {
  "use strict";
  document.querySelectorAll(".lang-select").forEach(function (select) {
    select.addEventListener("change", function () {
      var lang = select.value;
      try { localStorage.setItem("portfolio-lang", lang); } catch (err) {}
      var page = select.getAttribute("data-page") || "";
      window.location.href = "../" + lang + "/" + page + window.location.hash;
    });
  });
  var toggle = document.querySelector(".nav-toggle");
  if (toggle) {
    var syncLabel = function () {
      var open = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-label", open ? toggle.dataset.closeLabel : toggle.dataset.openLabel);
    };
    toggle.addEventListener("click", function () { setTimeout(syncLabel, 0); });
  }
})();

(function () {
  "use strict";
  document.querySelectorAll(".lang-pill").forEach(function (pill) {
    pill.addEventListener("click", function () {
      try { localStorage.setItem("portfolio-lang", pill.getAttribute("data-lang")); } catch (err) {}
    });
  });
})();
