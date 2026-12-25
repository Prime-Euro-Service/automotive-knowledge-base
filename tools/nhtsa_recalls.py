"""Read public recall campaign identifiers; avoid VINs and customer details."""
import argparse
import json
from datetime import datetime, timezone
from urllib.parse import urlencode
from urllib.request import urlopen, Request

BASE = "https://api.nhtsa.gov/recalls/recallsByVehicle"

def fetch(make, model, year, opener=urlopen):
    if not (1886 <= year <= 2100) or not make.strip() or not model.strip():
        raise ValueError("Provide a valid make, model and model year")
    url = BASE + "?" + urlencode({"make": make, "model": model, "modelYear": year})
    with opener(Request(url, headers={"Accept": "application/json", "User-Agent": "PrimeEuroReferenceIndex/0.1"}), timeout=25) as response:
        data = json.load(response)
    results = data.get("results")
    if not isinstance(results, list):
        raise ValueError("Unexpected NHTSA response; no index produced")
    items = []
    for record in results:
        items.append({key: record.get(key) for key in ("NHTSACampaignNumber", "Component", "ReportReceivedDate")})
    return {"make": make, "model": model, "year": year, "source_url": url,
            "retrieved_at": datetime.now(timezone.utc).isoformat(),
            "notice": "General model-year recall index; use official VIN lookup for specific vehicles.",
            "campaigns": items}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--make", required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--year", required=True, type=int)
    a = parser.parse_args()
    try:
        print(json.dumps(fetch(a.make, a.model, a.year), indent=2))
    except (OSError, ValueError, TypeError, json.JSONDecodeError) as e:
        parser.exit(1, f"NHTSA query failed: {e}\n")

if __name__ == "__main__":
    main()
