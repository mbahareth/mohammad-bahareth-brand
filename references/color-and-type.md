# Color and type

Use the six colors below for new personal work. Keep the original colors of photographs, covers, logos and partner artwork. For a change to an existing site, inspect its current theme first.

![The six personal colors in order from ink to emerald](../assets/palette.svg)

| Token | Hex | Best use | Contrast with ink | Contrast with paper |
|---|---|---|---:|---:|
| Ink | `#090909` | Body on paper, covers, button text on emerald | — | 18.46∶1 |
| Paper | `#F4F7F5` | Reading pages, titles on ink | 18.46∶1 | — |
| Muted | `#AAB5B0` | Captions on ink | 9.43∶1 | 1.96∶1 |
| Border | `#2F3935` | Secondary text on paper, decorative dividers on ink | 1.67∶1 | 11.08∶1 |
| Teal | `#19AAA7` | Links with underlines on ink | 6.97∶1 | 2.65∶1 |
| Emerald | `#48C184` | One point of emphasis on ink, buttons with ink labels | 8.76∶1 | 2.11∶1 |

Ratios use sRGB relative luminance for solid colors, shown to two decimals. Test the actual rendered background and use unrounded ratios for pass or fail. Photos, transparency and gradients can change the result.

**On paper** use ink for body text, underlined links and focus outlines. Use border for secondary text. Teal, emerald and muted all fall below 3∶1 on paper.

**On ink** use paper for titles, muted for secondary text and teal for underlined links. Use a visible emerald focus ring with an ink gap. Border on ink is decorative only. Pair a status color with a word or icon.

For digital work, target [WCAG 2.2 AA text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) of 4.5∶1 for normal text and 3∶1 for large text (at least 18 pt regular or 14 pt bold). Use at least 3∶1 against adjacent colors for [essential visual cues and graphics](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html). Proof print separately.

## Typography

Use **IBM Plex Sans Arabic** for Arabic and English personal materials. The [font inventory](manifest.md) includes three real weights. Embed used weights in PDFs. Avoid simulated bold, artificial letter spacing in Arabic, fully justified paragraphs and line breaks that separate a name from its mark.

| Use | Print starting size | Digital starting size | Weight |
|---|---:|---:|---|
| Title | 32–40 pt | 36–48 CSS px | Bold 700 |
| Section | 18–22 pt | 24–30 CSS px | SemiBold 600 |
| Body | 11–12 pt | 16–18 CSS px | Regular 400 |
| Caption | 10 pt | 14–16 CSS px | Regular 400 |

Use 1.55–1.65 line spacing for body copy. Increase space for Arabic diacritics if needed. Align to the start of the reading direction. Use generous margins, visible paragraph breaks and short headings. Prefer one column for long reading.

## Implementation

Load [fonts.css](../assets/fonts.css) with [tokens.css](../assets/tokens.css) for new personal components. Use `--mb-background`, `--mb-text`, `--mb-secondary`, `--mb-link`, `--mb-focus`, `--mb-button` and `--mb-button-text`. The default is light. Set `data-mb-theme="dark"` on a dark panel. Use `data-mb-theme="light"` to restore a reading panel inside it.

Use semantic markup and native shaping. Keep Latin terms together when they interrupt an Arabic sentence.

```html
<p lang="ar-SA" dir="rtl">
  محمد باحارث، مبتكر نموذج الأهداف
  <bdi dir="ltr" lang="en">Goal Model Canvas™</bdi>
</p>
```

## Earlier editions

The eight original `--bahareth-*` colors, 135° cyan–teal–lime gradient, font and URL remain in the stylesheet for 1.3 templates. Preserve these for an explicitly requested reprint. Keep the gradient on a cover, rule or logo plate, lime below roughly 5% of the design and long text charcoal on the original paper. The new palette has no mandatory gradient. Do not blend the two sets or import a site's gold, navy or display fonts into personal stationery.
