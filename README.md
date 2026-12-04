# South Dakota School Report Card data-populated prototype

Static GitHub Pages package. No npm, Vite, React, `.github` folder, workflow, API key, or server is required.

## Deploy
1. Back up the current repository.
2. Extract this ZIP.
3. Upload the **contents** of the extracted folder to the repository root.
4. Verify `index.html`, `app.js`, `styles.css`, and `data/` are at the root.
5. Settings → Pages → Deploy from a branch → `main` → `/(root)`.
6. Hard-refresh after deployment.

## Local review
```bash
python -m http.server 8000
```
Open `http://localhost:8000/#home`.

## Data
`data/state.json` contains statewide All Students summaries for 2024–2025 and 2025–2026. `data/schools.json` contains 673 matched school records. Suppressed and blank source values remain null. The site does not estimate missing values.

The supplied 2024–2025 spending and improvement files are documented but not visualized as two-year trends because matching 2025–2026 files were not supplied.
