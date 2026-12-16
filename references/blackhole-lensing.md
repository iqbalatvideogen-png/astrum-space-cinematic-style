# Optional: GLSL black-hole lensing (notes)

A believable black hole is a ray-tracing problem, not a texture. Keep it in a full-screen fragment shader that is a pure function of a camera uniform.

## Model

- Units of Schwarzschild radius Rs. For each pixel, build a ray from the camera; work in the ray's orbital plane.
- Integrate the photon orbit equation u'' = 1.5 u^2 - u with u = Rs/r, angle phi as the independent variable. RK4 with dphi around 0.1-0.13 rad is enough for video.
- Stop when u > 1 (captured: black) or u < small and decreasing (escaped: sample the sky in the outgoing direction - this bends the starfield).
- Record crossings of the equatorial plane; between 3 Rs (inner disk edge; the innermost stable orbit is 3 Rs) and ~15 Rs, shade the disk.
- The apparent shadow edge sits at the critical impact parameter b = (3 sqrt 3 / 2) Rs ~ 2.6 Rs.

## Shading the disk

- Temperature falls with radius; map to ember `#FF5321` -> amber `#FFBF52` -> white.
- Doppler beaming: approaching side brighter and bluer (`#3865FC` -> `#8EEBFF`), receding side dimmer and redder. Brightness scales roughly with the Doppler factor cubed or to the fourth power; exaggeration is acceptable if disclosed.
- Add turbulence that advects at orbital speed (faster inside).

## Honesty

- Label the dark region "the shadow". The event horizon is smaller than the shadow and is not visible.
- State "visualisation, not to scale in time" if the descent is shortened. Gravitational time dilation and aberration for a falling observer are usually not modelled: say so in the description.

## Performance

- 1920x1080 at 30 fps offline is fine. For previews render at half resolution and upscale.
- Precompute nothing that depends on frame history; everything from uniforms.
