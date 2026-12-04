# South Dakota School Report Card client-ready prototype

Static drop-in GitHub Pages edition. No npm, build, `.github` folder, workflow, API key, or server is required.

## Publish
1. Back up the existing repository.
2. Delete the current published files, or publish this package from a new branch.
3. Upload the **contents** of this folder to the repository root. `index.html` must be at the root.
4. In GitHub: Settings → Pages → Deploy from a branch → `main` → `/(root)`.
5. Save, wait for deployment, and hard-refresh.

## Local review
Run a simple local server because browsers may block JSON fetches from `file://`:
```bash
python -m http.server 8000
```
Open `http://localhost:8000/#home`.

## Rollback-safe sequence
1. Download a ZIP of the existing repository.
2. Create a branch named `client-ready-prototype`.
3. Upload this package to that branch and review locally or with a preview host.
4. Merge only after content, brand, accessibility, and data approval.
5. To rollback, restore the prior commit or switch Pages back to the previous branch.

## Important
No official statistics are included. Every visualization is labeled “Demonstration layout, data not loaded.” Connect only an approved directory and reporting source.
