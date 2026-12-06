<p align="center"><img src="../../docs/media/14-skin-stimulation-selector.gif" alt="Skin & Stimulation Selector animation" width="100%"></p>

<h1 align="center">Skin & Stimulation Selector</h1>
<p align="center"><b>Break down total skin and rank acid, re-perforation and fracturing by production gain.</b></p>
<p align="center">
<a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/14-skin-stimulation-selector/"><img alt="Open live" src="https://img.shields.io/badge/▶%20open%20live-in%20your%20browser-19d3f5?style=for-the-badge"></a>
<a href="https://github.com/MatinShahin/subsurface-visual-lab/releases/latest"><img alt="Download" src="https://img.shields.io/badge/download-single%20HTML%20file-7c3aed?style=for-the-badge"></a>
</p>
<p align="center">Oil & Gas · Stimulation · part of <a href="../../README.md"><b>Subsurface Visual Lab</b></a> · MIT · v1.1.0</p>

## Quick start

| Platform | How |
|---|---|
| Single file | Download 14-skin-stimulation-selector.html from the [latest release](https://github.com/MatinShahin/subsurface-visual-lab/releases/latest) and double-click it |
| Windows | Double-click **run.bat** in this folder |
| macOS / Linux | ./run.sh (or double-click index.html) |
| Web | Open the [live version](https://MatinShahin.github.io/subsurface-visual-lab/tools/14-skin-stimulation-selector/) |

No installation, no internet and no server are needed. All physics runs in plain JavaScript inside the page.

## What you see

- 3-D cone of depression with the skin pressure 'cliff', the damaged zone and fracture wings.
- Top-view inset of perforation tunnels by phasing and penetration.
- Skin breakdown bars, treatment comparison cards and the pressure-vs-radius profile.

## Engineering inside

- Hawkins damage skin; Karakas & Tariq perforation skin (s<sub>H</sub> + s<sub>V</sub> + s<sub>wb</sub>) with damage interaction
- McLeod crushed-zone skin; Brons & Marting partial-penetration skin
- Fracture effective wellbore radius from x<sub>f</sub> and F<sub>CD</sub>; steady-state radial inflow

The page itself has an expandable **Method & assumptions** panel with the full equations.

## Inputs → outputs

- **Inputs:** k, h, k<sub>v</sub>/k<sub>h</sub>, drawdown, viscosity, damage ratio and radius, shot density, penetration, tunnel radius, phasing, crushed-zone ratio, completed fraction, x<sub>f</sub>, F<sub>CD</sub>.
- **Outputs:** Skin components, total skin, Δp from skin, flow efficiency, rate for each treatment, best option.
- Every chart has a **CSV** button to export the plotted data, and a hover crosshair to read values.
- **⤢ Full screen** turns the page into a live dashboard: the animation and every plot fit one screen and update together while it plays (Esc to exit).
- **☀ / ☾** in the header switches between the dark theme (default) and a light theme; the choice is remembered.

## Validation

| Check | Model | Reference | Source | |
|---|---:|---:|---|:-:|
| Hawkins damage skin | 19.23 | 19.24 | Hawkins (1956): s<sub>d</sub> = (k/k<sub>s</sub> − 1)·ln(r<sub>s</sub>/r<sub>w</sub>); k/k<sub>s</sub> = 10, r<sub>s</sub> = 3 ft, r<sub>w</sub> = 0.354 ft → 19.24 | ✅ |
| Karakas–Tariq coefficients | 0 | 0 | Karakas & Tariq (1991), Table 1, for 0°, 45°, 60°, 90°, 120° and 180° phasing | ✅ |


## Limitations

Steady-state single-phase; idealised treatment outcomes; no non-Darcy skin. This tool is for screening, teaching and communication. It is **not** a substitute for a calibrated simulator or for engineering sign-off.

## References

1. Hawkins, M.F. (1956). A note on the skin effect. *Trans. AIME* 207.
2. Karakas, M., Tariq, S.M. (1991). Semianalytical productivity models for perforated completions. *SPE Production Engineering* 6(1).
3. McLeod, H.O. (1983). The effect of perforating conditions on well performance. *JPT* 35(1).
4. Brons, F., Marting, V.E. (1961). The effect of restricted fluid entry on well productivity. *JPT* 13(2).

## Files

```
14-skin-stimulation-selector/
├── index.html   ← the simulator (uses ../../assets/common.css + common.js)
├── run.bat      ← Windows launcher
├── run.sh       ← macOS / Linux launcher
└── README.md
```

---
Developed by **Matin Shahin**, Founder, Chairman & CTO · Co-founder & Research Director, Geoenergy Engineering Research Lab
