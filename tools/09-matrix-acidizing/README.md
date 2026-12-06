<p align="center"><img src="../../docs/media/09-matrix-acidizing.gif" alt="Matrix Acidizing animation" width="100%"></p>

<h1 align="center">Matrix Acidizing</h1>
<p align="center"><b>Grow acid wormholes through a damaged carbonate, or remove sandstone damage with mud acid, below fracture pressure.</b></p>
<p align="center">
<a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/09-matrix-acidizing/"><img alt="Open live" src="https://img.shields.io/badge/▶%20open%20live-in%20your%20browser-19d3f5?style=for-the-badge"></a>
<a href="https://github.com/MatinShahin/subsurface-visual-lab/releases/latest"><img alt="Download" src="https://img.shields.io/badge/download-single%20HTML%20file-7c3aed?style=for-the-badge"></a>
</p>
<p align="center">Oil & Gas · Stimulation · part of <a href="../../README.md"><b>Subsurface Visual Lab</b></a> · MIT · v1.1.0</p>

## Quick start

| Platform | How |
|---|---|
| Single file | Download 09-matrix-acidizing.html from the [latest release](https://github.com/MatinShahin/subsurface-visual-lab/releases/latest) and double-click it |
| Windows | Double-click **run.bat** in this folder |
| macOS / Linux | ./run.sh (or double-click index.html) |
| Web | Open the [live version](https://MatinShahin.github.io/subsurface-visual-lab/tools/09-matrix-acidizing/) |

No installation, no internet and no server are needed. All physics runs in plain JavaScript inside the page.

## What you see

- Top view around the wellbore: damaged zone, branching wormholes whose pattern follows the local dissolution regime (face, dominant, ramified, uniform).
- Sandstone mode: HCl preflush, HF main flush and overflush rings, and precipitates if the preflush is skipped.
- Skin vs acid volume, bottom-hole injection pressure vs fracture pressure, and the PV-to-breakthrough curve with the live front position.

## Engineering inside

- Buijse & Glasbergen (2005) global wormhole model: v<sub>wh</sub> = W<sub>eff</sub>·v<sub>i^</sub>(2/3)·B(v<sub>i</sub>)
- Radial interstitial velocity v<sub>i</sub> = q/(2π r h φ); integration of the front radius
- Hawkins skin with an infinitely conductive wormholed zone
- Steady-state injectivity and maximum matrix rate below fracture pressure

The page itself has an expandable **Method & assumptions** panel with the full equations.

## Inputs → outputs

- **Inputs:** Rate, acid volume and viscosity, preflush, h, k, φ, damage ratio and radius, reservoir pressure, fracture gradient, TVD, lab v<sub>i,opt</sub> and PV<sub>bt,opt</sub>.
- **Outputs:** Skin, productivity gain, wormhole length, volume pumped, BH injection pressure, max matrix rate.
- Every chart has a **CSV** button to export the plotted data, and a hover crosshair to read values.
- **⤢ Full screen** turns the page into a live dashboard: the animation and every plot fit one screen and update together while it plays (Esc to exit).
- **☀ / ☾** in the header switches between the dark theme (default) and a light theme; the choice is remembered.

## Validation

| Check | Model | Reference | Source | |
|---|---:|---:|---|:-:|
| Wormhole velocity at the optimum injection rate | 1.807 | 1.807 | Buijse & Glasbergen (2005): at v<sub>i,opt</sub> the pore volumes to breakthrough equal PV<sub>bt,opt</sub>, so v<sub>wh</sub> = v<sub>i,opt</sub> / PV<sub>bt,opt</sub> (times the (1 − exp(−4))² factor) | ✅ |


## Limitations

Single-phase, no diversion, isothermal; sandstone kinetics are lumped into an effective live-acid fraction. This tool is for screening, teaching and communication. It is **not** a substitute for a calibrated simulator or for engineering sign-off.

## References

1. Buijse, M.A., Glasbergen, G. (2005). A semi-empirical model to calculate wormhole growth in carbonate acidizing. SPE 96892.
2. Fredd, C.N., Fogler, H.S. (1999). Optimum conditions for wormhole formation in carbonate porous media. *SPE Journal* 4(3).
3. Economides, M.J., Hill, A.D., Ehlig-Economides, C., Zhu, D. (2013). *Petroleum Production Systems*, 2nd ed., Ch. 14–16.

## Files

```
09-matrix-acidizing/
├── index.html   ← the simulator (uses ../../assets/common.css + common.js)
├── run.bat      ← Windows launcher
├── run.sh       ← macOS / Linux launcher
└── README.md
```

---
Developed by **Matin Shahin**, Founder, Chairman & CTO · Co-founder & Research Director, Geoenergy Engineering Research Lab
