<p align="center"><img src="../../docs/media/07-drilling-mud-window.gif" alt="Drilling Mud-Weight Window animation" width="100%"></p>

<h1 align="center">Drilling Mud-Weight Window</h1>
<p align="center"><b>Drill through overpressure. Casing strings appear as you go, and kicks and losses light up.</b></p>
<p align="center">
<a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/07-drilling-mud-window/"><img alt="Open live" src="https://img.shields.io/badge/▶%20open%20live-in%20your%20browser-19d3f5?style=for-the-badge"></a>
<a href="https://github.com/MatinShahin/subsurface-visual-lab/releases/latest"><img alt="Download" src="https://img.shields.io/badge/download-single%20HTML%20file-7c3aed?style=for-the-badge"></a>
</p>
<p align="center">Oil & Gas · Drilling · part of <a href="../../README.md"><b>Subsurface Visual Lab</b></a> · MIT · v1.1.0</p>

## Quick start

| Platform | How |
|---|---|
| Single file | Download 07-drilling-mud-window.html from the [latest release](https://github.com/MatinShahin/subsurface-visual-lab/releases/latest) and double-click it |
| Windows | Double-click **run.bat** in this folder |
| macOS / Linux | ./run.sh (or double-click index.html) |
| Web | Open the [live version](https://MatinShahin.github.io/subsurface-visual-lab/tools/07-drilling-mud-window/) |

No installation, no internet and no server are needed. All physics runs in plain JavaScript inside the page.

## What you see

- Animated well being drilled with telescoping casing strings, mud in the hole and the bit glowing by status.
- **Kick** (gas influx bubbles) when MW < pore pressure; **losses** (fractures) when ECD > fracture gradient.
- Classic pressure–depth plot: pore pressure, fracture, overburden, collapse, planned MW, ECD and casing shoes.
- Automatic bottom-up casing program table.

## Engineering inside

- Overburden from exponential compaction density trend; offshore water column supported
- Pore pressure: hydrostatic then cosine ramp to peak overpressure
- Eaton (1969) fracture gradient with depth-dependent Poisson's ratio
- Bottom-up casing seat selection with trip and kick margins

The page itself has an expandable **Method & assumptions** panel with the full equations.

## Inputs → outputs

- **Inputs:** TD, water depth, top of overpressure, peak pore pressure, transition thickness, shale strength, trip margin, kick margin, ECD friction, MW offset.
- **Outputs:** PP, MW, ECD, FG, window width, BHP, overbalance, overburden at bit; casing program.
- Every chart has a **CSV** button to export the plotted data, and a hover crosshair to read values.
- **⤢ Full screen** turns the page into a live dashboard: the animation and every plot fit one screen and update together while it plays (Esc to exit).
- **☀ / ☾** in the header switches between the dark theme (default) and a light theme; the choice is remembered.

## Validation

| Check | Model | Reference | Source | |
|---|---:|---:|---|:-:|
| Hydrostatic pore pressure above overpressure | 8.6 | 8.6 | Normal pressure 8.6 ppg ≈ 0.447 psi/ft (Gulf of Mexico brine) | ✅ |
| Eaton fracture gradient lies between pore pressure and overburden | 1 | 1 | Eaton (1969): FG = ν/(1−ν)·(OBG − PP) + PP, 0 < ν < 0.5 | ✅ |


## Limitations

Synthetic pressure profiles; collapse gradient is indicative. Real wells need offset data and calibrated geomechanics. This tool is for screening, teaching and communication. It is **not** a substitute for a calibrated simulator or for engineering sign-off.

## References

1. Eaton, B.A. (1969). Fracture gradient prediction and its application in oilfield operations. *JPT* 21(10).
2. Mouchet, J.-P., Mitchell, A. (1989). *Abnormal Pressures While Drilling*. Elf Aquitaine Manuals.
3. Zoback, M.D. (2007). *Reservoir Geomechanics*. Cambridge University Press.

## Files

```
07-drilling-mud-window/
├── index.html   ← the simulator (uses ../../assets/common.css + common.js)
├── run.bat      ← Windows launcher
├── run.sh       ← macOS / Linux launcher
└── README.md
```

---
Developed by **Matin Shahin**, Founder, Chairman & CTO · Co-founder & Research Director, Geoenergy Engineering Research Lab
