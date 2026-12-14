#!/usr/bin/env python3
"""Generate the six static language versions of the portfolio.

Run from the repository root:  python3 tools/build_multilingual.py
Translation data lives in tools/translations.py; layout lives here.
Output: docs/<lang>/index.html, docs/<lang>/resume.html, root redirect
pages, docs/404.html, docs/sitemap.xml and per-language CV downloads.
"""
import html
import json
from pathlib import Path

from translations import LANGS, T

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
BASE = "https://jawadahmadtemore.github.io/Jawadahmadtemore"


def e(text):
    return html.escape(str(text), quote=True)


def hreflangs(path=""):
    lines = []
    for code in LANGS:
        lines.append(f'<link rel="alternate" hreflang="{code}" href="{BASE}/{code}/{path}" />')
    lines.append(f'<link rel="alternate" hreflang="x-default" href="{BASE}/{path}" />')
    return "\n  ".join(lines)


def lang_options(current):
    out = []
    for code, info in LANGS.items():
        selected = " selected" if code == current else ""
        out.append(f'<option value="{code}"{selected}>{e(info["name"])}</option>')
    return "".join(out)


def header(t, lang):
    return f'''<header class="site-header">
    <nav class="nav container" aria-label="Primary">
      <a class="brand" href="#top" aria-label="{e(t['home_label'])}">
        <span class="brand-mark" aria-hidden="true">&gt;_</span><span>Jawad Ahmad</span>
      </a>
      <div class="nav-actions">
        <label class="lang-switcher">
          <span class="sr-only">{e(t['lang_label'])}</span>
          <select class="lang-select" aria-label="{e(t['lang_label'])}">{lang_options(lang)}</select>
        </label>
        <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-links"
          aria-label="{e(t['menu_open'])}" data-open-label="{e(t['menu_open'])}" data-close-label="{e(t['menu_close'])}">
          <span></span><span></span><span></span>
        </button>
      </div>
      <div class="nav-links" id="nav-links">
        <a href="#about">{e(t['nav_about'])}</a>
        <a href="#skills">{e(t['nav_skills'])}</a>
        <a href="#projects">{e(t['nav_projects'])}</a>
        <a href="#journey">{e(t['nav_journey'])}</a>
        <a href="#github">{e(t['nav_github'])}</a>
        <a href="#cv">{e(t['nav_cv'])}</a>
        <a class="nav-cta" href="#contact">{e(t['nav_contact'])}</a>
      </div>
    </nav>
  </header>'''


def skill_li(name, badge_key, t):
    cls = "badge-practise" if badge_key == "practising" else "badge-learning"
    return f'<li><span>{e(name)}</span><span class="badge {cls}">{e(t[badge_key])}</span></li>'


def project_card(t, n, techs):
    features = "".join(f"<li>{e(f)}</li>" for f in t[f"p{n}f"])
    tags = "".join(f"<li>{e(x)}</li>" for x in techs)
    return f'''<article class="project-card">
          <p class="project-status">{e(t['coming'])}</p>
          <h3>{e(t[f'p{n}t'])}</h3>
          <p>{e(t[f'p{n}d'])}</p>
          <ul class="feature-list">{features}</ul>
          <ul class="tags">{tags}</ul>
          <p class="learning-outcome"><strong>{e(t['outcome_label'])}</strong> {e(t[f'p{n}o'])}</p>
        </article>'''


def index_page(lang):
    t = T[lang]
    info = LANGS[lang]
    tags = "".join(f"<li>{e(x)}</li>" for x in t["tags"])
    stages = ""
    for i, (title, desc, status) in enumerate(t["stages"], 1):
        cls = {"in_progress": "badge-practise", "learning": "badge-learning", "planned": "badge-planned"}[status]
        stages += (f'<li><span>{i:02d}</span><div><h3>{e(title)} '
                   f'<span class="badge {cls}">{e(t[status])}</span></h3><p>{e(desc)}</p></div></li>\n        ')
    jsonld = json.dumps({
        "@context": "https://schema.org", "@type": "Person", "name": "Jawad Ahmad",
        "url": f"{BASE}/{lang}/", "jobTitle": t["hero_kicker"],
        "sameAs": ["https://github.com/jawadahmadtemore", "https://t.me/jawadahmadansar"],
        "knowsAbout": ["Cybersecurity", "Linux", "Python", "Networking", "Defensive Security", "Open Source"],
    }, ensure_ascii=False)
    return f'''<!DOCTYPE html>
<html lang="{lang}" dir="{info['dir']}">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{e(t['meta_title'])}</title>
  <meta name="description" content="{e(t['meta_desc'])}" />
  <meta name="author" content="Jawad Ahmad" />
  <meta name="theme-color" content="#070b14" />
  <link rel="canonical" href="{BASE}/{lang}/" />
  {hreflangs()}
  <link rel="icon" href="../assets/favicon.svg" type="image/svg+xml" />
  <meta property="og:type" content="profile" />
  <meta property="og:locale" content="{info['locale']}" />
  <meta property="og:title" content="{e(t['meta_title'])}" />
  <meta property="og:description" content="{e(t['meta_desc'])}" />
  <meta property="og:url" content="{BASE}/{lang}/" />
  <meta property="og:image" content="{BASE}/assets/og-card.svg" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{e(t['meta_title'])}" />
  <meta name="twitter:description" content="{e(t['meta_desc'])}" />
  <link rel="preconnect" href="https://github-readme-stats.vercel.app" />
  <link rel="preconnect" href="https://github-readme-activity-graph.ashutosh-dwivedi0710.workers.dev" />
  <link rel="manifest" href="../site.webmanifest" />
  <link rel="stylesheet" href="../styles.css" />
  <script type="application/ld+json">{jsonld}</script>
</head>
<body>
  <a class="skip-link" href="#main">{e(t['skip'])}</a>
  {header(t, lang)}
  <main id="main">
    <section class="hero container" id="top">
      <div class="hero-copy reveal">
        <p class="eyebrow"><span class="status-dot" aria-hidden="true"></span>{e(t['hero_kicker'])}</p>
        <h1>Jawad Ahmad</h1>
        <p class="hero-role">{e(t['role'])}</p>
        <p class="hero-text">{e(t['hero_text'])}</p>
        <div class="hero-actions">
          <a class="button button-primary" href="#projects">{e(t['explore'])}</a>
          <a class="button button-secondary" href="https://github.com/jawadahmadtemore" target="_blank" rel="noopener noreferrer">{e(t['view_github'])}</a>
          <a class="button button-secondary" href="../assets/cv/Jawad-Ahmad-CV-{lang}.md" download>{e(t['download_cv'])}</a>
          <a class="button button-ghost" href="#contact">{e(t['contact_me'])}</a>
        </div>
        <ul class="hero-tags">{tags}</ul>
      </div>
      <div class="terminal reveal" dir="ltr">
        <div class="terminal-bar"><span></span><span></span><span></span><p>jawad@portfolio: ~/profile</p></div>
        <pre><code><span class="prompt">$</span> whoami
<span class="output">Jawad Ahmad</span>

<span class="prompt">$</span> cat role.txt
<span class="output">{e(t['term_role'])}</span>

<span class="prompt">$</span> cat focus.txt
<span class="output">{e(t['term_focus'])}</span>

<span class="prompt">$</span> ./status --learning
<span class="success">{e(t['term_status'])}</span></code></pre>
      </div>
    </section>

    <section class="section container reveal" id="about">
      <p class="section-kicker">{e(t['about_kicker'])}</p>
      <h2>{e(t['about_title'])}</h2>
      <div class="two-column">
        <div><p>{e(t['about_p1'])}</p><p>{e(t['about_p2'])}</p></div>
        <div class="info-card"><h3>{e(t['glance'])}</h3><dl>
          <div><dt>{e(t['level_label'])}</dt><dd>{e(t['level'])}</dd></div>
          <div><dt>{e(t['goal_label'])}</dt><dd>{e(t['goal'])}</dd></div>
          <div><dt>{e(t['interests_label'])}</dt><dd>{e(t['interests'])}</dd></div>
          <div><dt>{e(t['languages_label'])}</dt><dd>{e(t['languages'])}</dd></div>
        </dl></div>
      </div>
    </section>

    <section class="section container reveal" id="skills">
      <p class="section-kicker">{e(t['skills_kicker'])}</p>
      <h2>{e(t['skills_title'])}</h2>
      <p class="section-intro">{e(t['skills_intro'])}</p>
      <div class="card-grid">
        <article class="card"><h3>{e(t['cat_prog'])}</h3><ul class="skill-list">{skill_li('Python','practising',t)}</ul></article>
        <article class="card"><h3>{e(t['cat_os'])}</h3><ul class="skill-list">{skill_li('Linux','practising',t)}{skill_li('Termux','practising',t)}</ul></article>
        <article class="card"><h3>{e(t['cat_tools'])}</h3><ul class="skill-list">{skill_li('Git','practising',t)}{skill_li('GitHub','practising',t)}</ul></article>
        <article class="card"><h3>{e(t['cat_cyber'])}</h3><ul class="skill-list">{skill_li(t['sec_fund'],'learning',t)}{skill_li(t['ethical_sec'],'learning',t)}{skill_li(t['defensive'],'learning',t)}</ul></article>
        <article class="card"><h3>{e(t['cat_network'])}</h3><ul class="skill-list">{skill_li(t['net_fund'],'learning',t)}</ul></article>
        <article class="card card-accent"><h3>{e(t['approach_title'])}</h3><p>{e(t['approach_text'])}</p></article>
      </div>
    </section>

    <section class="section container reveal" id="projects">
      <p class="section-kicker">{e(t['proj_kicker'])}</p>
      <h2>{e(t['proj_title'])}</h2>
      <p class="section-intro">{e(t['proj_intro'])}</p>
      <div class="card-grid">
        {project_card(t, 1, ['Python', t['defensive'], 'Automation'])}
        {project_card(t, 2, ['Linux', 'Termux', t['defensive']])}
        {project_card(t, 3, ['Python', t['cat_network'], t['ethical_sec']])}
      </div>
      <p class="section-note">{e(t['template_note'])}
        <a href="https://github.com/jawadahmadtemore/Jawadahmadtemore/blob/main/projects/project-template.md" target="_blank" rel="noopener noreferrer">{e(t['template_link'])}</a>.
      </p>
    </section>

    <section class="section container reveal" id="journey">
      <p class="section-kicker">{e(t['journey_kicker'])}</p>
      <h2>{e(t['journey_title'])}</h2>
      <ol class="timeline">
        {stages}
      </ol>
    </section>

    <section class="section container reveal" id="certifications">
      <p class="section-kicker">{e(t['cert_kicker'])}</p>
      <h2>{e(t['cert_title'])}</h2>
      <div class="empty-state"><h3>{e(t['cert_empty_title'])}</h3><p>{e(t['cert_empty_text'])}</p></div>
    </section>

    <section class="section container reveal" id="github">
      <p class="section-kicker">{e(t['gh_kicker'])}</p>
      <h2>{e(t['gh_title'])}</h2>
      <p class="section-intro">{e(t['gh_intro'])}</p>
      <div class="stats-grid">
        <div class="stat-card"><img src="https://github-readme-stats.vercel.app/api?username=jawadahmadtemore&amp;show_icons=true&amp;bg_color=0B1220&amp;title_color=00E5FF&amp;text_color=E6EDF7&amp;icon_color=39FF14&amp;border_color=26354D" alt="{e(t['stats_alt'])}" loading="lazy" onerror="this.closest('.stat-card').style.display='none'" /></div>
        <div class="stat-card"><img src="https://github-readme-stats.vercel.app/api/top-langs/?username=jawadahmadtemore&amp;layout=compact&amp;langs_count=6&amp;bg_color=0B1220&amp;title_color=00E5FF&amp;text_color=E6EDF7&amp;border_color=26354D" alt="{e(t['langs_alt'])}" loading="lazy" onerror="this.closest('.stat-card').style.display='none'" /></div>
        <div class="stat-card stat-wide"><img src="https://github-readme-activity-graph.ashutosh-dwivedi0710.workers.dev/graph?username=jawadahmadtemore&amp;custom_title=Contribution%20Activity&amp;bg_color=0B1220&amp;color=E6EDF7&amp;title_color=00E5FF&amp;line=00E5FF&amp;point=A855F7&amp;area=true&amp;area_color=172554&amp;border_color=26354D" alt="{e(t['graph_alt'])}" loading="lazy" onerror="this.closest('.stat-card').style.display='none'" /></div>
      </div>
      <p class="section-note"><a href="https://github.com/jawadahmadtemore" target="_blank" rel="noopener noreferrer">{e(t['gh_link'])}</a> {e(t['gh_note'])}</p>
    </section>

    <section class="section container reveal" id="cv">
      <p class="section-kicker">{e(t['cv_kicker'])}</p>
      <h2>{e(t['cv_title'])}</h2>
      <div class="cv-card">
        <div><h3>{e(t['cv_card_title'])}</h3><p>{e(t['cv_card_text'])}</p></div>
        <div class="cv-actions">
          <a class="button button-primary" href="./resume.html">{e(t['view_cv'])}</a>
          <a class="button button-secondary" href="../assets/cv/Jawad-Ahmad-CV-{lang}.md" download>{e(t['download_cv_md'])}</a>
        </div>
      </div>
    </section>

    <section class="section container reveal" id="contact">
      <p class="section-kicker">{e(t['contact_kicker'])}</p>
      <h2>{e(t['contact_title'])}</h2>
      <p class="section-intro">{e(t['contact_intro'])}</p>
      <div class="contact-grid">
        <a class="contact-card" href="https://github.com/jawadahmadtemore" target="_blank" rel="noopener noreferrer">
          <span class="contact-label">GitHub</span><strong dir="ltr">@jawadahmadtemore</strong><span>{e(t['gh_card_text'])}</span></a>
        <a class="contact-card" href="https://t.me/jawadahmadansar" target="_blank" rel="noopener noreferrer">
          <span class="contact-label">Telegram</span><strong dir="ltr">@jawadahmadansar</strong><span>{e(t['tg_card_text'])}</span></a>
        <a class="contact-card" href="{BASE}/{lang}/">
          <span class="contact-label">{e(t['portfolio_label'])}</span><strong dir="ltr">jawadahmadtemore.github.io</strong><span>{e(t['pf_card_text'])}</span></a>
      </div>
    </section>
  </main>
  <footer class="site-footer"><div class="container footer-inner">
    <p>© <span id="year">2026</span> Jawad Ahmad. {e(t['footer_text'])}</p>
    <p class="footer-motto">{e(t['motto'])}</p>
  </div></footer>
  <button class="back-to-top" type="button" aria-label="{e(t['back_top'])}">↑</button>
  <script src="../script.js" defer></script>
</body>
</html>
'''


def resume_page(lang):
    t = T[lang]
    info = LANGS[lang]
    stages = "".join(f"<li>{e(s[0])}</li>" for s in t["stages"])
    return f'''<!DOCTYPE html>
<html lang="{lang}" dir="{info['dir']}">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{e(t['cv_page_title'])}</title>
  <meta name="description" content="{e(t['meta_desc'])}" />
  <link rel="canonical" href="{BASE}/{lang}/resume.html" />
  {hreflangs('resume.html')}
  <link rel="icon" href="../assets/favicon.svg" type="image/svg+xml" />
  <link rel="stylesheet" href="../resume.css" />
</head>
<body>
  <div class="toolbar">
    <a href="./index.html">{e(t['cv_back'])}</a>
    <label class="lang-switcher"><span class="sr-only">{e(t['lang_label'])}</span>
      <select class="lang-select" data-page="resume.html" aria-label="{e(t['lang_label'])}">{lang_options(lang)}</select></label>
    <button type="button" onclick="window.print()">{e(t['cv_print'])}</button>
  </div>
  <main>
    <h1>Jawad Ahmad</h1>
    <p class="role">{e(t['hero_kicker'])} | {e(t['role'])}</p>
    <p class="contact">
      GitHub: <a href="https://github.com/jawadahmadtemore" dir="ltr">github.com/jawadahmadtemore</a><br />
      Telegram: <a href="https://t.me/jawadahmadansar" dir="ltr">t.me/jawadahmadansar</a><br />
      {e(t['portfolio_label'])}: <a href="{BASE}/{lang}/" dir="ltr">jawadahmadtemore.github.io/Jawadahmadtemore/{lang}/</a><br />
      <span class="placeholder">{e(t['cv_contact_ph'])}</span>
    </p>
    <h2>{e(t['cv_summary_h'])}</h2><p>{e(t['cv_summary'])}</p>
    <h2>{e(t['cv_skills_h'])}</h2>
    <div class="grid">
      <div><strong>{e(t['cv_practising_h'])}</strong><ul><li>Python</li><li>Linux</li><li>Termux</li><li>Git &amp; GitHub</li></ul></div>
      <div><strong>{e(t['cv_learning_h'])}</strong><ul><li>{e(t['sec_fund'])}</li><li>{e(t['net_fund'])}</li><li>{e(t['ethical_sec'])}</li><li>{e(t['defensive'])}</li></ul></div>
    </div>
    <h2>{e(t['cv_roadmap_h'])}</h2><ol>{stages}</ol>
    <h2>{e(t['cv_projects_h'])}</h2><p class="placeholder">{e(t['cv_projects_ph'])}</p>
    <h2>{e(t['cv_education_h'])}</h2><p class="placeholder">{e(t['cv_education_ph'])}</p>
    <h2>{e(t['cv_certs_h'])}</h2><p>{e(t['cv_certs_none'])}</p>
    <h2>{e(t['cv_languages_h'])}</h2><ul><li>{e(t['languages'])}</li></ul>
  </main>
  <script src="../script.js" defer></script>
</body>
</html>
'''


def cv_markdown(lang):
    t = T[lang]
    stages = "\n".join(f"{i}. {s[0]}" for i, s in enumerate(t["stages"], 1))
    return f"""# Jawad Ahmad

**{t['hero_kicker']} | {t['role']}**

- GitHub: https://github.com/jawadahmadtemore
- Telegram: https://t.me/jawadahmadansar
- {t['portfolio_label']}: {BASE}/{lang}/
- {t['cv_contact_ph']}

## {t['cv_summary_h']}

{t['cv_summary']}

## {t['cv_skills_h']}

### {t['cv_practising_h']}
- Python
- Linux
- Termux
- Git & GitHub

### {t['cv_learning_h']}
- {t['sec_fund']}
- {t['net_fund']}
- {t['ethical_sec']}
- {t['defensive']}

## {t['cv_roadmap_h']}

{stages}

## {t['cv_projects_h']}

{t['cv_projects_ph']}

## {t['cv_education_h']}

{t['cv_education_ph']}

## {t['cv_certs_h']}

{t['cv_certs_none']}

## {t['cv_languages_h']}

- {t['languages']}
"""


def redirect_page(page=""):
    links = "".join(
        f'<li><a href="./{code}/{page}" hreflang="{code}">{e(info["name"])}</a></li>'
        for code, info in LANGS.items())
    return f'''<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Jawad Ahmad — Cybersecurity Student</title>
  <meta name="description" content="{e(T['en']['meta_desc'])}" />
  <link rel="canonical" href="{BASE}/{page}" />
  {hreflangs(page)}
  <link rel="icon" href="./assets/favicon.svg" type="image/svg+xml" />
  <link rel="stylesheet" href="./styles.css" />
  <script>
    (function () {{
      var supported = {json.dumps(list(LANGS))};
      var saved = null;
      try {{ saved = localStorage.getItem("portfolio-lang"); }} catch (err) {{}}
      var lang = supported.indexOf(saved) >= 0 ? saved : null;
      if (!lang) {{
        var prefs = navigator.languages || [navigator.language || "en"];
        for (var i = 0; i < prefs.length; i++) {{
          var code = String(prefs[i]).slice(0, 2).toLowerCase();
          if (supported.indexOf(code) >= 0) {{ lang = code; break; }}
        }}
      }}
      window.location.replace("./" + (lang || "en") + "/{page}" + window.location.hash);
    }})();
  </script>
</head>
<body>
  <main class="section container" style="text-align:center;padding-top:110px">
    <h1 style="font-size:clamp(2.2rem,7vw,3.6rem)">Jawad Ahmad</h1>
    <p class="hero-text" style="margin-inline:auto">{e(T['en']['role'])}</p>
    <ul class="hero-tags" style="justify-content:center;list-style:none">{links}</ul>
  </main>
</body>
</html>
'''


def not_found_page():
    links = "".join(
        f'<li><a href="./{code}/" hreflang="{code}">{e(info["name"])}</a></li>'
        for code, info in LANGS.items())
    return f'''<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>404 — Jawad Ahmad</title>
  <meta name="robots" content="noindex" />
  <link rel="icon" href="./assets/favicon.svg" type="image/svg+xml" />
  <link rel="stylesheet" href="./styles.css" />
</head>
<body>
  <main class="section container" style="text-align:center;padding-top:110px">
    <p class="section-kicker">404</p>
    <h1 style="font-size:clamp(2.4rem,7vw,4rem)">{e(T['en']['notfound_title'])}</h1>
    <p class="hero-text" style="margin-inline:auto">{e(T['en']['notfound_text'])}</p>
    <p><a class="button button-primary" href="./en/">{e(T['en']['notfound_back'])}</a></p>
    <ul class="hero-tags" style="justify-content:center;list-style:none">{links}</ul>
  </main>
</body>
</html>
'''


def main():
    for lang in LANGS:
        folder = DOCS / lang
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "index.html").write_text(index_page(lang), encoding="utf-8")
        (folder / "resume.html").write_text(resume_page(lang), encoding="utf-8")
        cv_dir = DOCS / "assets" / "cv"
        cv_dir.mkdir(parents=True, exist_ok=True)
        (cv_dir / f"Jawad-Ahmad-CV-{lang}.md").write_text(cv_markdown(lang), encoding="utf-8")
    (DOCS / "index.html").write_text(redirect_page(""), encoding="utf-8")
    (DOCS / "resume.html").write_text(redirect_page("resume.html"), encoding="utf-8")
    (DOCS / "404.html").write_text(not_found_page(), encoding="utf-8")
    urls = [f"{BASE}/"]
    for lang in LANGS:
        urls += [f"{BASE}/{lang}/", f"{BASE}/{lang}/resume.html"]
    body = "\n".join(
        f"  <url><loc>{u}</loc><changefreq>monthly</changefreq>"
        f"<priority>{'1.0' if u.endswith('/en/') or u == BASE + '/' else '0.8'}</priority></url>"
        for u in urls)
    (DOCS / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{body}\n</urlset>\n", encoding="utf-8")
    print(f"Generated {len(LANGS)} languages, {len(urls)} sitemap URLs.")


if __name__ == "__main__":
    main()
