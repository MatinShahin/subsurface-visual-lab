# Changelog

All notable changes to Subsurface Visual Lab. The format follows [Keep a Changelog](https://keepachangelog.com/) and the project uses [semantic versioning](https://semver.org/).

## [1.1.0] · 2026-12-05

### Added
- 16 simulators across stimulation, artificial lift, drilling, logging, seismic, reservoir engineering, CO₂ storage, hydrogen storage and geothermal energy.
- Light theme next to the default dark theme (☀ / ☾ in the header, or `?theme=light`); the choice is remembered.
- Full-screen live dashboard on every simulator: the animation and every plot fit one screen and update together.
- Single-file builds: one self-contained HTML per simulator plus an all-in-one file with the hub.
- Validation suite (`tests/validate.py`) comparing the models with published references and closed-form solutions, run on every push by GitHub Actions.
- GitHub Pages and release workflows, citation metadata (`CITATION.cff`, `.zenodo.json`).

### Changed
- Inputs sit in a left control panel that fits the screen; play controls sit above each animation.
- Result columns balance automatically so no empty areas appear beside shorter content.
