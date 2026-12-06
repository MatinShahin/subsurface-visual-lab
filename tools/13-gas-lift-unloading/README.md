<p align="center"><img src="../../docs/media/13-gas-lift-unloading.gif" alt="Gas-Lift Unloading animation" width="100%"></p>

<h1 align="center">Gas-Lift Unloading</h1>
<p align="center"><b>Space the valves, inject gas and watch the well unload, valve by valve.</b></p>
<p align="center">
<a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/13-gas-lift-unloading/"><img alt="Open live" src="https://img.shields.io/badge/▶%20open%20live-in%20your%20browser-19d3f5?style=for-the-badge"></a>
<a href="https://github.com/MatinShahin/subsurface-visual-lab/releases/latest"><img alt="Download" src="https://img.shields.io/badge/download-single%20HTML%20file-7c3aed?style=for-the-badge"></a>
</p>
<p align="center">Oil & Gas · Artificial lift · part of <a href="../../README.md"><b>Subsurface Visual Lab</b></a> · MIT · v1.1.0</p>

## Quick start

| Platform | How |
|---|---|
| Single file | Download 13-gas-lift-unloading.html from the [latest release](https://github.com/MatinShahin/subsurface-visual-lab/releases/latest) and double-click it |
| Windows | Double-click **run.bat** in this folder |
| macOS / Linux | ./run.sh (or double-click index.html) |
| Web | Open the [live version](https://MatinShahin.github.io/subsurface-visual-lab/tools/13-gas-lift-unloading/) |

No installation, no internet and no server are needed. All physics runs in plain JavaScript inside the page.

## What you see

- Well cut-away with annulus level descending, gas entering through the active valve, aerated tubing above it, and valve states (open, closed, idle).
- Classic pressure–depth design chart: kill-fluid and unloading gradients, casing kick-off and operating lines, spacing traverse, valves and point of balance.
- Valve schedule table and lifted production.

## Engineering inside

- Graphical spacing for casing-pressure-operated valves with a stepped surface closing pressure
- Static gas-column casing pressure P<sub>c</sub> ≈ P<sub>s</sub>(1 + 2.5·10⁻⁵·D)
- Operating valve from the producing tubing pressure; lifted-gradient model vs GLR

The page itself has an expandable **Method & assumptions** panel with the full equations.

## Inputs → outputs

- **Inputs:** Kick-off and operating pressure, closing step, gas rate, depth, wellhead pressure, kill and unloading gradients, reservoir pressure, PI, formation gradient, GOR.
- **Outputs:** Number and depths of valves, operating valve, point of balance, lifted rate, injection GLR.
- Every chart has a **CSV** button to export the plotted data, and a hover crosshair to read values.
- **⤢ Full screen** turns the page into a live dashboard: the animation and every plot fit one screen and update together while it plays (Esc to exit).
- **☀ / ☾** in the header switches between the dark theme (default) and a light theme; the choice is remembered.

## Validation

This simulator is covered by the page-load and button smoke tests in tests/validate.py; model-specific cases are welcome (see [CONTRIBUTING](../../CONTRIBUTING.md)).

## Limitations

No valve mechanics (dome, R-ratio, port), simplified gradients, no temperature correction. This tool is for screening, teaching and communication. It is **not** a substitute for a calibrated simulator or for engineering sign-off.

## References

1. API RP 11V6 (1999). *Design of Continuous Flow Gas Lift Installations Using Injection Pressure Operated Valves*.
2. Brown, K.E. (1980). *The Technology of Artificial Lift Methods*, Vol. 2a. PennWell.

## Files

```
13-gas-lift-unloading/
├── index.html   ← the simulator (uses ../../assets/common.css + common.js)
├── run.bat      ← Windows launcher
├── run.sh       ← macOS / Linux launcher
└── README.md
```

---
Developed by **Matin Shahin**, Founder, Chairman & CTO · Co-founder & Research Director, Geoenergy Engineering Research Lab
