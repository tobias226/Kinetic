# KINETIC v9.1 — Visible Energy Fibres and Sidebar Fix

12 December 2026

## Repairs

1. Rebuilt the original energy-fibre drawing into an **in-flow animated SVG ribbon** at the top of every workspace page, plus an optional ambient blue-fibre layer behind the dashboard. The original v9 element was fixed with near-zero visibility underneath the page's opaque stacking/background layers. The ribbon stays visible even if browser animations are disabled.
2. Increased contrast, continuous glowing fibre curves, a slow light sweep and a restrained blue gradient. The motion is original, rather than a direct clone of the supplied MotionSites reference.
3. Corrected Sidebar → **Check Display Settings**. It now checks whether the actual `.streamlit/config.toml` file exists and parses its dark/light theme settings. An unexpected value from `st.get_option()` is informational, rather than triggering a misleading "missing deployment" warning.
4. No changes to fictional investment data, financial assumptions, scoring, workflows, third-party access, or native Streamlit navigation.

## Deployment

Extract and upload **the contents of the ZIP**, including the hidden `.streamlit` directory, to your GitHub repository root. Streamlit entrypoint remains `app.py`. Restart the Streamlit app and perform a hard refresh. The fibre band will appear on the three-area overview and every inner workspace page, not the initial Infrastructure Iris introduction.

The local validation covers the deterministic code/tests and static Chromium rendering; a hosted Streamlit screenshot remains the final deployment-stage check.
