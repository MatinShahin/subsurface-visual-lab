<p align="center"><img src="../../docs/media/16-how-seismic-acquisition-works.gif" alt="How Seismic Acquisition Works animation" width="100%"></p>

<h1 align="center">How Seismic Acquisition Works</h1>
<p align="center"><b>From a vibroseis or air-gun shot to a stacked seismic image, step by step.</b></p>
<p align="center">
<a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/16-how-seismic-acquisition-works/"><img alt="Open live" src="https://img.shields.io/badge/▶%20open%20live-in%20your%20browser-19d3f5?style=for-the-badge"></a>
<a href="https://github.com/MatinShahin/subsurface-visual-lab/releases/latest"><img alt="Download" src="https://img.shields.io/badge/download-single%20HTML%20file-7c3aed?style=for-the-badge"></a>
</p>
<p align="center">Geophysics · Seismic · part of <a href="../../README.md"><b>Subsurface Visual Lab</b></a> · MIT · v1.1.0</p>

## Quick start

| Platform | How |
|---|---|
| Single file | Download 16-how-seismic-acquisition-works.html from the [latest release](https://github.com/MatinShahin/subsurface-visual-lab/releases/latest) and double-click it |
| Windows | Double-click **run.bat** in this folder |
| macOS / Linux | ./run.sh (or double-click index.html) |
| Web | Open the [live version](https://MatinShahin.github.io/subsurface-visual-lab/tools/16-how-seismic-acquisition-works/) |

No installation, no internet and no server are needed. All physics runs in plain JavaScript inside the page.

## What you see

- Earth model with layers and an anticline; land (vibroseis plus geophones) or marine (vessel, air gun and streamer) survey.
- Expanding wavefronts and reflected ray paths with moving pulses; receivers light up as echoes arrive.
- Shot gather recorded live (hyperbolas), NMO correction animation, stacking into one trace, and roll-along building the stacked section.

## Engineering inside

- Reflection coefficient R = (Z₂ − Z₁)/(Z₂ + Z₁)
- Hyperbolic moveout t = √(t₀² + x²/V<sub>rms²</sub>), Dix RMS velocity
- NMO correction, stacking fold and √fold signal-to-noise gain

The page itself has an expandable **Method & assumptions** panel with the full equations.

## Inputs → outputs

- **Inputs:** Survey type, channels, receiver spacing, number of shots, dominant frequency, random noise, anticline height.
- **Outputs:** Shot gather, NMO-corrected gather, stacked trace, stacked section; shots, fold, spread length, S/N gain.
- Every chart has a **CSV** button to export the plotted data, and a hover crosshair to read values.
- **⤢ Full screen** turns the page into a live dashboard: the animation and every plot fit one screen and update together while it plays (Esc to exit).
- **☀ / ☾** in the header switches between the dark theme (default) and a light theme; the choice is remembered.

## Validation

| Check | Model | Reference | Source | |
|---|---:|---:|---|:-:|
| Ricker wavelet zero crossing | 0 | 0 | Ricker (1953): w(t) = (1 − 2π²f²t²)·e^(−π²f²t²) is zero at t = 1/(π f √2) | ✅ |
| Ricker wavelet peak | 1 | 1 | w(0) = 1 | ✅ |


## Limitations

Straight rays, per-midpoint hyperbolas, each shot stacked at its source position; no multiples, ground roll, statics or migration. This tool is for screening, teaching and communication. It is **not** a substitute for a calibrated simulator or for engineering sign-off.

## References

1. Yilmaz, Ö. (2001). *Seismic Data Analysis*. SEG.
2. Sheriff, R.E., Geldart, L.P. (1995). *Exploration Seismology*, 2nd ed. Cambridge University Press.

## Files

```
16-how-seismic-acquisition-works/
├── index.html   ← the simulator (uses ../../assets/common.css + common.js)
├── run.bat      ← Windows launcher
├── run.sh       ← macOS / Linux launcher
└── README.md
```

---
Developed by **Matin Shahin**, Founder, Chairman & CTO · Co-founder & Research Director, Geoenergy Engineering Research Lab
