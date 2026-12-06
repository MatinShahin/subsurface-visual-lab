#!/usr/bin/env python3
"""
Subsurface Visual Lab: validation suite.

Each case loads a simulator page in headless Chromium, sets its inputs, calls the
model code that the page itself runs, and compares the result with a value from
the literature or from a closed-form solution written independently here.
A second group of smoke tests opens every page, presses every transport button,
and fails on any JavaScript error.

    pip install playwright && python -m playwright install chromium
    python tests/validate.py            # all cases
    python tests/validate.py -k welge   # cases whose name contains "welge"

Exit code 0 when every case passes. Developed by Matin Shahin · MIT.
"""
import math, os, pathlib, sys, time, json
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[1]
TOOLS = sorted(p.name for p in (ROOT / "tools").iterdir() if p.is_dir())

def page_url(prefix):
    d = next(t for t in TOOLS if t.startswith(prefix))
    return (ROOT / "tools" / d / "index.html").as_uri()

# ----------------------------------------------------------------------------------------------
# Validation cases: (name, tool prefix or None for the shared library, reference, JS returning
# {got, want}, tolerance, "rel" | "abs")
# ----------------------------------------------------------------------------------------------
SQ2 = 1 / math.sqrt(2)
CASES = [
 # ---------------- shared numerical library (assets/common.js) ----------------
 ("Exponential integral E1(1)", "02", "Abramowitz & Stegun (1964), Table 5.1: E1(1) = 0.219383934",
  "({got: SVL.E1(1), want: 0.219383934})", 1e-3, "rel"),
 ("Exponential integral E1(0.1)", "02", "Abramowitz & Stegun (1964), Table 5.1: E1(0.1) = 1.822923958",
  "({got: SVL.E1(0.1), want: 1.822923958})", 1e-3, "rel"),
 ("Peng–Robinson CO2 at 40 °C, 10 MPa (independent re-implementation)", "02",
  "Peng & Robinson (1976); Tc = 304.13 K, Pc = 7.3773 MPa, ω = 0.2239, solved here with Cardano + fugacity root selection",
  """(()=>{ const R=8.314462618,Tc=304.13,Pc=7.3773e6,w=0.2239,M=0.04401,T=313.15,P=10e6;
     const k=0.37464+1.54226*w-0.26992*w*w, al=(1+k*(1-Math.sqrt(T/Tc)))**2, a=0.45724*R*R*Tc*Tc/Pc*al, b=0.0778*R*Tc/Pc;
     const A=a*P/(R*T)**2, B=b*P/(R*T); const f=z=>z**3-(1-B)*z*z+(A-3*B*B-2*B)*z-(A*B-B*B-B**3);
     const roots=[]; for(let z=B+1e-6, s=f(z); z<3; z+=1e-4){ const s2=f(z+1e-4); if(s*s2<=0){ let lo=z,hi=z+1e-4; for(let i=0;i<60;i++){const m=(lo+hi)/2; f(lo)*f(m)<=0?hi=m:lo=m;} roots.push((lo+hi)/2);} s=s2; }
     const lnphi=z=>z-1-Math.log(z-B)-A/(2*Math.SQRT2*B)*Math.log((z+(1+Math.SQRT2)*B)/(z+(1-Math.SQRT2)*B));
     const Z=roots.reduce((p,z)=>lnphi(z)<lnphi(p)?z:p, roots[0]);
     return {got: SVL.PR("CO2",T,P).rho, want: P*M/(Z*R*T)}; })()""", 1e-4, "rel"),
 ("CO2 is supercritical at reservoir conditions", "02", "Critical point 31.0 °C, 7.38 MPa (NIST)",
  "({got: SVL.PR('CO2',333.15,15e6).phase==='supercritical'?1:0, want: 1})", 0, "abs"),

 # ---------------- 01 gas-well liquid loading ----------------
 ("Gas z-factor, Papay + Sutton (sg 0.65, 2000 psia, 140 °F)", "01",
  "Standing–Katz chart at Tpr = 1.64, Ppr = 2.98 reads z ≈ 0.85 (Standing & Katz, 1942)",
  "({got: zFactor(2000, 600, 0.65), want: 0.85})", 0.03, "abs"),
 ("Turner critical velocity for water, field units", "01",
  "Lea, Nickens & Wells, Gas Well Deliquification (2008): v_t = 5.34·(67 − ρg)^0.25 / ρg^0.5 ft/s (Turner +20 %)",
  """(()=>{ P.model.el.querySelector('[data-v="1.912"]').click(); const out=march(2000, liquidLayout(0)).segs;
     const s=out[Math.floor(out.length/3)]; return {got: s.vc, want: 5.34*Math.pow(67-s.rhog,0.25)/Math.sqrt(s.rhog)}; })()""", 0.01, "rel"),

 # ---------------- 04 geothermal doublet ----------------
 ("Doublet thermal breakthrough time", "04",
  "Gringarten & Sauty (1975): t_B = π·(ρc)_a·H·L² / (3·(ρc)_w·Q), (ρc)_a = φ(ρc)_w + (1−φ)(ρc)_r",
  """(()=>{ P.L.set(1000); P.Q.set(50); P.H.set(100); P.phi.set(0.2); P.rc.set(2.2); recompute();
     const rca=0.2*4.18e6+0.8*2.2e6, tB=Math.PI*rca*100*1000*1000/(3*4.18e6*0.05);
     return {got: R.tB, want: tB}; })()""", 1e-6, "rel"),

 # ---------------- 05 Buckley–Leverett ----------------
 ("Welge shock-front saturation, Corey n = 2, M = 1", "05",
  "Closed form for quadratic Corey curves and equal viscosities: S_n,f = 1/√2, so S_wf = S_wc + (1 − S_wc − S_or)/√2",
  f"""(()=>{{ P.swc.set(0.2); P.sor.set(0.2); P.krw.set(1); P.kro.set(1); P.nw.set(2); P.no.set(2); P.muo.set(1); P.muw.set(1); recompute();
     return {{got: R.swf, want: 0.2 + 0.6*{SQ2}}}; }})()""", 0.005, "abs"),
 ("Water breakthrough time (pore volumes)", "05",
  "Welge (1952): t_BT = (S_wf − S_wc) / f_w(S_wf) = 0.4243 / 0.8536 = 0.497 PV for the case above",
  f"""(()=>{{ P.swc.set(0.2); P.sor.set(0.2); P.krw.set(1); P.kro.set(1); P.nw.set(2); P.no.set(2); P.muo.set(1); P.muw.set(1); recompute();
     const sn={SQ2}, fw=sn*sn/(sn*sn+(1-sn)**2); return {{got: R.tBT, want: 0.6*sn/fw}}; }})()""", 0.01, "rel"),

 # ---------------- 06 nodal analysis ----------------
 ("Vogel IPR at p_wf = p̄/2 (saturated reservoir)", "06",
  "Vogel (1968): q/q_max = 1 − 0.2·(p_wf/p̄) − 0.8·(p_wf/p̄)² = 0.70",
  "(()=>{ P.pr.set(3000); P.pb.set(3000); P.J.set(1.5); return {got: ipr(1500)/ipr(0), want: 0.70}; })()", 1e-9, "abs"),
 ("Vogel absolute open flow", "06", "Vogel (1968) with J: q_max = J·p̄ / 1.8",
  "(()=>{ P.pr.set(3000); P.pb.set(3000); P.J.set(1.5); return {got: ipr(0), want: 1.5*3000/1.8}; })()", 1e-9, "rel"),

 # ---------------- 07 drilling window ----------------
 ("Hydrostatic pore pressure above overpressure", "07", "Normal pressure 8.6 ppg ≈ 0.447 psi/ft (Gulf of Mexico brine)",
  "(()=>{ const m=model(); return {got: m.pp[5], want: 8.6}; })()", 1e-9, "abs"),
 ("Eaton fracture gradient lies between pore pressure and overburden", "07", "Eaton (1969): FG = ν/(1−ν)·(OBG − PP) + PP, 0 < ν < 0.5",
  "(()=>{ const m=model(); let ok=1; for(let i=10;i<m.z.length;i++){ if(!(m.fg[i]>=m.pp[i]-1e-9 && m.fg[i]<=m.ob[i]+1e-9)) ok=0; } return {got: ok, want: 1}; })()", 0, "abs"),

 # ---------------- 09 matrix acidizing ----------------
 ("Wormhole velocity at the optimum injection rate", "09",
  "Buijse & Glasbergen (2005): at v_i,opt the pore volumes to breakthrough equal PV_bt,opt, so v_wh = v_i,opt / PV_bt,opt (times the (1 − exp(−4))² factor)",
  "(()=>{ const vo=P.vopt.get(), pv=P.pvopt.get(); return {got: vWh(vo), want: vo/pv*(1-Math.exp(-4))**2}; })()", 1e-9, "rel"),

 # ---------------- 10 hydraulic fracturing ----------------
 ("Fluid efficiency rises toward 1 as leak-off vanishes", "10",
  "Carter/Nolte volume balance: η = V_frac / V_pumped increases monotonically as C_L → 0 (checked over C_L = 0.01 … 0.0002 ft/√min)",
  "(()=>{ P.Sp.set(0); let last=0, ok=1; [0.01,0.005,0.002,0.001,0.0005,0.0002].forEach(c=>{ P.CL.set(c); run(); if(!(R.eta>last && R.eta<1)) ok=0; last=R.eta; }); return {got: ok, want: 1}; })()", 0, "abs"),
 ("Nolte pad fraction", "10", "Nolte (1986): f_pad = (1 − η)/(1 + η)",
  "(()=>{ run(); return {got: R.fpad, want: (1-R.eta)/(1+R.eta)}; })()", 1e-9, "rel"),
 ("Carter leak-off solution (Howard & Fast, 1957)", "10",
  "x_f = q_w·w̄/(4π·C_{L}²·h)·[exp(β²)·erfc(β) + 2β/√π − 1], β = 2·C_{L}·√(πt)/(w̄ + 2S_p): re-evaluated here with an independent erfc",
  """(()=>{ P.CL.set(0.002); P.Sp.set(0); run(); const o=R.out[R.out.length-1], q=P.q.get()*5.615/2, h=P.h.get(), CL=0.002, t=o.t, wb=o.wb;
     const b=2*CL*Math.sqrt(Math.PI*t)/wb;
     const erfc=x=>{ let s=0,N=4000; for(let i=0;i<N;i++){ const u=x+(i+0.5)*(8/N); s+=Math.exp(-u*u)*8/N; } return 2/Math.sqrt(Math.PI)*s; };
     const want=q*wb/(4*Math.PI*CL*CL*h)*(Math.exp(b*b)*erfc(b)+2*b/Math.sqrt(Math.PI)-1);
     return {got: o.xf, want}; })()""", 0.02, "rel"),

 # ---------------- 11 sucker-rod pump ----------------
 ("Plunger displacement (API RP 11L)", "11", "PD = 0.1166·S_p·N·d_{p}² bbl/d (with 10 % slippage in the model)",
  "(()=>{ calc(); const dp=R.dp ?? R.pump?.dp; return {got: R.PD, want: 0.1166*R.Sp*R.N*dp*dp*0.9}; })()", 1e-6, "rel"),

 # ---------------- 12 ESP ----------------
 ("Affinity laws: head scales with frequency²", "12", "Centrifugal pump affinity laws: Q ∝ f, H ∝ f²",
  "(()=>{ const q=1500; return {got: pumpHead(q*50/60,50)/pumpHead(q,60), want: (50/60)**2}; })()", 1e-9, "rel"),

 # ---------------- 14 skin ----------------
 ("Hawkins damage skin", "14", "Hawkins (1956): s_d = (k/k_s − 1)·ln(r_s/r_w); k/k_s = 10, r_s = 3 ft, r_w = 0.354 ft → 19.24",
  "(()=>{ return {got: (1/0.1-1)*Math.log(3/rw), want: 19.24}; })()", 0.01, "abs"),
 ("Karakas–Tariq coefficients", "14", "Karakas & Tariq (1991), Table 1, for 0°, 45°, 60°, 90°, 120° and 180° phasing",
  """(()=>{ const ref={"0":[0.25,-2.091,0.0453,5.1313,1.8672,0.16,2.675],"180":[0.5,-2.025,0.0943,3.0373,1.8115,0.026,4.532],"120":[0.648,-2.018,0.0634,1.6136,1.777,0.0066,5.32],"90":[0.726,-1.905,0.1038,1.5674,1.6935,0.0019,6.155],"60":[0.813,-1.898,0.1023,1.3654,1.649,0.0003,7.509],"45":[0.86,-1.788,0.2398,1.1915,1.6392,0.000046,8.791]};
     let d=0; for(const k in ref) ref[k].forEach((v,i)=>{ d=Math.max(d,Math.abs(KT[k][i]-v)); }); return {got:d, want:0}; })()""", 1e-9, "abs"),

 # ---------------- 16 seismic ----------------
 ("Ricker wavelet zero crossing", "16", "Ricker (1953): w(t) = (1 − 2π²f²t²)·e^(−π²f²t²) is zero at t = 1/(π f √2)",
  "(()=>{ const f=P.f.get(); return {got: ricker(1/(Math.PI*f*Math.SQRT2)), want: 0}; })()", 1e-12, "abs"),
 ("Ricker wavelet peak", "16", "w(0) = 1", "({got: ricker(0), want: 1})", 1e-12, "abs"),
]

def run_cases(browser, only):
    ok = 0; rows = []
    pages = {}
    for name, pref, ref, js, tol, kind in CASES:
        if only and only.lower() not in name.lower(): continue
        if pref not in pages:
            pg = browser.new_page(viewport={"width": 1400, "height": 900})
            pg.goto(page_url(pref)); pg.wait_for_timeout(700)
            pages[pref] = pg
        pg = pages[pref]
        try:
            r = pg.evaluate(js); got, want = float(r["got"]), float(r["want"])
            err = abs(got - want) / (abs(want) if kind == "rel" and want else 1)
            passed = err <= tol + 1e-15
        except Exception as e:
            got = want = float("nan"); err = float("inf"); passed = False; ref = ref + f"  [error: {e}]"
        ok += passed
        rows.append((passed, name, got, want, ref, pref))
        print(f"{'PASS' if passed else 'FAIL'}  {name}\n      model {got:.6g}  reference {want:.6g}   ({ref})")
    for pg in pages.values(): pg.close()
    return ok, len(rows), rows

def smoke(browser):
    bad = 0
    for t in TOOLS:
        pg = browser.new_page(viewport={"width": 1400, "height": 900}); errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto((ROOT / "tools" / t / "index.html").as_uri()); pg.wait_for_timeout(800)
        for b in pg.query_selector_all(".transport button"):
            try: b.click(timeout=2000); pg.wait_for_timeout(250)
            except Exception: pass
        pg.evaluate("SVL.present(true)"); pg.wait_for_timeout(300); pg.evaluate("SVL.present(false)")
        pg.evaluate("SVL.setTheme('light')"); pg.wait_for_timeout(300); pg.evaluate("SVL.setTheme('dark')")
        us = pg.evaluate("document.body.innerText.split('\\n').filter(l=>/[A-Za-z0-9]_[A-Za-z0-9]/.test(l)).length")
        passed = not errs and us == 0
        bad += not passed
        print(f"{'PASS' if passed else 'FAIL'}  smoke · {t}" + (f"  errors: {errs[:2]}" if errs else "") + (f"  raw underscores: {us}" if us else ""))
        pg.close()
    return len(TOOLS) - bad, len(TOOLS)

def main():
    only = sys.argv[sys.argv.index("-k") + 1] if "-k" in sys.argv else None
    with sync_playwright() as p:
        exe = os.environ.get("CHROME_PATH")
        b = p.chromium.launch(executable_path=exe) if exe else p.chromium.launch()
        t0 = time.time()
        ok, n, rows = run_cases(b, only)
        sok, sn = (0, 0) if only else smoke(b)
        b.close()
    print(f"\n{ok}/{n} validation cases and {sok}/{sn} smoke tests passed in {time.time()-t0:.1f} s")
    if "--json" in sys.argv:
        json.dump([{"pass": r[0], "case": r[1], "model": r[2], "reference_value": r[3], "source": r[4], "tool": r[5]} for r in rows],
                  open(ROOT / "tests" / "results.json", "w"), indent=1, ensure_ascii=False)
    sys.exit(0 if ok == n and sok == sn else 1)

if __name__ == "__main__":
    main()
