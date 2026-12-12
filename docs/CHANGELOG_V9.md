# KINETIC v9 — Infrastructure Iris / Energy Fibres

**12 December 2026** · Independent candidate prototype.

## What changed

- Replaced the static welcome graphic on supported Streamlit versions with an **original, interactive point-cloud infrastructure sculpture**, entirely authored in local HTML + Canvas 2D and installed as `assets/infrastructure_iris.html`. The cloud assembles from a circular ring and shows industrial structures, wind turbines, an abstract eye-like infrastructure nexus, capital and relationship nodes, and small connecting pulses.
- Added a **soft, blue energy-fibre atmosphere** behind the Explore view and work-area pages. It uses 46 deterministic SVG paths and CSS dash movement. It is decorative, cannot intercept pointer events, and sits behind native Streamlit controls.
- Preserved the exact same commercial application: sample opportunity data, market-signal sourcing, pipeline functionality, partnership matching, network explorer, briefing-room exports, carbon comparison, research methods and all three top-level themes.
- Preserved the **single native Explore KINETIC** button and existing caption/creator credit. Motion is never needed to navigate, use forms, save activities, or export data.
- Uses the built-in `st.iframe` API introduced in newer Streamlit versions to isolate trusted local JavaScript instead of injecting JavaScript into the application DOM. Requires Streamlit 1.68.x per requirements.txt. The previous SVG illustration is retained as a fallback for older local versions.
- Supports `prefers-reduced-motion`, frame-rate moderation (~37 fps), a capped device pixel ratio, page-visibility and viewport observation. The decoration also stops moving for reduced-motion users.
- **No remote images, GLB models, JavaScript libraries, fonts, APIs, cookies, telemetry, or tracking.** No additional Python runtime packages.
- All previous fictional-data, independent-origin, redaction, export and methodological caveats remain intact.

## Inspirations / originality

The visual concepts were inspired by user-supplied MotionSites prompts (Dot Portrait, a wildlife-photo sphere/portrait experience, and Energy Fibres). The new illustration **does not** reproduce their individual pages, fictional persons, brand identities, media assets, layouts, source code or exact shader pipelines. It is a custom design for KINETIC's origination story. This release uses performant **Canvas 2D / native SVG**, not WebGL2 or a downloaded 66,000-dot model.

## Test status

- Unit/navigation/style regression suite: `pytest -q` (legacy v8 tests retained and new motion tests added).
- Isolated desktop/mobile HTML rendering: tested with headless Chromium; no JavaScript errors.
- Static screenshot previews appear under `docs/previews/` and **are not screenshots of a live Streamlit-hosted app**.
- Streamlit executable was unavailable in the creation environment, so a live Streamlit Community Cloud run is an explicit deployment-stage check. In particular, verify `st.iframe` with the pinned Streamlit version, layout at typical browser widths, and native navigation after your commit.

## What to check after deployment

1. The welcome visual appears to the right of the headline; its points assemble and respond to cursor movement.
2. One **Explore KINETIC** button opens the three-area page.
3. Blue background fibres animate behind text but never obscure forms, charts or native controls.
4. All pages, scenario inputs, relationship exports and CSV restore continue to work.
5. A reduced-motion browser shows a fully formed illustration without continuous movement.
6. Mobile pages are readable without sideways scrolling.
7. All displayed contacts/opportunities/investor details remain visibly illustrative; don't enter real confidential information.
