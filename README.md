# Coimbatore Tech Companies Hiring — Part 01

An independently curated, mobile-first career discovery page by **productwithsasi** featuring seven technology companies with a Coimbatore presence.

## Run locally

```bash
python3 build.py
python3 -m http.server 8000 --bind 127.0.0.1
```

Open <http://localhost:8000/>. No runtime framework, database, credentials or third-party Python packages are required.

## Update content

`companies.json` is the canonical dataset. It contains each company’s industry, location evidence, official site and career URLs, current verification status, example roles, experience notes and source references. Update `verifiedAt` when you re-check the listings. Run `python3 build.py` to regenerate `index.html` from `template.html` and the JSON data.

Hiring statuses are deliberately conservative:

- **Currently Hiring:** official career listings show live openings.
- **Recent Openings Listed:** recent job listings or employer announcements were found, but the official portal could not be independently confirmed.
- **Check Careers Page:** no current Coimbatore vacancy was independently verified.

The website intentionally does not infer recruiter identities, salaries, work modes or fresher eligibility. Only role-specific facts supported by a source are included. Exact street addresses are omitted where not published or independently verified.

## Deployment

### GitHub Pages
Enable Pages for the `main` branch, root (`/`). `.nojekyll` is included. The page is static and needs no build command.

### Vercel
Import this repository and use the **Other** framework preset. Leave build command blank; output directory `.`.

When a public deployment URL is known, rebuild metadata with:

```bash
SITE_URL=https://your-domain.example python3 build.py
```

Replace the example with the actual HTTPS deployment origin. `cover.png` is the Open Graph image (1200 × 630).

## Notes on verification (22 December 2026)

- Responsive, Hash Agile, Kovai.co, Cartrabbit and Soliton show role listings on official career pages or official career systems.
- iamneo has recent employer-posted and job-board listings for Customer Success and trainer roles, but its supplied Keka careers portal could not be independently read; it is labelled **Recent Openings Listed**.
- AppViewX’s official contact page confirms its Tidel Park Coimbatore office. Its accessible careers page did not expose a specific current Coimbatore vacancy; it is labelled **Check Careers Page**.
- Several official career sources publish city-only locations, not public street addresses. The site states this rather than inventing an address.
- LinkedIn links open a company + HR / Talent Acquisition + Coimbatore People search. LinkedIn may require sign-in and results depend on its current search ranking.
- Logos are loaded from company-domain favicon endpoints; if a logo cannot load, a lettermark fallback is shown.
