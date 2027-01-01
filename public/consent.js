// Cookie choice and visit statistics for the static pages (/prints/, /trade/).
// Same stored choice, same wording and same rules as the React site
// (src/lib/consent.ts, src/lib/analytics.ts, src/components/site/Consent.tsx):
// nothing loads until the visitor says yes, and nothing is sent after they change to no.
(function () {
  "use strict";
  var KEY = "antaine.consent.v1";
  var PRIVACY = "https://checkout.shopify.com/106594828619/policies/63707971915.html";
  var loaded = false;
  var allowed = false;
  var banner = null;

  function read() {
    try {
      var p = JSON.parse(localStorage.getItem(KEY) || "null");
      return p ? { decided: !!p.decided, analytics: !!p.analytics } : { decided: false, analytics: false };
    } catch (e) {
      return { decided: false, analytics: false };
    }
  }

  function load() {
    if (loaded || navigator.globalPrivacyControl === true || navigator.doNotTrack === "1") return;
    loaded = true;
    window.va = window.va || function () {
      (window.vaq = window.vaq || []).push(Array.prototype.slice.call(arguments));
    };
    window.va("beforeSend", function (e) { return allowed ? e : null; });
    var s = document.createElement("script");
    s.defer = true;
    s.src = "/_vercel/insights/script.js";
    document.head.appendChild(s);
  }

  function decide(analytics) {
    allowed = analytics;
    try {
      localStorage.setItem(KEY, JSON.stringify({ decided: true, analytics: analytics, ts: Date.now() }));
    } catch (e) { /* storage blocked: the choice holds for this page only */ }
    if (analytics) load();
    if (banner) { banner.remove(); banner = null; }
  }

  function el(tag, attrs, text) {
    var n = document.createElement(tag);
    for (var k in attrs) n.setAttribute(k, attrs[k]);
    if (text) n.textContent = text;
    return n;
  }

  function show() {
    if (banner) return;
    banner = el("div", { id: "consent", role: "dialog", "aria-label": "Cookie and privacy consent" });
    var p = el("p", {}, "We use essential cookies to run the shop and, with your consent, privacy-friendly, cookieless analytics (Vercel Web Analytics) to understand what resonates. No advertising trackers, no personal-data profiling. See our ");
    p.appendChild(el("a", { href: PRIVACY, target: "_blank", rel: "noreferrer" }, "privacy policy"));
    p.appendChild(document.createTextNode("."));
    var row = el("div", {});
    var no = el("button", { type: "button" }, "Essential only");
    var yes = el("button", { type: "button", "class": "yes" }, "Accept analytics");
    no.onclick = function () { decide(false); };
    yes.onclick = function () { decide(true); };
    row.appendChild(no);
    row.appendChild(yes);
    banner.appendChild(p);
    banner.appendChild(row);
    document.body.appendChild(banner);
  }

  document.head.appendChild(el("style", {},
    "#consent{position:fixed;left:0;right:0;bottom:0;z-index:60;display:flex;flex-wrap:wrap;gap:14px 28px;align-items:center;justify-content:space-between;padding:18px 24px;background:#191712;color:#e9e2d0;border-top:1px solid rgba(233,226,208,.18)}" +
    "#consent p{margin:0;max-width:64ch;font-size:14px;line-height:1.5;color:#cfc7b2}" +
    "#consent a{color:#e9e2d0}" +
    "#consent div{display:flex;gap:10px;flex-wrap:wrap}" +
    "#consent button{min-height:44px;padding:0 18px;border:1px solid rgba(233,226,208,.5);background:none;color:#e9e2d0;font:12px ui-monospace,Menlo,Consolas,monospace;letter-spacing:.1em;text-transform:uppercase;cursor:pointer}" +
    "#consent button.yes{background:#d6451e;border-color:#d6451e;color:#fff}" +
    "@media(max-width:640px){#consent{padding:14px 16px}#consent p{font-size:13px}#consent div{width:100%}#consent button{flex:1;padding:0 8px}}" +
    "footer.foot button{background:none;border:0;padding:0;margin-right:18px;color:#cfc7b2;font:inherit;cursor:pointer}footer.foot button:hover{color:#e9e2d0}"));

  var links = document.querySelector("footer.foot .wrap > div:last-child");
  if (links) {
    var open = el("button", { type: "button" }, "Cookie settings");
    open.onclick = show;
    links.appendChild(open);
  }

  var now = read();
  allowed = now.analytics;
  if (allowed) load();
  if (!now.decided) show();
})();
