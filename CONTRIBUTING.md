# Contributing to Subsurface Visual Lab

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
