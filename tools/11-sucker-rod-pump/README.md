<p align="center"><img src="../../docs/media/11-sucker-rod-pump.gif" alt="Sucker-Rod Pump animation" width="100%"></p>

<h1 align="center">Sucker-Rod Pump</h1>
<p align="center"><b>Animate a beam pumping unit and read its dynamometer cards like a field engineer.</b></p>
<p align="center">
<a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/11-sucker-rod-pump/"><img alt="Open live" src="https://img.shields.io/badge/▶%20open%20live-in%20your%20browser-19d3f5?style=for-the-badge"></a>
<a href="https://github.com/MatinShahin/subsurface-visual-lab/releases/latest"><img alt="Download" src="https://img.shields.io/badge/download-single%20HTML%20file-7c3aed?style=for-the-badge"></a>
</p>
<p align="center">Oil & Gas · Artificial lift · part of <a href="../../README.md"><b>Subsurface Visual Lab</b></a> · MIT · v1.1.0</p>

## Quick start

| Platform | How |
|---|---|
| Single file | Download 11-sucker-rod-pump.html from the [latest release](https://github.com/MatinShahin/subsurface-visual-lab/releases/latest) and double-click it |
| Windows | Double-click **run.bat** in this folder |
| macOS / Linux | ./run.sh (or double-click index.html) |
| Web | Open the [live version](https://MatinShahin.github.io/subsurface-visual-lab/tools/11-sucker-rod-pump/) |

No installation, no internet and no server are needed. All physics runs in plain JavaScript inside the page.

## What you see

- Beam unit with walking beam, horsehead, crank, counterweight and pitman, all moving with the polished rod.
- Downhole pump zoom: plunger, barrel fill, and traveling and standing valves opening and closing.
- Live surface and pump dynamometer cards, with patterns for full pump, fluid pound and gas interference.

## Engineering inside

- Pump displacement PD = 0.1166·S<sub>p</sub>·N·d<sub>p²</sub> with rod stretch δ = F<sub>o</sub>·L/(A<sub>r</sub>·E)
- Mills acceleration factor α = S·N²/70 500; PPRL, MPRL, counterbalance, peak torque, PRHP
- Pump fillage from PI inflow at pumped-off intake pressure and free gas at the intake

The page itself has an expandable **Method & assumptions** panel with the full equations.

## Inputs → outputs

- **Inputs:** SPM, stroke length, pump depth, plunger size, rod size, reservoir pressure, PI, SG, GOR, gas-separator efficiency.
- **Outputs:** Production, displacement, fillage, plunger stroke, rod stretch, PIP, fluid over pump, PPRL/MPRL, torque, PRHP, lift efficiency.
- Every chart has a **CSV** button to export the plotted data, and a hover crosshair to read values.
- **⤢ Full screen** turns the page into a live dashboard: the animation and every plot fit one screen and update together while it plays (Esc to exit).
- **☀ / ☾** in the header switches between the dark theme (default) and a light theme; the choice is remembered.

## Validation

| Check | Model | Reference | Source | |
|---|---:|---:|---|:-:|
| Plunger displacement (API RP 11L) | 223.3 | 223.3 | PD = 0.1166·S<sub>p</sub>·N·d<sub>p</sub>² bbl/d (with 10 % slippage in the model) | ✅ |


## Limitations

Kinematic card construction (not a wave-equation solution); single-taper steel rods; tubing anchored. This tool is for screening, teaching and communication. It is **not** a substitute for a calibrated simulator or for engineering sign-off.

## References

1. API RP 11L (2008). *Recommended Practice for Design Calculations for Sucker Rod Pumping Systems*.
2. Gibbs, S.G. (1963). Predicting the behavior of sucker-rod pumping systems. *JPT* 15(7).
3. Takacs, G. (2015). *Sucker-Rod Pumping Handbook*. Gulf Professional Publishing.

## Files

```
11-sucker-rod-pump/
├── index.html   ← the simulator (uses ../../assets/common.css + common.js)
├── run.bat      ← Windows launcher
├── run.sh       ← macOS / Linux launcher
└── README.md
```

---
Developed by **Matin Shahin**, Founder, Chairman & CTO · Co-founder & Research Director, Geoenergy Engineering Research Lab
