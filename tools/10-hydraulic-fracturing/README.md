<p align="center"><img src="../../docs/media/10-hydraulic-fracturing.gif" alt="Hydraulic Fracturing animation" width="100%"></p>

<h1 align="center">Hydraulic Fracturing</h1>
<p align="center"><b>Pump a frac job and watch the fracture grow between stress barriers and pack with proppant.</b></p>
<p align="center">
<a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/10-hydraulic-fracturing/"><img alt="Open live" src="https://img.shields.io/badge/▶%20open%20live-in%20your%20browser-19d3f5?style=for-the-badge"></a>
<a href="https://github.com/MatinShahin/subsurface-visual-lab/releases/latest"><img alt="Download" src="https://img.shields.io/badge/download-single%20HTML%20file-7c3aed?style=for-the-badge"></a>
</p>
<p align="center">Oil & Gas · Stimulation · part of <a href="../../README.md"><b>Subsurface Visual Lab</b></a> · MIT · v1.1.0</p>

## Quick start

| Platform | How |
|---|---|
| Single file | Download 10-hydraulic-fracturing.html from the [latest release](https://github.com/MatinShahin/subsurface-visual-lab/releases/latest) and double-click it |
| Windows | Double-click **run.bat** in this folder |
| macOS / Linux | ./run.sh (or double-click index.html) |
| Web | Open the [live version](https://MatinShahin.github.io/subsurface-visual-lab/tools/10-hydraulic-fracturing/) |

No installation, no internet and no server are needed. All physics runs in plain JavaScript inside the page.

## What you see

- Side view of the fracture plane with pay zone and stress barriers, pad fluid, slurry and the settled proppant bank, plus the leak-off halo.
- Plan-view width profile inset and a stress-profile bar; a height-growth warning appears when net pressure approaches the barrier contrast.
- Half-length vs time, the Nolte–Smith log–log net-pressure plot and the Nolte proppant schedule.

## Engineering inside

- PKN width w<sub>max</sub> = 0.3·[qμ(1−ν)x<sub>f</sub>/G]^(1/4), net pressure p<sub>net</sub> = w<sub>max</sub>·E′/(2h<sub>f</sub>)
- Carter leak-off length solution (Howard & Fast) solved jointly with the width
- Nolte pad fraction and proppant ramp from fluid efficiency
- Propped width, F<sub>CD</sub>, effective wellbore radius and folds of increase

The page itself has an expandable **Method & assumptions** panel with the full equations.

## Inputs → outputs

- **Inputs:** Rate, pump time, viscosity, max ppa, E, ν, height, barrier stress contrast, C<sub>L</sub>, spurt, reservoir k, proppant permeability, r<sub>e</sub>.
- **Outputs:** x<sub>f</sub>, max width, net pressure, efficiency, pad %, proppant mass, propped width, F<sub>CD</sub>, fracture skin, folds of increase.
- Every chart has a **CSV** button to export the plotted data, and a hover crosshair to read values.
- **⤢ Full screen** turns the page into a live dashboard: the animation and every plot fit one screen and update together while it plays (Esc to exit).
- **☀ / ☾** in the header switches between the dark theme (default) and a light theme; the choice is remembered.

## Validation

| Check | Model | Reference | Source | |
|---|---:|---:|---|:-:|
| Fluid efficiency rises toward 1 as leak-off vanishes | 1 | 1 | Carter/Nolte volume balance: η = V<sub>frac</sub> / V<sub>pumped</sub> increases monotonically as C<sub>L</sub> → 0 (checked over C<sub>L</sub> = 0.01 … 0.0002 ft/√min) | ✅ |
| Nolte pad fraction | 0.07739 | 0.07739 | Nolte (1986): f<sub>pad</sub> = (1 − η)/(1 + η) | ✅ |
| Carter leak-off solution (Howard & Fast, 1957) | 1018 | 1018 | x<sub>f</sub> = q<sub>w</sub>·w̄/(4π·C<sub>L</sub>²·h)·[exp(β²)·erfc(β) + 2β/√π − 1], β = 2·C<sub>L</sub>·√(πt)/(w̄ + 2S<sub>p</sub>): re-evaluated here with an independent erfc | ✅ |


## Limitations

Constant height (breach is only flagged), Newtonian fluid, simple proppant bank. This tool is for screening, teaching and communication. It is **not** a substitute for a calibrated simulator or for engineering sign-off.

## References

1. Perkins, T.K., Kern, L.R. (1961). Widths of hydraulic fractures. *JPT* 13(9).
2. Nordgren, R.P. (1972). Propagation of a vertical hydraulic fracture. *SPE Journal* 12(4).
3. Howard, G.C., Fast, C.R. (1957). Optimum fluid characteristics for fracture extension. *API Drilling & Production Practice*.
4. Nolte, K.G., Smith, M.B. (1981). Interpretation of fracturing pressures. *JPT* 33(9).
5. Cinco-Ley, H., Samaniego-V., F. (1981). Transient pressure analysis for fractured wells. *JPT* 33(9).

## Files

```
10-hydraulic-fracturing/
├── index.html   ← the simulator (uses ../../assets/common.css + common.js)
├── run.bat      ← Windows launcher
├── run.sh       ← macOS / Linux launcher
└── README.md
```

---
Developed by **Matin Shahin**, Founder, Chairman & CTO · Co-founder & Research Director, Geoenergy Engineering Research Lab
