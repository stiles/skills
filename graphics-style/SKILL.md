---
name: graphics-style
description: >-
  Personal editorial design standards for charts, maps and data graphics in D3,
  Matplotlib, Seaborn, Altair, CSS and chorokit. Use when creating or styling
  graphics, selecting palettes, setting typography, designing legends,
  annotating data or choosing map projections. 
metadata:
  short-description: Editorial chart and map design standards
---

# Graphics style

Apply these defaults across tools and formats. Adapt to the story, medium and existing project conventions rather than forcing uniformity.

## Guiding principles

- Show the data. Favor clarity, minimal decoration and purposeful visual hierarchy.
- Represent values honestly. Start bars at zero; choose meaningful domains for lines and scatterplots.
- Match chart type to the question: bars for comparisons, lines for trends, scatterplots for relationships. Avoid pies unless part-to-whole is the central point.
- Use color to encode meaning or emphasize a finding, not decorate. A single series normally uses one color.
- Prefer direct labels, concise annotations and readable horizontal text. Omit redundant legends and axis titles.
- Tell a story with sentence-case headlines, informative deks and annotations where useful.
- Cite sources, explain uncertainty and distinguish missing values from zero.

## Typography

Use Inter throughout, including maps. Fallback: system sans-serif or DejaVu Sans for Python. Verify the font is available before rendering.

| Element | Size (web) | Weight | Color |
|---|---:|---:|---|
| Headline | 18px | 700 | #262626 |
| Dek | 15px | 400 | #262626 |
| Chart title | 14px | 500 | #262626 |
| Standalone chart title | 16px | 700 | #262626 |
| Annotation | 12px | 400 | #262626 |
| Endpoint value | 12px | 700 | #262626 |
| Axis labels | 12px | 400 | #767676 |
| Legend labels | 12px | 400 | #262626 |
| Source / note | 12px | 400 | #666666 |

For static map figures, use 18pt titles, 12pt subtitles, 10pt bold legend titles and 9pt legend labels and sources as starting points. Adapt sizes to final display dimensions; do not equate pixels with points.

## Core colors

| Token | Hex |
|---|---|
| Primary | #11605E |
| Text | #262626 |
| Secondary text | #666666 |
| Axis labels | #767676 |
| Gridlines | #B1B1B1 |
| Baseline | #6E6E6E |
| No data | #E6E6E6 |
| Background | #FEFEFE |

## Palettes

Sequential ramps run from low to high. Lagoon is the default. Use the full ramp for six classes; resample across its range for other class counts. Avoid arbitrary truncation.

| Name | Colors (low → high) |
|---|---|
| Lagoon | `#E2F0ED` `#B5D9D3` `#7FBDB4` `#41978E` `#11605E` `#083B3C` |
| Pacific | `#E5EFF8` `#BDD6EA` `#88B5D6` `#508FBC` `#30658F` `#193D5C` |
| Ember | `#FCE9DF` `#F5C6B0` `#E99C7C` `#D66B4D` `#AD422C` `#70251E` |
| Ochre | `#FAF2D9` `#F0DFA5` `#DFC16A` `#C49B37` `#93701F` `#5E4616` |
| Fern | `#EAF1DF` `#CDDDB6` `#A4C18A` `#759F5D` `#4B783B` `#294C25` |
| Iris | `#F0EAF5` `#DCD0E8` `#BDA8D5` `#977CB9` `#70539A` `#493367` |

Diverging palettes run from negative/below to positive/above. Use Copper / Iris for neutral comparisons, Ember / Lagoon for signed change when semantically appropriate and the weather palettes for anomalies. Preserve the midpoint when resampling.

| Name | Colors (negative → positive) |
|---|---|
| Copper / Iris | `#9C451D` `#D68B4D` `#F1D2AD` `#F7F7F7` `#DCD2E9` `#A18AC4` `#62428D` |
| Ember / Lagoon | `#A53626` `#D66B4D` `#F2C3B1` `#F7F7F7` `#B5D9D3` `#41978E` `#11605E` |
| Temperature anomaly | `#254E80` `#6399C5` `#C1D9EC` `#F7F7F7` `#F4C6A8` `#E47D4F` `#B8322B` |
| Precipitation anomaly | `#713C85` `#AD80BA` `#E2D0E9` `#F7F7F7` `#D2E3BE` `#83B16E` `#326B3C` |

Categorical colors, in suggested order: `#11605E`, `#D08038`, `#477FAD`, `#8963A8`, `#C44E3D`, `#789B50`, `#D9B43B`, `#C17A9A`.

Use only as many categories as needed. Keep category colors consistent across related graphics. Use established semantic colors (e.g., political parties) when appropriate. Do not rely on color alone; check contrast, grayscale and color-vision accessibility at output size. These custom palettes are provisional, not validated accessibility scales.

## Charts

- Gridlines: #B1B1B1, 0.5px; use only those that aid reading. Avoid enclosing the plot in a border.
- Zero/reference baseline: #6E6E6E, 0.5px. Target 3–4 ticks on mobile and 4–5 on desktop.
- Default marks: #11605E. Endpoint dots: 4px radius, line-color fill, 1.5px white stroke; use only when useful.
- Spacing: 30px headline-to-dek, 25px dek-to-chart title, 15–20px baseline rhythm and 8px before source. Adjust for compact layouts and wrapping.
- Format units, dates and precision consistently. Use common scales across comparable small multiples.

## Maps

Prefer chorokit when already used by the project. Override its bundled Barlow font with Inter where supported.

- Project static geographic data before plotting: US Albers Equal Area (EPSG:5070) for CONUS, appropriate UTM for local extents; choose a suitable projection elsewhere.
- Use normalized rates rather than raw counts for choropleths when comparing prevalence or intensity.
- Choose meaningful fixed breaks when available; otherwise consider equal intervals, quantiles or natural breaks. Explain the classification when relevant. Prefer 5–7 classes and consistent breaks across comparable maps.
- Center diverging scales on a meaningful reference (often zero), with symmetric breaks by default. Use continuous scales when values warrant them.
- White polygon edges around 0.5pt; subtle boundary overlays #666666 around 0.4pt. Use white overlays on dark fills when clearer.
- Missing values: #E6E6E6 with a labeled No data swatch; use a hatch or distinct fill if the gray resembles valid values.
- Horizontal legend above or below map, left-aligned or centered. Explicit interval or boundary labels, compact units, #CCCCCC outline around 0.6pt, no tick marks.
- Keep basemap features subordinate. Bold primary place labels; use muted roads and rivers. Show parks only when relevant.
- Derive figure height from projected aspect ratio and layout bands. Typical static width 10–12 inches; margins roughly 0.5in horizontally and 0.4in vertically. Export raster figures at 300 DPI or vector when appropriate.

## Before delivery

Finish all planned edits, then render and inspect the graphic once at its intended sizes. Check clipping, overlap, typography, scale domains, units, legend correspondence, missing values, contrast and source attribution in that single pass. If something is broken, fix every problem together and recheck once. Do not re-render for minor polish; mention remaining issues instead. Prefer project-specific reusable style tokens over duplicated configuration.
