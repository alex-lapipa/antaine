// Consent-gated, cookieless visit statistics.
//
// Default provider: Vercel Web Analytics (no cookies; the visitor hash is discarded after
// 24 hours). It is switched on for this Vercel project and served from our own domain.
// If VITE_PLAUSIBLE_DOMAIN is set, Plausible is used instead.
//
// Nothing loads until the visitor has said yes, and nothing is sent after they change to no.
// The static pages in public/ do the same through public/consent.js (same stored choice).
import { getConsent, onConsentChange } from "./consent";

type Va = (event: string, payload?: unknown) => void;
declare global {
  interface Window {
    va?: Va;
    vaq?: unknown[][];
  }
}

let loaded: "vercel" | "plausible" | null = null;
let allowed = false;
let view = "home";

// Honour global privacy signals worldwide (GPC / Do Not Track): never load if set.
function signalledNo(): boolean {
  const nav = navigator as Navigator & { globalPrivacyControl?: boolean };
  return nav.globalPrivacyControl === true || nav.doNotTrack === "1";
}

function addScript(src: string, data: Record<string, string>): void {
  const s = document.createElement("script");
  s.defer = true;
  for (const [k, v] of Object.entries(data)) s.dataset[k] = v;
  s.src = src;
  document.head.appendChild(s);
}

function injectVercel(): void {
  if (!import.meta.env.PROD) return; // the script only exists on Vercel
  window.va =
    window.va ||
    ((...p: unknown[]) => {
      (window.vaq = window.vaq || []).push(p);
    });
  window.va("beforeSend", (e: unknown) => (allowed ? e : null));
  // The site moves between views with #hash, which the script does not count by itself,
  // so page views are sent by hand. The first keeps the full address, with its utm tags.
  addScript("/_vercel/insights/script.js", { disableAutoTrack: "1" });
  window.va("pageview", { path: window.location.pathname });
  loaded = "vercel";
}

function injectPlausible(domain: string): void {
  addScript(
    (import.meta.env.VITE_PLAUSIBLE_SRC as string | undefined) ||
      "https://plausible.io/js/script.js",
    { domain },
  );
  loaded = "plausible";
}

function inject(): void {
  if (loaded || typeof document === "undefined" || signalledNo()) return;
  const domain = import.meta.env.VITE_PLAUSIBLE_DOMAIN as string | undefined;
  if (domain) injectPlausible(domain);
  else injectVercel();
}

// Call when the visitor moves to another view: "shop" is counted as /shop.
export function trackView(next: string): void {
  if (next === view) return;
  view = next;
  if (loaded === "vercel" && allowed) {
    window.va?.("pageview", { path: next === "home" ? "/" : `/${next}` });
  }
}

// Call once on app start. Loads now if already consented, and watches for changes.
export function initAnalytics(landing: string): void {
  view = landing;
  allowed = getConsent().analytics;
  if (allowed) inject();
  onConsentChange((s) => {
    allowed = s.analytics;
    if (allowed) inject();
  });
}
