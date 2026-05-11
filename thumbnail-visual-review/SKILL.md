---
name: thumbnail-visual-review
description: Generate and review thumbnail contact sheets for image sets. Use when reviewing screenshots, smoke-test artifacts, visual diffs, maps, crops, overlays, or directories of images; inspect 4x4/2x2 downsampled thumbnails first, compare mean/median/box/nearest sampling, then open full-resolution images only for text, alignment, and detail checks.
metadata:
  short-description: Thumbnail-first visual review workflow
---

# Thumbnail Visual Review

Use thumbnail contact sheets to judge composition and layout first, then open full-resolution crops only where detail matters.

## Quick Start

From this skill directory, generate a 4x4 multi-method thumbnail contact sheet:

```bash
python3 scripts/thumbnail_contact_sheet.py path/to/images --out-dir /tmp/thumbnail-visual-review-4x4 --block-size 4 --methods mean median box nearest
```

For finer detail, switch to 2x2 with the same method options:

```bash
python3 scripts/thumbnail_contact_sheet.py path/to/images --out-dir /tmp/thumbnail-visual-review-2x2 --block-size 2 --methods mean median box nearest
```

The script accepts image files or directories. Add `--recursive` for nested directories.

Outputs:

- `contact-*.png`: review contact sheet.
- `manifest.json`: input/output index.
- `sampling/<NxN>/`: per-image thumbnails for each method.

If an input image has width or height below 100px, the script warns that thumbnail review may not be useful, but still writes outputs.

## Review Flow

1. Start with `--block-size 4` to scan overall composition, layout, object placement, blocking, major color conflicts, and hierarchy.
2. Compare methods when the result is ambiguous:
   - `mean`: default overall average.
   - `median`: suppress texture noise and isolated bright/dark pixels.
   - `box`: Pillow reference downsampling.
   - `nearest`: control view that can expose unlucky source-pixel sampling.
3. Use `--block-size 2` only when 4x4 exposes suspicious edges, alignment, occlusion, or local contrast problems.
4. Open the original image or crop only for text readability, precise edge alignment, sprite/collision fit, and small visual details.
5. Record visual issues in the host project's tracker or backlog as separate items. Do not merge unrelated visual defects into one note.

## Report Findings

When reporting back, include:

- The generated contact sheet path.
- Visual findings grouped by affected image or region.
- Which images need full-resolution follow-up, and why.
- If no issues are visible, say the review was thumbnail-level and note any details that still require original-image inspection.

## Script Self-Test

Run:

```bash
python3 scripts/test_thumbnail_contact_sheet.py
```

The tests generate temporary PNGs and verify output sizes, 4x4 and 2x2 multi-method CLI behavior, manifest contents, recursive directory handling, low-resolution warnings, and invalid-input failures.

## Boundaries

- Do not treat thumbnails as proof that text is readable or pixel alignment is correct.
- Do not submit generated contact sheets unless the host project explicitly wants review artifacts committed.
- Prefer host-project visual tooling when it already provides semantic crops, overlays, or scenario-specific screenshots; use this script for generic image sets.
