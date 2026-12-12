"""Original motion identity for KINETIC v9.

The infrastructure canvas is static, trusted code in ``assets/`` and runs in
an isolated iframe. Interactive Streamlit controls remain native. The workspace
fibres are decorative, pointer-transparent SVG: no network, JavaScript, data
collection, analytics, or third-party models.
"""
from __future__ import annotations

import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HERO = ROOT / 'assets' / 'infrastructure_iris.html'


def hero_path() -> Path:
    return HERO


def energy_fibre_backdrop() -> str:
    """Calm, navy-blue fibre field behind workspace content.

    SVG paths are generated deterministically. CSS animation only varies the
    dash offset and lightness. This is deliberately less prominent than the
    MotionSites source, since this is a working investment research dashboard.
    """
    paths: list[str] = []
    for i in range(46):
        t = i / 45
        y0 = 35 + 145 * t
        y1 = 0 + t * 390
        y2 = 15 + t * 440
        # A tapered fan: a shared right-hand origin unfolding into a softly
        # wave-shaped bundle and disappearing before it reaches the content.
        xmid = 1210 - 150 * math.sin(t * math.pi)
        d = (
            f'M 1600 {y0:.1f} '
            f'C 1410 {70 + 220*t:.1f}, {xmid:.1f} {y2:.1f}, 880 {y1:.1f} '
            f'S 600 {y2 + 32:.1f}, 410 {y2 + 44:.1f}'
        )
        alpha = .10 + .13 * math.sin(math.pi * t)
        delay = (-i * .19) % 12
        paths.append(
            f'<path d="{d}" opacity="{alpha:.3f}" '
            f'style="--fibre-delay:-{delay:.2f}s;--fibre-width:{.65 + 1.1*math.sin(math.pi*t):.2f}px" />'
        )
    return (
        '<div class="kinetic-fibre-field" aria-hidden="true" role="presentation">'
        '<svg viewBox="0 0 1600 510" preserveAspectRatio="xMidYMin slice" '
        'focusable="false" xmlns="http://www.w3.org/2000/svg">'
        '<defs><linearGradient id="fibreIce" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0" stop-color="#5c9dd5" stop-opacity="0"/>'
        '<stop offset=".46" stop-color="#70ade4" stop-opacity=".52"/>'
        '<stop offset=".79" stop-color="#a6d6ff" stop-opacity=".94"/>'
        '<stop offset="1" stop-color="#d5edff" stop-opacity=".18"/>'
        '</linearGradient></defs>'
        '<g class="kinetic-fibre-strands" fill="none" '
        'stroke="url(#fibreIce)" stroke-linecap="round">'
        + ''.join(paths)
        + '</g></svg></div>'
    )
