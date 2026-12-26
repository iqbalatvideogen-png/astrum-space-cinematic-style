# Shot recipes

All recipes assume a planet of radius 1 at the origin, a unit vector `SUN` pointing toward the sun, and a camera that is a pure function of `t`. Times are suggestions for a 130-145 WPM documentary read.

## 1. Sunrise over the limb (4-7 s)

Purpose: open a chapter with awe; the first light is the hook.

- Build a basis: `U` = any up vector with its `SUN` component removed, normalised; `R = SUN x U`.
- Eye = `-SUN * d + U * m`. `m` is how far the sun ray passes outside the planet in radii.
- Animate `m` from 0.975 (sun hidden) to 1.06 (clear) with smoothstep; the sun breaks the limb at roughly the 40% mark. Animate `d` from 2.55 to 2.30 for a slow push.
- Look direction = `SUN - U * 0.2 + R * 0.1` so the sun sits in the upper third.
- Flare intensity = smoothstep of `(miss + 0.004) / 0.035`, where `miss = |C - (C.S)S| - 1`. Add an anamorphic streak (5 px tall, 35% alpha) and two ghosts along the line through frame centre.
- Sound: shimmer on the moment `miss` crosses 0.

## 2. Day-side orbit (4-6 s)

- Eye on the sunward hemisphere, 30-60 deg off the sun line so the terminator shows on one edge.
- Linear interpolation between two eye points at the same distance (3.5-4.5 R), easeInOutSine.
- Offset the frustum (`setViewOffset`) by 10% so the planet sits off-centre and a lower-third label has clear space.

## 3. Moon transit (inside recipe 2)

- Keyframe the moon in world space between two points in front of the camera's line of sight; 1.5-2 radii of travel over 5 s.
- Moon disc must be clearly lit on the sun side; its night side should match the planet's.
- Disclose: "Moon shown Nx closer than its orbit".

## 4. Pull-back reveal + title (4-6 s)

- Eye distance doubles over the shot; subject moves to a third with a view offset of 20-25% (16:9) or 10-13% vertical (9:16).
- Title enters 1 s after the cut, 0.9 s fade, holds >= 2.5 s. Honesty tag shown under it.

## 5. Scale step (any length)

- When jumping between scales (planet -> system), cut on a bright frame or a dip to black; never morph sizes continuously without a ruler. For continuous scale, hand off to `scale-comparison-3d-style`.

## 6. Black-hole approach (5-8 s)

- Use a full-screen fragment shader (see `blackhole-lensing.md`). Camera distance 30 -> 12 Rs, inclination 5 -> 12 deg above the disk plane. Label "the shadow", never "the event horizon".

## Timing table for a 60 s Short

| Time | Recipe | On screen |
|---|---|---|
| 0-5 | 1 | hook question (one line) |
| 5-20 | 2 + 3 | 2 labelled facts |
| 20-40 | 5 then 2 | one comparison |
| 40-55 | 4 | answer + disclosure |
| 55-60 | hold | title / follow prompt |

## 7. Tidal lock orbit (from the demo, 8-10 s)

`examples/demo/demo.html` (the far side of the Moon) shows one orbit = one spin. Moon local +X is the near side; set `moon.rotation.y = PI + phi` where `phi` is the orbital angle, so +X always points at Earth. A pointer from the Moon's Earth-facing surface toward Earth makes the lock readable. Drive `phi(t)` from angular-speed segments (constant during the orbit, linear slow-down into the next shot; solve w * T_const + w * T_slow / 2 = the angle you need) so the Moon arrives at new moon exactly at the cut. Show the dashed orbit ring and keep a permanent disclosure tag above the caption band: "ORBIT DRAWN 6x SMALLER · MOON DRAWN 3x LARGER · TIME SPED UP ~380,000x".

## 8. Myth redaction hook (2-4 s)

Type the myth in light weight, strike the wrong word with a 6 px accent bar (0.4 s), stamp the right word above it (scale 1.25 -> 1, 0.3 s) with a thud. Keep it in the top third so the sunrise or planet owns the frame.
