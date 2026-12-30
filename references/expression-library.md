# Expression library

## Pose-writing formula

A pose line has four parts. Missing a part is what makes a render look stiff.

1. Arms and hands: what each hand holds or does (point, open palm, fist, clipboard, tablet, hand on hip, hand on cheek, arms crossed, hands clasped).
2. Head and eyes: where the eyes look (camera, up and to the side, sideways), head tilt, wink.
3. Mouth and brows: smile, open smile, flat line, small o, smirk, raised brow, uneven brows.
4. Weight and legs: weight on one leg, one knee bent, one heel lifted, standing straight.

Then add one line of intent: `Expressive face that matches the pose, natural dynamic posture, not stiff.`

## Built-in poses (shipped in `assets/snishop/`)

| # | Pose name | Nish | Naya | Best for content pillar |
| --- | --- | --- | --- | --- |
| 01 | `thinking` | Tablet in left hand, finger on chin, eyes up | Tablet in left hand, finger on chin, gentle smile | Business education, problem framing |
| 02 | `explaining` | Points up with right index, left palm open | Points up, left hand on hip | Product demo, how-to |
| 03 | `thumbsup` | Winks, big thumbs up, happy grin | (not shipped for Naya; use `clipboard`) | Conversion, CTA |
| 04 | `surprised` | Both hands up near chest, wide eyes, small o | Hand on cheek, wide eyes, small o | Pain point hook, myth |
| 05 | `presenting` | Both arms open wide, palms up | Both arms open wide, palms up | Feature intro, offer |
| 06 | `celebrating` | Fist up, clipboard in other hand, eyes closed laugh | Clipboard up, waving hand, one knee bent | Client story, milestone |
| 07 | `skeptical` | Arms crossed, one brow up, flat mouth | Arms crossed, brow up, knowing smirk | Myth busting, objection handling |
| 08 | `confused` | Shrug, palms up, uneven brows | (Naya ships `clipboard` instead) | FAQ, common mistake |
| 08 | `clipboard` | (Nish ships `confused` instead) | Thumbs up, clipboard on hip, wink | Checklist, audit, CTA |

The 8th slot differs per character on purpose: Nish carries the shrug and
Naya carries the clipboard, so the duo covers nine expressions between them.

## Extra poses you can generate next

Pose text below works for either character. Swap the pronoun and add the
character's prop if the pose calls for one.

| Idea | Pose text |
| --- | --- |
| Waving hello | "She waves hello with her right hand raised at shoulder height, warm open smile, left arm relaxed, standing straight." |
| Yawning | "He covers his mouth with one hand while yawning, eyes half closed, other arm stretched out to the side, shoulders relaxed." |
| Worried | "She holds both hands together near her chin, eyebrows tilted up in worry, small frown, shoulders slightly raised." |
| Laughing hard | "He laughs hard with his head tilted back a little, one hand on his stomach, eyes squeezed shut, mouth wide open." |
| Facepalm | "She presses one palm to her forehead, eyes closed, small embarrassed smile, other hand on her hip." |
| Pointing to the side | "He points to his right with his right arm extended, looking at the camera with a raised eyebrow, other hand on his hip." |
| Listening | "She cups one hand behind her ear and leans forward slightly, eyebrows raised, curious smile." |
| Holding a phone | "He holds a smartphone up in his right hand at chest height, showing the screen toward the camera, pointing at it with his left index finger, proud smile." |
| Both hands up | "She raises both hands high in celebration, fingers spread, big open smile, eyes bright, standing on tiptoe." |
| Deep in thought | "He folds his arms with one hand on his chin, eyes looking down and to the side, lips pressed, serious thoughtful face." |

## Pose text checklist

- One prop per hand at most. Two props plus a gesture is where hands break.
- If a prop hides the badge, either skip the prop or accept a manual badge box.
- Keep hands away from the face unless the pose is about the face (thinking,
  surprised, facepalm); hands crossing the eyes change the likeness.
- Winks and closed-eye laughs are fine, but keep at least one shipped pose per
  character with both eyes open, for reuse in product overlays.
