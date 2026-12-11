# South Dakota Education Report Card pilot

A no-build, GitHub Pages-ready civic data prototype.

## Deploy
1. Upload the repository contents to the root of a GitHub repository.
2. In Settings > Pages, select **Deploy from a branch** and choose the root of `main`.
3. Open the generated Pages URL. No `.github` folder is required.

## Run locally
Use a simple local static server because browsers often block JSON fetches from `file://`:

```bash
python -m http.server 8000
```

Then open `http://localhost:8000`.

## Rebuild data preparation outputs
Place approved public files in `source-data/`, then run:

```bash
python scripts/build_public_extracts.py
```

## Scope
This package uses real, published 2021–22 values from the accessible source records for statewide results, Aberdeen 06-1, Central High School, C.C. Lee Elementary, and Holgate Middle School. It intentionally labels the package as a partial pilot extract. CTE/Perkins data was not accessible in the returned source set and is shown as unavailable, not simulated.
