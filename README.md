# Report Card Explorer update

This is an **overlay update** for the existing data-populated South Dakota School Report Card prototype.

## Why it is an overlay

The update reuses the existing normalized files:

- `data/state.json`
- `data/schools.json`

Do not delete the existing `data` folder.

## Install on GitHub

1. Back up the repository.
2. Keep the existing `data/` folder unchanged.
3. Replace the root `index.html`, `app.js`, and `styles.css` with the three files in this package.
4. Keep GitHub Pages configured for `main` and `/(root)`.
5. Hard-refresh the deployed site.

## Main change

Report Card Search, School Explorer, statewide exploration, and download tools are consolidated into one **Report Card Explorer** with three tabs:

1. Explore schools
2. Explore statewide measures
3. Build a download

The selected filters form a cohort, update visual summaries, and carry into CSV generation.
