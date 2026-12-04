# GitHub Pages deployment

This is an overlay for the existing repository. Keep the complete `data/` folder already deployed.

Replace at the repository root:

- `index.html`
- `app-react.js`
- `styles.css`

The demo imports React from `esm.sh`. That keeps the repository build-free, but an approved production implementation should bundle React locally or translate the components into ServiceNow UI Builder components.

Before publishing, run:

```bash
python verify_data.py
```

For a local browser review, start a local server rather than opening `index.html` through `file://`:

```bash
python -m http.server 8000
```
