# South Dakota School Explorer and Report Card

GitHub-ready React/Vite repository containing the complete Explorer and Report Card experience, normalized official data, reproducibility scripts, validation, definitions, provenance, and GitHub Pages deployment.

## Run
```bash
npm install
npm run validate:data
npm run dev
```

## Repository map
- `src/`: React application shell
- `public/`: complete browser experience and normalized JSON
- `scripts/`: normalization and validation tooling
- `validation/`: committed validation output
- `schemas/`: data contracts
- `provenance/`: source lineage
- `.github/workflows/`: Pages deployment

The interface provides report-card home, school search, School Explorer, school profiles, statewide data, trends, contextual school review, measure definitions, accessibility notes, and suppression handling. It does not create school rankings.
