<p align="center"><img src="../../docs/media/02-co2-plume-storage.gif" alt="CO₂ Plume & Trapping animation" width="100%"></p>

<h1 align="center">CO₂ Plume & Trapping</h1>
<p align="center"><b>Inject CO₂ into a saline aquifer and follow it for up to 10,000 years.</b></p>
<p align="center">
<a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/02-co2-plume-storage/"><img alt="Open live" src="https://img.shields.io/badge/▶%20open%20live-in%20your%20browser-19d3f5?style=for-the-badge"></a>
<a href="https://github.com/MatinShahin/subsurface-visual-lab/releases/latest"><img alt="Download" src="https://img.shields.io/badge/download-single%20HTML%20file-7c3aed?style=for-the-badge"></a>
</p>
<p align="center">CCS · Carbon capture & storage · part of <a href="../../README.md"><b>Subsurface Visual Lab</b></a> · MIT · v1.1.0</p>

## Quick start

| Platform | How |
|---|---|
| Single file | Download 02-co2-plume-storage.html from the [latest release](https://github.com/MatinShahin/subsurface-visual-lab/releases/latest) and double-click it |
| Windows | Double-click **run.bat** in this folder |
| macOS / Linux | ./run.sh (or double-click index.html) |
| Web | Open the [live version](https://MatinShahin.github.io/subsurface-visual-lab/tools/02-co2-plume-storage/) |

No installation, no internet and no server are needed. All physics runs in plain JavaScript inside the page.

## What you see

- Animated cross-section with overburden, shale caprock, dipping sandstone aquifer and injector.
- Mobile plume (glowing), residually trapped zone, sinking dissolution fingers, mineralised CO₂ and the pressure halo.
- Stacked trapping inventory over time (structural → residual → dissolved → mineral).
- Bottom-hole pressure vs. fracture pressure, and the CO₂ density–depth curve from the Peng–Robinson EOS.

## Engineering inside

- Nordbotten & Celia (2006) sharp-interface plume: h(r)/H = [√(λV/(πφH r²)) − 1]/(λ−1)
- Gravity number Γ reported to flag buoyancy-dominated regimes
- Post-injection up-dip migration and residual trapping (Hesse et al. 2008; Juanes et al. 2010)
- Convective dissolution flux F ≈ 0.017·k·Δρ·g·X<sub>s</sub>/μ (Neufeld et al. 2010)
- First-order mineralisation; Theis line-source pressure with superposition after shut-in
- Peng–Robinson EOS for pure CO₂ along hydrostatic pressure and the geotherm

The page itself has an expandable **Method & assumptions** panel with the full equations.

## Inputs → outputs

- **Inputs:** Depth, thickness, porosity, permeability, dip, geothermal and fracture gradients, injection rate and period, S<sub>wr</sub>, S<sub>gr</sub>, k<sub>rc</sub>, mineralisation rate, time horizon.
- **Outputs:** Injected mass, CO₂ density and phase, plume radius, up-dip shift, mobile vs. securely trapped fractions, max BHP vs. fracture limit, mobility ratio, Γ, pressure-front radius, storage efficiency.
- Every chart has a **CSV** button to export the plotted data, and a hover crosshair to read values.
- **⤢ Full screen** turns the page into a live dashboard: the animation and every plot fit one screen and update together while it plays (Esc to exit).
- **☀ / ☾** in the header switches between the dark theme (default) and a light theme; the choice is remembered.

## Validation

| Check | Model | Reference | Source | |
|---|---:|---:|---|:-:|
| Exponential integral E1(1) | 0.2194 | 0.2194 | Abramowitz & Stegun (1964), Table 5.1: E1(1) = 0.219383934 | ✅ |
| Exponential integral E1(0.1) | 1.823 | 1.823 | Abramowitz & Stegun (1964), Table 5.1: E1(0.1) = 1.822923958 | ✅ |
| Peng–Robinson CO2 at 40 °C, 10 MPa (independent re-implementation) | 563.5 | 563.5 | Peng & Robinson (1976); Tc = 304.13 K, Pc = 7.3773 MPa, ω = 0.2239, solved here with Cardano + fugacity root selection | ✅ |
| CO2 is supercritical at reservoir conditions | 1 | 1 | Critical point 31.0 °C, 7.38 MPa (NIST) | ✅ |


## Limitations

Homogeneous, infinite-acting aquifer; trapping rates are simplified (compartment model); PR slightly under-predicts dense CO₂ density. This tool is for screening, teaching and communication. It is **not** a substitute for a calibrated simulator or for engineering sign-off.

## References

1. Nordbotten, J.M., Celia, M.A. (2006). Similarity solutions for fluid injection into confined aquifers. *J. Fluid Mech.* 561.
2. Neufeld, J.A. et al. (2010). Convective dissolution of carbon dioxide in saline aquifers. *GRL* 37.
3. Hesse, M.A., Orr, F.M., Tchelepi, H.A. (2008). Gravity currents with residual trapping. *J. Fluid Mech.* 611.
4. Juanes, R., MacMinn, C.W., Szulczewski, M.L. (2010). The footprint of the CO₂ plume during carbon dioxide storage in saline aquifers. *Transport in Porous Media* 82.
5. Peng, D.-Y., Robinson, D.B. (1976). A new two-constant equation of state. *Ind. Eng. Chem. Fundam.* 15(1).
6. IPCC (2005). *Special Report on Carbon Dioxide Capture and Storage*, Ch. 5.

## Files

```
02-co2-plume-storage/
├── index.html   ← the simulator (uses ../../assets/common.css + common.js)
├── run.bat      ← Windows launcher
├── run.sh       ← macOS / Linux launcher
└── README.md
```

---
Developed by **Matin Shahin**, Founder, Chairman & CTO · Co-founder & Research Director, Geoenergy Engineering Research Lab
