<p align="center"><img src="../../docs/media/01-gas-well-liquid-loading.gif" alt="Gas Well Liquid Loading animation" width="100%"></p>

<h1 align="center">Gas Well Liquid Loading</h1>
<p align="center"><b>Watch a horizontal gas well deplete and load up with liquid, segment by segment.</b></p>
<p align="center">
<a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/01-gas-well-liquid-loading/"><img alt="Open live" src="https://img.shields.io/badge/▶%20open%20live-in%20your%20browser-19d3f5?style=for-the-badge"></a>
<a href="https://github.com/MatinShahin/subsurface-visual-lab/releases/latest"><img alt="Download" src="https://img.shields.io/badge/download-single%20HTML%20file-7c3aed?style=for-the-badge"></a>
</p>
<p align="center">Oil & Gas · Production · part of <a href="../../README.md"><b>Subsurface Visual Lab</b></a> · MIT · v1.1.0</p>

## Quick start

| Platform | How |
|---|---|
| Single file | Download 01-gas-well-liquid-loading.html from the [latest release](https://github.com/MatinShahin/subsurface-visual-lab/releases/latest) and double-click it |
| Windows | Double-click **run.bat** in this folder |
| macOS / Linux | ./run.sh (or double-click index.html) |
| Web | Open the [live version](https://MatinShahin.github.io/subsurface-visual-lab/tools/01-gas-well-liquid-loading/) |

No installation, no internet and no server are needed. All physics runs in plain JavaScript inside the page.

## What you see

- L-shaped well (vertical → build → lateral) split into 64 segments, in a **Schematic** view (regimes colour-coded) and a **Transparent** view (animated droplets, wall films, bubbles, stratified layer).
- Film direction arrows show whether liquid is **lifted ↑** or **falling back ↓** in every segment.
- Segment inspector (−/+ or tap the pipe) with local p, T, v<sub>g</sub>, v<sub>c</sub>, regime and indicative holdup.
- True-scale **whole-well** inset, production and pressure history, and the velocity profile along the well.
- Transport controls: ×1 / ×10 / ×100 / ×500, Play, Pause, **Shut in / Reopen**, Reset.

## Engineering inside

- Turner et al. (1969) droplet model with a +20 % adjustment, or Coleman et al. (1991): v<sub>c</sub> = K·σ^0.25·(ρL−ρg)^0.25/ρg^0.5
- Critical rate q<sub>c</sub> = 3.067·p·v<sub>c</sub>·A/(T·z) (MMscf/d)
- Back-pressure IPR q = C·(p̄² − p<sub>wf²</sub>)^n coupled to a 64-segment wellbore pressure march (gravity + Jain friction)
- Volumetric p/z material balance; z-factor from Papay with Sutton pseudo-criticals
- Liquid inventory: lifting efficiency from v<sub>g</sub>/v<sub>c</sub> at the most critical point; accumulation in the lateral, then as a column
- Deliquification: foam (effective v<sub>c</sub> × 0.55), velocity string (tubing ID), lower wellhead pressure, shut-in cycles

The page itself has an expandable **Method & assumptions** panel with the full equations.

## Inputs → outputs

- **Inputs:** Initial reservoir pressure, GIIP, deliverability C, kick-off depth, lateral length, tubing ID, wellhead pressure, liquid type and LGR, gas gravity, critical-velocity model, foam on/off.
- **Outputs:** Gas rate, critical rate, min v<sub>g</sub>/v<sub>c</sub>, p̄, p<sub>wf</sub>, liquid volume and column height, recovery, cumulative gas; CSV for every chart.
- Every chart has a **CSV** button to export the plotted data, and a hover crosshair to read values.
- **⤢ Full screen** turns the page into a live dashboard: the animation and every plot fit one screen and update together while it plays (Esc to exit).
- **☀ / ☾** in the header switches between the dark theme (default) and a light theme; the choice is remembered.

## Validation

| Check | Model | Reference | Source | |
|---|---:|---:|---|:-:|
| Gas z-factor, Papay + Sutton (sg 0.65, 2000 psia, 140 °F) | 0.8551 | 0.85 | Standing–Katz chart at Tpr = 1.64, Ppr = 2.98 reads z ≈ 0.85 (Standing & Katz, 1942) | ✅ |
| Turner critical velocity for water, field units | 13.38 | 13.42 | Lea, Nickens & Wells, Gas Well Deliquification (2008): v<sub>t</sub> = 5.34·(67 − ρg)^0.25 / ρg^0.5 ft/s (Turner +20 %) | ✅ |


## Limitations

The holdup values are indicative, not from a mechanistic multiphase correlation, and no angle correction is applied to the critical velocity in deviated sections. This tool is for screening, teaching and communication. It is **not** a substitute for a calibrated simulator or for engineering sign-off.

## References

1. Turner, R.G., Hubbard, M.G., Dukler, A.E. (1969). Analysis and prediction of minimum flow rate for the continuous removal of liquids from gas wells. *JPT* 21(11).
2. Coleman, S.B., Clay, H.B., McCurdy, D.G., Norris, H.L. (1991). A new look at predicting gas-well load-up. *JPT* 43(3).
3. Lea, J.F., Nickens, H.V., Wells, M.R. (2008). *Gas Well Deliquification*, 2nd ed. Gulf Professional Publishing.

## Files

```
01-gas-well-liquid-loading/
├── index.html   ← the simulator (uses ../../assets/common.css + common.js)
├── run.bat      ← Windows launcher
├── run.sh       ← macOS / Linux launcher
└── README.md
```

---
Developed by **Matin Shahin**, Founder, Chairman & CTO · Co-founder & Research Director, Geoenergy Engineering Research Lab
