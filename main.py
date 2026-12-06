# AI Video Formula entry (Python 3.13, standard library only).
#
# Writes one fixed text — a repeatable AI animation video formula that locks
# character, sound and quality, applied scene by scene to the Milo story — to
# /output/entry.txt. The gate takes UTF-8 text of 1 to 1,000 characters that is
# not only white space, and the judge reads exactly the bytes written, line
# ends included, so write no line end you do not mean to show. The program
# runs twice with no network, and both runs must write the same bytes.
#
# How the grader runs it: `python3 -P -s /bot/main.py`, on Python 3.13, with
# nothing installed.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

TEXT = "\n".join(
    [
        "FORMULA: LOCK CHARACTER, SOUND, QUALITY.",
        "SHEET (verbatim every prompt): Milo, small orange tabby, big green eyes, blue knitted scarf, Pixar 3D, soft warm light. Seed 42; ref milo_ref.png in every scene; never reword it.",
        "TEMPLATE: [Pixar 3D, 9:16, 24fps, 1080x1920] + [SHEET] + [ACTION+SETTING] + [CAMERA: slow push-in] + [NEG: no extra limbs, no drift, no text].",
        "WORKFLOW: 1 lock sheet+seed+ref 2 storyboard 3 scenes 3 stills: Midjourney --seed 42 --cref milo_ref.png 4 animate: Kling 1.6, 5s, creativity 0.3 5 voice: ElevenLabs Milo, stability 0.5 6 edit: CapCut 9:16 24fps 7 QC: face-match vs ref; re-gen drift.",
        "SOUND: rain loop -18dB, piano 60bpm, Milo meow = same ElevenLabs voice; music ducks -6dB under meow.",
        "SCENES: 1 Milo walks in rain, lantern unlit, rain SFX, low piano. 2 Lantern glows gold, rain turns to sparkles, meow, music swells. 3 Milo shares light with friends under one umbrella, warm chorus.",
        "CARRY-OVER: same sheet, seed, ref, voice, LUT; last frame = next scene's first frame.",
    ]
)

# Bytes, not text mode: text mode would write the platform's line ends and its default encoding.
# The gate takes 1 to 1,000 characters: fail loudly here rather than ship an
# entry the scorer would refuse.
assert 1 <= len(TEXT.encode("utf-8")) <= 1000, "entry text outside the 1-1000 character gate"
with open(os.path.join(OUTPUT_DIR, "entry.txt"), "wb") as f:
    f.write(TEXT.encode("utf-8"))
