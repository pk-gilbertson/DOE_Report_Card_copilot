# Drag-and-drop GitHub Pages edition

This version requires no npm, Vite, React build, `.github` folder, workflow, or server.

## Publish
1. Delete the existing repository contents, or use a new repository.
2. Upload the **contents of this folder** to the repository root. Do not upload the containing folder itself.
3. Confirm the repository root contains `index.html`, `app.js`, `styles.css`, and `data/`.
4. In GitHub: Settings → Pages → Build and deployment → **Deploy from a branch**.
5. Select branch `main`, folder `/(root)`, then Save.
6. Wait for the Pages deployment, then hard-refresh the site.

The site uses hash routes such as `#schools`, so refreshes work on GitHub Pages. All asset paths are relative and work under a repository subdirectory.

## Important
This is a prototype. Data is sample data and must not be used for reporting or decisions. Forms are nonfunctional. Replace content and data only after approval.
