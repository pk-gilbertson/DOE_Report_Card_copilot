# South Dakota School Report Card interactive prototype

A static, Pathways-inspired and ServiceNow-grounded prototype with five experiences:

1. Report Card search
2. School explorer
3. School report-card profile
4. Review schools together
5. South Dakota education explorer

## GitHub Pages deployment

No npm, build, `.github` folder, workflow, API key, or server is required.

1. Back up the existing repository.
2. Extract this ZIP.
3. Upload the **contents** of the extracted folder to the repository root.
4. Confirm `index.html`, `app.js`, `styles.css`, and `data/` are directly at the root.
5. Settings → Pages → Deploy from a branch → `main` → `/(root)`.
6. Save and hard-refresh after deployment.

## Local review

```bash
python -m http.server 8000
```

Open `http://localhost:8000/#home`.

## Data coverage

Statewide trends include available reporting years through 2025–2026. School explorer/profile data in this static build uses the locally available 2020–2021 through 2023–2024 workbooks. Suppressed values remain unavailable.

## ServiceNow implementation map

- Search: configurable search widget or Data Broker-backed component
- Explorer: filter widget + repeating record cards
- Profile: record page with tabbed/accordion sections
- Review workspace: two record selectors + reusable measure table
- State explorer: native summary cards plus embedded Power BI for deeper analysis
- URL state: query parameters or portal route parameters
