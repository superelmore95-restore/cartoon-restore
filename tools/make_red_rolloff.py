#!/usr/bin/env python3
"""Build tools/red_rolloff.cube: the red highlight roll-off applied after the grade.

His eight sliders push saturation to 1.53, which drives the red channel past 255 on
bright saturated surfaces: on the first episode 33% of a frame sat at R>=250 with no
detail left in it. This LUT desaturates only the pixels whose red has gone above 235,
by an amount that grows smoothly with the excess, so the red keeps its colour and
regains its shading instead of flattening into poster red.

Nothing here changes his sliders: it runs after them, on the finished grade.

Regenerate with:  python3 tools/make_red_rolloff.py > tools/red_rolloff.cube
Knobs: KNEE (where red starts being pulled in) and SCALE (how fast the pull grows).
"""
KNEE = 235.0
SCALE = 60.0
N = 33


def roll(r, g, b):
    y = 0.299 * r + 0.587 * g + 0.114 * b
    m = 1.0 / (1.0 + max(0.0, r * 255.0 - KNEE) / SCALE)
    return (y + m * (r - y), y + m * (g - y), y + m * (b - y))


print('TITLE "HOTMAGIC red roll-off"')
print(f"LUT_3D_SIZE {N}")
print("DOMAIN_MIN 0.0 0.0 0.0")
print("DOMAIN_MAX 1.0 1.0 1.0")
for bi in range(N):
    b = bi / (N - 1)
    for gi in range(N):
        g = gi / (N - 1)
        for ri in range(N):
            r = ri / (N - 1)
            out = roll(r, g, b)
            print(" ".join(f"{min(max(c, 0.0), 1.0):.6f}" for c in out))
