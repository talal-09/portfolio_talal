"""Build index.html (English) and ar.html (Arabic) from content.json.

Edit content.json (by hand or in Pages CMS), then run:  python build.py
Render runs the same command on every push (Build Command: python build.py).
Standard library only.
"""
import json
import os
from html import escape

ROOT = os.path.dirname(os.path.abspath(__file__))

# Fixed interface words (not portfolio content).
UI = {
    "en": {
        "skip": "Skip to content", "main": "Main", "menu": "Menu", "projects": "Projects",
        "stack": "Stack", "cert": "Certificate", "other_lang": "العربية", "other_lang_code": "ar",
        "other_page": "ar.html", "email_me": "Email me", "see_projects": "See the projects",
        "read_code": "Read the {name} code", "try_demo": "Try the {name} demo",
        "next": "Up next", "coming_soon": "Coming soon", "coming_soon_caps": "COMING SOON", "watch": "Watch for it on GitHub",
        "certificate": "Certificate", "or_find": "or find me on", "demos": "Demos", "demo": "{name} demo",
        "contact": "Contact", "email": "Email", "language": "Language",
        "collage_label": "Screens from SANAD and Masar, and the Introduction to Modern AI certificate",
        "c_sanad_lbl": "SANAD · LUNA16 test set", "c_sanad_num": "97 of 102",
        "c_sanad_txt": "nodules found, 2.51 false positives a scan",
        "c_btns": ("Accept", "Adjust", "Reject"), "c_masar_lbl": "Masar · Django", "c_masar_num": "7 apps",
        "c_cert_line": "King Khalid University · 18 Feb 2025",
        "c_dash": "img/masar-center-dashboard-en.png",
    },
    "ar": {
        "skip": "تخطَّ إلى المحتوى", "main": "الرئيسية", "menu": "القائمة", "projects": "المشاريع",
        "stack": "الأدوات", "cert": "الشهادة", "other_lang": "English", "other_lang_code": "en",
        "other_page": "index.html", "email_me": "راسلني", "see_projects": "شوف المشاريع",
        "read_code": "اقرأ كود {name}", "try_demo": "جرّب عرض {name}",
        "next": "الجديد", "coming_soon": "قريباً", "coming_soon_caps": "قريباً", "watch": "تابعه على GitHub",
        "certificate": "شهادة", "or_find": "أو تابعني على", "demos": "العروض", "demo": "عرض {name}",
        "contact": "تواصل", "email": "الإيميل", "language": "اللغة",
        "collage_label": "شاشات من سند ومسار، وشهادة مقدمة في الذكاء الاصطناعي الحديث",
        "c_sanad_lbl": "سند · بيانات LUNA16", "c_sanad_num": "97 من 102",
        "c_sanad_txt": "عقيدة مكتشفة، و2.51 إنذار خاطئ لكل فحص",
        "c_btns": ("قبول", "تعديل", "رفض"), "c_masar_lbl": "مسار · Django", "c_masar_num": "7 تطبيقات",
        "c_cert_line": "King Khalid University · 18 Feb 2025",
        "c_dash": "img/masar-center-dashboard-ar.png",
    },
}

ARROW = '<svg class="m-arrow" viewBox="0 0 12 12" aria-hidden="true"><path class="m-arrow__stem" d="M1 6h8"/><path class="m-arrow__head" d="M4.5 2.5 8 6l-3.5 3.5"/></svg>'
CHEV = '<svg class="chev" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 4.5l3 3 3-3" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'

HEAD_CSS = """  .ly-collage { container-type: inline-size; }
  .ly-collage .ly-piece { box-shadow: 0 1px 2px rgb(0 0 0 / .3), 0 22px 48px -22px rgb(0 0 0 / .8); }
  .ly-collage .ly-piece img { width: 100%; height: 100%; object-fit: cover; }
  .ly-collage .pc-note { background: #1a1a1a; color: #fff; padding: 3cqw 3.4cqw; display: grid; gap: 1.2cqw; font: 400 max(13px, 2cqw)/1.3 var(--font-text); border: 1px solid rgb(255 255 255 / .08); }
  .pc-note .lbl { color: #9a9a9a; font: 500 max(13px, 1.7cqw)/1.2 var(--font-mono); }
  .pc-note strong { font: 500 max(16px, 4.6cqw)/1 var(--font-display); letter-spacing: -0.02em; color: #dafa9c; }
  .ly-collage .pc-cert { background: #f4f4f1; color: #111; padding: 5cqw; display: grid; gap: 1.6cqw; align-content: center; text-align: center; font: 400 max(13px, 1.9cqw)/1.3 var(--font-text); }
  .pc-cert small { color: #5f5f5f; font: 500 max(13px, 1.6cqw)/1.2 var(--font-mono); }
  .pc-cert strong { font: 500 5.2cqw/1.05 var(--font-display); letter-spacing: -0.02em; color: #1a4fa0; }
  .pc-cert span { color: #333; }
  .ly-collage .pc-review { background: #fff; color: #111; padding: 2.6cqw; display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.4cqw; font: 500 max(13px, 1.8cqw)/1 var(--font-text); }
  .pc-review span { border: 1px solid #ddd; border-radius: 1.2cqw; padding: 1.8cqw 0; text-align: center; }
  .pc-review span.on { background: #0f0f0f; color: #dafa9c; border-color: #0f0f0f; }
  @media (max-width: 639px) { .pc-cert span { display: none; } }
  .shot { width: 880px; max-width: none; border-radius: 12px; display: block; box-shadow: 0 30px 60px -30px rgb(0 0 0 / .7); border: 1px solid rgb(255 255 255 / .08); }
  .shot--wide { width: 1100px; }
  .shot--tall { height: 900px; object-fit: cover; object-position: 50% 0; }
  @media (max-width: 639px) { .shot { width: 560px; } .shot--wide { width: 640px; } }
  .cert-stage { display: flex; flex-direction: column; gap: var(--s-5); align-items: center; justify-content: center; background: #0f0f0f; border-radius: var(--r-lg); padding: clamp(24px, 4vw, 48px); min-height: 320px; }
  .cert { background: #f4f4f1; color: #111; border-radius: var(--r-md); padding: clamp(24px, 5vw, 56px); width: min(100%, 520px); display: grid; gap: var(--s-3); text-align: center; box-shadow: 0 30px 60px -30px rgb(0 0 0 / .8); border-top: 6px solid #dafa9c; }
  .cert small { font: 500 13px/1.3 var(--font-mono); color: #5f5f5f; }
  .cert h3 { font: 500 clamp(26px, 3vw, 36px)/1.1 var(--font-display); letter-spacing: -0.02em; color: #1a4fa0; margin: 0; }
  .cert p { margin: 0; color: #333; }
  .cert .cert__date { font-weight: 600; color: #111; }
  .cert a { color: #1a4fa0; }
  .taw-stage { --ratio: 43%; margin-top: var(--s-5); padding: 0; background: radial-gradient(60% 80% at 50% 110%, rgb(218 250 156 / .28), transparent 70%), #0a0a0a; border-color: rgb(218 250 156 / .18); }
  .taw-stage::after { content: ""; position: absolute; inset: 0; pointer-events: none; background-image: linear-gradient(rgb(255 255 255 / .04) 1px, transparent 1px), linear-gradient(90deg, rgb(255 255 255 / .04) 1px, transparent 1px); background-size: 48px 48px; mask-image: radial-gradient(70% 70% at 50% 60%, #000, transparent); }
  .taw-svg { position: absolute; inset: 0; width: 100%; height: 100%; direction: ltr; }
  .taw-word { font: 600 250px/1 var(--font-display); letter-spacing: -0.04em; transition: letter-spacing .6s cubic-bezier(.2,.8,.2,1); }
  .taw-stage:hover .taw-word { letter-spacing: 0; }
  .taw-ar { font: 600 40px/1 "IBM Plex Sans Arabic", sans-serif; fill: #dafa9c; }
  .taw-tag rect { fill: rgb(218 250 156 / .12); stroke: rgb(218 250 156 / .4); }
  .taw-tag circle { fill: #dafa9c; }
  .taw-tag text { font: 500 17px/1 var(--font-mono); letter-spacing: .12em; fill: #dafa9c; }
  @media (max-width: 639px) { .taw-stage { --ratio: 165%; } }
  .frame--details { --ratio: 80%; }
  @media (max-width: 639px) { .frame--details { --ratio: 130%; } }
  .facts { display: grid; gap: var(--s-3); margin: 0; padding: 0; list-style: none; }
  .facts li { display: flex; gap: var(--s-3); align-items: baseline; }
  .facts b { font: 500 var(--t-lead)/1 var(--font-display); color: var(--accent); min-width: 4.5ch; }
"""

RTL_CSS = """  .ly-collage, .stage { direction: ltr; }
  .ly-collage .pc-note, .ly-collage .pc-review { direction: rtl; }
  .m-arrow { transform: scaleX(-1); }
  .facts b { min-width: 5ch; }
"""


def e(text):
    return escape(str(text or ""), quote=True)


def t(obj, key, lang):
    """The field in this language, falling back to English."""
    return obj.get(f"{key}_{lang}") or obj.get(f"{key}_en") or ""


def facts_html(facts, lang):
    if not facts:
        return ""
    rows = "".join(f'<li><b>{e(f.get("value"))}</b><span>{e(t(f, "label", lang))}</span></li>' for f in facts)
    return f'          <ul class="facts">{rows}</ul>\n'


def project_image(p, lang):
    return (lang == "ar" and p.get("image_ar")) or p.get("image") or ""


def split_section(p, lang, ui, first_split):
    pid, name = e(p["id"]), t(p, "name", lang)
    visual = ' data-visual style="--ratio: 96%"' if first_split else ' style="--ratio: 96%"'
    fx = ('          <div class="frame__fx" data-fx="grain-gradient" data-fx-seed="7" data-fx-params=\'{"speed":0.2}\'></div>\n'
          if first_split else "")
    link = ""
    if p.get("code_url"):
        link = f'          <a class="link split-col__end" href="{e(p["code_url"])}">{e(ui["read_code"].format(name=name))}</a>\n'
    elif p.get("demo_url"):
        link = f'          <a class="link split-col__end" href="{e(p["demo_url"])}">{e(ui["try_demo"].format(name=name))}</a>\n'
    img = project_image(p, lang)
    shot = (f'            <div class="at-corner" style="--ax:56px;--ay:56px"><img class="shot" src="{e(img)}" alt="{e(t(p, "image_alt", lang))}" loading="lazy"></div>\n'
            if img else "")
    return f"""  <section class="section" id="{pid}" aria-labelledby="{pid}-h">
    <div class="wrap">
      <div class="grid">
        <div class="span-5 split-col">
          <h2 id="{pid}-h">{e(t(p, "heading", lang))}</h2>
          <p class="t-lead">{e(t(p, "summary", lang))}</p>
{facts_html(p.get("facts"), lang)}{link}        </div>
        <div class="frame frame--split span-6 start-7"{visual}>
{fx}          <div class="stage stage--fade-br">
{shot}          </div>
        </div>
      </div>
    </div>
  </section>
"""


def wide_section(p, lang, ui, split_frame=True):
    pid, name = e(p["id"]), t(p, "name", lang)
    # the kit allows one frame layout at most twice a page: later details frames use a plain frame
    frame_cls = "frame frame--split" if split_frame else "frame frame--details"
    frame_style = ""
    link = ""
    if p.get("demo_url"):
        link = f'            <a class="link" href="{e(p["demo_url"])}">{e(ui["try_demo"].format(name=name))}</a>\n'
    elif p.get("code_url"):
        link = f'            <a class="link" href="{e(p["code_url"])}">{e(ui["read_code"].format(name=name))}</a>\n'
    img = project_image(p, lang)
    shot = (f'            <div class="at-rise" style="--w: 1100px"><img class="shot shot--wide" src="{e(img)}" alt="{e(t(p, "image_alt", lang))}"></div>\n'
            if img else "")
    head = f"""      <div class="group">
        <div class="grid">
          <h2 id="{pid}-h" class="span-6">{e(t(p, "heading", lang))}</h2>
          <div class="span-6 start-7 stack-4">
            <p class="muted">{e(t(p, "summary", lang))}</p>
{link}          </div>
        </div>
        <div class="frame frame--hero" style="margin-top: var(--s-5)">
          <div class="stage stage--fade-b">
{shot}          </div>
        </div>
      </div>
"""
    has_details = any([t(p, "details_title", lang), t(p, "details_text", lang), p.get("details_facts"), p.get("details_image")])
    if not has_details:
        return f"""  <section class="section" id="{pid}" aria-labelledby="{pid}-h">
    <div class="wrap">
{head}    </div>
  </section>
"""
    code = (f'          <a class="link split-col__end" href="{e(p["code_url"])}">{e(ui["read_code"].format(name=name))}</a>\n'
            if p.get("code_url") else "")
    title = f'          <h3>{e(t(p, "details_title", lang))}</h3>\n' if t(p, "details_title", lang) else ""
    text = f'          <p>{e(t(p, "details_text", lang))}</p>\n' if t(p, "details_text", lang) else ""
    dimg = p.get("details_image")
    dshot = (f'            <div class="at-corner" style="--ax:56px;--ay:56px"><img class="shot shot--tall" src="{e(dimg)}" alt="{e(t(p, "details_image_alt", lang))}"></div>\n'
             if dimg else "")
    return f"""  <section class="section g2" id="{pid}" aria-labelledby="{pid}-h">
    <div class="wrap">
{head}      <div class="grid">
        <div class="span-5 split-col">
{title}{text}{facts_html(p.get("details_facts"), lang)}{code}        </div>
        <div class="{frame_cls} span-6 start-7"{frame_style}>
          <div class="stage stage--fade-br">
{dshot}          </div>
        </div>
      </div>
    </div>
  </section>
"""


def soon_section(c, lang, ui):
    cid = e(c["id"])
    word_en, word_ar = c.get("name_en") or "", c.get("name_ar") or ""
    link = c.get("link_url") or ""
    link_html = f'\n        <a class="link" href="{e(link)}">{e(ui["watch"])}</a>' if link else ""
    size = 250 if len(word_en) <= 8 else max(110, int(2000 / max(len(word_en), 1)))
    return f"""  <section class="section tawazon" id="{cid}" aria-labelledby="{cid}-h">
    <div class="wrap">
      <div class="section-head section-head--row">
        <h2 id="{cid}-h">{e(t(c, "heading", lang))} <span class="muted">{e(t(c, "tagline", lang))}</span></h2>{link_html}
      </div>
      <div class="frame taw-stage" role="img" aria-label="{e(word_en)}, {e(word_ar)}, {e(t(c, "tag", lang) or ui["coming_soon"])}">
        <svg class="taw-svg" viewBox="0 0 1200 520" aria-hidden="true">
          <defs>
            <linearGradient id="taw-g-{cid}" x1="0" y1="0" x2="0" y2="1"><stop offset=".1" stop-color="#ffffff"/><stop offset=".62" stop-color="#dafa9c"/><stop offset="1" stop-color="#dafa9c" stop-opacity=".12"/></linearGradient>
          </defs>
          <text class="taw-ar" x="1140" y="78" text-anchor="end">{e(word_ar)}</text>
          <text class="taw-word" x="600" y="330" text-anchor="middle" fill="url(#taw-g-{cid})" style="font-size: {size}px">{e(word_en)}</text>
          <g class="taw-tag" transform="translate(600 446)">
            <rect x="-120" y="-24" width="240" height="48" rx="24"/>
            <circle cx="-88" cy="0" r="5"/>
            <text x="12" y="6" text-anchor="middle">{e(t(c, "tag", lang) or ui["coming_soon_caps"])}</text>
          </g>
        </svg>
      </div>
    </div>
  </section>
"""


def stack_section(s, certs, lang, ui):
    tools = "".join(f"<li>{e(x)}</li>" for x in s.get("tools") or [])
    cards = ""
    for c in certs:
        link = f'\n            <p><a href="{e(c["url"])}">{e(ui["certificate"])}</a></p>' if c.get("url") else ""
        cards += f"""          <div class="cert">
            <small>{e(ui["certificate"])} · {e(c.get("issuer"))}</small>
            <h3 lang="en" dir="ltr">{e(c.get("title"))}</h3>
            <p>{e(t(c, "offered_by", lang))}</p>
            <p class="cert__date">{e(t(c, "date", lang))}</p>{link}
          </div>
"""
    stage = f'        <div class="cert-stage span-6 start-7">\n{cards}        </div>\n' if cards else ""
    return f"""  <section class="section ground-inverse" id="stack" aria-labelledby="stack-h">
    <div class="wrap">
      <div class="section-head">
        <h2 id="stack-h">{e(t(s, "heading", lang))} <span class="muted">{e(t(s, "subheading", lang))}</span></h2>
      </div>
      <div data-moment="marquee-row" data-moment-opts='{{"speed": 36}}'>
        <ul class="mo-mq__track">{tools}</ul>
      </div>
      <div class="grid" id="study" style="margin-top: var(--s-7)">
        <div class="span-5 split-col">
          <h3>{e(t(s, "study_title", lang))}</h3>
          <p>{e(t(s, "study_text", lang))}</p>
{facts_html(s.get("facts"), lang)}        </div>
{stage}      </div>
    </div>
  </section>
"""


def collage(lang, ui):
    b1, b2, b3 = (e(x) for x in ui["c_btns"])
    return f"""      <div class="ly-collage span-6 start-4" role="img" aria-label="{e(ui["collage_label"])}">
        <div class="ly-collage__set is-on">
          <div class="ly-piece" style="left: 4%; top: 6%; width: 70%; height: 56%"><img src="img/sanad-english.png" alt="" style="object-view-box: inset(29% 9% 17% 53%)"></div>
          <div class="ly-piece pc-note" style="left: 56%; top: 50%; width: 40%">
            <span class="lbl">{e(ui["c_sanad_lbl"])}</span>
            <strong>{e(ui["c_sanad_num"])}</strong>
            <span>{e(ui["c_sanad_txt"])}</span>
          </div>
          <div class="ly-piece pc-review" style="left: 8%; top: 70%; width: 44%"><span class="on">{b1}</span><span>{b2}</span><span>{b3}</span></div>
        </div>
        <div class="ly-collage__set" aria-hidden="true">
          <div class="ly-piece" style="left: 4%; top: 6%; width: 64%; height: 66%"><img src="{ui["c_dash"]}" alt="" style="object-position: 0% 0%"></div>
          <div class="ly-piece" style="left: 52%; top: 40%; width: 44%; height: 54%"><img src="img/masar-showcase-en.png" alt="" style="object-position: 50% 0%"></div>
          <div class="ly-piece pc-note" style="left: 6%; top: 76%; width: 40%">
            <span class="lbl">{e(ui["c_masar_lbl"])}</span>
            <strong>{e(ui["c_masar_num"])}</strong>
          </div>
        </div>
        <div class="ly-collage__set" aria-hidden="true">
          <div class="ly-piece pc-cert" style="left: 4%; top: 8%; width: 60%; height: 60%">
            <small>Cisco Networking Academy</small>
            <strong>Introduction to Modern AI</strong>
            <span>{e(ui["c_cert_line"])}</span>
          </div>
          <div class="ly-piece" style="left: 50%; top: 46%; width: 46%; height: 48%"><img src="img/sanad-interactive-demo.png" alt="" style="object-position: 50% 40%"></div>
        </div>
      </div>
"""


def build(data, lang):
    ui = UI[lang]
    site, contact, hero = data["site"], data["contact"], data["hero"]
    projects, soon = data.get("projects") or [], data.get("coming_soon") or []
    stack, certs = data.get("stack") or {}, data.get("certificates") or []
    url = site.get("url", "").rstrip("/") + "/"
    name = t(site, "name", lang)
    page_url = url if lang == "en" else url + "ar.html"
    other_url = url + "ar.html" if lang == "en" else url
    first_id = projects[0]["id"] if projects else (soon[0]["id"] if soon else "contact")

    # nav menu: one column per category, coming-soon projects in their own column
    cats = {}
    for p in projects:
        cats.setdefault(t(p, "category", lang), []).append(
            f'<a href="#{e(p["id"])}">{e(t(p, "name", lang))}<span>{e(t(p, "menu_line", lang))}</span></a>')
    for c in soon:
        cats.setdefault(ui["next"], []).append(
            f'<a href="#{e(c["id"])}">{e(t(c, "name", lang))}<span>{e(t(c, "tag", lang) or ui["coming_soon"])}</span></a>')
    menu = "".join(
        f'            <div class="menu-col span-3">\n              <p class="t-label">{e(cat)}</p>\n              '
        + "\n              ".join(links) + "\n            </div>\n" for cat, links in cats.items())

    sections, first_split, split_frames = "", True, 0
    for p in projects:
        if p.get("layout") == "wide":
            sections += wide_section(p, lang, ui, split_frames < 2) + "\n"
        else:
            sections += split_section(p, lang, ui, first_split) + "\n"
            first_split = False
        split_frames += 1
    for c in soon:
        sections += soon_section(c, lang, ui) + "\n"
    sections += stack_section(stack, certs, lang, ui)

    proj_links = "".join(f'<li><a href="#{e(p["id"])}">{e(t(p, "name", lang))}</a></li>' for p in projects)
    proj_links += "".join(f'<li><a href="#{e(c["id"])}">{e(t(c, "name", lang))}</a></li>' for c in soon)
    demo_links = "".join(f'<li><a href="{e(p["demo_url"])}">{e(ui["demo"].format(name=t(p, "name", lang)))}</a></li>'
                         for p in projects if p.get("demo_url"))
    demo_col = f'        <div class="span-2 footer__col"><h3>{e(ui["demos"])}</h3><ul>{demo_links}</ul></div>\n' if demo_links else ""
    email, linkedin, github = contact.get("email", ""), contact.get("linkedin", ""), contact.get("github", "")
    contact_links = ""
    if email:
        contact_links += f'<li><a href="mailto:{e(email)}">{e(ui["email"])}</a></li>'
    if linkedin:
        contact_links += f'<li><a href="{e(linkedin)}">LinkedIn</a></li>'
    if github:
        contact_links += f'<li><a href="{e(github)}">GitHub</a></li>'
    close_line = e(email)
    if linkedin:
        close_line += f' · {e(ui["or_find"])} <a class="link" href="{e(linkedin)}">LinkedIn</a>'
    close_href = f"mailto:{e(email)}" if email else e(linkedin or github)

    if lang == "ar":
        fonts = "family=Instrument+Sans:wdth,wght@75..100,400..700&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=DM+Mono:wght@400;500"
        font_vars = """  --font-display: "IBM Plex Sans Arabic", "Instrument Sans", system-ui, sans-serif;
  --font-text: "IBM Plex Sans Arabic", "Instrument Sans", system-ui, sans-serif;"""
        tracking = "  --display-tracking: 0;\n  --display-tracking-xl: 0;"
        html_attrs = 'lang="ar" dir="rtl"'
    else:
        fonts = "family=Instrument+Sans:wdth,wght@75..100,400..700&family=IBM+Plex+Sans+Arabic:wght@600&family=DM+Mono:wght@400;500"
        font_vars = """  --font-display: "Instrument Sans", system-ui, sans-serif;
  --font-text: "Instrument Sans", system-ui, sans-serif;"""
        tracking = "  --display-tracking: -0.028em;\n  --display-tracking-xl: -0.036em;"
        html_attrs = 'lang="en"'

    return f"""<!doctype html>
<!-- Generated by build.py from content.json. Edit content.json, not this file. -->
<html {html_attrs} data-type="software" data-radius="soft" data-ground="sage" data-buttons="tonal" data-motion>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(name)}: {e(t(site, "title", lang))}</title>
<meta name="description" content="{e(t(site, "description", lang))}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(name)}: {e(t(site, "share_title", lang))}">
<meta property="og:description" content="{e(t(site, "share_text", lang))}">
<meta property="og:image" content="{e(url)}share.jpg">
<meta property="og:url" content="{e(page_url)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#0f0f0f">
<link rel="alternate" hreflang="{ui["other_lang_code"]}" href="{e(other_url)}">
<link rel="canonical" href="{e(page_url)}">
<meta name="site-kind" content="software">
<meta name="page-type" content="software">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/system.css">
<link rel="stylesheet" href="assets/ui/cards.css">
<link rel="stylesheet" href="assets/motion/motion.css">
<link rel="stylesheet" href="assets/backgrounds/backgrounds.css">
<link rel="stylesheet" href="assets/layout/layout.css">
<link rel="stylesheet" href="assets/icons/icon.css">
<style>
:root {{
  --p-bg: #0f0f0f; --p-surface: #1a1a1a; --p-ink: #ffffff; --p-muted: #8f8f8f;
  --p-accent: #dafa9c; --p-accent-ink: #0f0f0f; --p-action: #dafa9c; --p-action-ink: #0f0f0f;
  --p-inv-bg: #ffffff; --p-inv-surface: #ececec; --p-inv-ink: #0f0f0f; --p-inv-muted: #5f5f5f;
  --p-inv-accent: #0f0f0f; --p-inv-accent-ink: #ffffff; --p-inv-action: #0f0f0f; --p-inv-action-ink: #ffffff;
{font_vars}
  --font-mono: "DM Mono", ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace;
  --display-weight: 500;
{tracking}
  --display-stretch: 96%;
  --ly-scale: 1.04;
}}
</style>
<script>document.documentElement.classList.add('m-enter');setTimeout(()=>document.documentElement.classList.add('m-enter-done'),700)</script>
<script src="assets/backgrounds/backgrounds.js"></script>
<script>document.documentElement.classList.add('mo-js');setTimeout(()=>document.documentElement.classList.add('mo-safe'),2500)</script>
<link rel="modulepreload" href="assets/moments/moments.js">
<link rel="modulepreload" href="assets/moments/lib.js">
<link rel="modulepreload" href="assets/moments/marquee-row/moment.js">
<!-- page CSS: only inside the visuals -->
<style>
{RTL_CSS if lang == "ar" else ""}{HEAD_CSS}</style>
</head>
<body class="bg-paper">
<!-- type: software (a developer portfolio: the work shown is software and applied AI)
     deal: hero triptych, nav nav-centre, close close-type, footer footer-dark, rhythm dark-band, buttons tonal, mark stack,
           grounds paper + topglow, effect grain-gradient (in the first split project's [data-visual] frame)
     palette soot-pale-lime; moments: marquee-row (the stack section) -->

<header class="nav nav--centre">
  <div class="wrap nav__bar">
    <a class="skip-link" href="#top">{e(ui["skip"])}</a>
    <a class="nav__logo" href="#top"><span class="mark" data-mark="stack" aria-hidden="true"></span>{e(name)}</a>
    <nav class="nav__links" aria-label="{e(ui["main"])}">
      <div class="nav__item">
        <a class="nav__link" href="#{e(first_id)}">{e(ui["projects"])} {CHEV}</a>
        <div class="nav__menu">
          <div class="wrap grid">
{menu}          </div>
        </div>
      </div>
      <div class="nav__item"><a class="nav__link" href="#stack">{e(ui["stack"])}</a></div>
      <div class="nav__item"><a class="nav__link" href="#study">{e(ui["cert"])}</a></div>
      <div class="nav__item"><a class="nav__link" href="{ui["other_page"]}" hreflang="{ui["other_lang_code"]}" lang="{ui["other_lang_code"]}">{e(ui["other_lang"])}</a></div>
    </nav>
    <div class="nav__actions">
      <a class="nav__link" href="{e(github)}">GitHub</a>
      <a class="btn btn--primary" href="#contact">{e(ui["email_me"])}</a>
    </div>
    <button class="nav__toggle" type="button" aria-expanded="false" aria-label="{e(ui["menu"])}">
      <svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M2 5h14M2 13h14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>
    </button>
  </div>
</header>

<main id="top">
  <section class="hero hero--triptych bg-topglow" data-enter aria-labelledby="hero-h">
    <div class="wrap"><div class="hero-text grid hero__grid">
      <div class="span-3">
        <h1 id="hero-h">{e(t(hero, "title", lang))}</h1>
        <p class="hero__lead">{e(t(hero, "lead", lang))}</p>
      </div>
{collage(lang, ui)}      <div class="span-3 start-10 hero__cta"><a class="btn btn--primary" href="#{e(first_id)}">{e(ui["see_projects"])}{ARROW}</a></div>
    </div></div>
  </section>

{sections}</main>

<footer class="footer closing footer--dark ground-inverse" id="contact" aria-labelledby="close-h">
  <div class="wrap">
    <div class="closing__cta close--type">
      <div class="section-head">
        <h2 id="close-h">{e(t(contact, "heading", lang))}</h2>
        <p>{close_line}</p>
      </div>
      <a class="btn btn--primary btn--xl btn--wide" href="{close_href}">{e(ui["email_me"])}{ARROW}</a>
    </div>
    <div class="closing__links">
      <div class="grid">
        <div class="span-4 stack-4">
          <a class="nav__logo" href="#top"><span class="mark" data-mark="stack" aria-hidden="true"></span>{e(name)}</a>
          <p class="footer__lede">{e(t(site, "footer_line", lang))}</p>
        </div>
        <div class="span-2 footer__col"><h3>{e(ui["projects"])}</h3><ul>{proj_links}</ul></div>
{demo_col}        <div class="span-2 footer__col"><h3>{e(ui["contact"])}</h3><ul>{contact_links}</ul></div>
        <div class="span-2 footer__col"><h3>{e(ui["language"])}</h3><ul><li><a href="{ui["other_page"]}" lang="{ui["other_lang_code"]}">{e(ui["other_lang"])}</a></li><li><a href="#stack">{e(ui["stack"])}</a></li></ul></div>
      </div>
      <div class="footer__legal">
        <span>&copy; 2026 {e(name)}</span>
      </div>
    </div>
  </div>
</footer>

<script type="module" src="assets/system.js"></script>
<script type="module" src="assets/motion/motion.js"></script>
<script type="module" src="assets/layout/layout.js"></script>
</body>
</html>
"""


def main():
    with open(os.path.join(ROOT, "content.json"), encoding="utf-8") as f:
        data = json.load(f)
    for lang, out in (("en", "index.html"), ("ar", "ar.html")):
        with open(os.path.join(ROOT, out), "w", encoding="utf-8", newline="\n") as f:
            f.write(build(data, lang))
        print("built", out)


if __name__ == "__main__":
    main()
