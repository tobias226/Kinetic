"""Contract checks for new original motion assets; no browser needed."""
from pathlib import Path
import re
from core.motion import hero_path, energy_fibre_backdrop, ambient_fibre_styles

ROOT = Path(__file__).resolve().parents[1]
APP = (ROOT / 'app.py').read_text(encoding='utf-8')
STYLE = (ROOT / 'core/styles.py').read_text(encoding='utf-8')


def test_locally_bundled_hero_and_reduced_motion():
    html = hero_path().read_text(encoding='utf-8')
    assert '<canvas id="cloud"' in html
    assert 'requestAnimationFrame' in html
    assert "prefers-reduced-motion: reduce" in html
    assert 'IntersectionObserver' in html
    assert 'infrastructure iris' in html.lower()
    assert 'people · platforms · capital' in html.lower()
    assert '<script>' in html
    assert not re.search(r'https?://', html)
    assert 'fetch(' not in html


def test_native_streamlit_navigation_and_external_iframe_isolation():
    assert "st.iframe(hero_path()" in APP
    assert "st.button('Explore KINETIC" in APP
    assert "st.image(Path(__file__).resolve().parent / 'assets' / 'kinetic-network.svg'" in APP
    assert 'st.html(energy_fibre_backdrop())' in APP


def test_workspace_fibre_svg_is_never_interactive():
    html = energy_fibre_backdrop()
    assert html.count('<path ') == 46
    assert 'aria-hidden="true"' in html
    assert 'stroke="url(#fibreIce)"' in html
    assert 'pointer-events:none' in STYLE
    assert '@media(prefers-reduced-motion:reduce)' in STYLE
    assert 'kinetic-fibre-lightpass' in STYLE
    assert 'position:relative;display:block;width:100%' in STYLE
    assert 'kinetic-fibre-field' in ambient_fibre_styles()
    assert 'data:image/svg+xml;base64' in ambient_fibre_styles()


def test_deployment_pins_streamlit_supporting_iframe():
    req = (ROOT / 'requirements.txt').read_text()
    assert 'streamlit>=1.68,<1.69' in req
    assert (ROOT / '.streamlit' / 'config.toml').exists()
    assert (ROOT / 'docs' / 'CHANGELOG_V9.md').exists()
