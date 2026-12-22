"""Build the static career directory from companies.json. Python standard library only."""
from pathlib import Path
from html import escape
from datetime import date
from urllib.parse import urlsplit
import json, os

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / "companies.json").read_text(encoding="utf-8"))

def esc(value):
    return escape(str(value), quote=True)

def safe_url(url):
    if urlsplit(url).scheme != "https":
        raise ValueError(f"External link must use HTTPS: {url}")
    return esc(url)

def link(url, label, classes, aria):
    return f'<a class="{classes}" href="{safe_url(url)}" target="_blank" rel="noopener noreferrer" aria-label="{esc(aria)}">{esc(label)}</a>'

def card(company, index):
    name = company["name"]
    status = company["hiringStatus"]
    status_class = {"Currently Hiring": "current", "Recent Openings Listed": "recent", "Check Careers Page": "check"}[status]
    logo = company.get("logo", "")
    logo_html = f'<img class="logo" src="{safe_url(logo)}" alt="" loading="lazy" referrerpolicy="no-referrer" onerror="this.hidden=true;this.nextElementSibling.hidden=false">' if logo else ""
    short = "".join(word[0] for word in name.split()[:2]).upper()
    roles = "".join(f"<li>{esc(role)}</li>" for role in company.get("roles", [])) or '<li>See the official careers page for current vacancies.</li>'
    experience = company.get("experience", "Not confirmed")
    details = company["statusDetail"]
    return f'''<article class="company" aria-labelledby="company-{index}">
<div class="card-top"><span class="number" aria-hidden="true">{index:02d}</span><span class="location">{esc(company['location'])}</span></div>
<div class="identity"><span class="logo-wrap">{logo_html}<span class="fallback-logo" hidden>{esc(short)}</span></span><div><h2 id="company-{index}"><a class="company-name" href="{safe_url(company['website'])}" target="_blank" rel="noopener noreferrer">{esc(name)}</a></h2><span class="category">{esc(company['industry'])}</span></div></div>
<p class="description">{esc(company['description'])}</p><p class="campus"><strong>Coimbatore office:</strong> {esc(company['campus'])}</p>
<span class="status {status_class}">{esc(status)}</span><p class="status-detail">{esc(details)}</p>
<div><p class="roles-label">Roles to explore</p><ul class="roles">{roles}</ul></div><p class="experience"><strong>Experience:</strong> {esc(experience)}</p>
<div class="actions">{link(company['careers'],'View Current Openings','action apply',f"View current openings at {name}")}<p class="destination">{esc(company['careerLabel'])}</p>{link(company['hrUrl'],'Find HR on LinkedIn','action recruiter',f"Find HR and Talent Acquisition at {name} in Coimbatore on LinkedIn")}{link(company['website'],'Official company website','website-link',f"Visit {name} official website")}</div>
</article>'''

cards = "\n".join(card(c, i) for i, c in enumerate(DATA["companies"], 1))
verified = date.fromisoformat(DATA["verifiedAt"])
html = (ROOT / "template.html").read_text(encoding="utf-8")
html = html.replace("{{CARDS}}", cards).replace("{{DATE_ISO}}", verified.isoformat()).replace("{{DATE_DISPLAY}}", verified.strftime("%-d %b %Y"))
site_url = os.environ.get("SITE_URL", "").rstrip("/")
if site_url:
    if urlsplit(site_url).scheme != "https":
        raise ValueError("SITE_URL must be an HTTPS URL")
    html = html.replace('<meta property="og:type"', f'<meta property="og:url" content="{esc(site_url)}/"><meta property="og:type"', 1)
    html = html.replace('content="cover.png"', f'content="{esc(site_url)}/cover.png"')
(ROOT / "index.html").write_text(html, encoding="utf-8")
print(f"Built {len(DATA['companies'])} company cards; verified {verified.isoformat()}.")
