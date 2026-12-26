# Science honesty rules

## Data sources (cite the page you used, with access date)

| Need | Source |
|---|---|
| Positions, distances, light time on a date | JPL Horizons (ssd.jpl.nasa.gov/horizons) |
| Planet and satellite radii, masses | JPL Solar System Dynamics physical parameters tables |
| Exoplanet radius, period, host star | NASA Exoplanet Archive (exoplanetarchive.ipac.caltech.edu), Planetary Systems table; quote the default parameter set and its reference |
| Mission facts | the mission's own NASA/ESA page or press kit |
| Imagery | NASA Image and Video Library, ESA multimedia, ESO, NOIRLab; read each item's credit line |

## Licences in practice

- NASA imagery is generally not copyrighted in the US, but: credit it, do not imply endorsement, do not use NASA logos/insignia, and check each item because some contain third-party material.
- ESA imagery uses its own terms; many recent images are CC BY-SA 3.0 IGO. Copy the credit line exactly ("ESA/Webb, NASA & CSA, ...").
- ESO images are usually CC BY 4.0 with the credit "ESO/...".
- Record every asset in `review/credits.md`: file, URL, credit string, licence, date.

## Orbital mechanics you must not get wrong

- Kepler's third law: T^2 = 4 pi^2 a^3 / (G M). `scripts/orbit_check.py` computes T from a and M (or a from T).
- Tidally locked moons show the same face to the planet: do not spin them freely.
- Phases: the lit side of every body faces the same sun direction in one shot.
- Rings lie in the equatorial plane and cast shadows on the planet when the sun is above the ring plane.
- Space is silent; sound design is a creative choice, never presented as recorded sound.

## Compression policy

Compress freely, disclose always. Write the true value in the ledger next to the shown value and the factor. Narration can carry the disclosure ("drawn much closer than it really is").

## Words to avoid

"Photo of" for renders; "the event horizon" for a lensing shadow; "Earth-like" for exoplanets without qualification; "proves" for any single observation.

## Disclosure placement

The compression tag ("ORBIT DRAWN 6x SMALLER · TIME SPED UP") is a picture element: keep it above the caption band (16:9 y < 900, 9:16 y < 1480) and on screen for every shot that compresses, not only at the end. Mark it `role: "watermark"` in `texts(t)` so readability checks treat it as a tag. Say the real numbers in the captions (27.3 days, 384,400 km).
