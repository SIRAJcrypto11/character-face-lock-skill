# SNISHOP brand and character rules

## Brand in one line

SNISHOP (PT SNISHOP NETWORK INDONESIA) builds digital and ERP solutions for
Indonesian businesses: POS, inventory, finance, HR, CRM and an AI assistant.
Positioning: one integrated system for UMKM up to enterprise. Website
snishop.com, product at erp.snishop.com. ERP Business starts at Rp149.000 per
business per month, Enterprise is custom. The brand claims 200+ active ERP
users and experience since 2018; do not invent other numbers.

## The duo

| | Nish | Naya |
| --- | --- | --- |
| Role | Calm explainer, simple analogies, one step at a time | Precise and careful, data, steps, small details |
| Voice | "Anggap aja stok itu seperti saldo tabungan..." | "Ada tiga langkah. Pertama..." |
| Look | Short black hair styled up, light sky-blue jacket, white tee, navy blue chinos, white sneakers | High ponytail with side-swept fringe, white blouse, navy vest, straight navy skirt, white sneakers |
| Badge | White card in a blue frame on a royal blue lanyard | White card with a silver clip on a royal blue lanyard |
| Signature line | "Tenang, satu per satu." | "Rapi itu enak." |

Shared tagline: **"Nish & Naya, teman satu sistem kamu."**

Companion: **Satu**, a small floating cyan cube with rounded edges, the AI
assistant. It appears near the shoulder or not at all, never two of them.

Both characters are original SNISHOP property, designed 30 December 2026. They
are deliberately different from other brands' mascots: no beanie, no striped
shirt, no shorts, no sneakers with letters, no dark skin, no copying of the
blocky characters from other reference decks. Keep it that way when generating.

## Visual identity rules

- Style: 3D blocky blind-box toy, soft matte clay-like plastic, clean beveled
  edges, soft studio light, white background with a faint grid.
- Skin: fair light porcelain, not pink, not dark.
- Identity marks: royal blue lanyard plus white ID badge with the blue SN
  monogram, on every full-body image. That badge is the brand signature.
- One image equals one character. Never put both characters in one generated
  image; compose them in the layout tool when a scene needs the duo.
- No text inside generated images. Copy is added in the design tool.
- Palette: SNISHOP blue (#1F5BFF family), navy, white, cyan for Satu.

## Logo and badge specs

- Logo files: `assets/snishop/logo-snishop-mark.png` (blue SN monogram on
  transparent, 256x256) and `logo-snishop-wordmark.webp` (horizontal wordmark,
  400x96). Both come from snishop.com.
- The monogram goes on the white card, centered, at 76 percent of the card's
  shorter side, tinted by the card shading so it reads as printed, not pasted.
- Frame type matters for the offset: blue frame inset 10 percent on all sides;
  silver clip frame starts the card 30 percent down from the top of the box.
- If an arm, hand or clipboard covers the badge frame, pass a manual `--box`.
  Verified boxes for the 16 shipped poses live in `badge-boxes.json`.
- If a new logo version is supplied, re-run the batch manifest with the new
  logo file; no regeneration of images is needed.

## Content use

- Nish suits explanation, education and calm objection handling.
- Naya suits checklists, audits, numbers and precise how-tos.
- Pair poses with intent: thinking and skeptical for problem and myth content,
  explaining and presenting for demos, thumbsup and clipboard for CTA,
  celebrating for client stories, surprised and confused for hooks and FAQ.
- Do not claim results (revenue lift, efficiency percentages) in captions or
  overlays without client data and written permission. The Wafi Management
  material must stay factual and cleared for publication.

## Files

```
assets/snishop/
  characters.json        profiles and built-in pose text for make_prompt.py
  badge-boxes.json       verified badge boxes for the 16 shipped poses
  logo-snishop-mark.png  badge monogram
  logo-snishop-wordmark.webp
  nish/ nish-face-lock.png + nish-01..08 png (lossless 1024x1536)
  naya/ naya-face-lock.png + naya-01..08 png (lossless 1024x1536)
  nish-all-poses.png, naya-all-poses.png
```
