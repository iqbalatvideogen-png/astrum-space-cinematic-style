# Worked example: a 45 s vertical Short about an icy moon

## User request

> "Make an Astrum-style vertical Short, about 45 seconds, on why scientists think an icy moon of Jupiter might hide an ocean. Moody, slow, honest. I'll record the voice myself."

## Clarifying questions (asked once)

1. Real moon (Europa) with real values, or a generic icy moon? -> Europa.
2. May I show Jupiter and Europa closer together than reality, with an on-screen tag? -> Yes.
3. Any NASA images to intercut? -> One, if licence-clean.

## Ledger rows the skill writes first (values to be verified against the cited page before script lock)

| Claim | Evidence | Source | Status |
|---|---|---|---|
| Europa orbits Jupiter in about 3.55 days | orbital period table | JPL SSD satellite parameters | to verify; `orbit_check.py --period-days 3.551 --mass jupiter` gives ~671,000 km, consistent with the table's semi-major axis |
| Surface is water ice | mission overview | NASA Europa Clipper mission page | to verify |
| Subsurface ocean is inferred, not observed | magnetometer evidence summary | NASA/JPL mission science page | to verify; phrase as "evidence suggests" |

## Shot list (9:16, 45 s)

| Beat | Time | Recipe | Picture | On screen |
|---|---|---|---|---|
| B01 hook | 0-5 | Sunrise over limb | sun breaks over Jupiter's limb, Europa a dot | "Is there an ocean out here?" |
| B02 | 5-14 | Day-side orbit + moon transit | Europa crosses Jupiter's disc | "Europa" lower-third; tag "Drawn closer than its orbit" |
| B03 | 14-26 | Close day-side orbit of Europa | cracked ice surface shader (lineae as dark red-brown noise bands) | "Ice shell" label; "Illustrative surface" |
| B04 | 26-38 | Cutaway (hand to `branch-education-cutaway-style` for 6 s) | shell over a blue layer, labelled "inferred" | "Ocean: inferred, not seen" |
| B05 | 38-45 | Pull-back + title | Jupiter and Europa small, title on lower third | "THE HIDDEN SEA" + disclosure tag |

## Style decisions

- Variation: **Deep Field Noir**, sun direction fixed for all chapters.
- Europa palette: ice `#D9DEE2`, lineae `#8A5A44`; Jupiter bands from `#C9B79C` to `#8C6A4F`.
- Sound: drone bed, one shimmer at 2.1 s, sub swell at 39 s. Own voice, calm, 135 WPM.

## Gates recorded in brief.md

- Shot list approved.
- 15 s look sample (B01-B02) approved in both aspects before building B03-B05.
