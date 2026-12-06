import os, textwrap
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json as _json
SITE=_json.load(open(os.path.join(ROOT,"site.json"),encoding="utf-8"))
OWNER=SITE["github_owner"]; REPO=SITE["repo"]; VER=SITE["version"]
LIVE=f"https://{OWNER}.github.io/{REPO}/"; GH=f"https://github.com/{OWNER}/{REPO}"
_RES=os.path.join(ROOT,"tests","results.json")
RESULTS=_json.load(open(_RES,encoding="utf-8")) if os.path.exists(_RES) else []
def fnum(v):
    if v!=v: return "—"
    a=abs(v)
    if abs(v)<1e-9: return "0"
    if a>=1e5 or a<1e-3: return f"{v:.4g}"
    return f"{v:.4g}"
def vtable(rows):
    if not rows: return "_Run `python tests/validate.py --json` to fill this table._"
    out="| Check | Model | Reference | Source | |\n|---|---:|---:|---|:-:|\n"
    for r in rows: out+=f"| {r['case']} | {fnum(r['model'])} | {fnum(r['reference_value'])} | {r['source']} | {'✅' if r['pass'] else '❌'} |\n"
    return out
T=[
dict(dir="01-gas-well-liquid-loading", title="Gas Well Liquid Loading", domain="Oil & Gas · Production",
 tag="Watch a horizontal gas well deplete and load up with liquid, segment by segment.",
 shows=["L-shaped well (vertical → build → lateral) split into 64 segments, in a **Schematic** view (regimes colour-coded) and a **Transparent** view (animated droplets, wall films, bubbles, stratified layer).",
        "Film direction arrows show whether liquid is **lifted ↑** or **falling back ↓** in every segment.",
        "Segment inspector (−/+ or tap the pipe) with local p, T, v_g, v_c, regime and indicative holdup.",
        "True-scale **whole-well** inset, production and pressure history, and the velocity profile along the well.",
        "Transport controls: ×1 / ×10 / ×100 / ×500, Play, Pause, **Shut in / Reopen**, Reset."],
 physics=["Turner et al. (1969) droplet model with a +20 % adjustment, or Coleman et al. (1991): `v_c = K·σ^0.25·(ρL−ρg)^0.25/ρg^0.5`",
          "Critical rate `q_c = 3.067·p·v_c·A/(T·z)` (MMscf/d)",
          "Back-pressure IPR `q = C·(p̄² − p_wf²)^n` coupled to a 64-segment wellbore pressure march (gravity + Jain friction)",
          "Volumetric p/z material balance; z-factor from Papay with Sutton pseudo-criticals",
          "Liquid inventory: lifting efficiency from v_g/v_c at the most critical point; accumulation in the lateral, then as a column",
          "Deliquification: foam (effective v_c × 0.55), velocity string (tubing ID), lower wellhead pressure, shut-in cycles"],
 inputs="Initial reservoir pressure, GIIP, deliverability C, kick-off depth, lateral length, tubing ID, wellhead pressure, liquid type and LGR, gas gravity, critical-velocity model, foam on/off.",
 outputs="Gas rate, critical rate, min v_g/v_c, p̄, p_wf, liquid volume and column height, recovery, cumulative gas; CSV for every chart.",
 limits="The holdup values are indicative, not from a mechanistic multiphase correlation, and no angle correction is applied to the critical velocity in deviated sections.",
 refs=["Turner, R.G., Hubbard, M.G., Dukler, A.E. (1969). Analysis and prediction of minimum flow rate for the continuous removal of liquids from gas wells. *JPT* 21(11).",
       "Coleman, S.B., Clay, H.B., McCurdy, D.G., Norris, H.L. (1991). A new look at predicting gas-well load-up. *JPT* 43(3).",
       "Lea, J.F., Nickens, H.V., Wells, M.R. (2008). *Gas Well Deliquification*, 2nd ed. Gulf Professional Publishing."]),
dict(dir="02-co2-plume-storage", title="CO₂ Plume & Trapping", domain="CCS · Carbon capture & storage",
 tag="Inject CO₂ into a saline aquifer and follow it for up to 10,000 years.",
 shows=["Animated cross-section with overburden, shale caprock, dipping sandstone aquifer and injector.",
        "Mobile plume (glowing), residually trapped zone, sinking dissolution fingers, mineralised CO₂ and the pressure halo.",
        "Stacked trapping inventory over time (structural → residual → dissolved → mineral).",
        "Bottom-hole pressure vs. fracture pressure, and the CO₂ density–depth curve from the Peng–Robinson EOS."],
 physics=["Nordbotten & Celia (2006) sharp-interface plume: `h(r)/H = [√(λV/(πφH r²)) − 1]/(λ−1)`",
          "Gravity number Γ reported to flag buoyancy-dominated regimes",
          "Post-injection up-dip migration and residual trapping (Hesse et al. 2008; Juanes et al. 2010)",
          "Convective dissolution flux `F ≈ 0.017·k·Δρ·g·X_s/μ` (Neufeld et al. 2010)",
          "First-order mineralisation; Theis line-source pressure with superposition after shut-in",
          "Peng–Robinson EOS for pure CO₂ along hydrostatic pressure and the geotherm"],
 inputs="Depth, thickness, porosity, permeability, dip, geothermal and fracture gradients, injection rate and period, S_wr, S_gr, k_rc, mineralisation rate, time horizon.",
 outputs="Injected mass, CO₂ density and phase, plume radius, up-dip shift, mobile vs. securely trapped fractions, max BHP vs. fracture limit, mobility ratio, Γ, pressure-front radius, storage efficiency.",
 limits="Homogeneous, infinite-acting aquifer; trapping rates are simplified (compartment model); PR slightly under-predicts dense CO₂ density.",
 refs=["Nordbotten, J.M., Celia, M.A. (2006). Similarity solutions for fluid injection into confined aquifers. *J. Fluid Mech.* 561.",
       "Neufeld, J.A. et al. (2010). Convective dissolution of carbon dioxide in saline aquifers. *GRL* 37.",
       "Hesse, M.A., Orr, F.M., Tchelepi, H.A. (2008). Gravity currents with residual trapping. *J. Fluid Mech.* 611.",
       "Juanes, R., MacMinn, C.W., Szulczewski, M.L. (2010). The footprint of the CO₂ plume during carbon dioxide storage in saline aquifers. *Transport in Porous Media* 82.",
       "Peng, D.-Y., Robinson, D.B. (1976). A new two-constant equation of state. *Ind. Eng. Chem. Fundam.* 15(1).",
       "IPCC (2005). *Special Report on Carbon Dioxide Capture and Storage*, Ch. 5."]),
dict(dir="03-hydrogen-salt-cavern", title="Hydrogen Salt-Cavern Storage", domain="Hydrogen storage",
 tag="Cycle a salt cavern and see pressure, temperature and stored energy respond.",
 shows=["Salt dome with a cavern whose gas glows by temperature (cold blue ↔ hot orange), molecules whose speed scales with T and molar mass, and a brine sump.",
        "Electrolyser → compressor → turbine/fuel-cell chain lights up with the flow direction.",
        "Pressure gauge with the operating envelope, working-gas fill bar, and pressure/temperature/inventory histories.",
        "**H₂ vs CH₄** comparison table for the same cavern."],
 physics=["Explicit Peng–Robinson pressure from mass, volume and temperature (real-gas Z)",
          "Envelope from lithostatic stress at the casing shoe: p_max, p_min as fractions of σ_v",
          "Energy balance: `m·c_v·dT/dt = ṁ_in(c_p·T_in − c_v·T) − ṁ_out(c_p − c_v)·T + hA·(T_rock − T)`",
          "Demand patterns: seasonal, wind-firming (synthetic weather), daily; curtailment at the limits"],
 inputs="Gas (H₂/CH₄), casing-shoe depth, cavern volume, p_max/σ_v, p_min/σ_v, geothermal gradient, demand pattern, max rate, injection temperature, wall heat-transfer coefficient.",
 outputs="Pressure, gas temperature, Z, flow rate, stored energy (LHV), fill level, working and cushion gas, unmet demand.",
 limits="No salt creep/convergence, no brine-sump humidity, gas mixing or microbial H₂ loss. Lumped (0-D) thermodynamics.",
 refs=["Caglayan, D.G. et al. (2020). Technical potential of salt caverns for hydrogen storage in Europe. *Int. J. Hydrogen Energy* 45(11).",
       "Böttcher, N. et al. (2017). Thermo-mechanical investigation of salt caverns for short-term hydrogen storage. *Environ. Earth Sci.* 76.",
       "Tarkowski, R. (2019). Underground hydrogen storage: characteristics and prospects. *Renew. Sustain. Energy Rev.* 105."]),
dict(dir="04-geothermal-doublet", title="Geothermal Doublet", domain="Geothermal energy",
 tag="Watch the cold front travel from injector to producer, all the way to thermal breakthrough.",
 shows=["Plan view of a doublet with dipole streamlines, moving water parcels and a reservoir temperature field.",
        "Dashed **thermal front** that advances with time; an alternative travel-time view.",
        "Production temperature, thermal power, ORC electric power and pump power over 100 years."],
 physics=["Source–sink (dipole) Darcy flux field; streamline tracing with RK2",
          "Thermal retardation `(ρc)_w/(ρc)_a`; breakthrough per streamline; flow-weighted production temperature",
          "Gringarten & Sauty (1975) breakthrough `t_B = π(ρc)_a·H·L²/(3(ρc)_w·Q)`",
          "DiPippo (2004) binary-plant efficiency; doublet Δp `≈ Qμ/(πkH)·ln(L/r_w)`"],
 inputs="Well spacing, flow rate, re-injection temperature, reservoir temperature, thickness, porosity, permeability, rock heat capacity.",
 outputs="Production temperature, MWth, MWe, pump power, breakthrough time, Δp, front/water speed ratio, cumulative energy.",
 limits="No heat recharge from confining layers (conservative), no regional flow, homogeneous reservoir (channelling would accelerate breakthrough).",
 refs=["Gringarten, A.C., Sauty, J.P. (1975). A theoretical study of heat extraction from aquifers with uniform regional flow. *JGR* 80(35).",
       "DiPippo, R. (2004). Second law assessment of binary plants generating power from low-temperature geothermal fluids. *Geothermics* 33(5).",
       "Willems, C.J.L. et al. (2017). The impact of reduction of doublet well spacing on the Net Present Value and the life time of fluvial Hot Sedimentary Aquifer doublets. *Geothermics* 68."]),
dict(dir="05-waterflood-buckley-leverett", title="Waterflood · Buckley–Leverett", domain="Oil & Gas · Reservoir",
 tag="Push water through a reservoir and see the shock front and the residual oil left behind.",
 shows=["Animated 1-D reservoir between injector and producer coloured by water saturation, with rock grains.",
        "A **pore-scale magnifier** at the flood front showing trapped residual oil ganglia.",
        "Saturation profile, fractional-flow curve with Welge tangent, relative permeability, and recovery/water-cut vs PVI."],
 physics=["Corey relative permeability; `f_w = 1/(1 + k_ro·μ_w/(k_rw·μ_o))`",
          "Method of characteristics: `x_D = t_D·df_w/dS_w`; shock at Welge tangent point",
          "Welge average saturation after breakthrough; recovery `(S̄_w − S_wc)/(1 − S_wc)`",
          "Polymer flooding shown as increased injectant viscosity"],
 inputs="Oil and water viscosity, injectant (water/polymer), S_wc, S_or, Corey end-points and exponents.",
 outputs="Recovery (% OOIP), water cut, breakthrough PVI, front saturation, mobility ratio, max displacement efficiency.",
 limits="1-D, incompressible, horizontal, no capillary pressure; areal and vertical sweep not included.",
 refs=["Buckley, S.E., Leverett, M.C. (1942). Mechanism of fluid displacement in sands. *Trans. AIME* 146.",
       "Welge, H.J. (1952). A simplified method for computing oil recovery by gas or water drive. *Trans. AIME* 195.",
       "Corey, A.T. (1954). The interrelation between gas and oil relative permeabilities. *Producers Monthly* 19."]),
dict(dir="06-nodal-analysis", title="Nodal Analysis", domain="Oil & Gas · Production",
 tag="Find where reservoir inflow meets tubing outflow, then change the system.",
 shows=["Animated producing well: tubing coloured by liquid holdup, gas bubbles sized by void fraction and moving with mixture velocity, inflow converging at the node.",
        "IPR and VLP curves with the operating point and dashed sensitivities for other tubing sizes.",
        "Pressure traverse and holdup profile at the operating point; gas-lift valve visualised."],
 physics=["Vogel composite IPR above/below bubble point",
          "Standing Rs and B_o; free gas = GOR − Rs(p) + gas-lift gas above the valve",
          "Zuber–Findlay drift flux `v_g = 1.2·v_m + 0.35·√(gD·Δρ/ρ_L)` for holdup; Jain friction",
          "Rightmost IPR/VLP intersection is the stable operating point; VLP minimum flags heading/instability"],
 inputs="Reservoir pressure, bubble point, PI, API, GOR, water cut, gas gravity, depth, tubing ID, wellhead pressure, gas-lift rate and valve depth.",
 outputs="Liquid/oil/water/gas rates, flowing BHP, drawdown, AOF, VLP minimum, stability status.",
 limits="Teaching-grade drift-flux VLP, not Beggs & Brill, Hagedorn & Brown or a mechanistic model, and not tuned to well tests.",
 refs=["Vogel, J.V. (1968). Inflow performance relationships for solution-gas drive wells. *JPT* 20(1).",
       "Standing, M.B. (1947). A pressure-volume-temperature correlation for mixtures of California oils and gases. *API Drilling & Production Practice*.",
       "Zuber, N., Findlay, J.A. (1965). Average volumetric concentration in two-phase flow systems. *J. Heat Transfer* 87(4).",
       "Brill, J.P., Mukherjee, H. (1999). *Multiphase Flow in Wells*. SPE Monograph 17."]),
dict(dir="07-drilling-mud-window", title="Drilling Mud-Weight Window", domain="Oil & Gas · Drilling",
 tag="Drill through overpressure. Casing strings appear as you go, and kicks and losses light up.",
 shows=["Animated well being drilled with telescoping casing strings, mud in the hole and the bit glowing by status.",
        "**Kick** (gas influx bubbles) when MW < pore pressure; **losses** (fractures) when ECD > fracture gradient.",
        "Classic pressure–depth plot: pore pressure, fracture, overburden, collapse, planned MW, ECD and casing shoes.",
        "Automatic bottom-up casing program table."],
 physics=["Overburden from exponential compaction density trend; offshore water column supported",
          "Pore pressure: hydrostatic then cosine ramp to peak overpressure",
          "Eaton (1969) fracture gradient with depth-dependent Poisson's ratio",
          "Bottom-up casing seat selection with trip and kick margins"],
 inputs="TD, water depth, top of overpressure, peak pore pressure, transition thickness, shale strength, trip margin, kick margin, ECD friction, MW offset.",
 outputs="PP, MW, ECD, FG, window width, BHP, overbalance, overburden at bit; casing program.",
 limits="Synthetic pressure profiles; collapse gradient is indicative. Real wells need offset data and calibrated geomechanics.",
 refs=["Eaton, B.A. (1969). Fracture gradient prediction and its application in oilfield operations. *JPT* 21(10).",
       "Mouchet, J.-P., Mitchell, A. (1989). *Abnormal Pressures While Drilling*. Elf Aquitaine Manuals.",
       "Zoback, M.D. (2007). *Reservoir Geomechanics*. Cambridge University Press."]),
dict(dir="08-monte-carlo-volumetrics", title="Uncertainty · Monte Carlo Volumetrics", domain="Cross-domain · Uncertainty",
 tag="Draw thousands of possible reservoirs and get P90/P50/P10 for oil, gas, CO₂ or geothermal.",
 shows=["Live **realisation** view: an isometric reservoir block whose size, porosity speckle and fluid fill change with every sample.",
        "Histogram with P90/P50/P10, exceedance (probability) curve, and tornado sensitivity.",
        "Four modes: Oil reserves, Gas reserves, CO₂ storage capacity, Geothermal MWe."],
 physics=["Oil: `STOIIP = 7758·A·h·φ·(1−S_w)/B_o`; Gas: `GIIP = 43560·A·h·φ·(1−S_w)/B_g`",
          "CO₂ (US DOE/NETL): `G = A·h·φ·ρ_CO₂·E`",
          "Geothermal (USGS heat-in-place): `Q = (ρc)_v·A·h·(T_r − T_ref)`; `P = Q·R·η/(F·t)`",
          "PERT (Beta, λ = 4), triangular or uniform sampling with a seeded RNG"],
 inputs="Low/best/high for each parameter of the chosen mode; distribution type; number of samples (5k–100k).",
 outputs="P90, P50, P10, mean, deterministic best case, P10/P90 ratio, histogram, exceedance curve, tornado; CSV export.",
 limits="Inputs are sampled independently (no correlation); simple volumetric methods only.",
 refs=["SPE/WPC/AAPG/SPEE/SEG/SPWLA/EAGE (2018). *Petroleum Resources Management System (PRMS)*.",
       "Goodman, A. et al. (2011). U.S. DOE methodology for the development of geologic storage potential for carbon dioxide at the national and regional scale. *IJGGC* 5(4).",
       "Muffler, P., Cataldi, R. (1978). Methods for regional assessment of geothermal resources. *Geothermics* 7.",
       "Williams, C.F., Reed, M.J., Mariner, R.H. (2008). A review of methods applied by the U.S. Geological Survey in the assessment of identified geothermal resources. USGS OFR 2008-1296."]),
dict(dir="09-matrix-acidizing", title="Matrix Acidizing", domain="Oil & Gas · Stimulation",
 tag="Grow acid wormholes through a damaged carbonate, or remove sandstone damage with mud acid, below fracture pressure.",
 shows=["Top view around the wellbore: damaged zone, branching wormholes whose pattern follows the local dissolution regime (face, dominant, ramified, uniform).",
        "Sandstone mode: HCl preflush, HF main flush and overflush rings, and precipitates if the preflush is skipped.",
        "Skin vs acid volume, bottom-hole injection pressure vs fracture pressure, and the PV-to-breakthrough curve with the live front position."],
 physics=["Buijse & Glasbergen (2005) global wormhole model: `v_wh = W_eff·v_i^(2/3)·B(v_i)`",
          "Radial interstitial velocity `v_i = q/(2π r h φ)`; integration of the front radius",
          "Hawkins skin with an infinitely conductive wormholed zone",
          "Steady-state injectivity and maximum matrix rate below fracture pressure"],
 inputs="Rate, acid volume and viscosity, preflush, h, k, φ, damage ratio and radius, reservoir pressure, fracture gradient, TVD, lab v_i,opt and PV_bt,opt.",
 outputs="Skin, productivity gain, wormhole length, volume pumped, BH injection pressure, max matrix rate.",
 limits="Single-phase, no diversion, isothermal; sandstone kinetics are lumped into an effective live-acid fraction.",
 refs=["Buijse, M.A., Glasbergen, G. (2005). A semi-empirical model to calculate wormhole growth in carbonate acidizing. SPE 96892.",
       "Fredd, C.N., Fogler, H.S. (1999). Optimum conditions for wormhole formation in carbonate porous media. *SPE Journal* 4(3).",
       "Economides, M.J., Hill, A.D., Ehlig-Economides, C., Zhu, D. (2013). *Petroleum Production Systems*, 2nd ed., Ch. 14–16."]),
dict(dir="10-hydraulic-fracturing", title="Hydraulic Fracturing", domain="Oil & Gas · Stimulation",
 tag="Pump a frac job and watch the fracture grow between stress barriers and pack with proppant.",
 shows=["Side view of the fracture plane with pay zone and stress barriers, pad fluid, slurry and the settled proppant bank, plus the leak-off halo.",
        "Plan-view width profile inset and a stress-profile bar; a height-growth warning appears when net pressure approaches the barrier contrast.",
        "Half-length vs time, the Nolte–Smith log–log net-pressure plot and the Nolte proppant schedule."],
 physics=["PKN width `w_max = 0.3·[qμ(1−ν)x_f/G]^(1/4)`, net pressure `p_net = w_max·E′/(2h_f)`",
          "Carter leak-off length solution (Howard & Fast) solved jointly with the width",
          "Nolte pad fraction and proppant ramp from fluid efficiency",
          "Propped width, F_CD, effective wellbore radius and folds of increase"],
 inputs="Rate, pump time, viscosity, max ppa, E, ν, height, barrier stress contrast, C_L, spurt, reservoir k, proppant permeability, r_e.",
 outputs="x_f, max width, net pressure, efficiency, pad %, proppant mass, propped width, F_CD, fracture skin, folds of increase.",
 limits="Constant height (breach is only flagged), Newtonian fluid, simple proppant bank.",
 refs=["Perkins, T.K., Kern, L.R. (1961). Widths of hydraulic fractures. *JPT* 13(9).",
       "Nordgren, R.P. (1972). Propagation of a vertical hydraulic fracture. *SPE Journal* 12(4).",
       "Howard, G.C., Fast, C.R. (1957). Optimum fluid characteristics for fracture extension. *API Drilling & Production Practice*.",
       "Nolte, K.G., Smith, M.B. (1981). Interpretation of fracturing pressures. *JPT* 33(9).",
       "Cinco-Ley, H., Samaniego-V., F. (1981). Transient pressure analysis for fractured wells. *JPT* 33(9)."]),
dict(dir="11-sucker-rod-pump", title="Sucker-Rod Pump", domain="Oil & Gas · Artificial lift",
 tag="Animate a beam pumping unit and read its dynamometer cards like a field engineer.",
 shows=["Beam unit with walking beam, horsehead, crank, counterweight and pitman, all moving with the polished rod.",
        "Downhole pump zoom: plunger, barrel fill, and traveling and standing valves opening and closing.",
        "Live surface and pump dynamometer cards, with patterns for full pump, fluid pound and gas interference."],
 physics=["Pump displacement `PD = 0.1166·S_p·N·d_p²` with rod stretch `δ = F_o·L/(A_r·E)`",
          "Mills acceleration factor `α = S·N²/70 500`; PPRL, MPRL, counterbalance, peak torque, PRHP",
          "Pump fillage from PI inflow at pumped-off intake pressure and free gas at the intake"],
 inputs="SPM, stroke length, pump depth, plunger size, rod size, reservoir pressure, PI, SG, GOR, gas-separator efficiency.",
 outputs="Production, displacement, fillage, plunger stroke, rod stretch, PIP, fluid over pump, PPRL/MPRL, torque, PRHP, lift efficiency.",
 limits="Kinematic card construction (not a wave-equation solution); single-taper steel rods; tubing anchored.",
 refs=["API RP 11L (2008). *Recommended Practice for Design Calculations for Sucker Rod Pumping Systems*.",
       "Gibbs, S.G. (1963). Predicting the behavior of sucker-rod pumping systems. *JPT* 15(7).",
       "Takacs, G. (2015). *Sucker-Rod Pumping Handbook*. Gulf Professional Publishing."]),
dict(dir="12-esp-electrical-submersible-pump", title="ESP · Electrical Submersible Pump", domain="Oil & Gas · Artificial lift",
 tag="Change the VSD frequency and watch the pump curve, operating point and impellers respond.",
 shows=["Well cut-away with VSD panel, power cable, spinning impeller stages, intake, seal, motor, sensor and fluid level.",
        "Head–rate chart with 40–70 Hz curves, the system TDH curve, the operating point and the recommended range.",
        "Stage efficiency curve; gas bubbles at the intake when free gas is present."],
 physics=["Generic stage curve and efficiency; affinity laws `q∝f, H∝f², P∝f³`",
          "System TDH = net lift + Hazen–Williams tubing friction + wellhead pressure head",
          "BHP, suggested motor size, motor cooling velocity, gas volume fraction at the intake"],
 inputs="Frequency, stages, BEP rate, head per stage, efficiency, setting depth, reservoir pressure, PI, SG, wellhead pressure, GOR, tubing ID.",
 outputs="Rate, TDH, PIP, fluid over pump, efficiency, BHP, motor size, GVF, cooling velocity, p_wf, drawdown, AOF.",
 limits="Generic curves, water-like viscosity, no gas head degradation.",
 refs=["API RP 11S4 (2002). *Recommended Practice for Sizing and Selection of Electric Submersible Pump Installations*.",
       "Takacs, G. (2017). *Electrical Submersible Pumps Manual*, 2nd ed. Gulf Professional Publishing."]),
dict(dir="13-gas-lift-unloading", title="Gas-Lift Unloading", domain="Oil & Gas · Artificial lift",
 tag="Space the valves, inject gas and watch the well unload, valve by valve.",
 shows=["Well cut-away with annulus level descending, gas entering through the active valve, aerated tubing above it, and valve states (open, closed, idle).",
        "Classic pressure–depth design chart: kill-fluid and unloading gradients, casing kick-off and operating lines, spacing traverse, valves and point of balance.",
        "Valve schedule table and lifted production."],
 physics=["Graphical spacing for casing-pressure-operated valves with a stepped surface closing pressure",
          "Static gas-column casing pressure `P_c ≈ P_s(1 + 2.5·10⁻⁵·D)`",
          "Operating valve from the producing tubing pressure; lifted-gradient model vs GLR"],
 inputs="Kick-off and operating pressure, closing step, gas rate, depth, wellhead pressure, kill and unloading gradients, reservoir pressure, PI, formation gradient, GOR.",
 outputs="Number and depths of valves, operating valve, point of balance, lifted rate, injection GLR.",
 limits="No valve mechanics (dome, R-ratio, port), simplified gradients, no temperature correction.",
 refs=["API RP 11V6 (1999). *Design of Continuous Flow Gas Lift Installations Using Injection Pressure Operated Valves*.",
       "Brown, K.E. (1980). *The Technology of Artificial Lift Methods*, Vol. 2a. PennWell."]),
dict(dir="14-skin-stimulation-selector", title="Skin & Stimulation Selector", domain="Oil & Gas · Stimulation",
 tag="Break down total skin and rank acid, re-perforation and fracturing by production gain.",
 shows=["3-D cone of depression with the skin pressure 'cliff', the damaged zone and fracture wings.",
        "Top-view inset of perforation tunnels by phasing and penetration.",
        "Skin breakdown bars, treatment comparison cards and the pressure-vs-radius profile."],
 physics=["Hawkins damage skin; Karakas & Tariq perforation skin (s_H + s_V + s_wb) with damage interaction",
          "McLeod crushed-zone skin; Brons & Marting partial-penetration skin",
          "Fracture effective wellbore radius from x_f and F_CD; steady-state radial inflow"],
 inputs="k, h, k_v/k_h, drawdown, viscosity, damage ratio and radius, shot density, penetration, tunnel radius, phasing, crushed-zone ratio, completed fraction, x_f, F_CD.",
 outputs="Skin components, total skin, Δp from skin, flow efficiency, rate for each treatment, best option.",
 limits="Steady-state single-phase; idealised treatment outcomes; no non-Darcy skin.",
 refs=["Hawkins, M.F. (1956). A note on the skin effect. *Trans. AIME* 207.",
       "Karakas, M., Tariq, S.M. (1991). Semianalytical productivity models for perforated completions. *SPE Production Engineering* 6(1).",
       "McLeod, H.O. (1983). The effect of perforating conditions on well performance. *JPT* 35(1).",
       "Brons, F., Marting, V.E. (1961). The effect of restricted fluid entry on well productivity. *JPT* 13(2)."]),
dict(dir="15-how-well-logging-works", title="How Well Logging Works", domain="Formation evaluation · Well logging",
 tag="An animated wireline logging job, from rig-up to log-up, with the physics inside every sensor and the log recorded live.",
 shows=["Logging unit, cable over the sheave, tool string running in hole and then logging up through shale, gas/oil/water sands and limestone.",
        "A magnifier on the chosen sensor: natural gamma rays (GR); Cs-137 photons Compton-scattering to near/far detectors (density); neutrons slowing down on hydrogen (neutron); eddy-current loops (induction resistivity); refracted head waves (sonic).",
        "The truck display recording all five curves live, with a step-by-step narrative of the job."],
 physics=["GR counts ∝ shale content (K, Th, U)",
          "Density: gamma count rate falls exponentially with bulk density",
          "Neutron: hydrogen index slows neutrons; gas reads low (crossover)",
          "Induction: eddy-current strength ∝ conductivity (Archie R_t)",
          "Sonic: head-wave slowness Δt = transit time between receivers"],
 inputs="Logging speed, animation compression, sand porosity, fluid in the upper sand, formation-water resistivity; sensor selector.",
 outputs="Live logs (GR, density, neutron, resistivity, sonic), sensor reading, detector count rate, formation at the sensor, job phase.",
 limits="Schematic animation, not to scale; simple forward model of the formation.",
 refs=["Ellis, D.V., Singer, J.M. (2007). *Well Logging for Earth Scientists*, 2nd ed. Springer.",
       "Asquith, G., Krygowski, D. (2004). *Basic Well Log Analysis*, 2nd ed. AAPG."]),
dict(dir="16-how-seismic-acquisition-works", title="How Seismic Acquisition Works", domain="Geophysics · Seismic",
 tag="From a vibroseis or air-gun shot to a stacked seismic image, step by step.",
 shows=["Earth model with layers and an anticline; land (vibroseis plus geophones) or marine (vessel, air gun and streamer) survey.",
        "Expanding wavefronts and reflected ray paths with moving pulses; receivers light up as echoes arrive.",
        "Shot gather recorded live (hyperbolas), NMO correction animation, stacking into one trace, and roll-along building the stacked section."],
 physics=["Reflection coefficient R = (Z₂ − Z₁)/(Z₂ + Z₁)",
          "Hyperbolic moveout t = √(t₀² + x²/V_rms²), Dix RMS velocity",
          "NMO correction, stacking fold and √fold signal-to-noise gain"],
 inputs="Survey type, channels, receiver spacing, number of shots, dominant frequency, random noise, anticline height.",
 outputs="Shot gather, NMO-corrected gather, stacked trace, stacked section; shots, fold, spread length, S/N gain.",
 limits="Straight rays, per-midpoint hyperbolas, each shot stacked at its source position; no multiples, ground roll, statics or migration.",
 refs=["Yilmaz, Ö. (2001). *Seismic Data Analysis*. SEG.",
       "Sheriff, R.E., Geldart, L.P. (1995). *Exploration Seismology*, 2nd ed. Cambridge University Press."]),
]
CREDIT="Developed by **Matin Shahin**, Founder, Chairman & CTO · Co-founder & Research Director, Geoenergy Engineering Research Lab"
def bsafe(x): return x.replace('·','-').replace('₂','2').replace('–','-').replace('&','^&')
import re as _re
SUBRE=_re.compile(r"_(\{[^}]*\}|[^\s/()=:·<>\[\]_`*]+)")
def subs(x):
    def f(m):
        v=m.group(1)
        if v.startswith("{"): v=v[1:-1]
        tr=""
        while v and v[-1] in ",.;": tr=v[-1]+tr; v=v[:-1]
        return "<sub>"+v+"</sub>"+tr
    x=x.replace("`","")
    return SUBRE.sub(f,x)
def fix_md(md):
    # convert prose underscores to <sub>; keep fenced code blocks (file trees) as they are
    parts=md.split("```"); 
    for k in range(0,len(parts),2): parts[k]=subs(parts[k])
    return "```".join(parts)
def crlf(s): return s.replace("\r\n","\n").replace("\n","\r\n")
for t in T:
    d=os.path.join(ROOT,"tools",t["dir"])
    tv=[r for r in RESULTS if r.get("tool")==t["dir"][:2]]
    md=f"""<p align="center"><img src="../../docs/media/{t['dir']}.gif" alt="{t['title']} animation" width="100%"></p>

<h1 align="center">{t['title']}</h1>
<p align="center"><b>{t['tag']}</b></p>
<p align="center">
<a href="{LIVE}tools/{t['dir']}/"><img alt="Open live" src="https://img.shields.io/badge/▶%20open%20live-in%20your%20browser-19d3f5?style=for-the-badge"></a>
<a href="{GH}/releases/latest"><img alt="Download" src="https://img.shields.io/badge/download-single%20HTML%20file-7c3aed?style=for-the-badge"></a>
</p>
<p align="center">{t['domain']} · part of <a href="../../README.md"><b>Subsurface Visual Lab</b></a> · MIT · v{VER}</p>

## Quick start

| Platform | How |
|---|---|
| Single file | Download `{t['dir']}.html` from the [latest release]({GH}/releases/latest) and double-click it |\n| Windows | Double-click **`run.bat`** in this folder |
| macOS / Linux | `./run.sh` (or double-click `index.html`) |
| Web | Open the [live version]({LIVE}tools/{t['dir']}/) |

No installation, no internet and no server are needed. All physics runs in plain JavaScript inside the page.

## What you see

""" + "\n".join(f"- {s}" for s in t["shows"]) + """

## Engineering inside

""" + "\n".join(f"- {s}" for s in t["physics"]) + f"""

The page itself has an expandable **Method & assumptions** panel with the full equations.

## Inputs → outputs

- **Inputs:** {t['inputs']}
- **Outputs:** {t['outputs']}
- Every chart has a **CSV** button to export the plotted data, and a hover crosshair to read values.
- **⤢ Full screen** turns the page into a live dashboard: the animation and every plot fit one screen and update together while it plays (Esc to exit).
- **☀ / ☾** in the header switches between the dark theme (default) and a light theme; the choice is remembered.

## Validation

""" + (vtable(tv) if tv else "This simulator is covered by the page-load and button smoke tests in `tests/validate.py`; model-specific cases are welcome (see [CONTRIBUTING](../../CONTRIBUTING.md)).") + f"""

## Limitations

{t['limits']} This tool is for screening, teaching and communication. It is **not** a substitute for a calibrated simulator or for engineering sign-off.

## References

""" + "\n".join(f"{i+1}. {r}" for i,r in enumerate(t["refs"])) + f"""

## Files

```
{t['dir']}/
├── index.html   ← the simulator (uses ../../assets/common.css + common.js)
├── run.bat      ← Windows launcher
├── run.sh       ← macOS / Linux launcher
└── README.md
```

---
{CREDIT}
"""
    open(os.path.join(d,"README.md"),"w",encoding="utf-8").write(fix_md(md))
    open(os.path.join(d,"run.bat"),"w",encoding="utf-8",newline="").write(crlf(f"""@echo off
REM ==============================================================
REM  {bsafe(t['title'])} - Subsurface Visual Lab
REM  developed by Matin Shahin - MIT licence
REM ==============================================================
title {bsafe(t['title'])} - Subsurface Visual Lab
cd /d "%~dp0"
start "" "%~dp0index.html"
exit /b 0
"""))
    open(os.path.join(d,"run.sh"),"w").write(f"""#!/usr/bin/env sh
# {t['title']} - Subsurface Visual Lab · developed by Matin Shahin · MIT
DIR="$(cd "$(dirname "$0")" && pwd)"
FILE="$DIR/index.html"
if command -v xdg-open >/dev/null 2>&1; then xdg-open "$FILE"
elif command -v open >/dev/null 2>&1; then open "$FILE"
else echo "Open this file in your browser: $FILE"; fi
""")
    os.chmod(os.path.join(d,"run.sh"),0o755)

# ---------------- root README ----------------
def cell(t):
    n=t["dir"][:2]
    return (f'<a href="{LIVE}tools/{t["dir"]}/"><img src="docs/media/{t["dir"]}.gif" alt="{t["title"]}" width="100%"></a><br>'
            f'<b>{n} · {t["title"]}</b><br><sub>{t["domain"]}</sub><br>'
            f'<a href="{LIVE}tools/{t["dir"]}/">Open live</a> · <a href="tools/{t["dir"]}/">Docs &amp; source</a>')
grid="<table>\n"+"".join("<tr>\n"+"".join(f'<td width="50%" valign="top">{cell(t)}</td>\n' for t in T[i:i+2])+"</tr>\n" for i in range(0,len(T),2))+"</table>"
rows="\n".join(f"| {i+1:02d} | [{t['title']}](tools/{t['dir']}/) | {t['domain']} | {t['physics'][0].split(':')[0].replace('`','')} | [▶ live]({LIVE}tools/{t['dir']}/) |" for i,t in enumerate(T))
MODELS={"01":"Turner / Coleman critical rate · Papay z-factor","02":"Nordbotten–Celia plume · Theis pressure · trapping budget",
 "03":"Peng–Robinson real gas · cavern energy balance","04":"Dipole streamlines · Gringarten–Sauty breakthrough",
 "05":"Buckley–Leverett · Welge tangent · Corey curves","06":"Vogel IPR · drift-flux tubing curve",
 "07":"Eaton pore & fracture gradients · bottom-up casing design","08":"Monte Carlo (PERT, triangular) · tornado",
 "09":"Buijse–Glasbergen wormholes · radial skin","10":"PKN geometry · Carter leak-off · Nolte schedule",
 "11":"API RP 11L · kinematic dynamometer cards","12":"Affinity laws · TDH · motor sizing",
 "13":"Valve spacing · injection-pressure design","14":"Hawkins · Karakas–Tariq · McLeod · Brons–Marting",
 "15":"Gamma, density, neutron, resistivity & sonic responses","16":"Ray hyperbolas · NMO · CMP stack · roll-along"}
GROUPS=[("Stimulation",["Oil & Gas · Stimulation"]),("Production & artificial lift",["Oil & Gas · Production","Oil & Gas · Artificial lift"]),
 ("Drilling & reservoir engineering",["Oil & Gas · Drilling","Oil & Gas · Reservoir","Cross-domain · Uncertainty"]),
 ("Formation evaluation & geophysics",["Formation evaluation · Well logging","Geophysics · Seismic"]),
 ("Energy transition",["CCS · Carbon capture & storage","Hydrogen storage","Geothermal energy"])]
catalog=""
for gname,doms in GROUPS:
    catalog+=f"\n**{gname}**\n\n| # | Simulator | What you see | Models | |\n|---|---|---|---|---|\n"
    for t in [t for t in T if t["domain"] in doms]:
        models=MODELS.get(t["dir"][:2],"")
        catalog+=f"| {t['dir'][:2]} | [{t['title']}](tools/{t['dir']}/) | {t['tag']} | {models} | [▶ Live]({LIVE}tools/{t['dir']}/) |\n"
npass=sum(1 for r in RESULTS if r["pass"]); ntot=len(RESULTS)
byname={t["dir"][:2]:t["title"] for t in T}
vrows="\n".join(f"| {byname.get(r['tool'],'Shared library') if r['tool'] not in ('02',) or 'Exponential' not in r['case'] and 'Peng' not in r['case'] and 'supercritical' not in r['case'] else 'Shared library'} | {r['case']} | {fnum(r['model'])} | {fnum(r['reference_value'])} | {r['source']} | {'✅' if r['pass'] else '❌'} |" for r in RESULTS)
readme=f"""<p align="center"><img src="docs/media/social-preview.png" alt="Subsurface Visual Lab" width="100%"></p>

<h3 align="center">Open-source, visual-first simulators for the subsurface:<br>oil &amp; gas · CO₂ storage · hydrogen storage · geothermal energy</h3>

<p align="center">
<a href="{LIVE}"><img alt="Live demo" src="https://img.shields.io/badge/▶%20live%20demo-open%20in%20your%20browser-19d3f5?style=for-the-badge"></a>
<a href="{GH}/releases/latest"><img alt="Download" src="https://img.shields.io/badge/download-single%20HTML%20files-7c3aed?style=for-the-badge"></a>
</p>
<p align="center">
<a href="{GH}/actions/workflows/validate.yml"><img alt="Validation" src="{GH}/actions/workflows/validate.yml/badge.svg"></a>
<img alt="Version" src="https://img.shields.io/badge/version-{VER}-2f7bf2">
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
<td width="33%" valign="top"><b>📐 Physics you can check</b><br>Published models with equations and references on every page, and {ntot} validation cases run on every commit.</td>
<td width="33%" valign="top"><b>⚡ Zero install</b><br>Plain HTML and JavaScript, no dependencies, no server, no tracking. Works offline on a laptop, tablet or phone.</td>
</tr>
<tr>
<td valign="top"><b>📊 Live dashboards</b><br>Full-screen mode fits the animation and every plot on one screen and updates them together while it plays.</td>
<td valign="top"><b>🌗 Dark &amp; light</b><br>Two matched themes with colour-vision-deficiency-checked chart palettes, hover read-outs and CSV export.</td>
<td valign="top"><b>📦 Ship anywhere</b><br>Each simulator is also a single self-contained HTML file to email, embed in an LMS or present offline.</td>
</tr>
</table>

## The simulators

{grid}

### Catalogue
{catalog}

## Quick start

| | |
|---|---|
| **In the browser** | Open the [live demo]({LIVE}). Every simulator has its own address you can share. |
| **One file, offline** | Download `Subsurface-Visual-Lab-All-in-One.html` (hub + all 16) or any single simulator from the [latest release]({GH}/releases/latest) and double-click it. |
| **Windows** | Clone or unzip the repository and double-click **`Launch-Subsurface-Visual-Lab.bat`**, or `run.bat` in any tool folder. |
| **macOS / Linux** | `./launch.sh` opens the hub, `./launch.sh 10` opens simulator 10. |
| **Local server** | `python -m http.server 8000`, then <http://localhost:8000> (useful where browsers block `file://` pages). |

Inside every simulator: set the inputs on the left, press **▶**, and use **⤢ Full screen** for a live dashboard. **☀ / ☾** switches theme, and `?theme=light` opens any page in light mode.

## Validation

Each case loads a simulator in headless Chromium, sets its inputs, runs the model code the page itself uses, and compares the result with a published value or a closed-form solution. Smoke tests then open all 16 pages, press every play control, toggle full screen and theme, and fail on any script error. GitHub Actions runs everything on each push and pull request.

```bash
pip install playwright && python -m playwright install chromium
python tests/validate.py
```

**{npass} / {ntot} cases pass** in the current release:

| Simulator | Check | Model | Reference | Source | |
|---|---|---:|---:|---|:-:|
{vrows}

These checks confirm that the equations are implemented correctly. They do not make a screening model a substitute for a calibrated simulator (see [Disclaimer](#disclaimer)).

## Design principles

- **Visual first, physics underneath.** Every animation is driven by a published model, never by a hand-made keyframe.
- **Zero dependencies.** No framework, build step or CDN, so it works on an offshore laptop with no internet, and the code stays readable for students.
- **One design system, two themes.** The "Deep Earth" dark theme (default) and a matching light theme in a cyan → blue → violet gradient. Chart colours are checked for colour-vision deficiency in both.
- **Data you can take away.** Hover crosshairs on every chart, plus CSV export.
- **Responsive.** Works from a 4K screen down to a phone.

## Repository layout

```
{REPO}/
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

New simulators, validation cases and translations are welcome. Copy a tool folder, keep the two lines that load `assets/common.css` and `assets/common.js`, and build the page with `SVL.chrome`, `SVL.slider`, `SVL.Chart` and `SVL.canvas`. Add a case to `tests/validate.py` with its reference, then run `python scripts/build_standalone.py`. See [CONTRIBUTING.md](CONTRIBUTING.md).

## How to cite

If you use Subsurface Visual Lab in teaching, research or publications, please cite it (GitHub's **Cite this repository** button reads [`CITATION.cff`](CITATION.cff)):

```bibtex
@software{{shahin_subsurface_visual_lab,
  author  = {{Shahin, Matin}},
  title   = {{Subsurface Visual Lab: open-source visual simulators for the subsurface}},
  year    = {{{SITE['release_date'][:4]}}},
  version = {{{VER}}},
    url     = {{{GH}}},
  license = {{MIT}}
}}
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

MIT © {SITE['release_date'][:4]} Matin Shahin. See [LICENSE](LICENSE) and [CHANGELOG.md](CHANGELOG.md).
"""
open(os.path.join(ROOT,"README.md"),"w",encoding="utf-8").write(fix_md(readme))
menu="\n".join(f"echo   {i+1:2d}. {bsafe(t['title'])}" for i,t in enumerate(T))
cases="\n".join(f'if "%choice%"=="{i+1}" start "" "%~dp0tools\\{t["dir"]}\\index.html" & goto end' for i,t in enumerate(T))
open(os.path.join(ROOT,"Launch-Subsurface-Visual-Lab.bat"),"w",encoding="utf-8",newline="").write(crlf(f"""@echo off
REM ==============================================================
REM  Subsurface Visual Lab - launcher
REM  developed by Matin Shahin - MIT licence
REM ==============================================================
title Subsurface Visual Lab
cd /d "%~dp0"
:menu
cls
echo.
echo   ==========================================================
echo     SUBSURFACE VISUAL LAB    by Matin Shahin
echo     developed by Matin Shahin
echo   ==========================================================
echo.
echo   0. Hub (all simulators)
{menu}
echo.
echo   Q. Quit
echo.
set "choice="
set /p choice="  Choose a number (0-16) and press Enter: "
if /i "%choice%"=="Q" goto end
if "%choice%"=="" set "choice=0"
if "%choice%"=="0" start "" "%~dp0index.html" & goto end
{cases}
echo   Unknown choice.
timeout /t 2 >nul
goto menu
:end
exit /b 0
"""))
open(os.path.join(ROOT,"Serve-Locally.bat"),"w",encoding="utf-8",newline="").write(crlf("""@echo off
REM Optional: serve the lab on http://localhost:8000 (needs Python 3 installed)
title Subsurface Visual Lab - local server
cd /d "%~dp0"
where py >nul 2>nul && (set PY=py) || (set PY=python)
start "" http://localhost:8000/
echo Serving Subsurface Visual Lab at http://localhost:8000  (close this window to stop)
%PY% -m http.server 8000
"""))
dirs=" ".join(f'"{t["dir"]}"' for t in T)
open(os.path.join(ROOT,"launch.sh"),"w").write(f"""#!/usr/bin/env sh
# Subsurface Visual Lab launcher · developed by Matin Shahin · MIT
# Usage: ./launch.sh        (hub)
#        ./launch.sh 3      (tool 03)
DIR="$(cd "$(dirname "$0")" && pwd)"
set -- "$@"
TOOLS="{' '.join(t['dir'] for t in T)}"
FILE="$DIR/index.html"
if [ -n "$1" ]; then
  i=1; for t in $TOOLS; do [ "$i" = "$1" ] && FILE="$DIR/tools/$t/index.html"; i=$((i+1)); done
fi
if command -v xdg-open >/dev/null 2>&1; then xdg-open "$FILE"
elif command -v open >/dev/null 2>&1; then open "$FILE"
else echo "Open this file in your browser: $FILE"; fi
""")
os.chmod(os.path.join(ROOT,"launch.sh"),0o755)
open(os.path.join(ROOT,"LICENSE"),"w").write("""MIT License

Copyright (c) 2026 Matin Shahin

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

The Subsurface Visual Lab logo and the developer's photograph are not covered
by this licence. Forks should remove or replace those files in assets/ unless
they are distributing the original project unmodified.
""")
open(os.path.join(ROOT,"CONTRIBUTING.md"),"w",encoding="utf-8").write("""# Contributing to Subsurface Visual Lab

Thank you for helping people *see* the subsurface. Maintainer: **Matin Shahin**.

## Ground rules
1. **Physics first.** Every animation must be driven by a stated model. Put the equations and references in the page's *Method & assumptions* panel and in the tool README.
2. **Zero dependencies.** Plain HTML/CSS/JS only: no CDN, no build step. Tools must work by double-clicking `index.html`.
3. **Use the design system.** Load `../../assets/common.css` and `common.js`, call `SVL.chrome(...)`, use `SVL.slider / SVL.seg / SVL.kpis / SVL.Chart / SVL.canvas`, the `SVL.GEO` scene palette and the categorical chart colours (`SVL.COLORS`, validated for colour-vision deficiency; the light theme maps every colour automatically through `SVL.toLight`).
4. **One axis per chart.** Use two charts instead of a dual-axis plot. Status colours (good / warn / bad) always come with a text label.
5. **Be honest about limits.** State simplifications plainly.

## New tool checklist
- [ ] `tools/NN-name/index.html`, `README.md`, `run.bat` (CRLF line endings), `run.sh`
- [ ] Card added to the hub (`index.html`, `TOOLS` array) with a mini thumbnail
- [ ] Animated preview in `docs/media/NN-name.gif` (about 5 s, 640 px wide)
- [ ] At least one validation case in `tests/validate.py`, with the published value or closed-form solution and its source
- [ ] `python tests/validate.py` passes (it also opens every page, presses every play control and fails on script errors)
- [ ] `python scripts/build_standalone.py` and `python scripts/make_docs.py` re-run, so `standalone/` and the READMEs are current
- [ ] Looks right in both themes (☀ / ☾) and in full screen, and on a phone-width screen

## Ideas we would love
Gas-condensate banking · SAGD steam chamber · plunger lift · sand control / gravel pack · induced seismicity (Coulomb stress) · CO₂ well leakage · aquifer thermal energy storage (ATES) · decline-curve analysis (Arps) · well-test derivative plots.
""")
open(os.path.join(ROOT,".gitignore"),"w").write(".DS_Store\nThumbs.db\n*.log\nnode_modules/\n.vscode/\n.idea/\n__pycache__/\ndist/\ntests/results.json\n")
print("ok")
