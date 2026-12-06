<p align="center"><img src="../../docs/media/12-esp-electrical-submersible-pump.gif" alt="ESP · Electrical Submersible Pump animation" width="100%"></p>

<h1 align="center">ESP · Electrical Submersible Pump</h1>
<p align="center"><b>Change the VSD frequency and watch the pump curve, operating point and impellers respond.</b></p>
<p align="center">
<a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/12-esp-electrical-submersible-pump/"><img alt="Open live" src="https://img.shields.io/badge/▶%20open%20live-in%20your%20browser-19d3f5?style=for-the-badge"></a>
<a href="https://github.com/MatinShahin/subsurface-visual-lab/releases/latest"><img alt="Download" src="https://img.shields.io/badge/download-single%20HTML%20file-7c3aed?style=for-the-badge"></a>
</p>
<p align="center">Oil & Gas · Artificial lift · part of <a href="../../README.md"><b>Subsurface Visual Lab</b></a> · MIT · v1.1.0</p>

## Quick start

| Platform | How |
|---|---|
| Single file | Download 12-esp-electrical-submersible-pump.html from the [latest release](https://github.com/MatinShahin/subsurface-visual-lab/releases/latest) and double-click it |
| Windows | Double-click **run.bat** in this folder |
| macOS / Linux | ./run.sh (or double-click index.html) |
| Web | Open the [live version](https://MatinShahin.github.io/subsurface-visual-lab/tools/12-esp-electrical-submersible-pump/) |

No installation, no internet and no server are needed. All physics runs in plain JavaScript inside the page.

## What you see

- Well cut-away with VSD panel, power cable, spinning impeller stages, intake, seal, motor, sensor and fluid level.
- Head–rate chart with 40–70 Hz curves, the system TDH curve, the operating point and the recommended range.
- Stage efficiency curve; gas bubbles at the intake when free gas is present.

## Engineering inside

- Generic stage curve and efficiency; affinity laws q∝f, H∝f², P∝f³
- System TDH = net lift + Hazen–Williams tubing friction + wellhead pressure head
- BHP, suggested motor size, motor cooling velocity, gas volume fraction at the intake

The page itself has an expandable **Method & assumptions** panel with the full equations.

## Inputs → outputs

- **Inputs:** Frequency, stages, BEP rate, head per stage, efficiency, setting depth, reservoir pressure, PI, SG, wellhead pressure, GOR, tubing ID.
- **Outputs:** Rate, TDH, PIP, fluid over pump, efficiency, BHP, motor size, GVF, cooling velocity, p<sub>wf</sub>, drawdown, AOF.
- Every chart has a **CSV** button to export the plotted data, and a hover crosshair to read values.
- **⤢ Full screen** turns the page into a live dashboard: the animation and every plot fit one screen and update together while it plays (Esc to exit).
- **☀ / ☾** in the header switches between the dark theme (default) and a light theme; the choice is remembered.

## Validation

| Check | Model | Reference | Source | |
|---|---:|---:|---|:-:|
| Affinity laws: head scales with frequency² | 0.6944 | 0.6944 | Centrifugal pump affinity laws: Q ∝ f, H ∝ f² | ✅ |


## Limitations

Generic curves, water-like viscosity, no gas head degradation. This tool is for screening, teaching and communication. It is **not** a substitute for a calibrated simulator or for engineering sign-off.

## References

1. API RP 11S4 (2002). *Recommended Practice for Sizing and Selection of Electric Submersible Pump Installations*.
2. Takacs, G. (2017). *Electrical Submersible Pumps Manual*, 2nd ed. Gulf Professional Publishing.

## Files

```
12-esp-electrical-submersible-pump/
├── index.html   ← the simulator (uses ../../assets/common.css + common.js)
├── run.bat      ← Windows launcher
├── run.sh       ← macOS / Linux launcher
└── README.md
```

---
Developed by **Matin Shahin**, Founder, Chairman & CTO · Co-founder & Research Director, Geoenergy Engineering Research Lab
