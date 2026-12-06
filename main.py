"""Best AI Video Formula for Animation: Milo LOCK-3.

Writes the formula to /output/entry.txt (1-1000 chars, UTF-8).
Pure stdlib. No network, no assets needed: the entry is the text.
"""

import os

ENTRY = (
    "MILO LOCK-3 FORMULA\n"
    "Template: [Pixar 3D, 1080x1920, 9:16, 24fps] + [Milo: small orange tabby, "
    "big green eyes, blue knitted scarf] + [action] + [place, warm light] + "
    "motion 5/10, slow push-in. Seed 424242, ref milo_ref.png every scene.\n"
    "Workflow: 1) Midjourney v7 sheet: front/side/back. 2) Lock sheet+seed+ref. "
    "3) Pika 2.2 image-to-video, 5s/scene. 4) ElevenLabs voices, CapCut mix. "
    "5) Reject any frame where scarf or eyes change; regenerate, same seed.\n"
    "Character: same Milo line verbatim in every prompt; seed 424242; ref image opens every scene.\n"
    "Sound: Milo = one warm voice (ElevenLabs, stability 45%); rain -18dB, "
    "piano 72bpm C-major, same meow clip.\n"
    "Quality: one style only, no cut inside a scene; last frame = next scene's "
    "first frame.\n"
    "Scenes: 1) Milo walks in gentle rain, lantern unlit. 2) Lantern glows gold, "
    "rain turns to sparkles. 3) Milo shares the light with friends under one "
    "big umbrella.\n"
    "Carry-over: sheet+seed+ref+voice+style travel together; change one, "
    "restart the scene."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
