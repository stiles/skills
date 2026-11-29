---
name: tiktok-safe-area
description: Design and validate TikTok slideshow graphics within a conservative UI-safe region, using a fixed header, stage and footer grid. Use when laying out 1080x1920 slides, quiz cards, map posts or carousels for TikTok, or when checking renders for wasted space, covered text or maps that jump between slides.
---

# TikTok safe-area design

## How TikTok shows a photo
- Design at 1080 × 1920 px (9:16). On a tall iPhone (470 × 1024 points) the photo fills the screen width, so 1 canvas px is about 0.435 phone points and the photo is 835.6 points tall.
- TikTok centers the photo vertically in the media area, the space between the status bar (y=72 pt) and whatever sits under the photo. When that area is shorter than 835.6 points, the top and bottom of the slide are cropped. Photo top in points = (area top + area bottom) / 2 − 417.8.
- The post view (Nov. 1, 2026) puts the caption in a black panel under the photo. The panel grows with the caption, so the crop does too:

| Caption | Panel starts (pt) | Visible canvas y | Search bar covers to |
| --- | --- | --- | --- |
| Title, two lines and a music line | 723 | 212..1708 | 320 |
| Title and two lines, no music line | 758 | 172..1748 | 280 |

- Both panel views center on canvas y≈1014. Center the content box there and it sits evenly between the search bar and the panel in either one.
- An older view (Oct. 29-30, 2026, seen right after posting) laid the caption over the photo, which sat at y=81..917 pt uncropped. Its page dots reach canvas y≈1621 and its caption covers everything below. Slides built for that view put the kicker under the search bar in the panel view, which is how the box was first measured wrong.
- These are screenshot-derived guides, not TikTok platform specifications. The layout changes without notice. When a post looks different on the phone than in the preview, screenshot it, measure where a known feature (a globe's edges, the background's end) lands and update the numbers before changing the design.

## Content box
Keep essential text, maps, labels, legends, scoring and source credits inside the content box. Backgrounds may bleed across the canvas.

- Standard: x=63..896, y=369..1659 (833 × 1290).
- Globe: x=30..930, y=379..1650 (900 × 1271).

Other app edges in canvas px, panel view with a music line:
- The slide counter covers y≈355..428 at x≥910.
- The button rail starts at x=928, from y≈1100 down.
- Viewer comments and liker avatars float over the left side of the photo. They can't be designed around.

## Zone grid
Place every element in one of three fixed zones. Do not let a map take "whatever space is left" after the text; that is how slides drift. Each zone set is centered on y=1014 from its own heights, with 12 px gaps and a 177 px footer.

| Zone | x | y | Size | Holds |
| --- | --- | --- | --- | --- |
| Header | 63..896 | 369..625 | 833 × 256 | Kicker, then a title of up to 2 lines, or 1 line and a dek |
| Stage | 63..896 | 637..1470 | 833 × 833 | The map or chart, nothing else |
| Footer | 63..896 | 1482..1659 | 833 × 177 | Cue pill or answer fact at the top, source at the bottom |

Globe posts use a second set with a one-line title, so the disk gets the header's second line:

| Zone | x | y | Size | Holds |
| --- | --- | --- | --- | --- |
| Header | 63..896 | 379..549 | 833 × 170 | Kicker, then a one-line title, or a flag and name |
| Stage | 30..930 | 561..1461 | 900 × 900 | The globe as a full disk |
| Footer | 63..896 | 1473..1650 | 833 × 177 | Cue pill and scoring line, or answer fact, then source |

The globe stage runs from the left margin to the rail's edge. Its right corners sit beside the rail, but a disk is empty there and is back inside x=928 where the rail starts.

The footer has room for one row above the source line. A prompt's scoring line ("1 pt country · 2 pts city") sits beside the cue pill, not under it; a longer one wraps to two lines there. An answer fact gets up to three lines at the smallest size.

Covers and scorecards center one stack in the band from the top of the header to the bottom of the stage and keep the footer for the cue and source.

Budget text by measured extents, not point size. In Avenir Next a line's box is about 1.37 × the size in pixels, so a 28pt kicker and a two-line 56pt title fill the 256 px header, and a kicker and one 56pt line fill 170 px.

## Layout rules
- Use one stage rectangle for every map slide in a post. A prompt and its answer must line up exactly, so the swipe reads as a reveal.
- Put the prompt's cue pill and the answer's fact in the same place: the top of the footer, under the map.
- Fit square subjects to the square stage. Draw a globe as a full disk. To make small countries bigger, move the viewpoint closer (a near-side perspective) instead of cropping the disk; a cropped disk in a square stage reads as an octagon.
- Keep the map big. When the footer runs out of room, rearrange the footer before shrinking the stage.
- Do not size a batch's map to its tallest header. Fix the header height and make titles fit it.
- Wrap titles to balanced lines so a two-line title does not end on one word. If a title still widows, rewrite it to one line.
- Keep layout identical across color themes. A theme changes colors only, never margins, type scale or panels.
- Keep the answer free of hints on the prompt. A source note that names the country belongs on the answer slide only.
- Keep answer facts short enough for the footer. If a fact or source runs past its lines, rewrite it.
- Prefer short headlines, high contrast and readable type. Export 1080 × 1920 PNG, sRGB.

## Validation
`validate.py` checks one image or a whole post.

```bash
python validate.py path/to/export.png
python validate.py path/to/export.png --layout elements.json
python validate.py path/to/post-dir/
```

- A single image checks the canvas size. With `--layout`, it reads `{"elements": [{name, x, y, width, height, essential}]}` and rejects essential boxes outside the content box. Pass `--grid globe` for the globe zones.
- A directory reads its `layout.json`, which lists `safe`, `zones` and `slides`, each with `file` and `elements` that carry a `zone`. The file's own `safe` and `zones` win over the defaults. It checks:
  - canvas size;
  - essential elements inside the safe box and inside their zone;
  - overlaps within a zone;
  - one stage rectangle across all map slides.

  It warns when map ink fills less than half of the stage.

The tiktoks repo writes this `layout.json` for layout 2 posts, with a `grid` key of `standard` or `globe`. Its zones come from `src/tiktoks/design/grid.py`, and `scripts/layout_review.py` draws them over a batch for review at phone size.

## Phone preview
The tiktoks repo's `scripts/preview/server.py` (http://localhost:8765) shows rendered carousels in a mock phone screen with TikTok's interface on top. Each view in `scripts/preview/overlays.json` has a `media` area in points; the preview centers and crops the photo in it the way the app does. Views labeled "Current:" are the caption-panel views; "Old:" views are kept for comparison. It swipes, compares two posts, shades what each view covers and re-renders a post. Add a new screenshot's measurements there when the app changes.

## Agent workflow
1. Build at 1080 × 1920 on the zone grid. Use `template.svg` as a Figma guide; lock the guide and zone layers and draw on top.
2. Keep every essential element inside its zone.
3. Validate the export or post directory.
4. Review the whole batch in the phone preview in a "Current:" view. Look for empty bands, maps that move between slides and text near zone edges.
5. Verify the final post in TikTok, because app overlays vary. Check again a day later; the view right after posting can differ from what viewers get.
