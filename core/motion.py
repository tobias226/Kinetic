"""Original KINETIC motion assets.

The full welcome sculpture uses an isolated, self-contained local HTML asset.
The dashboard's energy fibres render as an in-flow SVG band, so their visibility
is not dependent on layering underneath Streamlit's opaque app background.
A softly illuminated fixed layer adds atmosphere where the host browser permits it.
No network resources, scripts, user data, or trackers are involved in the fibres.
"""
from __future__ import annotations

import base64
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HERO = ROOT / 'assets' / 'infrastructure_iris.html'


def hero_path() -> Path:
    return HERO


def _fibre_svg() -> str:
    """A sweeping ice-blue fibre fan; visible continuously, even without animation."""
    paths: list[str] = []
    for i in range(46):
        t = i / 45
        # Thousands of pixels worth of strands converge at the right-hand
        # "investment nexus" and open toward people and opportunities.
        origin = 101 + (t - .5) * 25
        mid = 92 + (t - .5) * 80
        far = -48 + 306*t
        wobble = 22*math.sin(math.pi*t)
        path = (
            f'M 1280 {origin:.1f} '
            f'C 1165 {origin-14:.1f}, 1090 {mid-39:.1f}, 944 {mid:.1f} '
            f'C 776 {mid+19:.1f}, 682 {far-wobble:.1f}, 468 {far:.1f} '
            f'S 274 {far+15*math.sin(t*6):.1f}, 130 {far+8:.1f}'
        )
        strength = .40 + .45*math.sin(math.pi*t)**.6
        delay = (i * .37) % 13
        width = .68 + 1.35 * math.sin(math.pi*t)
        paths.append(
            f'<path d="{path}" opacity="{strength:.3f}" '
            f'style="--fibre-delay:-{delay:.2f}s;--fibre-width:{width:.2f}px" />'
        )
    return (
        '<svg class="kinetic-fibre-svg" viewBox="0 0 1200 215" preserveAspectRatio="xMidYMid slice" '
        'focusable="false" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
        '<defs>'
        '<linearGradient id="fibreIce" x1="0" y1="0" x2="1" y2="0">'
        '<stop offset="0" stop-color="#59a2ef" stop-opacity=".04"/>'
        '<stop offset=".22" stop-color="#59b6ff" stop-opacity=".50"/>'
        '<stop offset=".59" stop-color="#9ad6ff" stop-opacity=".95"/>'
        '<stop offset=".82" stop-color="#c4e7ff" stop-opacity=".98"/>'
        '<stop offset="1" stop-color="#eef8ff" stop-opacity=".58"/>'
        '</linearGradient>'
        '<filter id="fibreGlow" x="-15%" y="-150%" width="135%" height="400%">'
        '<feGaussianBlur stdDeviation="3.3"/></filter>'
        '<radialGradient id="fibreNexus">'
        '<stop offset="0" stop-color="#daf0ff" stop-opacity=".8"/>'
        '<stop offset=".3" stop-color="#68baff" stop-opacity=".3"/>'
        '<stop offset="1" stop-color="#68baff" stop-opacity="0"/>'
        '</radialGradient>'
        '</defs>'
        '<ellipse cx="1100" cy="105" rx="140" ry="95" fill="url(#fibreNexus)"/>'
        '<use class="kinetic-fibre-haze" href="#kinetic-fibre-lines" filter="url(#fibreGlow)" opacity=".55"/>'
        '<g id="kinetic-fibre-lines" class="kinetic-fibre-strands" fill="none" stroke="url(#fibreIce)" '
        'stroke-linecap="round">'
        + ''.join(paths) + '</g>'
        '</svg>'
    )


def energy_fibre_backdrop() -> str:
    """Visible energy-fibre ribbon with a subtle ambient field behind the page.

    The old v9 element was position:fixed and layered behind an opaque app
    background; this replacement occupies physical page height and remains
    visible regardless of the host app's stacking contexts. It contains no
    live-data claims and is hidden from assistive technology.
    """
    svg = _fibre_svg()
    # SVG <use> draws a soft glow under the same 46 continuous, crisp strands.
    return (
        '<div class="kinetic-fibre-field" aria-hidden="true">'
        '<div class="kinetic-fibre-visual">' + svg + '</div>'
        '<div class="kinetic-fibre-topline"><span>THE RELATIONSHIP FIELD</span>'
        '<span>PEOPLE · PLATFORMS · CAPITAL</span></div>'
        '<div class="kinetic-fibre-sweep"></div>'
        '</div>'
    )


def ambient_fibre_styles() -> str:
    """Lightweight animated SVG atmosphere beyond the prominent band.

    Inline data URL avoids missing static assets on Streamlit Community Cloud.
    This enhancement is not relied upon to show the actual energy fibres.
    """
    svg = _fibre_svg()
    svg = svg.replace('class="kinetic-fibre-svg"', 'class="kinetic-fibre-svg"')
    b64 = base64.b64encode(svg.encode('utf-8')).decode('ascii')
    return (
        '<style>'
        'body:has(.kinetic-fibre-field) [data-testid="stAppViewContainer"]{position:relative;isolation:isolate;}'
        'body:has(.kinetic-fibre-field) [data-testid="stAppViewContainer"]::before{'
        'content:"";position:fixed;inset:0;z-index:0;pointer-events:none;'
        f'background-image:url("data:image/svg+xml;base64,{b64}");'
        'background-position:center top;background-size:160% auto;background-repeat:no-repeat;'
        'opacity:.20;mix-blend-mode:screen;'
        'mask-image:linear-gradient(#000,transparent 65%);'
        'animation:kinetic-ambient-drift 19s ease-in-out infinite alternate;}'
        'body:has(.kinetic-fibre-field) [data-testid="stMain"]{position:relative;z-index:1;background:transparent!important;}'
        '@keyframes kinetic-ambient-drift{to{background-position:calc(50% - 75px) 26px;opacity:.29;}}'
        '@media(prefers-reduced-motion:reduce){'
        'body:has(.kinetic-fibre-field) [data-testid="stAppViewContainer"]::before{animation:none!important;}}'
        '</style>'
    )
