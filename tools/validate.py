from pathlib import Path
import json
from urllib.parse import urlparse

ROOT=Path(__file__).resolve().parents[1]
def validate():
    articles=json.loads((ROOT/"data/articles.json").read_text())
    sources=json.loads((ROOT/"data/sources.json").read_text())
    assert len({a["slug"] for a in articles})==len(articles)
    ids={s["id"] for s in sources}
    assert len(ids)==len(sources)
    for s in sources:
        assert urlparse(s["url"]).scheme=="https" and urlparse(s["url"]).netloc
    approved=[]
    for a in articles:
        path=(ROOT/a["path"]).resolve()
        assert path.is_relative_to(ROOT)
        assert path.is_file()
        assert a["status"] in ("draft","approved")
        assert set(a["source_ids"])<=ids and a["source_ids"]
        text=path.read_text()
        assert text.startswith("# "+a["title"])
        if a["status"]=="approved":
            assert a["reviewer"] and a["reviewed_on"]
            assert "pending technical review" not in text
            approved.append(a["path"])
        else:
            assert "pending technical review" in text
    return len(articles),len(sources),approved
if __name__=="__main__":
    n,s,a=validate()
    print(f"Validated {n} article records and {s} source records. {len(a)} approved; no drafts publishable.")
