<p align="center"><img src="../../docs/media/05-waterflood-buckley-leverett.gif" alt="Waterflood · Buckley–Leverett animation" width="100%"></p>

<h1 align="center">Waterflood · Buckley–Leverett</h1>
<p align="center"><b>Push water through a reservoir and see the shock front and the residual oil left behind.</b></p>
<p align="center">
<a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/05-waterflood-buckley-leverett/"><img alt="Open live" src="https://img.shields.io/badge/▶%20open%20live-in%20your%20browser-19d3f5?style=for-the-badge"></a>
<a href="https://github.com/MatinShahin/subsurface-visual-lab/releases/latest"><img alt="Download" src="https://img.shields.io/badge/download-single%20HTML%20file-7c3aed?style=for-the-badge"></a>
</p>
<p align="center">Oil & Gas · Reservoir · part of <a href="../../README.md"><b>Subsurface Visual Lab</b></a> · MIT · v1.1.0</p>

## Quick start

| Platform | How |
|---|---|
| Single file | Download 05-waterflood-buckley-leverett.html from the [latest release](https://github.com/MatinShahin/subsurface-visual-lab/releases/latest) and double-click it |
| Windows | Double-click **run.bat** in this folder |
| macOS / Linux | ./run.sh (or double-click index.html) |
| Web | Open the [live version](https://MatinShahin.github.io/subsurface-visual-lab/tools/05-waterflood-buckley-leverett/) |

No installation, no internet and no server are needed. All physics runs in plain JavaScript inside the page.

## What you see

- Animated 1-D reservoir between injector and producer coloured by water saturation, with rock grains.
- A **pore-scale magnifier** at the flood front showing trapped residual oil ganglia.
- Saturation profile, fractional-flow curve with Welge tangent, relative permeability, and recovery/water-cut vs PVI.

## Engineering inside

- Corey relative permeability; f<sub>w</sub> = 1/(1 + k<sub>ro</sub>·μ<sub>w</sub>/(k<sub>rw</sub>·μ<sub>o</sub>))
- Method of characteristics: x<sub>D</sub> = t<sub>D</sub>·df<sub>w</sub>/dS<sub>w</sub>; shock at Welge tangent point
- Welge average saturation after breakthrough; recovery (S̄<sub>w</sub> − S<sub>wc</sub>)/(1 − S<sub>wc</sub>)
- Polymer flooding shown as increased injectant viscosity

The page itself has an expandable **Method & assumptions** panel with the full equations.

## Inputs → outputs

- **Inputs:** Oil and water viscosity, injectant (water/polymer), S<sub>wc</sub>, S<sub>or</sub>, Corey end-points and exponents.
- **Outputs:** Recovery (% OOIP), water cut, breakthrough PVI, front saturation, mobility ratio, max displacement efficiency.
- Every chart has a **CSV** button to export the plotted data, and a hover crosshair to read values.
- **⤢ Full screen** turns the page into a live dashboard: the animation and every plot fit one screen and update together while it plays (Esc to exit).
- **☀ / ☾** in the header switches between the dark theme (default) and a light theme; the choice is remembered.

## Validation

| Check | Model | Reference | Source | |
|---|---:|---:|---|:-:|
| Welge shock-front saturation, Corey n = 2, M = 1 | 0.6247 | 0.6243 | Closed form for quadratic Corey curves and equal viscosities: S<sub>n,f</sub> = 1/√2, so S<sub>wf</sub> = S<sub>wc</sub> + (1 − S<sub>wc</sub> − S<sub>or</sub>)/√2 | ✅ |
| Water breakthrough time (pore volumes) | 0.4988 | 0.4971 | Welge (1952): t<sub>BT</sub> = (S<sub>wf</sub> − S<sub>wc</sub>) / f<sub>w</sub>(S<sub>wf</sub>) = 0.4243 / 0.8536 = 0.497 PV for the case above | ✅ |


## Limitations

1-D, incompressible, horizontal, no capillary pressure; areal and vertical sweep not included. This tool is for screening, teaching and communication. It is **not** a substitute for a calibrated simulator or for engineering sign-off.

## References

1. Buckley, S.E., Leverett, M.C. (1942). Mechanism of fluid displacement in sands. *Trans. AIME* 146.
2. Welge, H.J. (1952). A simplified method for computing oil recovery by gas or water drive. *Trans. AIME* 195.
3. Corey, A.T. (1954). The interrelation between gas and oil relative permeabilities. *Producers Monthly* 19.

## Files

```
05-waterflood-buckley-leverett/
├── index.html   ← the simulator (uses ../../assets/common.css + common.js)
├── run.bat      ← Windows launcher
├── run.sh       ← macOS / Linux launcher
└── README.md
```

---
Developed by **Matin Shahin**, Founder, Chairman & CTO · Co-founder & Research Director, Geoenergy Engineering Research Lab
