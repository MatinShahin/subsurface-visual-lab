<p align="center"><img src="docs/media/social-preview.png" alt="Subsurface Visual Lab" width="100%"></p>

<h3 align="center">Open-source, visual-first simulators for the subsurface:<br>oil &amp; gas · CO₂ storage · hydrogen storage · geothermal energy</h3>

<p align="center">
<a href="https://MatinShahin.github.io/subsurface-visual-lab/"><img alt="Live demo" src="https://img.shields.io/badge/▶%20live%20demo-open%20in%20your%20browser-19d3f5?style=for-the-badge"></a>
<a href="https://github.com/MatinShahin/subsurface-visual-lab/releases/latest"><img alt="Download" src="https://img.shields.io/badge/download-single%20HTML%20files-7c3aed?style=for-the-badge"></a>
</p>
<p align="center">
<a href="https://github.com/MatinShahin/subsurface-visual-lab/actions/workflows/validate.yml"><img alt="Validation" src="https://github.com/MatinShahin/subsurface-visual-lab/actions/workflows/validate.yml/badge.svg"></a>
<img alt="Version" src="https://img.shields.io/badge/version-1.1.0-2f7bf2">
<img alt="Licence" src="https://img.shields.io/badge/licence-MIT-19d3f5">
<img alt="Simulators" src="https://img.shields.io/badge/simulators-16-2f7bf2">
<img alt="Dependencies" src="https://img.shields.io/badge/dependencies-0-7c3aed">
<img alt="Offline" src="https://img.shields.io/badge/runs-offline-25a476">
</p>
<p align="center"><a href="#the-simulators">Simulators</a> · <a href="#quick-start">Quick start</a> · <a href="#validation">Validation</a> · <a href="#how-to-cite">Cite</a> · <a href="#developer">Developer</a></p>

---

Nobody can look inside a reservoir, a CO₂ plume or a salt cavern, so engineers, students and decision-makers have to *imagine* what happens down there. **Subsurface Visual Lab** turns that mental model into a moving picture driven by published engineering models. Change an assumption and you see its consequence straight away.

<table>
<tr>
<td width="33%" valign="top"><b>🎯 Visual first</b><br>Every process is animated from the physics up: fractures grow, wormholes branch, plumes migrate, valves open, waves reflect.</td>
<td width="33%" valign="top"><b>📐 Physics you can check</b><br>Published models with equations and references on every page, and 23 validation cases run on every commit.</td>
<td width="33%" valign="top"><b>⚡ Zero install</b><br>Plain HTML and JavaScript, no dependencies, no server, no tracking. Works offline on a laptop, tablet or phone.</td>
</tr>
<tr>
<td valign="top"><b>📊 Live dashboards</b><br>Full-screen mode fits the animation and every plot on one screen and updates them together while it plays.</td>
<td valign="top"><b>🌗 Dark &amp; light</b><br>Two matched themes with colour-vision-deficiency-checked chart palettes, hover read-outs and CSV export.</td>
<td valign="top"><b>📦 Ship anywhere</b><br>Each simulator is also a single self-contained HTML file to email, embed in an LMS or present offline.</td>
</tr>
</table>

## The simulators

<table>
<tr>
<td width="50%" valign="top"><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/01-gas-well-liquid-loading/"><img src="docs/media/01-gas-well-liquid-loading.gif" alt="Gas Well Liquid Loading" width="100%"></a><br><b>01 · Gas Well Liquid Loading</b><br><sub>Oil & Gas · Production</sub><br><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/01-gas-well-liquid-loading/">Open live</a> · <a href="tools/01-gas-well-liquid-loading/">Docs &amp; source</a></td>
<td width="50%" valign="top"><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/02-co2-plume-storage/"><img src="docs/media/02-co2-plume-storage.gif" alt="CO₂ Plume & Trapping" width="100%"></a><br><b>02 · CO₂ Plume & Trapping</b><br><sub>CCS · Carbon capture & storage</sub><br><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/02-co2-plume-storage/">Open live</a> · <a href="tools/02-co2-plume-storage/">Docs &amp; source</a></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/03-hydrogen-salt-cavern/"><img src="docs/media/03-hydrogen-salt-cavern.gif" alt="Hydrogen Salt-Cavern Storage" width="100%"></a><br><b>03 · Hydrogen Salt-Cavern Storage</b><br><sub>Hydrogen storage</sub><br><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/03-hydrogen-salt-cavern/">Open live</a> · <a href="tools/03-hydrogen-salt-cavern/">Docs &amp; source</a></td>
<td width="50%" valign="top"><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/04-geothermal-doublet/"><img src="docs/media/04-geothermal-doublet.gif" alt="Geothermal Doublet" width="100%"></a><br><b>04 · Geothermal Doublet</b><br><sub>Geothermal energy</sub><br><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/04-geothermal-doublet/">Open live</a> · <a href="tools/04-geothermal-doublet/">Docs &amp; source</a></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/05-waterflood-buckley-leverett/"><img src="docs/media/05-waterflood-buckley-leverett.gif" alt="Waterflood · Buckley–Leverett" width="100%"></a><br><b>05 · Waterflood · Buckley–Leverett</b><br><sub>Oil & Gas · Reservoir</sub><br><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/05-waterflood-buckley-leverett/">Open live</a> · <a href="tools/05-waterflood-buckley-leverett/">Docs &amp; source</a></td>
<td width="50%" valign="top"><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/06-nodal-analysis/"><img src="docs/media/06-nodal-analysis.gif" alt="Nodal Analysis" width="100%"></a><br><b>06 · Nodal Analysis</b><br><sub>Oil & Gas · Production</sub><br><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/06-nodal-analysis/">Open live</a> · <a href="tools/06-nodal-analysis/">Docs &amp; source</a></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/07-drilling-mud-window/"><img src="docs/media/07-drilling-mud-window.gif" alt="Drilling Mud-Weight Window" width="100%"></a><br><b>07 · Drilling Mud-Weight Window</b><br><sub>Oil & Gas · Drilling</sub><br><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/07-drilling-mud-window/">Open live</a> · <a href="tools/07-drilling-mud-window/">Docs &amp; source</a></td>
<td width="50%" valign="top"><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/08-monte-carlo-volumetrics/"><img src="docs/media/08-monte-carlo-volumetrics.gif" alt="Uncertainty · Monte Carlo Volumetrics" width="100%"></a><br><b>08 · Uncertainty · Monte Carlo Volumetrics</b><br><sub>Cross-domain · Uncertainty</sub><br><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/08-monte-carlo-volumetrics/">Open live</a> · <a href="tools/08-monte-carlo-volumetrics/">Docs &amp; source</a></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/09-matrix-acidizing/"><img src="docs/media/09-matrix-acidizing.gif" alt="Matrix Acidizing" width="100%"></a><br><b>09 · Matrix Acidizing</b><br><sub>Oil & Gas · Stimulation</sub><br><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/09-matrix-acidizing/">Open live</a> · <a href="tools/09-matrix-acidizing/">Docs &amp; source</a></td>
<td width="50%" valign="top"><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/10-hydraulic-fracturing/"><img src="docs/media/10-hydraulic-fracturing.gif" alt="Hydraulic Fracturing" width="100%"></a><br><b>10 · Hydraulic Fracturing</b><br><sub>Oil & Gas · Stimulation</sub><br><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/10-hydraulic-fracturing/">Open live</a> · <a href="tools/10-hydraulic-fracturing/">Docs &amp; source</a></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/11-sucker-rod-pump/"><img src="docs/media/11-sucker-rod-pump.gif" alt="Sucker-Rod Pump" width="100%"></a><br><b>11 · Sucker-Rod Pump</b><br><sub>Oil & Gas · Artificial lift</sub><br><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/11-sucker-rod-pump/">Open live</a> · <a href="tools/11-sucker-rod-pump/">Docs &amp; source</a></td>
<td width="50%" valign="top"><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/12-esp-electrical-submersible-pump/"><img src="docs/media/12-esp-electrical-submersible-pump.gif" alt="ESP · Electrical Submersible Pump" width="100%"></a><br><b>12 · ESP · Electrical Submersible Pump</b><br><sub>Oil & Gas · Artificial lift</sub><br><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/12-esp-electrical-submersible-pump/">Open live</a> · <a href="tools/12-esp-electrical-submersible-pump/">Docs &amp; source</a></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/13-gas-lift-unloading/"><img src="docs/media/13-gas-lift-unloading.gif" alt="Gas-Lift Unloading" width="100%"></a><br><b>13 · Gas-Lift Unloading</b><br><sub>Oil & Gas · Artificial lift</sub><br><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/13-gas-lift-unloading/">Open live</a> · <a href="tools/13-gas-lift-unloading/">Docs &amp; source</a></td>
<td width="50%" valign="top"><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/14-skin-stimulation-selector/"><img src="docs/media/14-skin-stimulation-selector.gif" alt="Skin & Stimulation Selector" width="100%"></a><br><b>14 · Skin & Stimulation Selector</b><br><sub>Oil & Gas · Stimulation</sub><br><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/14-skin-stimulation-selector/">Open live</a> · <a href="tools/14-skin-stimulation-selector/">Docs &amp; source</a></td>
</tr>
<tr>
<td width="50%" valign="top"><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/15-how-well-logging-works/"><img src="docs/media/15-how-well-logging-works.gif" alt="How Well Logging Works" width="100%"></a><br><b>15 · How Well Logging Works</b><br><sub>Formation evaluation · Well logging</sub><br><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/15-how-well-logging-works/">Open live</a> · <a href="tools/15-how-well-logging-works/">Docs &amp; source</a></td>
<td width="50%" valign="top"><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/16-how-seismic-acquisition-works/"><img src="docs/media/16-how-seismic-acquisition-works.gif" alt="How Seismic Acquisition Works" width="100%"></a><br><b>16 · How Seismic Acquisition Works</b><br><sub>Geophysics · Seismic</sub><br><a href="https://MatinShahin.github.io/subsurface-visual-lab/tools/16-how-seismic-acquisition-works/">Open live</a> · <a href="tools/16-how-seismic-acquisition-works/">Docs &amp; source</a></td>
</tr>
</table>

### Catalogue

**Stimulation**

| # | Simulator | What you see | Models | |
|---|---|---|---|---|
| 09 | [Matrix Acidizing](tools/09-matrix-acidizing/) | Grow acid wormholes through a damaged carbonate, or remove sandstone damage with mud acid, below fracture pressure. | Buijse–Glasbergen wormholes · radial skin | [▶ Live](https://MatinShahin.github.io/subsurface-visual-lab/tools/09-matrix-acidizing/) |
| 10 | [Hydraulic Fracturing](tools/10-hydraulic-fracturing/) | Pump a frac job and watch the fracture grow between stress barriers and pack with proppant. | PKN geometry · Carter leak-off · Nolte schedule | [▶ Live](https://MatinShahin.github.io/subsurface-visual-lab/tools/10-hydraulic-fracturing/) |
| 14 | [Skin & Stimulation Selector](tools/14-skin-stimulation-selector/) | Break down total skin and rank acid, re-perforation and fracturing by production gain. | Hawkins · Karakas–Tariq · McLeod · Brons–Marting | [▶ Live](https://MatinShahin.github.io/subsurface-visual-lab/tools/14-skin-stimulation-selector/) |

**Production & artificial lift**

| # | Simulator | What you see | Models | |
|---|---|---|---|---|
| 01 | [Gas Well Liquid Loading](tools/01-gas-well-liquid-loading/) | Watch a horizontal gas well deplete and load up with liquid, segment by segment. | Turner / Coleman critical rate · Papay z-factor | [▶ Live](https://MatinShahin.github.io/subsurface-visual-lab/tools/01-gas-well-liquid-loading/) |
| 06 | [Nodal Analysis](tools/06-nodal-analysis/) | Find where reservoir inflow meets tubing outflow, then change the system. | Vogel IPR · drift-flux tubing curve | [▶ Live](https://MatinShahin.github.io/subsurface-visual-lab/tools/06-nodal-analysis/) |
| 11 | [Sucker-Rod Pump](tools/11-sucker-rod-pump/) | Animate a beam pumping unit and read its dynamometer cards like a field engineer. | API RP 11L · kinematic dynamometer cards | [▶ Live](https://MatinShahin.github.io/subsurface-visual-lab/tools/11-sucker-rod-pump/) |
| 12 | [ESP · Electrical Submersible Pump](tools/12-esp-electrical-submersible-pump/) | Change the VSD frequency and watch the pump curve, operating point and impellers respond. | Affinity laws · TDH · motor sizing | [▶ Live](https://MatinShahin.github.io/subsurface-visual-lab/tools/12-esp-electrical-submersible-pump/) |
| 13 | [Gas-Lift Unloading](tools/13-gas-lift-unloading/) | Space the valves, inject gas and watch the well unload, valve by valve. | Valve spacing · injection-pressure design | [▶ Live](https://MatinShahin.github.io/subsurface-visual-lab/tools/13-gas-lift-unloading/) |

**Drilling & reservoir engineering**

| # | Simulator | What you see | Models | |
|---|---|---|---|---|
| 05 | [Waterflood · Buckley–Leverett](tools/05-waterflood-buckley-leverett/) | Push water through a reservoir and see the shock front and the residual oil left behind. | Buckley–Leverett · Welge tangent · Corey curves | [▶ Live](https://MatinShahin.github.io/subsurface-visual-lab/tools/05-waterflood-buckley-leverett/) |
| 07 | [Drilling Mud-Weight Window](tools/07-drilling-mud-window/) | Drill through overpressure. Casing strings appear as you go, and kicks and losses light up. | Eaton pore & fracture gradients · bottom-up casing design | [▶ Live](https://MatinShahin.github.io/subsurface-visual-lab/tools/07-drilling-mud-window/) |
| 08 | [Uncertainty · Monte Carlo Volumetrics](tools/08-monte-carlo-volumetrics/) | Draw thousands of possible reservoirs and get P90/P50/P10 for oil, gas, CO₂ or geothermal. | Monte Carlo (PERT, triangular) · tornado | [▶ Live](https://MatinShahin.github.io/subsurface-visual-lab/tools/08-monte-carlo-volumetrics/) |

**Formation evaluation & geophysics**

| # | Simulator | What you see | Models | |
|---|---|---|---|---|
| 15 | [How Well Logging Works](tools/15-how-well-logging-works/) | An animated wireline logging job, from rig-up to log-up, with the physics inside every sensor and the log recorded live. | Gamma, density, neutron, resistivity & sonic responses | [▶ Live](https://MatinShahin.github.io/subsurface-visual-lab/tools/15-how-well-logging-works/) |
| 16 | [How Seismic Acquisition Works](tools/16-how-seismic-acquisition-works/) | From a vibroseis or air-gun shot to a stacked seismic image, step by step. | Ray hyperbolas · NMO · CMP stack · roll-along | [▶ Live](https://MatinShahin.github.io/subsurface-visual-lab/tools/16-how-seismic-acquisition-works/) |

**Energy transition**

| # | Simulator | What you see | Models | |
|---|---|---|---|---|
| 02 | [CO₂ Plume & Trapping](tools/02-co2-plume-storage/) | Inject CO₂ into a saline aquifer and follow it for up to 10,000 years. | Nordbotten–Celia plume · Theis pressure · trapping budget | [▶ Live](https://MatinShahin.github.io/subsurface-visual-lab/tools/02-co2-plume-storage/) |
| 03 | [Hydrogen Salt-Cavern Storage](tools/03-hydrogen-salt-cavern/) | Cycle a salt cavern and see pressure, temperature and stored energy respond. | Peng–Robinson real gas · cavern energy balance | [▶ Live](https://MatinShahin.github.io/subsurface-visual-lab/tools/03-hydrogen-salt-cavern/) |
| 04 | [Geothermal Doublet](tools/04-geothermal-doublet/) | Watch the cold front travel from injector to producer, all the way to thermal breakthrough. | Dipole streamlines · Gringarten–Sauty breakthrough | [▶ Live](https://MatinShahin.github.io/subsurface-visual-lab/tools/04-geothermal-doublet/) |


## Quick start

| | |
|---|---|
| **In the browser** | Open the [live demo](https://MatinShahin.github.io/subsurface-visual-lab/). Every simulator has its own address you can share. |
| **One file, offline** | Download Subsurface-Visual-Lab-All-in-One.html (hub + all 16) or any single simulator from the [latest release](https://github.com/MatinShahin/subsurface-visual-lab/releases/latest) and double-click it. |
| **Windows** | Clone or unzip the repository and double-click **Launch-Subsurface-Visual-Lab.bat**, or run.bat in any tool folder. |
| **macOS / Linux** | ./launch.sh opens the hub, ./launch.sh 10 opens simulator 10. |
| **Local server** | python -m http.server 8000, then <http://localhost:8000> (useful where browsers block file:// pages). |

Inside every simulator: set the inputs on the left, press **▶**, and use **⤢ Full screen** for a live dashboard. **☀ / ☾** switches theme, and ?theme=light opens any page in light mode.

## Validation

Each case loads a simulator in headless Chromium, sets its inputs, runs the model code the page itself uses, and compares the result with a published value or a closed-form solution. Smoke tests then open all 16 pages, press every play control, toggle full screen and theme, and fail on any script error. GitHub Actions runs everything on each push and pull request.

```bash
pip install playwright && python -m playwright install chromium
python tests/validate.py
```

**23 / 23 cases pass** in the current release:

| Simulator | Check | Model | Reference | Source | |
|---|---|---:|---:|---|:-:|
| Shared library | Exponential integral E1(1) | 0.2194 | 0.2194 | Abramowitz & Stegun (1964), Table 5.1: E1(1) = 0.219383934 | ✅ |
| Shared library | Exponential integral E1(0.1) | 1.823 | 1.823 | Abramowitz & Stegun (1964), Table 5.1: E1(0.1) = 1.822923958 | ✅ |
| Shared library | Peng–Robinson CO2 at 40 °C, 10 MPa (independent re-implementation) | 563.5 | 563.5 | Peng & Robinson (1976); Tc = 304.13 K, Pc = 7.3773 MPa, ω = 0.2239, solved here with Cardano + fugacity root selection | ✅ |
| Shared library | CO2 is supercritical at reservoir conditions | 1 | 1 | Critical point 31.0 °C, 7.38 MPa (NIST) | ✅ |
| Gas Well Liquid Loading | Gas z-factor, Papay + Sutton (sg 0.65, 2000 psia, 140 °F) | 0.8551 | 0.85 | Standing–Katz chart at Tpr = 1.64, Ppr = 2.98 reads z ≈ 0.85 (Standing & Katz, 1942) | ✅ |
| Gas Well Liquid Loading | Turner critical velocity for water, field units | 13.38 | 13.42 | Lea, Nickens & Wells, Gas Well Deliquification (2008): v<sub>t</sub> = 5.34·(67 − ρg)^0.25 / ρg^0.5 ft/s (Turner +20 %) | ✅ |
| Geothermal Doublet | Doublet thermal breakthrough time | 1.301e+09 | 1.301e+09 | Gringarten & Sauty (1975): t<sub>B</sub> = π·(ρc)<sub>a</sub>·H·L² / (3·(ρc)<sub>w</sub>·Q), (ρc)<sub>a</sub> = φ(ρc)<sub>w</sub> + (1−φ)(ρc)<sub>r</sub> | ✅ |
| Waterflood · Buckley–Leverett | Welge shock-front saturation, Corey n = 2, M = 1 | 0.6247 | 0.6243 | Closed form for quadratic Corey curves and equal viscosities: S<sub>n,f</sub> = 1/√2, so S<sub>wf</sub> = S<sub>wc</sub> + (1 − S<sub>wc</sub> − S<sub>or</sub>)/√2 | ✅ |
| Waterflood · Buckley–Leverett | Water breakthrough time (pore volumes) | 0.4988 | 0.4971 | Welge (1952): t<sub>BT</sub> = (S<sub>wf</sub> − S<sub>wc</sub>) / f<sub>w</sub>(S<sub>wf</sub>) = 0.4243 / 0.8536 = 0.497 PV for the case above | ✅ |
| Nodal Analysis | Vogel IPR at p<sub>wf</sub> = p̄/2 (saturated reservoir) | 0.7 | 0.7 | Vogel (1968): q/q<sub>max</sub> = 1 − 0.2·(p<sub>wf</sub>/p̄) − 0.8·(p<sub>wf</sub>/p̄)² = 0.70 | ✅ |
| Nodal Analysis | Vogel absolute open flow | 2500 | 2500 | Vogel (1968) with J: q<sub>max</sub> = J·p̄ / 1.8 | ✅ |
| Drilling Mud-Weight Window | Hydrostatic pore pressure above overpressure | 8.6 | 8.6 | Normal pressure 8.6 ppg ≈ 0.447 psi/ft (Gulf of Mexico brine) | ✅ |
| Drilling Mud-Weight Window | Eaton fracture gradient lies between pore pressure and overburden | 1 | 1 | Eaton (1969): FG = ν/(1−ν)·(OBG − PP) + PP, 0 < ν < 0.5 | ✅ |
| Matrix Acidizing | Wormhole velocity at the optimum injection rate | 1.807 | 1.807 | Buijse & Glasbergen (2005): at v<sub>i,opt</sub> the pore volumes to breakthrough equal PV<sub>bt,opt</sub>, so v<sub>wh</sub> = v<sub>i,opt</sub> / PV<sub>bt,opt</sub> (times the (1 − exp(−4))² factor) | ✅ |
| Hydraulic Fracturing | Fluid efficiency rises toward 1 as leak-off vanishes | 1 | 1 | Carter/Nolte volume balance: η = V<sub>frac</sub> / V<sub>pumped</sub> increases monotonically as C<sub>L</sub> → 0 (checked over C<sub>L</sub> = 0.01 … 0.0002 ft/√min) | ✅ |
| Hydraulic Fracturing | Nolte pad fraction | 0.07739 | 0.07739 | Nolte (1986): f<sub>pad</sub> = (1 − η)/(1 + η) | ✅ |
| Hydraulic Fracturing | Carter leak-off solution (Howard & Fast, 1957) | 1018 | 1018 | x<sub>f</sub> = q<sub>w</sub>·w̄/(4π·C<sub>L</sub>²·h)·[exp(β²)·erfc(β) + 2β/√π − 1], β = 2·C<sub>L</sub>·√(πt)/(w̄ + 2S<sub>p</sub>): re-evaluated here with an independent erfc | ✅ |
| Sucker-Rod Pump | Plunger displacement (API RP 11L) | 223.3 | 223.3 | PD = 0.1166·S<sub>p</sub>·N·d<sub>p</sub>² bbl/d (with 10 % slippage in the model) | ✅ |
| ESP · Electrical Submersible Pump | Affinity laws: head scales with frequency² | 0.6944 | 0.6944 | Centrifugal pump affinity laws: Q ∝ f, H ∝ f² | ✅ |
| Skin & Stimulation Selector | Hawkins damage skin | 19.23 | 19.24 | Hawkins (1956): s<sub>d</sub> = (k/k<sub>s</sub> − 1)·ln(r<sub>s</sub>/r<sub>w</sub>); k/k<sub>s</sub> = 10, r<sub>s</sub> = 3 ft, r<sub>w</sub> = 0.354 ft → 19.24 | ✅ |
| Skin & Stimulation Selector | Karakas–Tariq coefficients | 0 | 0 | Karakas & Tariq (1991), Table 1, for 0°, 45°, 60°, 90°, 120° and 180° phasing | ✅ |
| How Seismic Acquisition Works | Ricker wavelet zero crossing | 0 | 0 | Ricker (1953): w(t) = (1 − 2π²f²t²)·e^(−π²f²t²) is zero at t = 1/(π f √2) | ✅ |
| How Seismic Acquisition Works | Ricker wavelet peak | 1 | 1 | w(0) = 1 | ✅ |

These checks confirm that the equations are implemented correctly. They do not make a screening model a substitute for a calibrated simulator (see [Disclaimer](#disclaimer)).

## Design principles

- **Visual first, physics underneath.** Every animation is driven by a published model, never by a hand-made keyframe.
- **Zero dependencies.** No framework, build step or CDN, so it works on an offshore laptop with no internet, and the code stays readable for students.
- **One design system, two themes.** The "Deep Earth" dark theme (default) and a matching light theme in a cyan → blue → violet gradient. Chart colours are checked for colour-vision deficiency in both.
- **Data you can take away.** Hover crosshairs on every chart, plus CSV export.
- **Responsive.** Works from a 4K screen down to a phone.

## Repository layout

```
subsurface-visual-lab/
├── index.html                  hub / landing page
├── tools/NN-name/              one folder per simulator: index.html · README.md · run.bat · run.sh
├── assets/                     common.css (design system) · common.js (charts, controls, EOS, themes) · logos
├── standalone/                 single-file builds: all-in-one + one file per simulator
├── tests/validate.py           validation cases and smoke tests
├── scripts/                    build_standalone.py · make_docs.py
├── docs/                       media (GIFs, social preview) · PUBLISHING.md
├── .github/                    workflows: validate · GitHub Pages · release
├── Launch-Subsurface-Visual-Lab.bat · Serve-Locally.bat · launch.sh
└── CITATION.cff · CHANGELOG.md · CONTRIBUTING.md · LICENSE
```

## Architecture

```
 tools/NN-name/index.html          one page per simulator: inputs → model → animation + plots
        │  uses
        ▼
 assets/common.js   (window.SVL)   page chrome & layout · sliders · charts (crosshair, CSV)
                                   canvas loop · themes · full-screen dashboard
                                   numerics: Peng–Robinson EOS · E1 · cubic roots · RNG
 assets/common.css                 design system: tokens, components, dark + light themes
        │
        ▼
 scripts/build_standalone.py  →  standalone/*.html   (assets inlined, one file per tool + all-in-one)
 tests/validate.py            →  headless Chromium runs the page's own model code against references
```

Every model lives in the page that draws it, in a few hundred readable lines, so a student can open the source next to the animation and follow the equations.

## FAQ

<details><summary><b>Can it replace a commercial simulator?</b></summary><br>No. The models are screening-level and chosen to explain behaviour, not to history-match a field. Use them to build intuition, teach, communicate and sanity-check, then use calibrated tools for design decisions.</details>
<details><summary><b>Can I use it in courses, training or client work?</b></summary><br>Yes. The MIT licence allows commercial and academic use; keep the copyright notice. A citation is appreciated (see below).</details>
<details><summary><b>Does it send any data anywhere?</b></summary><br>No. There are no network requests, analytics or cookies. Your theme choice is stored only in your own browser.</details>
<details><summary><b>Which browsers are supported?</b></summary><br>Current Chrome, Edge, Firefox and Safari on desktop and mobile. If your browser blocks pages opened from disk, use the single-file build or <code>python -m http.server</code>.</details>
<details><summary><b>How do I add a simulator or report a physics issue?</b></summary><br>See <a href="CONTRIBUTING.md">CONTRIBUTING.md</a>, or open an issue with the <i>Physics or validation issue</i> template and include your reference.</details>

## Roadmap

- More validation cases per simulator, including field and laboratory benchmarks
- Interface translations
- Guided lessons: short step-by-step scenarios inside each simulator
- Embedding kit for learning-management systems

Suggestions are welcome in the issue tracker.

## Contributing

New simulators, validation cases and translations are welcome. Copy a tool folder, keep the two lines that load assets/common.css and assets/common.js, and build the page with SVL.chrome, SVL.slider, SVL.Chart and SVL.canvas. Add a case to tests/validate.py with its reference, then run python scripts/build<sub>standalone.py</sub>. See [CONTRIBUTING.md](CONTRIBUTING.md).

## How to cite

If you use Subsurface Visual Lab in teaching, research or publications, please cite it (GitHub's **Cite this repository** button reads [CITATION.cff](CITATION.cff)):

```bibtex
@software{shahin_subsurface_visual_lab,
  author  = {Shahin, Matin},
  title   = {Subsurface Visual Lab: open-source visual simulators for the subsurface},
  year    = {2026},
  version = {1.1.0},
    url     = {https://github.com/MatinShahin/subsurface-visual-lab},
  license = {MIT}
}
```

## Developer

<img src="assets/matin-shahin.jpg" width="140" align="left" alt="Matin Shahin">

**Matin Shahin**
- Founder, Chairman & CTO
- Principal Applied AI Research Scientist
- AI Entrepreneur
- Co-founder & Research Director, **Geoenergy Engineering Research Lab**

<br clear="left">

## Disclaimer

These are screening-level, educational models. They are built for intuition, teaching, communication and early screening, and they are **not** a substitute for calibrated reservoir or wellbore simulators, laboratory data or professional engineering judgement.

## Licence

MIT © 2026 Matin Shahin. See [LICENSE](LICENSE) and [CHANGELOG.md](CHANGELOG.md).
