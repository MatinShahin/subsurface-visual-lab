<p align="center"><img src="../../docs/media/08-monte-carlo-volumetrics.gif" alt="Uncertainty · Monte Carlo Volumetrics animation" width="100%"></p>

<h1 align="center">Uncertainty · Monte Carlo Volumetrics</h1>
<p align="center"><b>Draw thousands of possible reservoirs and get P90/P50/P10 for oil, gas, CO₂ or geothermal.</b></p>
<p align="center">
<a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/08-monte-carlo-volumetrics/"><img alt="Open live" src="https://img.shields.io/badge/▶%20open%20live-in%20your%20browser-19d3f5?style=for-the-badge"></a>
<a href="https://github.com/MatinShahin/subsurface-visual-lab/releases/latest"><img alt="Download" src="https://img.shields.io/badge/download-single%20HTML%20file-7c3aed?style=for-the-badge"></a>
</p>
<p align="center">Cross-domain · Uncertainty · part of <a href="../../README.md"><b>Subsurface Visual Lab</b></a> · MIT · v1.1.0</p>

## Quick start

| Platform | How |
|---|---|
| Single file | Download 08-monte-carlo-volumetrics.html from the [latest release](https://github.com/MatinShahin/subsurface-visual-lab/releases/latest) and double-click it |
| Windows | Double-click **run.bat** in this folder |
| macOS / Linux | ./run.sh (or double-click index.html) |
| Web | Open the [live version](https://MatinShahin.github.io/subsurface-visual-lab/tools/08-monte-carlo-volumetrics/) |

No installation, no internet and no server are needed. All physics runs in plain JavaScript inside the page.

## What you see

- Live **realisation** view: an isometric reservoir block whose size, porosity speckle and fluid fill change with every sample.
- Histogram with P90/P50/P10, exceedance (probability) curve, and tornado sensitivity.
- Four modes: Oil reserves, Gas reserves, CO₂ storage capacity, Geothermal MWe.

## Engineering inside

- Oil: STOIIP = 7758·A·h·φ·(1−S<sub>w</sub>)/B<sub>o</sub>; Gas: GIIP = 43560·A·h·φ·(1−S<sub>w</sub>)/B<sub>g</sub>
- CO₂ (US DOE/NETL): G = A·h·φ·ρ<sub>CO₂</sub>·E
- Geothermal (USGS heat-in-place): Q = (ρc)<sub>v</sub>·A·h·(T<sub>r</sub> − T<sub>ref</sub>); P = Q·R·η/(F·t)
- PERT (Beta, λ = 4), triangular or uniform sampling with a seeded RNG

The page itself has an expandable **Method & assumptions** panel with the full equations.

## Inputs → outputs

- **Inputs:** Low/best/high for each parameter of the chosen mode; distribution type; number of samples (5k–100k).
- **Outputs:** P90, P50, P10, mean, deterministic best case, P10/P90 ratio, histogram, exceedance curve, tornado; CSV export.
- Every chart has a **CSV** button to export the plotted data, and a hover crosshair to read values.
- **⤢ Full screen** turns the page into a live dashboard: the animation and every plot fit one screen and update together while it plays (Esc to exit).
- **☀ / ☾** in the header switches between the dark theme (default) and a light theme; the choice is remembered.

## Validation

This simulator is covered by the page-load and button smoke tests in tests/validate.py; model-specific cases are welcome (see [CONTRIBUTING](../../CONTRIBUTING.md)).

## Limitations

Inputs are sampled independently (no correlation); simple volumetric methods only. This tool is for screening, teaching and communication. It is **not** a substitute for a calibrated simulator or for engineering sign-off.

## References

1. SPE/WPC/AAPG/SPEE/SEG/SPWLA/EAGE (2018). *Petroleum Resources Management System (PRMS)*.
2. Goodman, A. et al. (2011). U.S. DOE methodology for the development of geologic storage potential for carbon dioxide at the national and regional scale. *IJGGC* 5(4).
3. Muffler, P., Cataldi, R. (1978). Methods for regional assessment of geothermal resources. *Geothermics* 7.
4. Williams, C.F., Reed, M.J., Mariner, R.H. (2008). A review of methods applied by the U.S. Geological Survey in the assessment of identified geothermal resources. USGS OFR 2008-1296.

## Files

```
08-monte-carlo-volumetrics/
├── index.html   ← the simulator (uses ../../assets/common.css + common.js)
├── run.bat      ← Windows launcher
├── run.sh       ← macOS / Linux launcher
└── README.md
```

---
Developed by **Matin Shahin**, Founder, Chairman & CTO · Co-founder & Research Director, Geoenergy Engineering Research Lab
