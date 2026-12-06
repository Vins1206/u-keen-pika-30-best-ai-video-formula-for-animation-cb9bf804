# Best AI Video Formula for Animation — Milo LOCK-3

[![make.fun](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Vins1206/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![Reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/Vins1206/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A compact, repeatable formula for AI animation video that locks character, sound and quality across every scene — applied scene by scene to Milo the Orange Cat and the Rain Lantern.

**The formula in one line:** one character sheet + one fixed seed (424242) + one reference image, one voice per character, one style — carried together from scene to scene, with the last frame of each scene becoming the first frame of the next.

## How to run

```sh
python3 main.py
```

Writes the formula (989 characters) to `/output/entry.txt`. Pure Python stdlib, no dependencies, no network.

## What it covers

- **Prompt template** — style + character + action + place/light + motion, with seed and reference image in every scene.
- **Workflow** — character sheet (Midjourney v7) → lock → Pika 2.2 image-to-video → ElevenLabs voices → CapCut mix → reject-and-regenerate check.
- **Character lock** — same Milo line verbatim, seed 424242, reference image opening every scene.
- **Sound lock** — one warm Milo voice (ElevenLabs, stability 45%), rain at -18dB, piano 72bpm C-major, the same meow clip every scene.
- **Quality lock** — 1080x1920, 9:16, 24fps, Pixar-style 3D, motion 5/10, slow push-in, no cut inside a scene.
- **Scenes** — Milo walks in gentle rain with the lantern unlit; the lantern glows gold and rain turns to sparkles; Milo shares the light with friends under one big umbrella.
- **Carry-over** — sheet + seed + reference + voice + style travel together; change one, restart the scene.

Built for the [make.fun bounty](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804).
