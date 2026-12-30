---
name: character-face-lock
description: "Keep one 3D mascot character's face identical across many expressions, poses and branded assets. Use when generating new expressions or poses for an existing mascot from a single face-lock portrait, when a character's face drifts between images, or when branding a character's ID badge or outfit with a logo. Ships ready to use with the SNISHOP duo Nish and Naya: face-lock portraits, 16 finished poses, prompt profiles and a badge-logo compositor."
---

# Character face lock

Text-to-image drifts a face on every generation. This skill removes the drift:
you approve ONE neutral portrait (the face-lock), then generate every new
expression from that portrait as the reference image at high input fidelity.
The face stays the same person; only the expression, pose and props change.

## What is in this repo

| Path | What it is |
| --- | --- |
| `assets/snishop/nish/nish-face-lock.png` | Approved neutral portrait of Nish (the lock) |
| `assets/snishop/naya/naya-face-lock.png` | Approved neutral portrait of Naya (the lock) |
| `assets/snishop/nish/nish-0X-*.png` | 8 finished Nish poses, lossless PNG 1024x1536, badge already branded |
| `assets/snishop/naya/naya-0X-*.png` | 8 finished Naya poses, lossless PNG 1024x1536, badge already branded |
| `assets/snishop/nish-all-poses.png`, `naya-all-poses.png` | Contact sheets for review |
| `assets/snishop/characters.json` | Character profiles and built-in pose text |
| `assets/snishop/badge-boxes.json` | Verified badge pixel boxes for the 16 shipped poses |
| `assets/snishop/logo-snishop-mark.png` | Blue SN monogram placed on the ID badge |
| `scripts/make_prompt.py` | Builds the expression prompt from a profile |
| `scripts/add_logo_to_badge.py` | Composites the logo onto the white ID card |
| `scripts/contact_sheet.py` | Builds a labeled contact sheet for QA |
| `references/face-lock-workflow.md` | Full workflow, QA gate, troubleshooting |
| `references/expression-library.md` | Pose-writing formula, 16 poses, extra ideas |
| `references/snishop-brand.md` | Brand voice, character rules, badge and logo specs |

## Workflow

1. Read `references/face-lock-workflow.md` once before generating anything.
2. Pick the character. If there is no face-lock yet, create and approve one first.
3. Build the prompt:

   ```bash
   python scripts/make_prompt.py --character nish --pose-name thinking
   python scripts/make_prompt.py --character naya --pose "She yawns, covering her mouth with one hand..."
   python scripts/make_prompt.py --list
   ```

4. Generate ONE expression per image with the face-lock as `image1`, high input
   fidelity, portrait 1024x1536. One image equals one character, full body.
5. Run the QA gate. Regenerate anything that fails; never patch a bad face.
6. Brand the badge:

   ```bash
   python scripts/add_logo_to_badge.py --image raw.png \
     --logo assets/snishop/logo-snishop-mark.png --out final.png \
     --box 493,801,555,872 --frame blue
   ```

   Omit `--box` to auto-detect. Batch mode takes a manifest JSON
   (`--manifest assets/snishop/badge-boxes.json --out-dir out/`).
7. Build a contact sheet and check the badge zoom before delivering:

   ```bash
   python scripts/contact_sheet.py --out sheet.png --labels --dir final/
   ```

## Rules that keep the face locked

- Always generate from the face-lock file, never from a previously generated
  expression. Chaining expressions compounds drift.
- One image, one character, one expression. Do not ask for sheets or collages.
- Name the outfit colors in every prompt (`navy blue chinos`, `straight navy
  knee-length skirt`, `plain white sneakers without any letters`). The model
  drifts colors when the prompt only says "same outfit".
- Ask for `full body from head to toe, standing at a distance so both shoes are
  visible`. Cropped feet sneak in otherwise.
- End prompts with `no text, no letters, no watermark, no other people, no
  extra logos`. The badge logo is composited later, not generated.
- Image generation spends credits. Tell the user how many images you plan to
  generate before a batch, and stop on a 429 credits-exhausted error.

## Deliverables checklist

- Final PNGs named `<character>-<NN>-<expression>.png` in a clean folder.
- Labeled contact sheet per character, plus a zoomed badge crop check.
- Face-lock portraits kept unchanged next to the outputs.
