<p align="center"><img src="../../docs/media/15-how-well-logging-works.gif" alt="How Well Logging Works animation" width="100%"></p>

<h1 align="center">How Well Logging Works</h1>
<p align="center"><b>An animated wireline logging job, from rig-up to log-up, with the physics inside every sensor and the log recorded live.</b></p>
<p align="center">
<a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/15-how-well-logging-works/"><img alt="Open live" src="https://img.shields.io/badge/▶%20open%20live-in%20your%20browser-19d3f5?style=for-the-badge"></a>
<a href="https://github.com/MatinShahin/subsurface-visual-lab/releases/latest"><img alt="Download" src="https://img.shields.io/badge/download-single%20HTML%20file-7c3aed?style=for-the-badge"></a>
</p>
<p align="center">Formation evaluation · Well logging · part of <a href="../../README.md"><b>Subsurface Visual Lab</b></a> · MIT · v1.1.0</p>

## Quick start

| Platform | How |
|---|---|
| Single file | Download 15-how-well-logging-works.html from the [latest release](https://github.com/MatinShahin/subsurface-visual-lab/releases/latest) and double-click it |
| Windows | Double-click **run.bat** in this folder |
| macOS / Linux | ./run.sh (or double-click index.html) |
| Web | Open the [live version](https://MatinShahin.github.io/subsurface-visual-lab/tools/15-how-well-logging-works/) |

No installation, no internet and no server are needed. All physics runs in plain JavaScript inside the page.

## What you see

- Logging unit, cable over the sheave, tool string running in hole and then logging up through shale, gas/oil/water sands and limestone.
- A magnifier on the chosen sensor: natural gamma rays (GR); Cs-137 photons Compton-scattering to near/far detectors (density); neutrons slowing down on hydrogen (neutron); eddy-current loops (induction resistivity); refracted head waves (sonic).
- The truck display recording all five curves live, with a step-by-step narrative of the job.

## Engineering inside

- GR counts ∝ shale content (K, Th, U)
- Density: gamma count rate falls exponentially with bulk density
- Neutron: hydrogen index slows neutrons; gas reads low (crossover)
- Induction: eddy-current strength ∝ conductivity (Archie R<sub>t</sub>)
- Sonic: head-wave slowness Δt = transit time between receivers

The page itself has an expandable **Method & assumptions** panel with the full equations.

## Inputs → outputs

- **Inputs:** Logging speed, animation compression, sand porosity, fluid in the upper sand, formation-water resistivity; sensor selector.
- **Outputs:** Live logs (GR, density, neutron, resistivity, sonic), sensor reading, detector count rate, formation at the sensor, job phase.
- Every chart has a **CSV** button to export the plotted data, and a hover crosshair to read values.
- **⤢ Full screen** turns the page into a live dashboard: the animation and every plot fit one screen and update together while it plays (Esc to exit).
- **☀ / ☾** in the header switches between the dark theme (default) and a light theme; the choice is remembered.

## Validation

This simulator is covered by the page-load and button smoke tests in tests/validate.py; model-specific cases are welcome (see [CONTRIBUTING](../../CONTRIBUTING.md)).

## Limitations

Schematic animation, not to scale; simple forward model of the formation. This tool is for screening, teaching and communication. It is **not** a substitute for a calibrated simulator or for engineering sign-off.

## References

1. Ellis, D.V., Singer, J.M. (2007). *Well Logging for Earth Scientists*, 2nd ed. Springer.
2. Asquith, G., Krygowski, D. (2004). *Basic Well Log Analysis*, 2nd ed. AAPG.

## Files

```
15-how-well-logging-works/
├── index.html   ← the simulator (uses ../../assets/common.css + common.js)
├── run.bat      ← Windows launcher
├── run.sh       ← macOS / Linux launcher
└── README.md
```

---
Developed by **Matin Shahin**, Founder, Chairman & CTO · Co-founder & Research Director, Geoenergy Engineering Research Lab
