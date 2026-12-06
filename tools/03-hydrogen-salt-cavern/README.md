<p align="center"><img src="../../docs/media/03-hydrogen-salt-cavern.gif" alt="Hydrogen Salt-Cavern Storage animation" width="100%"></p>

<h1 align="center">Hydrogen Salt-Cavern Storage</h1>
<p align="center"><b>Cycle a salt cavern and see pressure, temperature and stored energy respond.</b></p>
<p align="center">
<a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/03-hydrogen-salt-cavern/"><img alt="Open live" src="https://img.shields.io/badge/▶%20open%20live-in%20your%20browser-19d3f5?style=for-the-badge"></a>
<a href="https://github.com/MatinShahin/subsurface-visual-lab/releases/latest"><img alt="Download" src="https://img.shields.io/badge/download-single%20HTML%20file-7c3aed?style=for-the-badge"></a>
</p>
<p align="center">Hydrogen storage · part of <a href="../../README.md"><b>Subsurface Visual Lab</b></a> · MIT · v1.1.0</p>

## Quick start

| Platform | How |
|---|---|
| Single file | Download 03-hydrogen-salt-cavern.html from the [latest release](https://github.com/MatinShahin/subsurface-visual-lab/releases/latest) and double-click it |
| Windows | Double-click **run.bat** in this folder |
| macOS / Linux | ./run.sh (or double-click index.html) |
| Web | Open the [live version](https://MatinShahin.github.io/subsurface-visual-lab/tools/03-hydrogen-salt-cavern/) |

No installation, no internet and no server are needed. All physics runs in plain JavaScript inside the page.

## What you see

- Salt dome with a cavern whose gas glows by temperature (cold blue ↔ hot orange), molecules whose speed scales with T and molar mass, and a brine sump.
- Electrolyser → compressor → turbine/fuel-cell chain lights up with the flow direction.
- Pressure gauge with the operating envelope, working-gas fill bar, and pressure/temperature/inventory histories.
- **H₂ vs CH₄** comparison table for the same cavern.

## Engineering inside

- Explicit Peng–Robinson pressure from mass, volume and temperature (real-gas Z)
- Envelope from lithostatic stress at the casing shoe: p<sub>max</sub>, p<sub>min</sub> as fractions of σ<sub>v</sub>
- Energy balance: m·c<sub>v</sub>·dT/dt = ṁ<sub>in</sub>(c<sub>p</sub>·T<sub>in</sub> − c<sub>v</sub>·T) − ṁ<sub>out</sub>(c<sub>p</sub> − c<sub>v</sub>)·T + hA·(T<sub>rock</sub> − T)
- Demand patterns: seasonal, wind-firming (synthetic weather), daily; curtailment at the limits

The page itself has an expandable **Method & assumptions** panel with the full equations.

## Inputs → outputs

- **Inputs:** Gas (H₂/CH₄), casing-shoe depth, cavern volume, p<sub>max</sub>/σ<sub>v</sub>, p<sub>min</sub>/σ<sub>v</sub>, geothermal gradient, demand pattern, max rate, injection temperature, wall heat-transfer coefficient.
- **Outputs:** Pressure, gas temperature, Z, flow rate, stored energy (LHV), fill level, working and cushion gas, unmet demand.
- Every chart has a **CSV** button to export the plotted data, and a hover crosshair to read values.
- **⤢ Full screen** turns the page into a live dashboard: the animation and every plot fit one screen and update together while it plays (Esc to exit).
- **☀ / ☾** in the header switches between the dark theme (default) and a light theme; the choice is remembered.

## Validation

This simulator is covered by the page-load and button smoke tests in tests/validate.py; model-specific cases are welcome (see [CONTRIBUTING](../../CONTRIBUTING.md)).

## Limitations

No salt creep/convergence, no brine-sump humidity, gas mixing or microbial H₂ loss. Lumped (0-D) thermodynamics. This tool is for screening, teaching and communication. It is **not** a substitute for a calibrated simulator or for engineering sign-off.

## References

1. Caglayan, D.G. et al. (2020). Technical potential of salt caverns for hydrogen storage in Europe. *Int. J. Hydrogen Energy* 45(11).
2. Böttcher, N. et al. (2017). Thermo-mechanical investigation of salt caverns for short-term hydrogen storage. *Environ. Earth Sci.* 76.
3. Tarkowski, R. (2019). Underground hydrogen storage: characteristics and prospects. *Renew. Sustain. Energy Rev.* 105.

## Files

```
03-hydrogen-salt-cavern/
├── index.html   ← the simulator (uses ../../assets/common.css + common.js)
├── run.bat      ← Windows launcher
├── run.sh       ← macOS / Linux launcher
└── README.md
```

---
Developed by **Matin Shahin**, Founder, Chairman & CTO · Co-founder & Research Director, Geoenergy Engineering Research Lab
