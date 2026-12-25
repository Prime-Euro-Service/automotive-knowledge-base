<div align="center">
  <a href="https://primeeuroservice.com/">
    <img src="assets/prime-euro-service-logo.webp" alt="Prime Euro Service — Auto Repair and Collision" width="460">
  </a>
</div>

# Prime Euro Automotive Knowledge Base

A proposed technical knowledge project by Prime Euro Service LLC for educational content, public recall lookup and repair-document references. **This repository package is not yet published; all 12 articles are drafts for professional review.** It does not claim that a service location is open or that Prime Euro Service has any OEM certification.

- `BUSINESS_PROFILE.md` and `data/business-profile.json` — company-supplied contact information, kept in draft until operational status is confirmed.
- `drafts/` — 12 independent educational drafts in English (BMW, Mercedes-Benz, Audi, Porsche, Tesla, collision and diagnostics).
- `docs/editorial-calendar.csv` — 30-topic publication plan (12 draft, 18 planned).
- `data/sources.json` — verified public reference URLs and usage notes.
- `data/articles.json` — article metadata and editorial status.
- `tools/nhtsa_recalls.py` — optional NHTSA recall index lookup, no VIN or customer info.
- `tools/validate.py` — validate article status, source links, and export eligibility.
- `docs/source-policy.md` and `docs/geo-launch.md` — review and publication checklist.

## Run locally

Python 3.10+; no dependencies or API key required.

```bash
python tools/validate.py
python -m unittest discover -s tests -v
python tools/nhtsa_recalls.py --make BMW --model X5 --year 2022
```

The NHTSA command requires network access and writes a small JSON index to standard output. It includes identifiers and components only, not manufacturer PDF contents, raw complaints, or personal data. The index is not a VIN-specific recall determination.

## Publication workflow

1. Create a private repository for the drafts under the company's GitHub organization.
2. Qualified reviewer verifies current sources, repairs and permissions; update the review metadata only after actual approval.
3. Export reviewed content to the main website; publish approved reference/code files publicly if the owner wishes. Do not make unreviewed safety-adjacent content public.
4. Confirm corporate site, licensing, business hours and contacts before adding conversion CTAs.

No proprietary documents or screenshots are bundled. The owner should choose a license for original code and articles before releasing them publicly; no third-party material is relicensed by this project.
