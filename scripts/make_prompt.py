#!/usr/bin/env python3
"""Build a face-lock expression prompt for Nish or Naya (or any profile in characters.json).

Usage:
  python make_prompt.py --character nish --pose-name thinking
  python make_prompt.py --character naya --pose "She yawns, covering her mouth with one hand..."
  python make_prompt.py --character nish --pose-name celebrating --no-cube
  python make_prompt.py --list

The printed prompt is meant to be sent together with the character's face-lock
portrait as the reference image (image1) at high input fidelity.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DEFAULT_CHARS = os.path.join(ROOT, "assets", "snishop", "characters.json")

TEMPLATE = (
    "Use the exact same character from the reference image. {description} "
    "Outfit: {outfit} "
    "Expression and pose: {pose} "
    "{cube}"
    "Full body from head to toe, standing at a distance so both shoes are visible, "
    "centered in frame, facing the camera. "
    "3D blocky blind-box toy style, soft matte clay-like plastic, clean beveled edges, "
    "soft studio lighting, clean soft white background with a faint grid, soft shadow under the feet. "
    "Keep the face, hairstyle, skin tone, body proportions and outfit colors identical to the "
    "reference image; do not change the character identity. "
    "Expressive face that matches the pose, natural dynamic posture, not stiff. "
    "No text, no letters, no watermark, no other people, no extra logos."
)


def build_prompt(profile, pose, cube=True, companion=None):
    data = companion or {}
    cube_line = ""
    if cube:
        key = "cube_line_" + ("female" if profile.get("pronoun") == "her" else "male")
        cube_line = data.get(key, "") + " "
    return TEMPLATE.format(
        description=profile["description"].strip(),
        outfit=profile["outfit"].strip().rstrip(".") + ".",
        pose=pose.strip(),
        cube=cube_line,
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--character")
    ap.add_argument("--pose-name", help="pick a built-in pose from characters.json")
    ap.add_argument("--pose", help="free-form pose and expression text")
    ap.add_argument("--no-cube", action="store_true", help="leave out the floating cube companion")
    ap.add_argument("--chars", default=DEFAULT_CHARS)
    ap.add_argument("--out", help="write prompt to a text file instead of stdout only")
    ap.add_argument("--list", action="store_true", help="list characters and built-in pose names")
    args = ap.parse_args()

    data = json.load(open(args.chars, encoding="utf-8"))
    chars = data["characters"]
    if args.list:
        for key, prof in chars.items():
            print(f"{key}: {', '.join(prof['poses'].keys())}")
        return
    if not args.character or args.character not in chars:
        ap.error("--character must be one of: " + ", ".join(chars))
    profile = chars[args.character]
    if args.pose:
        pose = args.pose
    elif args.pose_name and args.pose_name in profile["poses"]:
        pose = profile["poses"][args.pose_name]
    else:
        ap.error("give --pose \"...\" or --pose-name one of: " + ", ".join(profile["poses"]))
    prompt = build_prompt(profile, pose, cube=not args.no_cube, companion=data.get("companion"))
    if args.out:
        with open(args.out, "w", encoding="utf-8") as fh:
            fh.write(prompt)
        print("ok", args.out)
    print(prompt)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:  # noqa: BLE001
        print("error:", exc, file=sys.stderr)
        sys.exit(1)
