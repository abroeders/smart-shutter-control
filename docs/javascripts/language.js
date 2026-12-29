// Sends a reader of an English page to their own language (#128). The candidates are the links of the language
// switcher, so only published languages are offered, each pointing at the same page.
(function () {
  "use strict";

  var CHOSEN = "ssc-language"; // localStorage: last picked in the switcher
  var LINKED = "ssc-link-language"; // sessionStorage: asked for by ?lang= in this tab

  // the site's code for a browser tag, or null when the site does not have it
  function siteCode(tag, published) {
    var parts = String(tag).toLowerCase().split("-");
    var traditional = parts[0] === "zh" && parts.some(function (p) { return p === "tw" || p === "hk" || p === "hant"; });
    if (traditional) return null;
    return published.indexOf(parts[0]) >= 0 ? parts[0] : null;
  }

  // ?lang= of this tab, else the switcher's choice, else the browser's first published language, else English
  function chooseLanguage(published, linked, chosen, browser) {
    var wanted = [linked, chosen].concat(browser || []);
    for (var i = 0; i < wanted.length; i++) {
      var code = wanted[i] && siteCode(wanted[i], published);
      if (code) return code;
    }
    return "en";
  }

  if (typeof module !== "undefined") {
    module.exports = { chooseLanguage: chooseLanguage, siteCode: siteCode };
    return;
  }

  // storage may be blocked (private window): then nothing is remembered
  function read(store, key) {
    try { return window[store].getItem(key); } catch (e) { return null; }
  }

  function write(store, key, value) {
    try {
      if (value === null) window[store].removeItem(key);
      else window[store].setItem(key, value);
    } catch (e) { /* not remembered */ }
  }

  var links = Array.prototype.slice.call(document.querySelectorAll("a.md-select__link[hreflang]"));
  links.forEach(function (link) {
    link.addEventListener("click", function () {
      write("localStorage", CHOSEN, link.hreflang);
      write("sessionStorage", LINKED, null);
    });
  });

  var linked = new URLSearchParams(window.location.search).get("lang");
  if (linked) write("sessionStorage", LINKED, linked);
  if (document.documentElement.lang !== "en") return; // a URL with a language prefix is never redirected

  var published = links.map(function (link) { return link.hreflang; });
  var code = chooseLanguage(published, linked || read("sessionStorage", LINKED), read("localStorage", CHOSEN),
    navigator.languages || [navigator.language]);
  var target = links.filter(function (link) { return link.hreflang === code; })[0];
  if (code === "en" || !target) return;
  var url = new URL(target.href, window.location.href);
  if (url.origin !== window.location.origin) return; // only ever a page of this site
  url.search = window.location.search;
  url.hash = window.location.hash;
  window.location.replace(url.href);
})();
