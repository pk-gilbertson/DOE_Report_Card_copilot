# Release test checklist

- [ ] `npm run lint` and `npm run build` pass without console errors
- [ ] Every required hash route loads and refreshes
- [ ] Keyboard-only operation; Escape closes menu and focus returns
- [ ] NVDA/Firefox and VoiceOver/Safari smoke tests
- [ ] 320, 375, 430, 768, 1024, 1280, 1440, 1920 widths; no page overflow
- [ ] 200% text resize and reduced-motion preference
- [ ] Automated axe scan and Lighthouse: performance 90+, accessibility 100 target
- [ ] Contrast, headings, landmarks, labels, errors, status announcements
- [ ] Chart summary, legend, values, table and CSV download
- [ ] Meaningful alternative text; decorative visuals hidden
- [ ] GitHub Pages repository base path and HashRouter links
- [ ] Mock-data notice on every data page; official-source link works
- [ ] Asset/source inventories complete; no private/protected/student records
- [ ] Forms labeled as demonstrations and do not submit/store values
- [ ] SEO metadata, robots, sitemap, canonical placeholders reviewed
- [ ] Production CSP and privacy review completed
