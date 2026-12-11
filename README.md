# South Dakota Education Report Card v2

Presentation-quality, no-build GitHub Pages prototype using a source-grounded 2021–22 pilot extract.

## Deploy
1. Upload the **contents of this folder** to the root of the GitHub repository.
2. In **Settings → Pages**, choose **Deploy from a branch**.
3. Select `main` and `/ (root)`.
4. Save. Open the Pages URL after deployment completes.

No `.github` folder, npm install, framework, API key, or build step is required.

## Replace the earlier package
Delete the older site files before uploading v2 so stale scripts are not retained. After deployment, hard-refresh with `Ctrl+Shift+R`.

## Local preview
```bash
python -m http.server 8000
```
Then open `http://localhost:8000`.

## Data scope
The site uses real published 2021–22 observations represented in the validated pilot extract. It includes South Dakota statewide records and selected Aberdeen district/school records. It does not invent missing CTE data or imply complete reporting parity.
