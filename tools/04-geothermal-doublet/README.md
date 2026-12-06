<p align="center"><img src="../../docs/media/04-geothermal-doublet.gif" alt="Geothermal Doublet animation" width="100%"></p>

<h1 align="center">Geothermal Doublet</h1>
<p align="center"><b>Watch the cold front travel from injector to producer, all the way to thermal breakthrough.</b></p>
<p align="center">
<a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/04-geothermal-doublet/"><img alt="Open live" src="https://img.shields.io/badge/▶%20open%20live-in%20your%20browser-19d3f5?style=for-the-badge"></a>
<a href="https://github.com/MatinShahin/subsurface-visual-lab/releases/latest"><img alt="Download" src="https://img.shields.io/badge/download-single%20HTML%20file-7c3aed?style=for-the-badge"></a>
</p>
<p align="center">Geothermal energy · part of <a href="../../README.md"><b>Subsurface Visual Lab</b></a> · MIT · v1.1.0</p>

## Quick start

| Platform | How |
|---|---|
| Single file | Download 04-geothermal-doublet.html from the [latest release](https://github.com/MatinShahin/subsurface-visual-lab/releases/latest) and double-click it |
| Windows | Double-click **run.bat** in this folder |
| macOS / Linux | ./run.sh (or double-click index.html) |
| Web | Open the [live version](https://MatinShahin.github.io/subsurface-visual-lab/tools/04-geothermal-doublet/) |

No installation, no internet and no server are needed. All physics runs in plain JavaScript inside the page.

## What you see

- Plan view of a doublet with dipole streamlines, moving water parcels and a reservoir temperature field.
- Dashed **thermal front** that advances with time; an alternative travel-time view.
- Production temperature, thermal power, ORC electric power and pump power over 100 years.

## Engineering inside

- Source–sink (dipole) Darcy flux field; streamline tracing with RK2
- Thermal retardation (ρc)<sub>w</sub>/(ρc)<sub>a</sub>; breakthrough per streamline; flow-weighted production temperature
- Gringarten & Sauty (1975) breakthrough t<sub>B</sub> = π(ρc)<sub>a</sub>·H·L²/(3(ρc)<sub>w</sub>·Q)
- DiPippo (2004) binary-plant efficiency; doublet Δp ≈ Qμ/(πkH)·ln(L/r<sub>w</sub>)

The page itself has an expandable **Method & assumptions** panel with the full equations.

## Inputs → outputs

- **Inputs:** Well spacing, flow rate, re-injection temperature, reservoir temperature, thickness, porosity, permeability, rock heat capacity.
- **Outputs:** Production temperature, MWth, MWe, pump power, breakthrough time, Δp, front/water speed ratio, cumulative energy.
- Every chart has a **CSV** button to export the plotted data, and a hover crosshair to read values.
- **⤢ Full screen** turns the page into a live dashboard: the animation and every plot fit one screen and update together while it plays (Esc to exit).
- **☀ / ☾** in the header switches between the dark theme (default) and a light theme; the choice is remembered.

## Validation

| Check | Model | Reference | Source | |
|---|---:|---:|---|:-:|
| Doublet thermal breakthrough time | 1.301e+09 | 1.301e+09 | Gringarten & Sauty (1975): t<sub>B</sub> = π·(ρc)<sub>a</sub>·H·L² / (3·(ρc)<sub>w</sub>·Q), (ρc)<sub>a</sub> = φ(ρc)<sub>w</sub> + (1−φ)(ρc)<sub>r</sub> | ✅ |


## Limitations

No heat recharge from confining layers (conservative), no regional flow, homogeneous reservoir (channelling would accelerate breakthrough). This tool is for screening, teaching and communication. It is **not** a substitute for a calibrated simulator or for engineering sign-off.

## References

1. Gringarten, A.C., Sauty, J.P. (1975). A theoretical study of heat extraction from aquifers with uniform regional flow. *JGR* 80(35).
2. DiPippo, R. (2004). Second law assessment of binary plants generating power from low-temperature geothermal fluids. *Geothermics* 33(5).
3. Willems, C.J.L. et al. (2017). The impact of reduction of doublet well spacing on the Net Present Value and the life time of fluvial Hot Sedimentary Aquifer doublets. *Geothermics* 68.

## Files

```
04-geothermal-doublet/
├── index.html   ← the simulator (uses ../../assets/common.css + common.js)
├── run.bat      ← Windows launcher
├── run.sh       ← macOS / Linux launcher
└── README.md
```

---
Developed by **Matin Shahin**, Founder, Chairman & CTO · Co-founder & Research Director, Geoenergy Engineering Research Lab
