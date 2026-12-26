# Space Cinematic Documentary

> Planet flybys, orbits, black holes, cosmic scale with scientifically honest cinematic 3D.

Part of the **[AI Video Production Skills](https://github.com/iqbalatvideogen-png/AI-Video-Production-Skills)** library (Explainer animation styles). Version 1.3.1.

Directs and builds scientifically honest, cinematic space documentaries in code: Three.js planets with procedural surfaces and atmosphere glow shaders, seeded starfields, sun-limb sunrises with lens flare, slow dollies, moon passes and title lockups, rendered natively in 16:9 and 9:16. Enforces a disclosure policy for compressed scale and time, credits NASA/ESA imagery correctly, and checks orbital facts (Kepler's third law, JPL Horizons, NASA Exoplanet Archive). Use when the user asks for an "Astrum-style" or "NASA visualisation style" video, a "space documentary", "planet flyby", "exoplanet video", "black hole visualization", "cosmic scale", "like ScienceClic", "orbit animation" or "cinematic space Short".

## Demo film

[![The Far Side](examples/demo/preview.gif)](examples/demo/demo-16x9.mp4)

**The Far Side**: A cinematic, honest look at why we only ever see one face of the Moon, and why its far side is not dark.
36 s · 16:9 · no narration, the script is shown as captions (CC) · [watch the full film](examples/demo/demo-16x9.mp4) · [captions file](examples/demo/cc.srt) · [poster](examples/demo/poster.jpg)

The film is rendered entirely from code by this skill ([`demo.html`](examples/demo/demo.html)). Rebuild it from the
central repository with `python3 tools/make_demo.py astrum-space-cinematic-style`.

## Install

Claude Code (personal skills folder):

```bash
git clone https://github.com/iqbalatvideogen-png/astrum-space-cinematic-style.git ~/.claude/skills/astrum-space-cinematic-style
```

Project-only install: clone into `<your-project>/.claude/skills/astrum-space-cinematic-style` instead.

Claude.ai / Claude Desktop: download this repo as a ZIP and upload it under Settings → Capabilities → Skills.

Check: start Claude Code and ask *"What skills do you have for video?"*. `astrum-space-cinematic-style` should be listed.

## Use

Just describe what you want; Claude loads the skill when the request matches. You can also name it:

```text
Use the astrum-space-cinematic-style skill to ...
```

For the full idea-to-video pipeline, also install `video-explainer`, which routes between all skills in the library.

## What's inside

```text
SKILL.md
VERSION
examples/
  europa-short.md
  demo/
    cc.srt
    demo-16x9.mp4
    demo.html
    demo.json
    poster.jpg
    preview.gif
    readcheck.json
references/
  blackhole-lensing.md
  science-honesty.md
  shot-recipes.md
scripts/
  orbit_check.py
templates/
  scene.html
```

## Requirements

See the *Inputs* and *Workflow* sections of [SKILL.md](SKILL.md). Typical tools: Python 3.10+, Node 18+, FFmpeg, Playwright (Chromium) for code-rendered styles. Narration uses your own recorded voice or ElevenLabs (API key in the `ELEVENLABS_API_KEY` environment variable, never in chat).

## Credits

Inspired by the publicly visible techniques of Astrum, NASA visualisations, ScienceClic. This is an independent, original skill: it is not affiliated with or endorsed by them, and it contains none of their assets. Technique research drew on the MIT-licensed [DoorlessAI explainer-video](https://github.com/doorlessai/explainer-video) and [stickman-video-director](https://github.com/doorlessai/stickman-video-director) projects; no code or text was copied from them.

## License

MIT. See [LICENSE](LICENSE).
