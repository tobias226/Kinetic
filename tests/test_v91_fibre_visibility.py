"""Regression tests for the v9.1 deployment repairs."""
from pathlib import Path
import tomllib
import xml.etree.ElementTree as ET
from core.motion import _fibre_svg, energy_fibre_backdrop, ambient_fibre_styles
from core.styles import CSS

ROOT = Path(__file__).resolve().parents[1]
APP = (ROOT / 'app.py').read_text(encoding='utf-8')

def test_fibre_ribbon_occupies_real_page_height():
    html = energy_fibre_backdrop()
    assert 'class="kinetic-fibre-field"' in html
    assert 'class="kinetic-fibre-visual"' in html
    assert 'PEOPLE · PLATFORMS · CAPITAL' in html
    assert html.count('<path ') == 46
    assert 'position:relative;display:block;width:100%' in CSS
    assert 'height:clamp(118px,13vw,156px)' in CSS
    assert 'kinetic-fibre-lightpass' in CSS
    assert 'st.html(energy_fibre_backdrop())' in APP

def test_fibre_drawing_is_valid_inline_svg_and_safe():
    svg = _fibre_svg()
    root = ET.fromstring(svg)
    assert root.tag.endswith('svg')
    assert len([el for el in root.iter() if el.tag.endswith('path')]) == 46
    assert '<script' not in svg
    assert 'https://' not in svg and 'http://' not in svg.replace('xmlns="http://www.w3.org/2000/svg"', '')
    assert 'data:image/svg+xml;base64,' in ambient_fibre_styles()
    assert 'pointer-events:none' in CSS

def test_sidebar_theme_diagnostic_reads_config_file():
    cfg = ROOT / '.streamlit' / 'config.toml'
    data = tomllib.loads(cfg.read_text(encoding='utf-8'))
    assert data['theme']['secondaryBackgroundColor'] == '#142E4C'
    assert 'config_path.is_file()' in APP
    assert 'tomllib.loads' in APP
    assert 'this does not mean the deployment is missing' in APP
    assert 'The deployment may be missing .streamlit/config.toml' not in APP

def test_reduced_motion_and_responsive_fibre_layout():
    assert '@media(max-width:850px)' in CSS
    assert '@media(max-width:480px)' in CSS
    assert 'prefers-reduced-motion:reduce' in CSS
    assert '.kinetic-fibre-strands path{stroke-dasharray:none!important;}' in CSS
