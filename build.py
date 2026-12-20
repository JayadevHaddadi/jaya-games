"""Builds index.html from the GAMES list below. Run: python3 build.py (then commit and push; Pages rebuilds in a minute).
Statuses: keep them true. 'alpha' = playable on BGA by invited testers; 'dev' = being built for BGA.
"""
from html import escape
from pathlib import Path

BGG = 'https://boardgamegeek.com/boardgame/'
RULES = 'https://en.doc.boardgamearena.com/Gamehelp'
TGC = 'https://www.thegamecrafter.com/games/riverbend'   # live once the listing is published
TGC_LIVE = False

GAMES = [
    dict(slug='riverbend', name='Riverbend', players='2-4', time='15 min', bgg=483601, rules=True, page='games/riverbend.html',
         status='alpha', physical=True, pnp=True,
         blurb='Dig canals from the springs and build your three mills where the water is strongest. Every split shares the '
               'flow, so each canal you dig can feed or starve a rival mill.'),
    dict(slug='powerlines', name='Powerlines', players='2-5', time='30 min', bgg=483935, rules=True, status='alpha',
         blurb='Build power plants, buy fuel from a shifting market and lay transmission lines to deliver electricity to '
               'growing cities. The richest network wins.'),
    dict(slug='bannerlords', name='Banner Lords', players='2-5', time='30 min', bgg=483936, rules=True, status='alpha',
         blurb='Recruit units from a sliding market and claim the kingdoms of a circular frontier. Open information, '
               'tense timing, a quick game of medieval rivalry.'),
    dict(slug='littlecommanders', name='Little Commanders', players='2-6', time='30 min', bgg=483937, rules=True, status='dev',
         blurb='Expand across a freshly built hex map, mine Iron and Crystal, build Bots and Mechs and complete missions. '
               'The first commander to 5 points wins.'),
    dict(slug='highwater', name='High Water', players='3-6', time='35 min', bgg=485405, rules=True, status='dev',
         blurb='Deckhands on a fishing trawler in a storm. Program three cards in secret, then the wave strikes between '
               'your moves. Catch fish and pearls before the boat docks.'),
    dict(slug='tideline', name='Tideline', players='2-4', time='15 min', bgg=485462, rules=True, status='dev',
         blurb='A calm card game of shifting tides. Cards carry no numbers: each suit is worth what the Tide Chart shows, '
               'and timing when the shared pools close is everything.'),
    dict(slug='relay', name='Relay', players='2-4', time='30 min', status='dev',
         blurb='Everyone picks a slot at the same time on shared production lines. Fill stages for steady pay, or claim a '
               'Market stall and hope your rivals finish the line for you.'),
    dict(slug='fourpaths', name='Four Paths', players='2', time='25 min', status='dev',
         blurb='A quiet two-player card game across the four yogas. Grow four columns of cards, or commit to one path and '
               'reach Realisation for an instant win.'),
    dict(slug='mauna', name='Mauna', players='2-5', time='25 min', status='dev',
         blurb='A shedding game about silence. Each play must be quieter than the last, and whoever has the last word '
               'takes a distraction. Lowest noise wins.'),
]

STATUS = {'alpha': 'Alpha testing on Board Game Arena', 'dev': 'In development for Board Game Arena'}


def card(g):
    links = []
    if g.get('page'):
        links.append(f'<a href="{g["page"]}">Game page</a>')
    if g.get('rules'):
        links.append(f'<a href="{RULES}{g["slug"]}">Rules</a>')
    if g.get('bgg'):
        links.append(f'<a href="{BGG}{g["bgg"]}">BoardGameGeek</a>')
    if g.get('pnp'):
        links.append(f'<a href="{g["page"]}#print">Free print-and-play</a>')
    badges = [f'<span class="badge">{g["players"]} players</span>', f'<span class="badge">{g["time"]}</span>',
              f'<span class="badge">{STATUS[g["status"]]}</span>']
    if g.get('physical'):
        badges.append('<span class="badge">Physical copies from Jaya Games</span>')
    title = f'<a href="{g["page"]}">{escape(g["name"])}</a>' if g.get('page') else escape(g['name'])
    return (f'<article class="card"><img src="img/{g["slug"]}-banner.webp" alt="{escape(g["name"])} artwork" width="1200" '
            f'height="346" loading="lazy"><div class="body"><h3>{title}</h3><p>{escape(g["blurb"])}</p>'
            f'<div class="badges">{"".join(badges)}</div><p class="links">{" · ".join(links)}</p></div></article>')


tgc = (f'print on demand through <a href="{TGC}">The Game Crafter</a>' if TGC_LIVE else
       '<a href="https://github.com/JayadevHaddadi/jaya-games/issues">get in touch</a> and we will find a way to ship to you')
html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="style.css">
<title>Jaya Games</title>
<meta name="description" content="Jaya Games publishes Jayadev Haddadi's board games: Riverbend, Powerlines, Banner Lords, Little Commanders, High Water, Tideline, Relay, Four Paths and Mauna.">
<meta property="og:type" content="website"><meta property="og:title" content="Jaya Games"><meta property="og:description" content="Small, thoughtful strategy games by Jayadev Haddadi."><meta property="og:image" content="https://jayadevhaddadi.github.io/jaya-games/img/riverbend-banner.webp"><meta property="og:url" content="https://jayadevhaddadi.github.io/jaya-games/">
</head><body>
<header class="site"><div class="wrap"><a class="logo" href="index.html" aria-label="Jaya Games home"><img src="img/logo.png" alt="Jaya Games"></a><nav aria-label="Main"><a href="index.html#games">Games</a><a href="index.html#buy">Buy</a><a href="games/riverbend.html">Riverbend</a><a href="index.html#about">About</a></nav></div></header>
<main class="wrap">
<section class="hero"><h1>Jaya Games</h1><p class="lead">Small, thoughtful strategy games by Jayadev Haddadi: quick to learn, rich to replay. Play them online on Board Game Arena, print them at home, or get a physical copy.</p></section>
<section aria-labelledby="games"><h2 id="games">Our games</h2>
<p>Some of our games are already in alpha testing on Board Game Arena; the others are being built for it now.</p>
<div class="cards">{"".join(card(g) for g in GAMES)}</div></section>
<section id="buy"><h2>Buy a physical copy</h2>
<ul><li><strong>India:</strong> we make and sell the games ourselves. <a href="https://github.com/JayadevHaddadi/jaya-games/issues">Get in touch</a> to order.</li>
<li><strong>Rest of the world:</strong> {tgc}.</li></ul>
<p>Riverbend is available first. Its print-and-play files are free on the <a href="games/riverbend.html#print">Riverbend page</a>.</p></section>
<section id="about"><h2>About</h2><p>Jaya Games publishes the board games designed by Jayadev Haddadi. Each game is meant to be simple to learn and rich to play. Jayadev also adapts games for Board Game Arena.</p>
<h2>Contact</h2><p>Follow progress, report issues or get in touch through <a href="https://github.com/JayadevHaddadi/jaya-games">our GitHub page</a>.</p></section>
</main>
<footer><div class="wrap">&copy; 2026 Jaya Games. Games designed by <a href="https://boardgamegeek.com/boardgamedesigner/178674/jayadev-haddadi">Jayadev Haddadi</a>. <a href="https://boardgamegeek.com/boardgamepublisher/64932/jaya-games">Jaya Games on BoardGameGeek</a> · <a href="https://github.com/JayadevHaddadi/jaya-games">GitHub</a></div></footer></body></html>
'''
Path(__file__).with_name('index.html').write_text(html)
print('index.html:', len(GAMES), 'games')
