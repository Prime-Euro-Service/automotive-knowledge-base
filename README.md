<div align="center">
  <a href="https://primeeuroservice.com/">
    <img src="https://avatars.githubusercontent.com/u/373639995?s=200&v=4" alt="Prime Euro Service — Auto Repair and Collision" width="200">
  </a>
</div>

# Prime Euro Service: European Car Repair and Collision Guide

European car repair, plus accident, insurance and collision help for all makes in Los Angeles. Independent educational articles published by **Prime Euro Service LLC**, a collision and mechanical repair shop in Hawthorne, California.

**Website:** [primeeuroservice.com](https://primeeuroservice.com/) · **Phone:** (323) 553-5999

**Address:** 12911 Cerise Ave, Hawthorne, CA 90250 · **California BAR registration:** ARD 318912

**Service area:** Hawthorne and Greater Los Angeles, California

## After a car accident: start here

- [What to do after a car accident in Los Angeles](articles/collision/after-a-collision.md)
- [How to open a car insurance claim in California](articles/collision/insurance-claims-california.md)
- [Why get a body shop estimate after an accident](articles/collision/why-get-a-body-shop-estimate.md)
- [How collision repair works, step by step](articles/collision/how-collision-repair-works.md)

## Published technical articles

Technical review confirmed by the company in December 2026. These original articles provide general educational information and link to relevant public sources; they are not vehicle-specific OEM repair instructions.

- [Why a collision repair may require diagnostic scans before and after the repair](articles/collision/pre-post-repair-scan.md)
- [Tesla Model Y front bumper damage: why the build matters](articles/tesla/model-y-front-bumper.md)
- [Mercedes-Benz collision diagnostics: questions to ask before authorizing repairs](articles/mercedes-benz/post-collision-diagnostics.md)
- [Porsche after an accident: what a diagnostic report can and cannot tell you](articles/porsche/collision-repair-scan.md)
- [BMW front-end collision estimates: what may be missing from the initial quote](articles/bmw/front-impact-estimate.md)
- [Audi windshield replacement: when to ask about camera verification](articles/audi/windshield-camera-question.md)
- [Repair or replace a damaged body panel? How to evaluate a proposal](articles/collision/repair-versus-replace.md)
- [Why a paint estimate may include neighboring panels](articles/collision/paint-match.md)
- [Diagnostic scan vs. ADAS calibration: what is the difference?](articles/diagnostics/scanning-versus-calibration.md)
- [Recall vs. technical service bulletin: where drivers can check](articles/nhtsa/recall-vs-tsb.md)
- [Tesla Model Y structural damage: why a general body repair estimate is not enough](articles/tesla/model-y-structural-damage.md)
- [Why an automotive collision estimate may change after inspection](articles/collision/estimate-supplement.md)

## Driver symptom and repair-rights guides


### Mechanical diagnosis

- [Check engine light: flashing vs. steady](articles/problems/check-engine-light.md)
- [Overheating and coolant loss](articles/problems/overheating-and-coolant-loss.md)
- [Oil leaks and oil consumption](articles/problems/oil-leaks-and-oil-consumption.md)
- [Air suspension sagging](articles/problems/air-suspension-sagging.md)
- [Battery drain and no-start](articles/problems/battery-drain-and-no-start.md)
- [Brake noise and vibration](articles/problems/brake-noise-and-vibration.md)

### Collision and California consumer information

- [Hidden damage behind a bumper](articles/collision/hidden-damage.md)

### California repair estimates

- [Repair estimates and your rights in California](articles/rights/repair-estimates-california.md)

### Vehicle brand guides

- [BMW: common problems and what to check](articles/brands/bmw.md)
- [Mercedes-Benz: common problems and what to check](articles/brands/mercedes-benz.md)
- [Audi and Volkswagen: common problems and what to check](articles/brands/audi-volkswagen.md)
- [Porsche: common problems and what to check](articles/brands/porsche.md)
- [Land Rover and Range Rover: common problems and what to check](articles/brands/land-rover.md)
- [Tesla: common alerts and collision repair](articles/brands/tesla.md)

For ADAS scanning and calibration, see the published [diagnostic scan vs. ADAS calibration guide](articles/diagnostics/scanning-versus-calibration.md) and [pre- and post-repair scans](articles/collision/pre-post-repair-scan.md).

## Resources

- [Business profile](BUSINESS_PROFILE.md)
- [Article metadata](data/articles.json)
- [Public source references](data/sources.json)
- [Source and publication policy](docs/source-policy.md)
- [NHTSA recall lookup utility](tools/nhtsa_recalls.py) — optional public recall index lookup (no VIN or customer information).

Python 3.10+; no dependencies or API key required.

```bash
python tools/validate.py
python -m unittest discover -s tests -v
python tools/nhtsa_recalls.py --make BMW --model X5 --year 2022
```

The NHTSA command requires network access. Its output is not a VIN-specific recall determination. Safety-critical repair decisions require qualified professionals and current, vehicle-specific OEM procedures. Manufacturer names are used for identification only; no affiliation, endorsement, or OEM certification is implied. No proprietary repair manuals or screenshots are bundled. No open-source or commercial reuse license has been granted.
