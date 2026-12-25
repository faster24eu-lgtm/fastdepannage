#!/usr/bin/env python3
"""Build fr/appel-depannage/index.html: ad landing page for the partner (45 min around Jemappes).

Only the partner's number appears on the page. No menu links to pages that carry
the main 0496 number. Layout and CSS come from the existing site.
"""
import json
import sys

ROOT = sys.argv[1]
URL = "https://fastdepannage.com/fr/appel-depannage/"
TEL = "+32488061013"
SHOW = "0488 06 10 13"
TITLE = "Dépannage et remorquage en 30 min | Fast Dépannage"
DESC = ("Votre voiture ne roule plus ? Un dépanneur de la région est sur place en 30 minutes environ. Dépannage ou "
        "remorquage vers votre garage. Appelez le 0488 06 10 13, prix fixé avant le départ.")
ICON = ('<svg class="i" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg" '
        'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
        'stroke-linecap="round" stroke-linejoin="round" ><path d="M5 4h4l2 5l-2.5 1.5a11 11 0 0 0 '
        '5 5l1.5 -2.5l5 2v4a2 2 0 0 1 -2 2a16 16 0 0 1 -15 -15a2 2 0 0 1 2 -2" /></svg>')

FAQ = [
    ("Vous venez jusqu'à moi ?",
     "Dites-nous où vous êtes. Nous vous disons tout de suite si nous pouvons venir et en combien de temps."),
    ("Combien coûte un remorquage ?",
     "Cela dépend de l'endroit, de la voiture et de la destination. Vous recevez le prix au "
     "téléphone, avant que la dépanneuse parte. Vous décidez ensuite."),
    ("Je suis en panne sur l'autoroute. Je fais quoi ?",
     "Mettez-vous en sécurité derrière la glissière, gilet fluo sur le dos, et appelez-nous. "
     "Donnez le sens de circulation et le dernier panneau ou la dernière sortie que vous avez vus."),
    ("Ma voiture peut aller chez mon garagiste ?",
     "Oui. Donnez-nous son adresse. Si le garage est fermé, nous convenons ensemble d'un "
     "endroit sûr pour déposer la voiture."),
    ("Vous réparez aussi sur place ?",
     "Souvent, oui : batterie à plat, pneu crevé ou panne de carburant. Si la voiture ne repart "
     "pas, nous la remorquons."),
]

AREAS = ["Jemappes", "Mons", "Quaregnon", "Flénu", "Cuesmes", "Ghlin", "Saint-Ghislain",
         "Boussu", "Frameries", "Colfontaine", "Dour", "Quiévrain", "La Louvière", "Binche",
         "Soignies", "Ath", "Tournai", "Charleroi"]


def tel_btn(label, cls="btn btn-tel btn-lg"):
    return f'<a class="{cls}" href="tel:{TEL}">{ICON}{label}</a>'


ld = [
    {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Accueil", "item": "https://fastdepannage.com/fr/"},
        {"@type": "ListItem", "position": 2, "name": "Dépannage", "item": URL}]},
    {"@context": "https://schema.org", "@type": "Service", "serviceType": "Dépannage et remorquage",
     "name": "Dépannage et remorquage", "url": URL,
     "availableChannel": {"@type": "ServiceChannel",
                          "servicePhone": {"@type": "ContactPoint", "telephone": TEL}}},
    {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
]
ld_html = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False, separators=(",", ":"))}</script>' for x in ld)

faq_html = "\n".join(f"""      <details class="faq">
        <summary>{q}</summary>
        <p>{a}</p>
      </details>""" for q, a in FAQ)

strip_items = ["Appelez-nous", "Dépanneur de la région", "Prix fixé avant le départ",
               "Sur place en 30 minutes environ", "Dépannage sur place ou remorquage", "Vous décidez, sans surprise"]
strip = "".join(f"<span>{s}</span>" for s in strip_items * 2)

html = f"""<!doctype html>
<html lang="fr-BE">
<head>
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-18517785509"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'AW-18517785509');
  // Conversion "Call click VL (fastdepannage.com)": fires on every tap on a phone number
  document.addEventListener('click', function (e) {{
    var a = e.target.closest && e.target.closest('a[href^="tel:"]');
    if (!a) return;
    gtag('event', 'conversion', {{send_to: 'AW-18517785509/nzd8CMSY8bIdEKX3-_1E', transport_type: 'beacon'}});
  }});
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_BE">
<meta property="og:site_name" content="Fast Dépannage">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="https://fastdepannage.com/assets/img/depanneuse-double-chargement.jpg">
<meta name="theme-color" content="#0b0c0b">
<link rel="icon" type="image/svg+xml" href="/assets/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;800&family=Barlow:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v=20261113">
<style>.city-links .city-link{{display:block;margin:0;font-size:inherit;color:inherit;background:var(--bg);border:1px solid var(--line);border-left:5px solid var(--green);padding:14px 18px}}.site-header .head-call{{margin-left:auto}}.zone-map{{margin:22px 0 0}}.zone-map img{{display:block;width:100%;height:auto;border:1px solid var(--line);border-radius:10px}}@media(max-width:760px){{.city-links{{grid-template-columns:1fr 1fr}}}}</style>
{ld_html}
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<div class="strip" aria-hidden="true"><div class="strip-in">{strip}</div></div>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{URL}" aria-label="Fast Dépannage"><span class="brand-mark">F</span><span class="brand-txt">Fast<b>Dépannage</b></span></a>
    <a class="head-call" href="tel:{TEL}">{ICON}<span><small>Appelez-nous</small>{SHOW}</span></a>
  </div>
</header>
<main id="contenu">
<section class="page-hero">
  <div class="wrap">
    <h1>Dépannage et <em>remorquage</em> près de vous</h1>
    <p class="lead">Votre voiture ne roule plus ? Appelez-nous et dites-nous où vous êtes. Nous vous donnons le prix avant que la dépanneuse parte, puis un dépanneur de la région est chez vous en 30 minutes environ.</p>
    <div class="btns">{tel_btn("Appeler le " + SHOW)}</div>
  </div>
</section>
<section class="section white">
  <div class="wrap">
    <div class="sec-head"><h2>Un dépanneur de chez vous</h2></div>
    <p>Nous travaillons dans toute la zone en vert : jusqu'à environ 45 minutes de route de notre base, de Tournai à Charleroi et d'Enghien à Beaumont. Vous êtes ailleurs ? Appelez quand même, nous vous disons tout de suite si nous pouvons venir.</p>
    <figure class="zone-map">
      <picture><source media="(max-width:600px)" srcset="/assets/img/zone-intervention-wallonie-mobile.webp" width="715" height="542">
      <img src="/assets/img/zone-intervention-wallonie.webp" srcset="/assets/img/zone-intervention-wallonie-800.webp 800w, /assets/img/zone-intervention-wallonie.webp 1132w" sizes="(max-width:1180px) 100vw, 1132px" width="1132" height="836" alt="Carte de notre zone d'intervention en Wallonie : Mons, Tournai, Ath, Soignies, La Louvière, Binche, Charleroi, Nivelles et environs"></picture>
    </figure>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="sec-head"><h2>Comment ça se passe</h2></div>
    <div class="grid g2">
      <div class="card"><h3>1. Vous appelez</h3><p>Dites-nous où se trouve la voiture, ce qui se passe et où elle doit aller. Une adresse, un nom de rue ou le dernier panneau que vous avez vu suffit.</p></div>
      <div class="card"><h3>2. Vous recevez un prix</h3><p>Le prix est fixé au téléphone, avant le départ. Vous savez aussi à quelle heure nous arrivons. Vous décidez ensuite, sans engagement.</p></div>
      <div class="card"><h3>3. Nous venons sur place</h3><p>Si la panne se règle sur place, nous le faisons : batterie, pneu, carburant. Sinon, la voiture monte sur le plateau.</p></div>
      <div class="card"><h3>4. La voiture arrive à destination</h3><p>Chez votre garagiste, chez vous ou à l'adresse de votre choix. Vous pouvez souvent monter avec nous dans la dépanneuse.</p></div>
    </div>
  </div>
</section>
<section class="section">
  <div class="wrap split">
    <div class="prose">
      <h2>En ville ou à la campagne</h2>
      <p>Rue étroite, parking souterrain, chemin de campagne ou parking de supermarché : nous avons le matériel pour sortir la voiture, avec un treuil ou un chariot si la dépanneuse ne peut pas s'approcher.</p>
      <p>Dites-nous au téléphone si la voiture peut encore rouler au point mort et s'il y a une hauteur limitée.</p>
    </div>
    <figure class="photo">
      <img src="/assets/img/depanneuse-double-chargement-1200.webp" srcset="/assets/img/depanneuse-double-chargement-800.webp 800w, /assets/img/depanneuse-double-chargement-1200.webp 1200w" sizes="(max-width:760px) 100vw, 50vw" width="1200" height="900" alt="Dépanneuse avec une voiture sur le plateau" loading="lazy">
    </figure>
  </div>
</section>
<section class="section white">
  <div class="wrap">
    <div class="prose">
      <h2>Panne sur l'autoroute</h2>
      <p>Mettez vos feux de détresse, enfilez le gilet fluo et passez derrière la glissière avec vos passagers. Ensuite, appelez-nous. Le sens de circulation et le dernier numéro de sortie nous aident à vous trouver vite.</p>
      <p>Sur l'autoroute, la police peut aussi envoyer elle-même un dépanneur agréé. Si c'est le cas, suivez ses instructions.</p>
    </div>
  </div>
</section>
<section class="section white">
  <div class="wrap">
    <div class="sec-head"><h2>Questions fréquentes</h2></div>
    <div class="faqs">
{faq_html}
    </div>
  </div>
</section>
</main>
<section class="cta-band">
  <div class="wrap">
    <div>
      <h2>En panne maintenant&nbsp;?</h2>
      <p>Appelez-nous. Vous recevez un prix avant le départ, et nous sommes chez vous en 30 minutes environ.</p>
    </div>
    <div class="btns">{tel_btn("Appeler le " + SHOW)}</div>
  </div>
</section>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot">
      <div>
        <a class="brand brand-foot" href="{URL}"><span class="brand-mark">F</span><span class="brand-txt">Fast<b>Dépannage</b></span></a>
        <p>Dépannage et remorquage de voitures et camionnettes.</p>
        <p class="foot-tel"><a href="tel:{TEL}">{ICON}{SHOW}</a></p>
      </div>
    </div>
    <div class="foot-bottom"><span>&copy; 2026 Fast Dépannage</span></div>
  </div>
</footer>
<a class="mcall" href="tel:{TEL}">{ICON}Appeler {SHOW}</a>
</body>
</html>
"""

import os
out = os.path.join(ROOT, "fr/appel-depannage/index.html")
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, "w", encoding="utf-8").write(html)
print("wrote", out, len(html))
