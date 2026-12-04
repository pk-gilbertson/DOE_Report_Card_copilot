# React Report Card proposal

This package is a proposal build that reads the real normalized files already in the repository:

- `data/state.json`
- `data/schools.json`

## GitHub Pages

Upload `index.html`, `app-react.js`, and `styles.css` to the repository root while keeping `data/`. The prototype imports React from `esm.sh`; production ServiceNow should bundle approved dependencies or replace the prototype charts with Power BI.

## Visualization basis

The React components use SVG/CSS patterns aligned with the React Graph Gallery's React + D3 examples: horizontal bars, part-to-whole donut, and time evolution. Every selected visual has a direct Power BI equivalent: clustered/stacked bar, donut, line/column trend, card, and table.

## Wireframes

The `wireframes/` folder contains annotated 4K PNGs for desktop and mobile pages. `INTERACTION-STATES.md` defines filters, chips, saved views, and URL behavior.
