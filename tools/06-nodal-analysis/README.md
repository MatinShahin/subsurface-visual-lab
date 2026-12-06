<p align="center"><img src="../../docs/media/06-nodal-analysis.gif" alt="Nodal Analysis animation" width="100%"></p>

<h1 align="center">Nodal Analysis</h1>
<p align="center"><b>Find where reservoir inflow meets tubing outflow, then change the system.</b></p>
<p align="center">
<a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/06-nodal-analysis/"><img alt="Open live" src="https://img.shields.io/badge/▶%20open%20live-in%20your%20browser-19d3f5?style=for-the-badge"></a>
<a href="https://github.com/MatinShahin/subsurface-visual-lab/releases/latest"><img alt="Download" src="https://img.shields.io/badge/download-single%20HTML%20file-7c3aed?style=for-the-badge"></a>
</p>
<p align="center">Oil & Gas · Production · part of <a href="../../README.md"><b>Subsurface Visual Lab</b></a> · MIT · v1.1.0</p>

## Quick start

| Platform | How |
|---|---|
| Single file | Download 06-nodal-analysis.html from the [latest release](https://github.com/MatinShahin/subsurface-visual-lab/releases/latest) and double-click it |
| Windows | Double-click **run.bat** in this folder |
| macOS / Linux | ./run.sh (or double-click index.html) |
| Web | Open the [live version](https://MatinShahin.github.io/subsurface-visual-lab/tools/06-nodal-analysis/) |

No installation, no internet and no server are needed. All physics runs in plain JavaScript inside the page.

## What you see

- Animated producing well: tubing coloured by liquid holdup, gas bubbles sized by void fraction and moving with mixture velocity, inflow converging at the node.
- IPR and VLP curves with the operating point and dashed sensitivities for other tubing sizes.
- Pressure traverse and holdup profile at the operating point; gas-lift valve visualised.

## Engineering inside

- Vogel composite IPR above/below bubble point
- Standing Rs and B<sub>o</sub>; free gas = GOR − Rs(p) + gas-lift gas above the valve
- Zuber–Findlay drift flux v<sub>g</sub> = 1.2·v<sub>m</sub> + 0.35·√(gD·Δρ/ρ<sub>L</sub>) for holdup; Jain friction
- Rightmost IPR/VLP intersection is the stable operating point; VLP minimum flags heading/instability

The page itself has an expandable **Method & assumptions** panel with the full equations.

## Inputs → outputs

- **Inputs:** Reservoir pressure, bubble point, PI, API, GOR, water cut, gas gravity, depth, tubing ID, wellhead pressure, gas-lift rate and valve depth.
- **Outputs:** Liquid/oil/water/gas rates, flowing BHP, drawdown, AOF, VLP minimum, stability status.
- Every chart has a **CSV** button to export the plotted data, and a hover crosshair to read values.
- **⤢ Full screen** turns the page into a live dashboard: the animation and every plot fit one screen and update together while it plays (Esc to exit).
- **☀ / ☾** in the header switches between the dark theme (default) and a light theme; the choice is remembered.

## Validation

| Check | Model | Reference | Source | |
|---|---:|---:|---|:-:|
| Vogel IPR at p<sub>wf</sub> = p̄/2 (saturated reservoir) | 0.7 | 0.7 | Vogel (1968): q/q<sub>max</sub> = 1 − 0.2·(p<sub>wf</sub>/p̄) − 0.8·(p<sub>wf</sub>/p̄)² = 0.70 | ✅ |
| Vogel absolute open flow | 2500 | 2500 | Vogel (1968) with J: q<sub>max</sub> = J·p̄ / 1.8 | ✅ |


## Limitations

Teaching-grade drift-flux VLP, not Beggs & Brill, Hagedorn & Brown or a mechanistic model, and not tuned to well tests. This tool is for screening, teaching and communication. It is **not** a substitute for a calibrated simulator or for engineering sign-off.

## References

1. Vogel, J.V. (1968). Inflow performance relationships for solution-gas drive wells. *JPT* 20(1).
2. Standing, M.B. (1947). A pressure-volume-temperature correlation for mixtures of California oils and gases. *API Drilling & Production Practice*.
3. Zuber, N., Findlay, J.A. (1965). Average volumetric concentration in two-phase flow systems. *J. Heat Transfer* 87(4).
4. Brill, J.P., Mukherjee, H. (1999). *Multiphase Flow in Wells*. SPE Monograph 17.

## Files

```
06-nodal-analysis/
├── index.html   ← the simulator (uses ../../assets/common.css + common.js)
├── run.bat      ← Windows launcher
├── run.sh       ← macOS / Linux launcher
└── README.md
```

---
Developed by **Matin Shahin**, Founder, Chairman & CTO · Co-founder & Research Director, Geoenergy Engineering Research Lab
