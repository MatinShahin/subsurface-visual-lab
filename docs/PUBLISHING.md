# Publishing checklist

**Fastest way (Windows):** double-click `Publish-to-GitHub.bat` in the project folder. It commits the project, creates the public repository `MatinShahin/subsurface-visual-lab` (or opens the GitHub page to create it if GitHub CLI is not installed), pushes, turns on the live site and makes release v1.1.0. The steps below do the same by hand and add the DOI and profile polish; they take about 15 minutes, once.

## 1. Create the repository
1. On GitHub, create a **public** repository named `subsurface-visual-lab` (no README, licence or .gitignore: they are already here).
2. `site.json` already points every link to `MatinShahin`. If you ever move the repository, change `github_owner` there and run
   `python scripts/make_docs.py && python scripts/build_standalone.py`.
3. Push:
   ```bash
   git init && git add . && git commit -m "Subsurface Visual Lab v1.1.0"
   git branch -M main
   git remote add origin https://github.com/MatinShahin/subsurface-visual-lab.git
   git push -u origin main
   ```

## 2. Turn on the live site
**Settings → Pages → Build and deployment → Source: GitHub Actions.** The `Publish to GitHub Pages` workflow deploys on every push. The hub is then at `https://MatinShahin.github.io/subsurface-visual-lab/` and each simulator has its own address, for example `…/tools/10-hydraulic-fracturing/`.

## 3. Check the validation badge
The `Validate models` workflow runs `tests/validate.py` on every push and pull request. The badge in the README turns green when all cases pass.

## 4. Make a release
```bash
git tag v1.1.0 && git push origin v1.1.0
```
The `Release` workflow attaches the 16 single-file simulators, the all-in-one file and a source zip to the release page.

## 5. Get a DOI (so researchers can cite it)
1. Sign in to [zenodo.org](https://zenodo.org) with GitHub and switch the repository on under **GitHub → Repositories**.
2. Publish a new release (step 4). Zenodo archives it and issues a DOI, using `CITATION.cff` for the metadata.
3. Add the DOI badge Zenodo gives you to the top of `README.md`, and the DOI to `CITATION.cff`.

## 6. Repository settings that look professional
- **About** (top right of the repo page): description *"Open-source visual simulators for oil & gas, CO₂ storage, hydrogen and geothermal: 16 browser-based tools, validated, zero install"*, website = the Pages address, topics: `petroleum-engineering`, `hydraulic-fracturing`, `ccs`, `hydrogen-storage`, `geothermal`, `seismic`, `well-logging`, `simulation`, `visualization`, `education`.
- **Social preview** (Settings → General): upload `docs/media/social-preview.png`.
- Pin the repository on your GitHub profile.

## 7. Sharing on LinkedIn
- Post the intro video natively (upload the MP4, do not link to YouTube) and put the repository link in the first comment.
- Follow with one post per simulator over the following weeks, each with its GIF from `docs/media/` and its own Pages address.
