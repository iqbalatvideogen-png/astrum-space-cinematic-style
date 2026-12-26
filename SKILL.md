---
name: astrum-space-cinematic-style
description: "Directs and builds scientifically honest, cinematic space documentaries in code: Three.js planets with procedural surfaces and atmosphere glow shaders, seeded starfields, sun-limb sunrises with lens flare, slow dollies, moon passes and title lockups, rendered natively in 16:9 and 9:16. Enforces a disclosure policy for compressed scale and time, credits NASA/ESA imagery correctly, and checks orbital facts (Kepler's third law, JPL Horizons, NASA Exoplanet Archive). Use when the user asks for an \"Astrum-style\" or \"NASA visualisation style\" video, a \"space documentary\", \"planet flyby\", \"exoplanet video\", \"black hole visualization\", \"cosmic scale\", \"like ScienceClic\", \"orbit animation\" or \"cinematic space Short\"."
---

# Space Cinematic Documentary

Makes slow, beautiful, accurate space films: a lit world turning in silence, the sun breaking over the limb, a moon crossing the frame, a quiet title. Every shot is generated in code (Three.js + Canvas2D overlay), is a pure function of time, and carries an honest disclosure of what was compressed. The starter `templates/scene.html` renders a 16 s sample in both aspects.

## When to use

- Planet, moon, exoplanet, star or black-hole explainers where mood matters as much as information.
- Long-form documentary chapters and 30-60 s Shorts about astronomy or spaceflight.
- Any shot that needs a believable planet without licensed footage.

## When not to use

- Size line-ups of many bodies or "how big is X" comparisons: use `scale-comparison-3d-style`.
- Flat, cheerful cartoon science: use `kurzgesagt-style`.
- Hardware cutaways of spacecraft engines and internals: use `branch-education-cutaway-style`.
- Whole-channel strategy for an astronomy channel: use `space-astronomy-playbook`.
- Equations and orbital derivations on screen: use `3blue1brown-style` or `manim-animation-engine`.

## Inputs

Read `brief.md`, `script/script.md` and `research/ledger.md`. Ask once, batched, for anything missing:

| Input | Default if user does not care |
|---|---|
| Subject bodies and the one feeling per chapter (awe, loneliness, danger) | one planet, awe |
| Real body or invented world | invented worlds must be labelled "illustrative" |
| Aspect(s) and length | 16:9 + 9:16, 16 s sample |
| Scale policy: true scale, compressed scale, or "not to scale" | compressed, disclosed on screen |
| Any NASA/ESA imagery to intercut | none; procedural only |

## Workflow

1. **Fact sheet.** For every body on screen, put radius, orbit radius, period, axial tilt and rotation period in `research/ledger.md` with a source (JPL Horizons, JPL SSD physical parameters, NASA Exoplanet Archive). Run `python3 scripts/orbit_check.py` for any period or distance you will show. Flag anything you will compress.
2. **Shot list.** Map each script beat to one of the shot recipes (sunrise limb, day-side orbit, moon transit, pull-back reveal, black-hole lensing) in `references/shot-recipes.md`. Write `storyboard/shots.json` with camera eye/target keys per aspect. **Gate: shot list approval.**
3. **Look sample.** Copy `templates/scene.html` into `scenes/`, change the planet palette, sun direction and title, and render 10-20 s in both aspects with `deterministic-canvas-engine` (`render_scene.py`). **Gate: style + animated sample approval** (show both aspects).
4. **Build chapters.** One scene file per chapter (10-40 s each). Reuse the approved planet material; change only camera, light and labels.
5. **Disclosure pass.** Every shot with compressed scale, time or invented surfaces carries the on-screen tag or narration line from the disclosure table below. Record third-party imagery in `review/credits.md`.
6. **Sound spotting.** Export `window.__scene.events`; hand to `sound-design-mix`.
7. **QA** with the checklist below, then hand to `video-assembly-render`.

## Style bible

**Palette** (hex): deep space `#02040A`; star white `#F2F5FA`; atmosphere rim blue `#7FB8FF` (shader 0.38, 0.64, 1.0); terminator amber `#FFB36B` (shader 1.0, 0.45, 0.18); ocean deep `#05132A`; label grey `#9AA6B8`; honesty tag `#7D8796`. Never use pure saturated purple nebulae behind a planet; they flatten the limb.

**Light.** One sun, always. Direction fixed per chapter (`SUN` vector). Night side at 2-4% of day brightness, never pure black, so the limb reads. Terminator is soft (smoothstep -0.08 to 0.22 on N·L) and tinted amber. Specular glint only on water, exponent 120-160, weight <= 0.5.

**Atmosphere.** Back-face shell at 1.06-1.12 R. Glow = pow(depth, 3-4) where depth runs 1 at the limb to 0 at the shell edge, multiplied by sun-side mask, plus forward scattering pow(dot(-V, sun), 8) x 2 for backlit sunrise rims. Front-face haze at 1.01 R, weight 0.3.

**Stars.** 4,000-6,000 points on a sphere, seeded, magnitude = rnd^5 (most faint), fixed pixel size 1.8-2.0, no twinkle (space has no air). Starfield never moves relative to the camera's rotation incorrectly: it is world-fixed.

**Camera.** Slow. Dolly speed <= 0.08 planet radii per second in close shots. Ease in-out sine. Shots 4-8 s. Use `setViewOffset` to put the subject on a third without changing perspective. Lens 30-38 deg vertical in 16:9, 55-62 deg in 9:16.

**Cuts.** 0.25 s dip to black either side of a cut, or a hard cut on a bright event (sun flare). No whip pans, no shake.

**Type.** Avenir Next / Helvetica Neue / Arial, weight 300-500. Chapter label 26 px caps tracked 8 px in `#9AA6B8`, chapter title 54 px. Final title 76-92 px tracked 12-18 px. Lower-third: 4 px rim-blue bar + 40 px label + 26 px qualifier. Disclosure tag 20 px caps.

**Sound.** Low drone bed (-20 dB), shimmer on sunrise, sub-swell on title, soft whooshes on cuts at -18 dB. Silence is allowed; space shots do not need "engine" sounds.

**Disclosure table** (use the exact wording or close to it):

| Situation | On-screen tag |
|---|---|
| Bodies drawn closer than real | "Moon shown Nx closer than its orbit" |
| Sizes and distances compressed | "ILLUSTRATIVE RENDER - SIZES AND DISTANCES COMPRESSED" |
| Time sped up | "Rotation sped up Nx" |
| Invented world | "Artist's impression" / "illustrative world" |
| Real imagery | "Image: NASA/JPL-Caltech" (exact credit string from the source page) |

### Demo

`examples/demo/` holds a finished 36 s, 16:9 film, "The Far Side": a sunrise over the lunar limb at new moon with the myth "THE DARK SIDE" redacted to "FAR", a telephoto of the near side from Earth's limb, a high view where one orbit equals one spin (27.3 days), the far side in full daylight at new moon with Earth behind, and a pull-back title. The orbit is drawn 6x smaller, the Moon 3x larger in the orbit view only, and time is sped up about 380,000x; a tag above the caption band says so in every compressed shot. Silent with captions from `cc.srt`. Rebuild from the library root: `python3 tools/make_demo.py astrum-space-cinematic-style --gl swiftshader --workers 2`.

## Variations

1. **Deep Field Noir** - darker exposure, no lens flare, white serif titles (Georgia), single cold rim `#7FB8FF`; for lonely, philosophical narration.
2. **Mission Control** - adds thin HUD rings, telemetry numbers in monospaced `#9FE3C1`, timecode in a corner; for spacecraft and mission stories.
3. **Golden Hour Orbit** - warm sun `#FFD9A0`, amber terminator, thicker atmosphere (1.12 R), dust lanes in the sky; for Earth-like and habitability episodes.
4. **Event Horizon** - black-hole chapter: shader-based lensing (see `references/blackhole-lensing.md`), violet-black shadow `#090519`, ember-to-cyan Doppler disk.
5. **Vertical Short** - 9:16, subject on the upper third, title on the lower third, 3 shots in 20 s, one big number on screen.

## Quality checklist

- [ ] Every number on screen has a ledger row and a source; orbit periods pass `orbit_check.py` within 2%.
- [ ] Each compressed shot shows the disclosure tag for >= 2 s or narration states it.
- [ ] The limb is visible against space in every planet shot (night side never pure black).
- [ ] Sun direction is consistent within a chapter (shadows and terminator agree with the flare position).
- [ ] No text overlaps the planet limb or the sun flare; all text inside safe areas.
- [ ] Both aspects composed separately (not cropped); subject on a third.
- [ ] Seek to any time twice: identical frame (no `Math.random`, no `Date.now`).
- [ ] Credits for NASA/ESA/ESO imagery recorded in `review/credits.md`, including any "no endorsement" note.

## Common mistakes

- Atmosphere drawn as a hard ring (shell too thin, no depth falloff). Use a 1.10 R shell with the depth ramp.
- Moving the camera fast to "add energy". Space reads big when motion is slow.
- Using NASA logos or the "meatball" insignia: NASA forbids logo use without permission even though most imagery is public domain.
- Claiming an exoplanet "looks like" anything. Say "artist's impression"; we have no images of its surface.
- Showing a moon's orbit at real scale and real speed in a 6 s shot: nothing moves. Compress, then disclose.
- Honesty tag only on the end card or under the captions: keep the compression tag on screen during every compressed shot, above the caption band (`CCB`).
- Tidal lock shown with the Moon's spin added to the orbit (it turns twice): rotation.y must equal PI + orbital angle so the same face stays toward Earth.

## Troubleshooting

| Symptom | Fix |
|---|---|
| Planet looks flat | Lower ambient to 0.05, raise terminator softness, add glint on water only. |
| Sun never appears over the limb | Use the sunrise recipe: camera = -SUN*d + U*m, animate m from 0.975 to 1.06 R. |
| Blank canvas in headless capture | WebGL needs a GPU or SwiftShader; run Chromium with `--use-angle=swiftshader --enable-unsafe-swiftshader`, outside restrictive sandboxes. |
| Stars shimmer between frames | Points with sizeAttenuation false, pixel ratio 1, no per-frame jitter. |
| Title collides with planet in 9:16 | Push planet up with `setViewOffset(.., oy)` and set the title at y = safe bottom - 260. |
| Telephoto of the Moon from Earth shows only Earth | The camera was placed on the far side of Earth (position = -dir * d) so the planet blocks the target. Put the camera on the target's side, just above the surface, and aim slightly below the target. |
| Sun streak cuts through the hook title | The horizontal flare streak runs at the sun's screen height. Aim the sunrise so the sun sits in the right third and set the title at least 150 px below it. |
| Orbit diagram cannot show which face points at Earth | At true scale the Moon is a dot. Draw it larger in that shot only, attach the pointer to the Moon's own near-side axis (local +X) rather than to the Earth direction, and say "MOON DRAWN 3x LARGER" on screen. |

## Works with

- Receives from: `deep-topic-research`, `source-verification` (fact ledger), `retention-scriptwriting`, `storyboard-shot-planning`.
- Hands to: `deterministic-canvas-engine` (render), `sound-design-mix`, `video-assembly-render`, `video-quality-review`.
- Siblings: `scale-comparison-3d-style` (size line-ups), `camera-direction-cinematics` (move vocabulary), `space-astronomy-playbook` (channel strategy), `voiceover-direction` (calm documentary read).

References: `references/shot-recipes.md`, `references/science-honesty.md`, `references/blackhole-lensing.md`. Example: `examples/europa-short.md`.
