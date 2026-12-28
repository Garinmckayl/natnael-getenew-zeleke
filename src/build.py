"""Run python3 -B src/build.py to regenerate the static site for both hosts."""

import json
from html import escape as esc
from pathlib import Path
import content as c

root = Path(__file__).resolve().parents[1]
base = "https://natnael.arcumet.com/"
name = "Natnael Getenew Zeleke"
photo = "natnael-getenew-zeleke.jpg"
player = (root / "src/player.html").read_text()
pages = {
    "": (
        "Home",
        f"{name} | Ethiopian AI founder & engineer",
        "Natnael Getenew Zeleke is the Ethiopian co-founder and CEO of Ivy, founder of Arcumet, co-founder and CTO of HomeStand AI, and creator of Anima and Title AI.",
    ),
    "work/": (
        "Work",
        f"AI companies & open-source projects | {name}",
        "Explore Natnael Getenew Zeleke’s work on Ivy, Anima, Title AI, HomeStand AI and Arcumet, with engineering articles, live demos and open-source code.",
    ),
    "awards/": (
        "Awards",
        f"Awards, grants & speaking | {name}",
        "Natnael Getenew Zeleke’s AWS 10,000 AIdeas Innovation Award, Amazon Nova UI Automation win, technical talks, grants and hackathon judging.",
    ),
    "press/": (
        "Press",
        f"{name} on BBC World Service & DW Amharic",
        "Listen to Natnael Getenew Zeleke on BBC World Service’s Tech Life and explore interviews about Ivy, HomeStand AI and entrepreneurship in Ethiopia.",
    ),
}


def links(items):
    return " ".join(
        f'<a href="{esc(url)}">{esc(label)} <span aria-hidden="true">↗</span></a>'
        for label, url in items.items()
    )


def rows(records):
    return "".join(
        f"""<article class="row"><small>{esc(date)}</small>
      <h3>{esc(title)}</h3><div><p>{esc(text)}</p>
      <div class="links">{links(sources)}</div></div></article>"""
        for date, title, text, sources in records
    )


def broadcast(prefix):
    return f"""<section class="radio" id="interview">
    <div><small>BBC World Service &nbsp; / &nbsp; 12 May 2026</small>
    <h2>My interview on <em>Tech Life</em></h2>
    <p>Chris Vallance introduced me, Natnael Getenew Zeleke, in <a href="{c.bbc}">The AI pothole hunter</a>.
    The title comes from the opening story. In the final segment, I talk about learning C++ on paper and building
    <a href="{prefix}work/#ivy">Ivy</a> for students who can’t rely on the internet.</p></div>
    <div>{player}</div></section>"""


def heading(label, title, intro):
    return f'<section class="heading"><small>{name} / {label}</small><h1>{title}</h1><p>{intro}</p></section>'


def homepage():
    highlights = "".join(
        f"""<a class="card" href="work/#{slug}">
      <small>0{i} / {esc(role)}</small><h3>{esc(title)} ↗</h3><p>{line}</p></a>"""
        for i, ((slug, title, role, *_), line) in enumerate(
            zip(
                c.work,
                [
                    "An offline tutor for budget Android phones. Winner of an AWS 10,000 AIdeas Innovation Award.",
                    "Open-source tools for interactive scientific figures. More than 20,000 installs.",
                    "Property research across 110+ US counties. Winner of Amazon Nova’s UI Automation category.",
                ],
            ),
            1,
        )
    )
    return f"""<section class="hero"><div><small>Founder &amp; AI engineer &nbsp; / &nbsp; Ethiopia</small>
      <h1>Natnael<br>Getenew <em>Zeleke</em></h1>
      <p>I started writing C++ on paper at 14. Today I’m co-founder and CEO of <a href="work/#ivy">Ivy</a>,
      where we put an AI tutor on phones that don’t need to be online.</p>
      <p>I founded <a href="work/#arcumet">Arcumet</a>, co-founded <a href="work/#homestand">HomeStand AI</a> as CTO,
      and created Anima and Title AI.</p>
      <div class="actions"><a class="button" href="work/">Explore my work ↓</a>
      <a href="#interview">▶ BBC interview</a></div></div>
      <figure><img src="{photo}" width="766" height="1024" fetchpriority="high" alt="{name} in Helsinki">
      <figcaption>Helsinki, Finland <span>Nov 2026</span></figcaption></figure></section>
      <section><div class="bar"><h2>Selected work</h2><a href="work/">All projects →</a></div>
      <div class="cards">{highlights}</div></section>
      {broadcast("")}
      <section><div class="bar"><h2>Recognition</h2><a href="awards/">Awards &amp; talks →</a></div>
      {rows(c.awards[:2])}</section>
      <section><div class="bar"><h2>In the press</h2><a href="press/">All coverage →</a></div>
      {rows(c.press[:3])}</section>"""


def portfolio():
    cards = "".join(
        f"""<article id="{slug}" class="project"><div>
       <small>{i:02} / {esc(role)}</small><h2>{esc(title)}</h2></div>
       <div><p>{esc(text)}</p>{f"<p>{esc(detail)}</p>" if detail else ""}
       <div class="links">{links(sources)}</div></div></article>"""
        for i, (slug, title, role, text, detail, sources) in enumerate(c.work, 1)
    )
    return (
        heading(
            "Portfolio",
            "Companies &amp; projects",
            "My work spans offline learning, scientific visualization, property records and tools for AI agents.",
        )
        + cards
    )


def recognition():
    return (
        heading(
            "Recognition",
            "Awards &amp; grants",
            "From my first startup programs to international competitions, these are the projects and people behind the recognition.",
        )
        + rows(c.awards)
        + '<section id="speaking"><h2>Speaking &amp; judging</h2>'
        + f"""<div class="illustrated"><figure>
        <img src="../natnael-aws-addis.jpg" width="480" height="600" loading="lazy"
             alt="{name} presenting to attendees at AWS Community Day Addis Ababa">
        <figcaption>AWS Community Day, Addis Ababa <span>Sep 2026</span></figcaption></figure>
        <div>{rows(c.talks)}</div></div></section>"""
    )


def media():
    return (
        '<div class="illustrated media-intro">'
        + heading(
            "Media",
            "Press &amp; interviews",
            "Conversations about learning to code in Ethiopia, running AI offline and building companies across borders.",
        )
        + f"""<figure><img src="../natnael-helsinki.jpg" width="1024" height="768"
        alt="{name} in Senate Square in front of Helsinki Cathedral">
        <figcaption>Helsinki, Finland <span>Nov 2026</span></figcaption></figure></div>"""
        + broadcast("../")
        + "<section><h2>Coverage by date</h2>"
        + rows(c.press)
        + "</section>"
    )


def metadata(route, title, desc):
    person = {
        "@type": "Person",
        "@id": base + "#person",
        "name": name,
        "url": base,
        "image": base + photo,
        "description": pages[""][2],
        "jobTitle": [
            "Co-founder and CEO of Ivy",
            "Founder of Arcumet",
            "Co-founder and CTO of HomeStand AI",
            "AI engineer",
        ],
        "sameAs": list(c.profiles.values()),
        "award": [
            "AWS 10,000 AIdeas Innovation Award (EMEA), 2026",
            "Amazon Nova AI Hackathon: Best of UI Automation, 2026",
        ],
        "subjectOf": [{"@id": c.bbc}],
    }
    episode = {
        "@type": "RadioEpisode",
        "@id": c.bbc,
        "name": "The AI pothole hunter",
        "url": c.bbc,
        "datePublished": "2026-05-12",
        "contributor": {"@id": person["@id"]},
        "partOfSeries": {"@type": "RadioSeries", "name": "Tech Life"},
        "publisher": {"@type": "Organization", "name": "BBC World Service"},
    }
    page = {
        "@type": "CollectionPage" if route else "ProfilePage",
        "url": base + route,
        "name": title,
        "description": desc,
        "inLanguage": "en",
        "about" if route else "mainEntity": {"@id": person["@id"]},
    }
    if route == "work/":
        page["hasPart"] = [
            {
                "@type": "WebPageElement",
                "name": label,
                "url": base + route + "#" + slug,
                "description": text,
            }
            for slug, label, _, text, *_ in c.work
        ]
    if route == "press/":
        page["mentions"] = [{"@id": c.bbc}] + [
            {
                "@type": "CreativeWork",
                "publisher": {"@type": "Organization", "name": outlet},
                "url": next(iter(refs.values())),
                "about": {"@id": person["@id"]},
            }
            for _, outlet, _, refs in c.press
        ]
    return json.dumps(
        {"@context": "https://schema.org", "@graph": [page, person, episode]},
        ensure_ascii=False,
    )


for route, render in zip(pages, [homepage, portfolio, recognition, media]):
    label, title, desc = pages[route]
    prefix = "../" if route else "./"
    nav = ""
    for path, (item, *_) in pages.items():
        active = ' aria-current="page"' if path == route else ""
        nav += f'<a href="{prefix}{path}"{active}>{item}</a>'
    output = root / route
    output.mkdir(exist_ok=True)
    (output / "index.html").write_text(f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{base}{route}">
<meta name="robots" content="max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:url" content="{base}{route}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{base}profile.jpg">
<meta property="og:image:alt" content="{name}, Ethiopian founder and AI engineer">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{prefix}site.css">
<script type="application/ld+json">{metadata(route, title, desc)}</script>
</head><body>
<header><a class="brand" href="{prefix}" aria-label="{name}">NGZ<em>.</em></a><nav>{nav}</nav></header>
<main>{render()}</main>
<footer><strong>{name}</strong><div class="links">{links(c.profiles)}</div></footer>
</body></html>
""")

urls = "".join(f"  <url><loc>{base}{path}</loc></url>\n" for path in pages)
(root / "sitemap.xml").write_text(f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{urls}</urlset>
""")
directory = [f"# {name}", "", "> " + pages[""][2], "", "## Portfolio"]
for path, (label, _, desc) in pages.items():
    directory.append(f"- [{label}]({base}{path}): {desc}")
directory += ["", "## Primary sources"]
for label, url in {
    "AWS Innovation Award winners": c.aws,
    "Ivy engineering article": c.ivy,
    "Amazon Nova winners": c.nova,
    "Anima": c.anima,
    "BBC Tech Life, 12 May 2026": c.bbc,
    "Archived BBC episode page": c.archive,
    "HomeStand AI profile": c.home,
    **c.profiles,
}.items():
    directory.append(f"- [{label}]({url})")
(root / "llms.txt").write_text("\n".join(directory) + "\n")
