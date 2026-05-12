# Thumbnail Visual Review Skills

This repository contains the `thumbnail-visual-review` Codex skill.

Use it when reviewing screenshots, smoke-test artifacts, visual diffs, map images, crops, overlays, or directories of images. The workflow is simple: generate compact sampled thumbnails first, optionally build a contact sheet for broad scanning, then inspect the original images only where detail matters.

## For Users

Visual review often fails in two opposite ways: full-resolution screenshots are too large to compare quickly, while single resized previews hide the sampling artifacts that can change what an agent notices. This skill gives you a repeatable thumbnail-first review flow.

Why use it:

- It writes per-image sampled thumbnails first, so generated artifacts stay focused by default.
- When requested, it turns many images into one contact sheet, so layout and composition issues stand out quickly.
- It supports `4x4` thumbnails for broad review and `2x2` thumbnails for closer follow-up.
- It compares `mean`, `median`, `box`, and `nearest` sampling so texture noise, aliasing, and unlucky source pixels are easier to spot.
- It warns when an image is already below `100x100`, where thumbnail review is usually unnecessary.
- It keeps generated review artifacts out of your project unless you explicitly choose an output directory inside it.

Quick use without installing the skill:

```bash
cd thumbnail-visual-review
python3 scripts/thumbnail_contact_sheet.py path/to/images --out-dir /tmp/thumbnail-visual-review-4x4 --block-size 4 --methods mean median box nearest
```

For a closer pass:

```bash
cd thumbnail-visual-review
python3 scripts/thumbnail_contact_sheet.py path/to/images --out-dir /tmp/thumbnail-visual-review-2x2 --block-size 2 --methods mean median box nearest
```

To generate a contact sheet as well, add `--contact-sheet` to either command.

Outputs:

- `manifest.json`: a machine-readable input/output index.
- `sampling/<NxN>/`: per-image thumbnails for each method.
- `contact-*.png`: optional review contact sheet, only when `--contact-sheet` or `--contact-name` is provided.

Dependencies:

- Python 3.
- Pillow, only when running the thumbnail scripts or self-tests.

Install the script dependency in a virtual environment from the repo root when you need to run the scripts:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r thumbnail-visual-review/requirements.txt
```

Run the source checkout self-test:

```bash
python -m unittest discover -s tests -p 'test_*.py'
```

## For Agents

Install the skill by using `$skill-installer`, or by copying or linking the `thumbnail-visual-review/` directory into the active Codex skills directory.

Recommended Codex install prompt:

```text
Use $skill-installer to install the skill from GitHub repo Kingwl/thumbnail-visual-review-skills at path thumbnail-visual-review.
```

After installing, restart Codex to pick up new skills.

Recommended copy install:

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R thumbnail-visual-review "${CODEX_HOME:-$HOME/.codex}/skills/thumbnail-visual-review"
```

Recommended symlink install for local development:

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
ln -sfn "$(pwd)/thumbnail-visual-review" "${CODEX_HOME:-$HOME/.codex}/skills/thumbnail-visual-review"
```

Validate a source checkout:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r thumbnail-visual-review/requirements.txt
python -m unittest discover -s tests -p 'test_*.py'
python3 /path/to/skill-creator/scripts/quick_validate.py thumbnail-visual-review
```

Validate an installed skill directory with `quick_validate.py` against the installed `thumbnail-visual-review` folder. The repository-level `tests/` directory is for this source checkout and is not installed by `$skill-installer`.

`quick_validate.py` is bundled with `$skill-creator`; it is a Codex skill development check, not a runtime dependency of this skill.

Use `$thumbnail-visual-review` when the task asks for thumbnail-based visual review, screenshot triage, contact sheet generation, or a first-pass scan of many image artifacts. Prefer host-project tools when they already provide semantic crops, overlays, or scenario-specific screenshot reports; use this skill for generic image sets or as a portable fallback.

## License

MIT. See [LICENSE](LICENSE).
