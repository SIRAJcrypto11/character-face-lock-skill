# Face-lock workflow

The goal: one character, one face, many expressions. The face is anchored to a
single approved portrait, the **face-lock**. Every new expression is generated
from that file, never from another expression.

## 1. Create the face-lock (only when the character is new)

Prompt for a neutral bust portrait, one character only:

```
3D blocky blind-box toy style character, upper body portrait, facing the camera
straight on, neutral calm expression with a slight closed-mouth smile, eyes open
and looking at the camera, arms relaxed out of frame.
<character description from characters.json>
Outfit: <outfit from characters.json>
Clean soft white background with a faint grid, soft even studio lighting.
Plain white ID badge on the chest, blank card, no logo yet.
No text, no letters, no watermark, no other people.
```

Generate 2 to 4 candidates, show them to the user, and let the user pick one.
Only the approved portrait becomes the face-lock. Save it as
`assets/<brand>/<character>/<character>-face-lock.png` and never overwrite it.

Why a bust: the face gets the most pixels, so it carries the strongest identity
signal into every later generation.

## 2. Generate one expression

1. Build the prompt with `scripts/make_prompt.py` (it already contains the
   character description, outfit, pose text, style and negative rules).
2. Send it with the face-lock as the reference image (`image1`), input fidelity
   high, size 1024x1536 (2:3 portrait).
3. One call generates one expression. Do not ask for a multi-pose sheet.
4. Tell the user the credit cost before a batch. Each image costs credits; if
   the tool returns 429 credits exhausted, stop, report it, and resume later
   with the same prompt.

Pose text formula (arm and hands) + (head and eyes) + (mouth and brows) +
(weight and legs). Example: "She clasps both hands together in front of her
chest, eyes sparkling, big bright smile, leaning slightly forward with
excitement, one heel lifted."

## 3. QA gate

Open every generated image before accepting it. Reject and regenerate on any
failed line; do not try to fix a face with a follow-up edit.

| Check | Pass condition |
| --- | --- |
| Identity | Same face shape, eyebrows, eye shape and color, nose, hairline and hair color as the face-lock |
| Skin | Fair light porcelain, not pink or red, not darker than the lock |
| Hair | Nish: short black tufts styled up, no bangs. Naya: high ponytail, side-swept fringe, no bangs on the forehead |
| Outfit colors | Nish: light sky-blue jacket, white tee, navy blue chinos. Naya: white blouse, navy vest, straight navy skirt (not pleated) |
| Shoes | Plain white sneakers, no letters, not black |
| Framing | Full body head to toe, both shoes visible, centered, nothing cropped |
| Expression | Face matches the pose and is not stiff; eyes and mouth agree |
| Extras | No text, no watermark, no extra logos, no other people, one character only |
| Companion | Cyan cube either present near the shoulder or absent, never duplicated |

## 4. Brand the badge

Generated images come out with a blank white card on the lanyard. The logo is
composited locally with Pillow, so it costs no credits and is pixel exact.

```bash
# single image, auto-detect the badge
python scripts/add_logo_to_badge.py --image raw.png \
  --logo assets/snishop/logo-snishop-mark.png --out final.png

# single image, manual box (use when an arm or prop covers the frame)
python scripts/add_logo_to_badge.py --image raw.png \
  --logo assets/snishop/logo-snishop-mark.png --out final.png \
  --box 498,833,555,893 --frame blue

# batch
python scripts/add_logo_to_badge.py --manifest assets/snishop/badge-boxes.json \
  --logo assets/snishop/logo-snishop-mark.png --out-dir out/
```

How the box is read:

- `box` is `x0,y0,x1,y1` in pixels on the full 1024x1536 image and encloses the
  whole badge, frame included.
- `frame blue` (Nish): the white card sits inside a blue frame. The card rect is
  the box inset by 10 percent on every side.
- `frame silver` (Naya): the box includes the metal clip on top, so the card
  rect starts 30 percent down from the top of the box.
- The logo is scaled to 76 percent of the card's shorter side, centered, tinted
  by the card's own shading, and composited at 97 percent opacity.

How to get a manual box: crop around the badge at 3x zoom, read the pixel
coordinates of the frame corners, and write them into the manifest. A quick
way to verify is a zoomed crop sheet: crop 156 px around the box center for
every output and review them side by side.

## 5. Deliver

- Save finals as `<character>-<NN>-<expression>.png` in `output/<project>/final/`.
- Build one labeled contact sheet per character with `scripts/contact_sheet.py`.
- Keep the zoomed badge check image next to the contact sheet.
- Copy the approved face-lock and finals back into the skill assets so the next
  session starts from the same lock.

## 6. Troubleshooting

| Symptom | Fix in the prompt |
| --- | --- |
| Chinos turn light blue | Name them: `navy blue chinos`, and keep `outfit colors identical to the reference` |
| Shoes turn black or get letters | `plain white sneakers without any letters, no text on shoes` |
| Bangs appear on Naya | `no bangs covering the forehead, hair pulled back in a high ponytail with a side-swept fringe` |
| Skirt becomes pleated | `straight navy knee-length skirt, not pleated` |
| Feet cropped | `full body from head to toe, standing at a distance so both shoes are visible` |
| Skin turns pink or red | `fair light porcelain skin, not pink, not dark, same skin tone as the reference` |
| Face looks like a different person | Regenerate from the face-lock with the same prompt; do not edit the failed image |
| Two characters in one image | `one character only, no other people` |
| Badge missing or hidden | Regenerate with `white ID badge clearly visible on the chest`; if an arm covers the frame, use a manual box |
| 429 credits exhausted | Stop generating, tell the user, resume later with the identical prompt |
