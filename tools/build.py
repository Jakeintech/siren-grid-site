#!/usr/bin/env python3
"""Builds the Siren Grid site into the repo root. No scripts, cookies, analytics or third-party requests on any page.

Every claim here is checked against the app repo. It names no price
until one is confirmed. Run: python3 tools/build.py
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://jakeintech.github.io/siren-grid-site/"
MAIL = "support@denvered.com"
DATE = "20 November 2026"
ISO = "2026-11-20"
TAG = "Lay the roads, place the stations and trace every ambulance, engine and patrol car to the call."
ALT_OG = "Siren Grid. Trace the route. A small toy-like city with a red route drawn from the hospital to a house."


def head(title, desc, path, extra=""):
    url = BASE + path
    t, d = html.escape(title), html.escape(desc)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="theme-color" content="#141A26">
<meta name="color-scheme" content="dark">
<meta name="apple-itunes-app" content="app-id=6837603218">
<link rel="canonical" href="{url}">
<link rel="icon" href="assets/img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Siren Grid">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}assets/img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{ALT_OG}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{BASE}assets/img/og.png">
<meta name="twitter:image:alt" content="{ALT_OG}">
<link rel="stylesheet" href="assets/site.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
  <a class="brand" href="./"><img src="assets/img/icon.png" alt="" width="36" height="36">Siren Grid</a>
  <nav aria-label="Main"><a href="support.html">Support</a><a href="press.html">Press</a></nav>
</div></header>
"""


FOOT = f"""<footer class="foot"><div class="wrap">
  <nav aria-label="Footer">
    <a href="./">Home</a><a href="support.html">Support</a><a href="press.html">Press kit</a>
    <a href="privacy-policy.html">Privacy Policy</a><a href="terms-of-service.html">Terms of Service</a>
    <a href="mailto:{MAIL}">Contact</a>
  </nav>
  <p>The video and screenshots are captures of the game. Siren Grid is set in a fictional city and is not emergency training or advice.</p>
  <p>&copy; 2026 Denvered. Apple, iPhone, iPad, Game Center, TestFlight and App Store are trademarks of Apple Inc., registered in the U.S. and other countries and regions.</p>
</div></footer>
</body>
</html>
"""

LD = {
    "@context": "https://schema.org", "@type": "VideoGame", "name": "Siren Grid",
    "description": "Siren Grid is a dispatch city builder for iPhone and iPad. Lay roads, choose where stations go, and trace ambulances, engines and patrol cars to calls in a growing fictional city.",
    "url": BASE, "image": BASE + "assets/img/og.png", "genre": ["Strategy", "Simulation"],
    "gamePlatform": ["iPhone", "iPad"], "operatingSystem": "iOS 18 or later", "applicationCategory": "GameApplication",
    "playMode": "SinglePlayer", "inLanguage": "en",
    "publisher": {"@type": "Organization", "name": "Denvered"}, "author": {"@type": "Organization", "name": "Denvered"},
}

FEATURES = [
    ("Three cities", "Harbourtown on the water, snowy Northvale, and Sunset Mesa, split by a canyon. Help 50 people in one run to open the second, 100 for the third."),
    ("Big calls", "A tower fire takes two engines and a patrol car at once. Fires spread if you leave them."),
    ("The Prankster", "A harmless troublemaker sets off false alarms and opens hydrants. Tap him to send a patrol car after him."),
    ("Sunday offers", "Pick one each week: more road, a new unit, a new station, a helipad, or standing orders."),
    ("Daily and Weekly", "One Daily city with one scored attempt. A Weekly city with a twist: No Bridges or Double Tiles Half Units change the rules, and every third week is the Night Shift, played in the dark."),
    ("Made for everyone", "VoiceOver labels, a list of open calls that sends the nearest unit, Reduce Motion, and day and night themes."),
]


def index():
    feats = "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in FEATURES)
    ld = f'<script type="application/ld+json">{json.dumps(LD)}</script>\n'
    return head("Siren Grid: a dispatch city builder for iPhone and iPad", TAG + " On the App Store.", "", ld) + f"""<main id="main">
<section class="hero"><div class="wrap">
  <div class="pitch">
    <p class="badge"><a href="https://apps.apple.com/app/id6837603218">Download on the App Store</a></p>
    <h1>Trace the route. Send help.</h1>
    <p class="lede">A small city is growing, and you run its emergency services. Lay the roads, choose where the stations go, and draw each crew to the call.</p>
    <p class="meta">iPhone and iPad &middot; No ads &middot; No in-app purchases &middot; No data collected</p>
  </div>
  <div class="phone">
    <video class="moving" autoplay muted loop playsinline preload="metadata" poster="assets/img/hero-poster.webp" width="540" height="1170" aria-label="A finger traces a red route from the hospital to a house, and an ambulance follows it through a small city.">
      <source src="assets/video/hero.mp4" type="video/mp4">
    </video>
    <img class="still" src="assets/img/hero-poster.webp" width="540" height="1170" alt="A red route traced from the hospital to a house in a small city.">
  </div>
</div></section>
<section class="stats" aria-label="At a glance"><div class="wrap"><dl>
  <div><dt>Cities</dt><dd>3</dd></div><div><dt>Achievements</dt><dd>10</dd></div>
  <div><dt>Leaderboards</dt><dd>5</dd></div><div><dt>Data collected</dt><dd>0</dd></div>
</dl></div></section>
<section class="how"><div class="wrap">
  <h2>How it plays</h2>
  <ol>
    <li><img src="assets/img/shots/04.webp" width="660" height="1434" loading="lazy" alt="Choosing where a new fire station goes on the map."><h3>Build</h3><p>Drag to lay road to the houses. New stations go where you put them, and they stay there.</p></li>
    <li><img src="assets/img/shots/01.webp" width="660" height="1434" loading="lazy" alt="A red route drawn from the hospital to a medical call."><h3>Trace</h3><p>When a call rings, drag from a station or a moving unit to the call, through the streets you pick.</p></li>
    <li><img src="assets/img/shots/02.webp" width="660" height="1434" loading="lazy" alt="Engines converging on a burning tower."><h3>Hold on</h3><p>The city keeps growing. A run ends when a building waits too long for help.</p></li>
  </ol>
</div></section>
<section class="features"><div class="wrap"><h2>What&rsquo;s inside</h2><ul>{feats}</ul></div></section>
<section class="close"><div class="wrap"><h2>Private by design</h2><p>No account, no ads, no tracking. Your progress stays on your device. Game Center is optional.</p><p><a class="btn" href="press.html">Press kit</a></p></div></section>
</main>
""" + FOOT


def page(title, desc, path, body):
    return head(title, desc, path) + f'<main id="main" class="doc"><div class="wrap narrow">{body}</div></main>\n' + FOOT


PRIVACY = f"""<h1>Privacy Policy</h1><p class="eff">Effective {DATE}</p>
<h2>1. The short version</h2><p>Siren Grid collects no data. It has no account, no ads, no analytics and no network code of its own. Your progress stays on your device.</p>
<h2>2. What the game stores</h2><dl class="facts">
<div><dt>Your progress</dt><dd>Best scores, unlocked cities, a saved run and your settings. <b>Stored on your device only.</b></dd></div>
<div><dt>Game Center, if you use it</dt><dd>Leaderboards and achievements. <b>Handled by Apple</b> under Apple's privacy policy. See section 3.</dd></div>
<div><dt>The result card</dt><dd>A picture made on your device after a run. <b>It goes only where you choose to send it.</b></dd></div>
<div><dt>Email you send us</dt><dd>If you write to us, we receive your email address and whatever you include. We use it only to reply, and you can ask us to delete it.</dd></div></dl>
<h2>3. Game Center</h2><p>Siren Grid uses Apple's Game Center for leaderboards and achievements. It is optional: the game plays the same without it.</p>
<p>Game Center is run by Apple. When you are signed in, scores and achievements are sent to Apple, and other players may see your Game Center name beside your score. Apple handles that information under its own <a href="https://www.apple.com/legal/privacy/">privacy policy</a>. We do not receive your Apple Account, your email address or your contacts. You control your Game Center profile in Settings &gt; Game Center on your device.</p>
<h2>4. TestFlight beta builds</h2><p>TestFlight is Apple's service. If a tester chooses to send feedback or a crash report through TestFlight, Apple passes it to us under Apple's own terms, and we use it only to fix the game.</p>
<h2>5. What we do not do</h2><ul><li>No accounts and no sign-in of our own.</li><li>No advertising, and no advertising identifier.</li><li>No in-app purchases.</li><li>No analytics, tracking or advertising software from us or from third parties.</li><li>No tracking of you across other companies' apps and websites.</li><li>No sale or sharing of personal information.</li></ul>
<h2>6. Keeping and deleting your data</h2><p>Your progress and settings stay on your device until you delete the game, which removes everything it stored. We hold no copy, so there is nothing for us to delete on our side. Scores posted to Game Center are held by Apple and managed through your Game Center account.</p>
<h2>7. Children's privacy</h2><p>Siren Grid is not directed at children in particular and collects no personal information from anyone, including children. Game Center is controlled by Apple and can be limited by a parent or guardian with Screen Time. If you believe a child has sent us personal information by email, write to <a href="mailto:{MAIL}">{MAIL}</a> and we will delete it.</p>
<h2>8. Your rights</h2><p>Depending on where you live, laws such as the GDPR and the CCPA give you rights to access, correct, delete or restrict the use of your personal data. Siren Grid keeps your data on your own device, so you can use these rights directly by deleting the game. If there is something we can help with, write to <a href="mailto:{MAIL}">{MAIL}</a>.</p>
<h2>9. This website</h2><p>This site is hosted by GitHub Pages. It sets no cookies and uses no analytics, tracking or third-party fonts. GitHub may keep standard server logs, such as IP addresses, under the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub Privacy Statement</a>.</p>
<h2>10. Changes</h2><p>If this policy changes, we will change the effective date at the top of this page. For a significant change we will also say so in the game.</p>
<h2>11. Contact</h2><p>Denvered<br><a href="mailto:{MAIL}">{MAIL}</a></p>"""

TERMS = f"""<h1>Terms of Service</h1><p class="eff">Effective {DATE}</p>
<h2>1. Agreement</h2><p>These terms cover your use of Siren Grid, a game for iPhone and iPad published by Denvered ("we", "us"). By downloading or playing Siren Grid you agree to them. If you do not agree, do not use the game.</p>
<h2>2. What Siren Grid is</h2><p>Siren Grid is a single-player strategy game set in a fictional city. You build roads, place stations and dispatch units to calls. It has Free, Daily and Weekly modes and no account of its own. It is entertainment. It is not emergency training or medical, safety or professional advice. In a real emergency, call your local emergency number.</p>
<h2>3. Purchase</h2><p>Siren Grid has no in-app purchases, no subscriptions and no ads. Any payment and refunds are handled by Apple under its own terms and policies. You can ask Apple for a refund at <a href="https://reportaproblem.apple.com/">reportaproblem.apple.com</a>.</p>
<h2>4. Licence</h2><p>We grant you a personal, non-exclusive, non-transferable, revocable licence to use Siren Grid on Apple devices you own or control, as allowed by the App Store's Usage Rules, including Family Sharing where it is available. You may not copy, modify, sell, lease or reverse engineer the game, except where the law allows it.</p>
<h2>5. Apple's standard licence</h2><p>Except where these terms expressly say otherwise, your use of Siren Grid is also governed by Apple's standard Licensed Application End User License Agreement (the "Apple EULA"). Where these terms and the Apple EULA conflict, the Apple EULA controls for the matters Apple requires it to govern.</p>
<h2>6. Beta builds</h2><p>We may offer test builds through Apple's TestFlight. They may be unfinished, may change or stop working, and may be withdrawn at any time. Progress made in a test build may not carry over. Apple's TestFlight terms also apply.</p>
<h2>7. Our content</h2><p>The game, its design, artwork, sound, text and code belong to us and are protected by law. Screenshots and videos you capture of your own play are yours to share. Press and creators are welcome to use the materials on the <a href="press.html">press page</a> to write about or show Siren Grid.</p>
<h2>8. Game Center and fair play</h2><p>Leaderboards and achievements use Apple's Game Center, and Apple's own terms apply to it. Please do not cheat, tamper with the game or exploit bugs to post scores that other players will see. We may ask Apple to remove scores posted that way.</p>
<h2>9. No warranty</h2><p>Siren Grid is provided "as is" and "as available", without warranties of any kind, express or implied, including merchantability, fitness for a particular purpose and non-infringement, to the extent the law allows. Your progress is stored on your device and can be lost if the device is lost or reset, or if the game is deleted.</p>
<h2>10. Limit of liability</h2><p>To the fullest extent the law allows, we are not liable for indirect, incidental, special, consequential or punitive damages, or for lost profits, data or goodwill, arising from your use of Siren Grid. Our total liability for any claim will not exceed what you paid for the game.</p>
<h2>11. Ending these terms</h2><p>You can stop at any time by deleting the game. We may end your licence if you seriously breach these terms. Sections 7, 9, 10 and 13 continue to apply afterwards.</p>
<h2>12. Changes</h2><p>We may update these terms. If we do, we will change the effective date at the top of this page and, for a significant change, say so in the game. Playing Siren Grid after a change means you accept the new terms.</p>
<h2>13. Governing law</h2><p>These terms are governed by the laws of the State of Colorado, United States, without regard to its conflict-of-law rules. Nothing in these terms takes away rights that consumer law gives you where you live, including any right to bring a claim in your local courts.</p>
<h2>14. Apple</h2><p>These terms are between you and us, not Apple. Apple is not responsible for Siren Grid or its content and has no obligation to provide maintenance or support for it; we are. If Siren Grid fails to conform to any applicable warranty, you may notify Apple and Apple will refund the purchase price; Apple has no other warranty obligation. We, not Apple, are responsible for any claims relating to Siren Grid, including product liability, legal or regulatory compliance and intellectual property claims. You confirm that you are not in a country subject to a U.S. Government embargo and are not on any U.S. Government list of prohibited or restricted parties. Apple and its subsidiaries are third-party beneficiaries of these terms and may enforce them against you.</p>
<h2>15. Contact</h2><p>Denvered<br><a href="mailto:{MAIL}">{MAIL}</a></p>"""

FAQ = [
    ("How do I send a unit to a call?", "Drag from a station or a moving unit to the call, through the streets you want it to take. Drag from a unit that is already on a job to give it its next call; it goes there when it is free."),
    ("How do I build road?", "Drag across the ground. Corners curve on their own. Swipe a house to turn its driveway. The Erase tool gives road back."),
    ("Why did my run end?", "A run ends when a building waits too long for help. Connect it by road and get the right unit there sooner next time."),
    ("How do I open the other cities?", "Help 50 people in a run to open Northvale, and 100 to open Sunset Mesa."),
    ("What are Daily and Weekly?", "Daily is one city for the day with one scored attempt, then practice runs. Weekly is one city for the week with a twist: No Bridges, Double Tiles Half Units, or the Night Shift, played in the dark. Both are on the Choose a city screen."),
    ("How do I catch the Prankster?", "Tap him to send the nearest free patrol car. Once caught, he spends a while in jail."),
    ("Can I play with VoiceOver?", "Yes. With VoiceOver on, an Open calls button lists every call with Send nearest, so no tracing is needed."),
    ("Do I need Game Center?", "No. It adds leaderboards and achievements, and the game plays the same without it."),
    ("Does the game collect my data?", 'No. See the <a href="privacy-policy.html">Privacy Policy</a>.'),
    ("How do I get a refund?", 'Apple handles purchases and refunds at <a href="https://reportaproblem.apple.com/">reportaproblem.apple.com</a>.'),
]
SUPPORT = "<h1>Support</h1><p class=\"lede\">Stuck? Most answers are here. If not, write to <a href=\"mailto:" + MAIL + "\">" + MAIL + "</a>.</p>" + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)

PRESS = f"""<h1>Press kit</h1><p class="lede">Siren Grid is a dispatch city builder for iPhone and iPad from Denvered. You lay the roads, choose where the stations go, and trace each crew to the call while a small fictional city grows around you.</p>
<h2>Fact sheet</h2><dl class="facts">
<div><dt>Developer</dt><dd>Denvered</dd></div><div><dt>Platforms</dt><dd>iPhone and iPad, iOS 18 or later</dd></div>
<div><dt>Release</dt><dd>November 21, 2026, <a href="https://apps.apple.com/app/id6837603218">App Store</a></dd></div><div><dt>Genre</dt><dd>Strategy, simulation</dd></div>
<div><dt>Modes</dt><dd>Free, Daily, Weekly</dd></div><div><dt>Content</dt><dd>3 cities, 10 achievements, 5 leaderboards</dd></div>
<div><dt>Business model</dt><dd>No ads, no in-app purchases</dd></div><div><dt>Privacy</dt><dd>No data collected</dd></div></dl>
<h2>Screenshots</h2><div class="gallery">{"".join(f'<a href="assets/img/shots/{i:02d}.webp"><img src="assets/img/shots/{i:02d}.webp" width="660" height="1434" loading="lazy" alt="Siren Grid screenshot {i}"></a>' for i in range(1, 7))}</div>
<h2>Downloads</h2><ul><li><a href="assets/img/icon.png">App icon (PNG)</a></li><li><a href="assets/img/og.png">Share image, 1200&times;630 (PNG)</a></li><li><a href="assets/video/hero.mp4">Gameplay clip (MP4, no sound)</a></li></ul>
<h2>Contact</h2><p><a href="mailto:{MAIL}">{MAIL}</a></p>"""

NOTFOUND = '<h1>Wrong turn</h1><p class="lede">This street doesn&rsquo;t connect to anything.</p><p><a class="btn" href="./">Back to the city</a></p>'

PAGES = {
    "index.html": index(),
    "privacy-policy.html": page("Privacy Policy | Siren Grid", "Siren Grid collects no data. No account, no ads, no tracking.", "privacy-policy.html", PRIVACY),
    "terms-of-service.html": page("Terms of Service | Siren Grid", "The terms for using Siren Grid.", "terms-of-service.html", TERMS),
    "support.html": page("Support | Siren Grid", "Answers about playing Siren Grid, and how to reach us.", "support.html", SUPPORT),
    "press.html": page("Press kit | Siren Grid", "Fact sheet, screenshots and downloads for Siren Grid.", "press.html", PRESS),
}
for name, text in PAGES.items():
    open(os.path.join(ROOT, name), "w").write(text)
# 404 is served from any path, so its links must be absolute.
nf = page("Page not found | Siren Grid", "This page doesn't exist.", "404.html", NOTFOUND)
for a in ('href="assets/', 'src="assets/', 'href="./"', 'href="support.html"', 'href="press.html"', 'href="privacy-policy.html"', 'href="terms-of-service.html"'):
    attr, val = a.split('="')
    nf = nf.replace(a, f'{attr}="/siren-grid-site/' + val.replace("./", ""))
open(os.path.join(ROOT, "404.html"), "w").write(nf)
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
urls = "".join(f"  <url><loc>{BASE}{'' if p == 'index.html' else p}</loc><lastmod>{ISO}</lastmod></url>\n" for p in PAGES)
open(os.path.join(ROOT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
open(os.path.join(ROOT, ".nojekyll"), "w").close()
