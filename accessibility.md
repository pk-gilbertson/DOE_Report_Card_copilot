# Accessibility

## Target
WCAG 2.1 Level AA, ADA Title II web expectations, and Section 508-aligned development.

## Components reviewed
Government banner, header/navigation, mobile drawer, search, filters, cards, charts and equivalent tables, data notices, accordions/details, footer, and print view.

## Keyboard procedure
1. At 100% and 200% zoom, use Tab/Shift+Tab through every control. 2. Confirm visible focus, logical order, Enter/Space activation, and no traps. 3. Open the mobile menu; press Escape and confirm focus returns to its button. 4. Operate filters, disclosures and links without a pointer.

## Screen-reader procedure
Test current NVDA + Firefox and VoiceOver + Safari. Confirm route titles, landmarks, headings, labels, result counts, tables, link purpose, chart summaries, and suppression explanations.

## Contrast and reflow
Verify text and component contrast with an automated checker and manual sampling. Test 320, 375, 430, 768, 1024, 1280, 1440 and 1920 CSS pixels; test 200% text zoom and reduced motion.

## Known limitations
Recharts tooltips need production assistive-technology validation. Generic pages, mock forms, map placeholder and language control are incomplete demonstrations. Focus trapping in the mobile drawer is not yet implemented; background content remains reachable.

## Report issues
Use the prototype Help page, then replace the placeholder with an approved accessible support channel. Include page, browser, assistive technology, expected behavior and observed behavior.
