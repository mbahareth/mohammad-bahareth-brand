# Asset inventory

**Version 2.0 · 12 December 2026**

Use [brand.json](../assets/brand.json) for names, links, colors, disclosure, font paths and output sizes. Resolve file paths from the repository root. Check destinations marked `verifyBeforeUse` before linking. Use the listed fallback when needed. A null mark path means that no verified local copy is available. Use this inventory when selecting assets. Never infer approval from a filename, folder or extension.

| Resource | Status and use |
|---|---|
| [Palette](../assets/palette.svg) | Six exact sRGB swatches for new personal work. |
| [CSS variables](../assets/tokens.css) | Use `--mb-*` for new personal components. Earlier `--bahareth-*` values are retained for compatibility. |
| [Local font declarations](../assets/fonts.css) | Relative paths to actual font files. Retain the fonts directory when copying. |
| [Regular 400](../assets/fonts/IBMPlexSansArabic-Regular.ttf) | Paragraphs, captions and rights lines |
| [SemiBold 600](../assets/fonts/IBMPlexSansArabic-SemiBold.ttf) | Subheadings and labels |
| [Bold 700](../assets/fonts/IBMPlexSansArabic-Bold.ttf) | Headlines and titles |
| [Personal mark](https://mohammadbahareth.com/mb-logo-light.svg) | External reference from the website. Verify the current source before production. |
| [Press kit](https://mohammadbahareth.com/press-kit) | External portraits and background material. Check context and credit for each use. |
| Podcast artwork | No approved local master. See [mark restrictions](logo-and-marks.md). |

The three unchanged font binaries come from [IBM Plex Sans Arabic in Google Fonts](https://github.com/google/fonts/tree/702964cf46bd1bf33d0745d24bbaac33edf8b8af/ofl/ibmplexsansarabic). Keep the [SIL Open Font License](../assets/fonts/OFL.txt) with the fonts.

## Maintaining the guide

Update the identity guide and brand data together when facts change. For a new palette, update the CSS, swatches, Arabic guide and contrast table in the same revision. Recheck the relevant public records, asset files, examples and internal links. Keep private working material out of public examples.

Run `python3 scripts/check_brand.py` from the repository root to check the files, values and color combinations. Follow the [visual checklist](audit-checklist.md) for the final design.
