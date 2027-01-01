#!/usr/bin/env python3
"""Builds public/videos/index.html. Add a track to TRACKS, put its 960x540 picture in public/videos/, run this file.
MANIN opens with a dedication: it stays first in its text, and no print is offered beside it."""
import html, json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://www.antaine.xyz"
TRACKS = [
    dict(id="Hr3oMtzKgqw", slug="manin", name="MANIN", kind="Hypnotic techno · 133 BPM", secs=480, date="2026-11-22",
         lines=["Hasta siempre grande,", "Driving underground techno, built for late hours, smoke and green lasers. An end-of-the-90s club laser and strobe show."], print=None),
    dict(id="y8Epj61EqKU", slug="archivo", name="ARCHIVO", kind="Warehouse techno · 132 BPM", secs=445, date="2026-11-21",
         lines=["The kick never lets go; the tension lives in the hats, the drop-outs and the builds. A corridor of laser shelves where stored blocks light up on the beat."],
         print=("/prints/", "The other archive: thirty years of photographs")),
    dict(id="3TrOrieWY4o", slug="norte-circuit", name="NORTE CIRCUIT", kind="Hypnotic techno · 133 BPM · DJ edit", secs=476, date="2026-11-21",
         lines=["16 bars of drums in and 16 bars of drums out, so it mixes cleanly. Rings, triangles and squares fly through the fog, one per beat."],
         print=("/prints/reclaim-the-streets-ii-london/", "The photograph: Reclaim the Streets II, London")),
    dict(id="Qr-MaWX2wkc", slug="deva", name="DEVA", kind="Underground house · 125 BPM", secs=391, date="2026-11-20",
         lines=["Rooted in the UK warehouse and disco sound, and named after Deva, Asturias. Bauhaus geometry drawn in acid-green laser light."],
         print=("/prints/hackney-squat-party-1999/", "The photograph: Hackney Free Party, 1999")),
]
e = html.escape
mmss = lambda s: f"{s // 60}:{s % 60:02d}"
trade = (ROOT / "public/trade/index.html").read_text()
css = trade[trade.index("<style>") + 7: trade.index("</style>")]
top = trade[trade.index('<header class="top">'): trade.index("</header>") + 9]
foot = trade[trade.index('<footer class="foot">'): trade.index("</body>")]
title = "ANTAINE Videos — Underground Techno with Laser Shows"
desc = "Four tracks by ANTAINE, each with its own laser show: MANIN, ARCHIVO, NORTE CIRCUIT and DEVA. Watch here or on YouTube."
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "CollectionPage", "@id": f"{SITE}/videos/#page", "name": "ANTAINE videos", "url": f"{SITE}/videos/", "description": desc},
    *[{"@type": "VideoObject", "@id": f"{SITE}/videos/#{t['slug']}", "name": f"ANTAINE - {t['name']}", "description": " ".join(t["lines"]),
       "thumbnailUrl": f"{SITE}/videos/{t['slug']}.jpg", "uploadDate": t["date"], "duration": f"PT{t['secs'] // 60}M{t['secs'] % 60}S",
       "embedUrl": f"https://www.youtube.com/embed/{t['id']}", "url": f"https://www.youtube.com/watch?v={t['id']}",
       "creator": {"@id": f"{SITE}/#organization"}} for t in TRACKS]]}
rows = []
for t in TRACKS:
    pr = f'<a class="cta" href="{t["print"][0]}">{e(t["print"][1])}</a>\n    ' if t["print"] else ""
    rows.append(f'''<article class="vid" id="{t['slug']}">
  <a class="play" href="https://www.youtube.com/watch?v={t['id']}" target="_blank" rel="noopener" data-id="{t['id']}" aria-label="Play {e(t['name'])}, {mmss(t['secs'])}. Contains flashing lights">
    <img src="/videos/{t['slug']}.jpg" width="960" height="540" alt="{e(t['name'])} by ANTAINE, a laser show" {'fetchpriority="high"' if t is TRACKS[0] else 'loading="lazy"'}><span class="btn" aria-hidden="true">▶ {mmss(t['secs'])}</span></a>
  <div><div class="mono">{e(t['kind'])}</div><h2 class="display">{e(t['name'])}</h2>
    {"".join(f'<p>{e(x)}</p>' for x in t['lines'])}
    {pr}<a class="cta ghost" href="https://www.youtube.com/watch?v={t['id']}" target="_blank" rel="noopener">Watch on YouTube</a></div>
</article>''')
extra = """
.vid{display:grid;grid-template-columns:1.35fr 1fr;gap:36px;align-items:center;padding:38px 0;border-top:1px solid rgba(233,226,208,.14)}
.vid h2{font-size:clamp(28px,3.6vw,44px);margin:8px 0 12px}.vid p{color:var(--bone2);margin:0 0 12px;max-width:46ch}.vid .cta{margin-top:10px}
.play{display:block;position:relative;background:#000;aspect-ratio:16/9;overflow:hidden}.play img{width:100%;height:100%;object-fit:cover;display:block}
.play .btn{position:absolute;right:14px;bottom:14px;background:var(--accent);color:#fff;font:600 13px/1 ui-monospace,Menlo,Consolas,monospace;padding:11px 14px;letter-spacing:.06em}
.play:focus-visible{outline:3px solid var(--accent);outline-offset:4px}.play iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.warn{border-left:3px solid var(--accent);padding:4px 0 4px 14px;color:var(--bone2);font-size:14px;margin:22px 0 34px;max-width:64ch}
@media(max-width:800px){.vid{grid-template-columns:1fr;gap:18px;padding:28px 0}}
"""
js = """document.querySelectorAll('.play').forEach(function(a){a.addEventListener('click',function(ev){
if(ev.metaKey||ev.ctrlKey||ev.shiftKey||ev.button)return;ev.preventDefault();var d=document.createElement('div');d.className='play';var f=document.createElement('iframe');
f.src='https://www.youtube-nocookie.com/embed/'+a.dataset.id+'?autoplay=1&rel=0';f.title=a.getAttribute('aria-label');f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;f.referrerPolicy='strict-origin-when-cross-origin';
d.appendChild(f);a.replaceWith(d);f.focus()})});"""
page = f"""<!doctype html><html lang="en-IE"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<link rel="canonical" href="{SITE}/videos/">
<meta property="og:type" content="website"><meta property="og:site_name" content="ANTAINE">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}/videos/"><meta property="og:image" content="{SITE}/videos/manin.jpg">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{SITE}/videos/manin.jpg">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{css}{extra}</style></head><body>
{top}
<div class="wrap">
<div class="hero"><div class="mono">Sound · Laser shows</div>
<h1 class="display">Four tracks, drawn in light.</h1>
<p class="lead">Underground techno and house by ANTAINE. Every track has its own laser show, generated in code and locked to the beat.</p>
<a class="cta" href="https://www.youtube.com/@antainereilly?sub_confirmation=1" target="_blank" rel="me noopener">Subscribe on YouTube</a>
<a class="cta ghost" href="/prints/">See the photographs</a></div>
<p class="warn"><b>Flashing lights.</b> These videos contain strobes that may affect people with photosensitive epilepsy. Playing one loads it from YouTube.</p>
{"".join(rows)}
</div>
{foot}<script>{js}</script></body></html>
"""
out = ROOT / "public/videos/index.html"; out.parent.mkdir(exist_ok=True); out.write_text(page); print("wrote", out.relative_to(ROOT), len(page))
