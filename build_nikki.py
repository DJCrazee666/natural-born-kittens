#!/usr/bin/env python3
"""Nikki's pass: real Kitten Files from Larry's original site, art included, clearly credited."""
import pathlib
ROOT = pathlib.Path(__file__).parent

NAV = """<div class="topline">An independent fan-made tribute concept · Not an official Larry Bundy Jr. website</div>
<header class="header"><div class="wrap nav">
<a class="brand" href="index.html"><span class="brand-mark">NBK</span><span>NATURAL BORN<br>KITTENS!</span></a>
<nav class="navlinks">
<a href="index.html">Home</a><a href="comics.html">Comics</a><a class="active" href="characters.html">Characters</a><a href="gallery.html">Gallery</a><a href="world.html">The World</a><a href="extras.html">Extras</a><a href="about.html">About</a>
<a class="nav-cta" href="reader.html?issue=demo-1">Read comics ↗</a></nav></div></header>"""

FOOTER = """<footer class="footer"><div class="wrap">
<div class="footer-top"><div><h2>NATURAL BORN KITTENS!</h2>
<p>An independent fan-made website concept celebrating Larry Bundy Jr.'s comic. Character artwork and biographies shown here are Larry's originals from naturalbornkittens.com, reproduced for this private prototype pending his approval; the site is not official or endorsed.</p></div>
<div class="footer-links"><a href="index.html">Home</a><a href="comics.html">Comic archive</a><a href="reader.html?issue=demo-1">Reader</a><a href="characters.html">Characters</a><a href="gallery.html">Gallery</a><a href="world.html">The world</a><a href="extras.html">Extras</a><a href="about.html">About</a><a href="shop.html">Shop concept</a><a href="updates.html">Updates</a></div></div>
<div class="copyright"><span>Fan concept · Built with admiration · All original series rights remain with their respective owner.</span><span>© Natural Born Kittens fan project</span></div>
</div></footer>"""

def page(title, hero_h1, hero_sub, body, active_characters=True):
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#171318">
<meta name="description" content="An independent fan-made Natural Born Kittens website concept.">
<title>{title} · Natural Born Kittens</title>
<link rel="stylesheet" href="styles.css"></head><body>
{NAV}
<section class="page-hero"><div class="wrap">
<div class="crumb"><a href="index.html">Home</a> / <a href="characters.html">Kitten Files</a></div>
<h1>{hero_h1}</h1><p>{hero_sub}</p></div></section>
<main class="page-content"><div class="wrap">
{body}
</div></main>
{FOOTER}
</body></html>
"""

CHARACTERS = [
 dict(slug="kari", name="Kari", role="Cat Goddess of Utter Ultimate Destruction", img="assets/nbk-kari_02.jpg",
      tag="Kitten File 01 · The Leader (self-appointed)",
      bio=["Kari is the Personification of Evil. She believes herself to be a Cat Goddess of Utter Ultimate Destruction.",
           "This kitten is devious and cunning, highly trained in sabotage and all forms of insurrection. She is looked upon as the unofficial 'leader' of the cat pack. This is more based upon her absolute screaming insistence that she is the leader rather than any firm evidence that the other kittens believe in this assertion."]),
 dict(slug="skarae", name="Skarae", role="Natural disaster, with sarcasm", img="assets/nbk-skarae_02.jpg",
      tag="Kitten File 02 · Spell Happy",
      bio=["Skarae has the ability to cause huge natural phenomena and large scale disaster. This is nothing compared to her devastating sarcasm which can lay an enemy low quicker than any avalanche or tornado.",
           "Deeply violent and rather 'spell happy' she will take any opportunity to wreak havoc on the Earth. Because of this, an uneasy alliance exists between her and Kitten Kari which is sometimes resolved by the other kittens acting as peacemakers but more often decided by what has been described as 'an almighty bitch fest'."]),
 dict(slug="kyoko", name="Kyoko", role="Dreamer. Romantic. Menace to her own side.", img="assets/nbk-kyoko_02.jpg",
      tag="Kitten File 03 · Power of the Crystals",
      bio=["Kitten Kyoko is in some ways the most dangerous of all the Kittens. Fortunately for us, her principal danger seems to be in potentially damaging the other Kittens. Kyoko is a dreamer, a romantic, believing strongly in all 'new age' theories as well having a profound belief in Ancient Egyptian theology. She compromises her powers as she always prefers to rely on the rather dubious 'Power of the Crystals' rather than using her enormous powers."]),
 dict(slug="yuu", name="Yuu", role="Just lovely. Really lovely.", img="assets/nbk-yuu_02.jpg",
      tag="Kitten File 04 · Goddess of Plague (reluctant)",
      bio=["Intelligence about Yuu is sketchy compared to other kittens. People who come into contact with her report time and time again that she's 'just lovely'. When pressed for further information or reports, they again affirm that 'she's just lovely, really lovely' or become vague and mumble about her being 'an absolute darling'. It is suspected that Yuu has fooled everyone by rather cleverly creating a persona of having little or no brain power and little or no sense of virtually anything. Either that or she's just a complete dimwit.",
           "Kitten Yuu herself has been on the record as stating that she regards her role as Goddess of Plague as 'silly' and much prefers to design clothes for herself.",
           "While appearing to be the least deadly of all the kittens, she is in fact often the most useful of them all. (even if she has no awareness of this)"]),
]

SUPPORT = [
 dict(slug="albino", name="The Albino", role="Reluctantly tolerated ex-government agent", img="assets/nbk-albino_02.jpg",
      tag="Persons of Interest · HMS Warrior, Northwood",
      bio=["Precise origin unknown, but 100% human.",
           "Status: Reluctantly tolerated Ex-Government Agent.",
           "Current Location: HMS Warrior, Northwood. (note - although bearing the title 'HMS,' as the site is administered by the Royal Navy, Warrior is a land based site, also headquarters of British NATO.)"]),
 dict(slug="digby", name="Nanuuk Digby", role="Half Yorkshire terrier, or insane fantasist", img="assets/nbk-digby_02.jpg",
      tag="Persons of Interest · Wears a collar for kicks",
      bio=["Some reports suggest Digby is a half human/half Yorkshire terrier force created in ancient times to prevent the kittens gaining control of the earth. Other intelligence experts dismiss this as fanciful nonsense and claim that Nanuuk Digby is an insane fantasist 'who wears a collar for kicks'.",
           "Whatever the truth, Nanuuk Digby often seems to ally himself with The Albino in his work against the kittens.",
           "Digby seems more practical than The Albino and often angers him by pointing out shortcomings in the Albino's various anti-kitten schemes. Conversely, The Albino exhibits signs of dependency upon Nanuuk Digby, possibly for the practical help he can offer."]),
 dict(slug="dixon", name="Sergeant Dixon", role="Northwood Police. Local history enthusiast.", img="assets/nbk-dixon_02.jpg",
      tag="Persons of Interest · Northwood Police Station",
      bio=["Marital Status: Married. Born: Northwood. Lives: Northwood.",
           "Hobbies: Vice-President, Northwood Local History Society.",
           "Career History: Constable, Northwood Police Station, then promoted to Sergeant, Northwood Police Station."]),
]

def char_page(c, prev_c, next_c):
    paras = "\n".join(f'<p class="section-intro">{p}</p>' for p in c["bio"])
    body = f"""<div class="split">
<div class="feature-art" style="background:#e34c38;padding:0;overflow:hidden"><img src="{c['img']}" alt="{c['name']} — original artwork by Larry Bundy Jr." style="width:100%;height:100%;object-fit:cover;display:block"></div>
<div><div class="kicker">{c['tag']}</div>
<h2 class="page-title">{c['name']}</h2>
<p class="section-intro"><strong>{c['role']}</strong></p>
{paras}
<div class="notice">Artwork and biography are Larry Bundy Jr.'s originals from naturalbornkittens.com, shown in this private fan-made prototype pending his approval. All rights remain with the creator.</div>
<a class="btn" href="characters.html">← All Kitten Files</a>
<a class="btn dark" href="{next_c['slug']}.html">Next file: {next_c['name']} →</a>
</div></div>"""
    return page(c["name"], c["name"], c["role"], body)

ALL = CHARACTERS + SUPPORT
for i, c in enumerate(ALL):
    (ROOT / f"{c['slug']}.html").write_text(char_page(c, ALL[i-1], ALL[(i+1) % len(ALL)]))

def card(c):
    return f"""<a class="card" href="{c['slug']}.html"><div class="art" style="padding:0"><img src="{c['img']}" alt="{c['name']} — original artwork by Larry Bundy Jr." style="width:100%;height:100%;object-fit:cover;display:block"></div>
<div class="card-body"><span class="tag">{c['tag']}</span><h3>{c['name']}</h3><p>{c['role']}</p><p><strong>Open Kitten File →</strong></p></div></a>"""

chars_body = f"""<div class="section-head"><div><div class="kicker">The cast</div><h2>Meet the Kittens.</h2></div>
<p class="section-intro">Four Egyptian kitten spirits, one suburban house in Northwood, and a long-term plan for world domination. Files below use Larry's original artwork and biographies from naturalbornkittens.com.</p></div>
<div class="grid two">{''.join(card(c) for c in CHARACTERS)}</div>
<div class="section-head" style="margin-top:48px"><div><div class="kicker">Persons of interest</div><h2>The opposition.</h2></div>
<p class="section-intro">The humans (and one possible half-terrier) standing between the Kittens and total control of the Earth.</p></div>
<div class="grid">{''.join(card(c) for c in SUPPORT)}</div>
<div class="notice">Character artwork and biographies are Larry Bundy Jr.'s originals, reproduced here for this private fan-made prototype pending his approval. No ownership or endorsement is claimed.</div>"""
(ROOT / "characters.html").write_text(page("Kitten Files", "The Kitten Files", "Kari, Skarae, Kyoko and Yuu are the Natural Born Kittens", chars_body))

# Remove Cayde's merged/invented placeholder files (kept in git history)
for old in ["character-03.html", "character-04.html"]:
    p = ROOT / old
    if p.exists(): p.unlink()

print("Built:", ", ".join(c["slug"] + ".html" for c in ALL), "+ characters.html")

# --- Pass 2: world/case files, gallery, trivia, updates, index/comics/about fixes ---
def simple_page(title, h1, sub, body, crumb="Home"):
    html = page(title, h1, sub, body)
    html = html.replace('<a href="characters.html">Kitten Files</a>', crumb)
    html = html.replace('<a class="active" href="characters.html">', '<a href="characters.html">')
    return html

world_body = """<div class="split"><div class="feature-art" style="padding:0;overflow:hidden"><img src="assets/nbk-home_03.jpg" alt="The Kittens on a scooter — original artwork by Larry Bundy Jr." style="width:100%;height:100%;object-fit:cover;display:block"></div>
<div><div class="kicker">Series setting</div><h2 class="page-title">Northwood. Sacred, mystical Northwood.</h2>
<p class="section-intro">Four Egyptian kitten spirits, a suburban council house, and a plan to take over the world — as soon as they get their powers sorted. The case files below are Larry's originals from naturalbornkittens.com.</p>
<a class="btn" href="characters.html">Meet the Kittens →</a></div></div>
<div class="section-head" style="margin-top:48px"><div><div class="kicker">Case File 01</div><h2>The Eye of Horus.</h2></div></div>
<p class="section-intro"><em>The Eye of Horus</em>, a mystical glass orb, was excavated from an Egyptian tomb by renowned archaeologist Howard Carter in 1922. Taken to the British Museum it lay dormant until broken in an idiotic accident. Unseen by anyone, the four Egyptian Kitten spirits within escaped.</p>
<p class="section-intro">The kittens, seeking a place to settle, allowed themselves to be guided by Yuu who said: "If you take an alignment from the Pole Star on Midsummer's Day through the Pyramids, and another through Stonehenge, those lines will cross at one of the most sacred and mystical places on Earth. A place called... Northwood."</p>
<p class="section-intro">They settled into a suburban house (which they paid for with Egyptian gold), and made some attempts to integrate with the local community.</p>
<div class="section-head" style="margin-top:48px"><div><div class="kicker">Case File 02</div><h2>The internet incident.</h2></div></div>
<p class="section-intro">The Kittens placed semi nude pictures of each other on the Internet for money, not realising that the backgrounds of these same pictures gave The Albino the proof he needs that they are inherently evil creatures. A race developed between the two factions; the Kittens trying to destroy the evidence before The Albino can fully download them.</p>
<p class="section-intro">As a result half of the kittens' school was destroyed and the Albino committed fifty crack troops in a futile effort to destroy the Kittens forever. It is unclear what the long term implications to local and National Security will be.</p>
<div class="notice">Case files and artwork are Larry Bundy Jr.'s originals from naturalbornkittens.com, shown in this private fan-made prototype pending his approval.</div>"""
(ROOT/"world.html").write_text(simple_page("The World","The World","Egyptian goddesses. Suburban Northwood. World domination pending.",world_body))

gallery_items = [("kari","Kari"),("skarae","Skarae"),("kyoko","Kyoko"),("yuu","Yuu"),("albino","The Albino"),("digby","Nanuuk Digby"),("dixon","Sergeant Dixon")]
tiles = "".join(f"""<a class="gallery-tile" href="{s}.html"><div class="art" style="padding:0"><img src="assets/nbk-{s}_02.jpg" alt="{n} — original artwork by Larry Bundy Jr." style="width:100%;height:100%;object-fit:cover;display:block"></div><div class="card-body"><h3>{n}</h3><p>Original character artwork by Larry Bundy Jr. Open the Kitten File →</p></div></a>""" for s,n in gallery_items)
tiles += """<a class="gallery-tile" href="world.html"><div class="art" style="padding:0"><img src="assets/nbk-home_03.jpg" alt="The Kittens on a scooter — original artwork by Larry Bundy Jr." style="width:100%;height:100%;object-fit:cover;display:block"></div><div class="card-body"><h3>The Kittens, mobile</h3><p>Original artwork by Larry Bundy Jr. Read the case files →</p></div></a>"""
gallery_body = f"""<div class="section-head"><div><div class="kicker">Visual collection</div><h2>Bits, pieces &amp; pictures.</h2></div>
<p class="section-intro">Larry's original character artwork from naturalbornkittens.com, gathered in one place. More covers, sketches and promotional art can join them with his approval.</p></div>
<div class="gallery-grid">{tiles}</div>
<div class="notice">All artwork shown is Larry Bundy Jr.'s original work, reproduced for this private fan-made prototype pending his approval. All rights remain with the creator.</div>"""
(ROOT/"gallery.html").write_text(simple_page("Gallery","The Gallery","Covers, character art and extras.",gallery_body))

trivia_body = """<div class="section-head"><div><div class="kicker">Extras</div><h2>Trivia &amp; curiosities.</h2></div>
<p class="section-intro">Verified details from Larry's original site and series history.</p></div>
<div class="grid two">
<div class="card"><div class="card-body"><span class="tag">Origins</span><h3>Northwood, by sacred geometry</h3><p>The Kittens settled in Northwood because Yuu aligned the Pole Star, the Pyramids and Stonehenge — and the lines crossed there. They paid for the house with Egyptian gold.</p></div></div>
<div class="card"><div class="card-body"><span class="tag">The house</span><h3>HMS Warrior is land-based</h3><p>The Albino is stationed at HMS Warrior, Northwood — administered by the Royal Navy and headquarters of British NATO, despite having no sea to speak of.</p></div></div>
<div class="card"><div class="card-body"><span class="tag">Leadership</span><h3>Leader by screaming insistence</h3><p>Kari leads the cat pack based on her absolute screaming insistence that she is the leader, rather than any firm evidence the others agree.</p></div></div>
<div class="card"><div class="card-body"><span class="tag">Yuu</span><h3>Goddess of Plague (reluctant)</h3><p>Yuu regards her role as Goddess of Plague as 'silly' and much prefers to design clothes for herself.</p></div></div>
<div class="card"><div class="card-body"><span class="tag">History</span><h3>Since 2002</h3><p>The original Natural Born Kittens website dates to 2002, under Absolutely Productions LTD — built in the Flash era, which is why this rebuild exists.</p></div></div>
<div class="card"><div class="card-body"><span class="tag">Digby</span><h3>Half terrier?</h3><p>Intelligence is divided on whether Nanuuk Digby is an ancient half-Yorkshire-terrier guardian or an insane fantasist who wears a collar for kicks.</p></div></div>
</div>
<a class="btn" href="extras.html">← Back to extras</a>"""
(ROOT/"trivia.html").write_text(simple_page("Trivia & curiosities","Trivia & curiosities","Verified facts, references and fun details.",trivia_body))

updates_body = """<div class="section-head"><div><div class="kicker">News from the Kitten Files</div><h2>The latest.</h2></div></div>
<div class="grid two">
<div class="card"><div class="card-body"><span class="tag">Prototype update</span><h3>The Kittens move in</h3><p>The Kitten Files now carry Larry's original character artwork and biographies — Kari, Skarae, Kyoko and Yuu as four separate files, plus The Albino, Digby and Sergeant Dixon. Case Files 01 and 02 have joined The World page, and the gallery shows the real art.</p><p><strong>Status:</strong> Private prototype for creator review. All original material pending Larry's approval.</p></div></div>
<div class="card"><div class="card-body"><span class="tag">Prototype update</span><h3>The multi-page concept</h3><p>This prototype expands the old Flash-era site into separate destinations for the comic archive, reader, Kitten Files, gallery, world guide and extras — readable on phones, no plugins required.</p><p><strong>Status:</strong> Demonstration build. Content and visual identity remain subject to creator approval.</p></div></div>
</div>
<div class="notice">No mailing list or update subscription is active in this prototype. Do not enter personal information.</div>
<a class="btn" href="index.html">Back home →</a>"""
(ROOT/"updates.html").write_text(simple_page("News & Updates","A place for the latest.","Announcements and project updates.",updates_body))

# Index fixes: remove invented elemental claims, real stats, hero art swap where placeholder svg used
idx = (ROOT/"index.html").read_text()
idx = idx.replace("elemental chaos", "Egyptian-goddess chaos")
idx = idx.replace("<strong>4</strong>Elemental files in concept", "<strong>4</strong>Kitten Files, plus the opposition")
idx = idx.replace("Series roots · confirm with creator", "Series roots · Absolutely Productions")
idx = idx.replace('src="assets/kitten.svg"', 'src="assets/nbk-home_03.jpg"')
idx = idx.replace("Temporary placeholder illustration", "The Kittens — original artwork by Larry Bundy Jr.")
(ROOT/"index.html").write_text(idx)

comics = (ROOT/"comics.html").read_text().replace("Elemental Trouble", "Northwood Trouble")
(ROOT/"comics.html").write_text(comics)

about = (ROOT/"about.html").read_text()
about = about.replace("The current build uses placeholder artwork, sample reader pages and provisional character-file structure. The aim is to make the framework easy to explore and, if the creator wishes, easy to adapt using approved original material.",
 "The current build pairs sample reader pages with Larry's original character artwork, biographies and case files from naturalbornkittens.com, clearly credited and pending his approval. The aim is to show the real series in a modern, browsable home — and, if the creator wishes, to become its official one.")
about = about.replace('src="assets/kitten.svg"', 'src="assets/nbk-home_03.jpg"')
(ROOT/"about.html").write_text(about)

# Artwork placeholder pages -> point at real gallery files
for old in ["artwork-1.html","artwork-2.html","artwork-3.html","artwork-4.html"]:
    p = ROOT/old
    if p.exists(): p.unlink()

print("Pass 2 done: world, gallery, trivia, updates, index/comics/about fixes")
