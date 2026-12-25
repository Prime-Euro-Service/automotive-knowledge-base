<div align="center">
  <a href="https://primeeuroservice.com/">
    <img src="https://avatars.githubusercontent.com/u/373639995?s=200&v=4" alt="Prime Euro Service — Auto Repair and Collision" width="200">
  </a>
</div>

# Prime Euro Service — Automotive Knowledge Base

Independent educational articles on European automotive repair, collision damage assessment, mechanical and electronic diagnostics, and public vehicle safety information, published by **Prime Euro Service LLC** in the Greater Los Angeles area.

**Website:** [primeeuroservice.com](https://primeeuroservice.com/) · **Phone:** (323) 553-5999

**Planned service location:** 12911 Cerise Ave, Hawthorne, CA 90250. Please contact the company to confirm opening status and service availability.

## Published technical articles

Technical review confirmed by the company on December 25, 2026. These original articles provide general educational information and link to relevant public sources; they are not vehicle-specific OEM repair instructions.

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
