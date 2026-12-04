# South Dakota Department of Education Public Portal Prototype

A static React prototype exploring a modern, ServiceNow-inspired public education portal. It balances public service, communication, and accountable presentation of education data. It is **not an official website**.

## Stack
React, JavaScript, Vite, React Router (HashRouter), Recharts, Lucide React, local JSON, CSS, GitHub Actions.

## Run locally
```bash
npm install
npm run dev
npm run lint
npm run build
npm run preview
```

## GitHub Pages
The project uses `HashRouter`, so route refreshes work under a repository subdirectory without a server fallback. The workflow sets `BASE_PATH` to `/<repository-name>/`; Vite uses `./` locally. Enable **Settings → Pages → Source: GitHub Actions**, then push to `main`.

For a custom domain, copy `public/CNAME.sample` to `public/CNAME`, replace the placeholder, configure DNS, and change canonical and sitemap URLs. Do not commit a real domain until approved.

## Content and data
All report-card values are realistic mock data, labeled wherever displayed. Replace files in `src/data/` only after validating definitions, years, suppression rules, and approvals. Keep the metadata object and update `status`, retrieval date, and source. Page content is in `src/App.jsx`; production work should move it to a governed CMS or structured content layer.

## Images
No third-party images are copied. CSS-generated abstract placeholders avoid uncertain reuse rights. Replace only with approved, optimized local assets and update `asset-sources.md`.

## Accessibility
Target: WCAG 2.1 AA, ADA Title II expectations, and Section 508-aligned practices. Includes semantic landmarks, skip link, keyboard navigation, focus styles, reflow, reduced motion, chart summaries/tables, form labels, data notices, and axe in development. See `accessibility.md`.

## Prototype limitations
Generic content pages are intentionally lightweight; search currently prioritizes schools; map/location, form submission, multilingual content, real contacts, editorial workflow, analytics, and official data integration are placeholders. Recharts SVG interaction should receive additional screen-reader testing. TODO comments identify approval needs.

## Recommended production architecture
Use an approved public CMS or ServiceNow content/data integration, a governed data publication pipeline, CDN, automated accessibility and visual regression tests, content security headers at the host, privacy-reviewed analytics, and editorial approval workflows.

## Security and CSP
No secrets, trackers, personal-data storage, backend, or live form submission. Recommended header: `default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self'; connect-src 'self'; frame-ancestors 'none'; base-uri 'self'; form-action 'self'`. Validate against final hosting and remove allowances where possible.

## Troubleshooting
- Blank Pages site: confirm Pages uses GitHub Actions and workflow completed.
- Missing assets: keep Vite base configuration and workflow `BASE_PATH` unchanged.
- Deep link: include `#/`, for example `/#/schools`.
- Build mismatch: use Node 20 and `npm ci`.
- To prevent indexing during review, deploy behind access control when possible; otherwise temporarily change `robots.txt` to `Disallow: /` and add `noindex` metadata. Restore before production.
