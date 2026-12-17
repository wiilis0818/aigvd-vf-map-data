"""Offline verification of the 9 December workbook export. Python 3.11."""
import csv
import json
from collections import Counter
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

root = Path(__file__).resolve().parent
with (root / "works.csv").open(encoding="utf-8", newline="") as stream:
    rows = list(csv.DictReader(stream))
ids = {row["openalex_id"] for row in rows}
counts = Counter(tag for row in rows for tag in row["modules"].split("|"))
if len(ids) != 405 or len(rows) != len(ids) or counts != dict(A=144, B=8, C=52, D=294, E=123):
    raise ValueError("Unexpected IDs or module totals")

requests = json.loads((root / "requests.json").read_text(encoding="utf-8"))
first = None
for page in range(1, 6):
    url = urlsplit(requests[f"oa{page}"])
    params = parse_qs(url.query)
    if url.netloc != "api.openalex.org" or params.pop("page") != [str(page)]:
        raise ValueError("Unexpected endpoint or page")
    if first is None:
        first = params
    if params != first or params["per_page"] != ["100"]:
        raise ValueError("Paging parameters changed")
    blocks = params["search.title_and_abstract"][0].split(" AND ")
    if [len(b.split(" OR ")) for b in blocks] != [38, 8, 19, 15]:
        raise ValueError("Unexpected term counts")
    if len(params["search.title"][0].split(" OR ")) != 11:
        raise ValueError("Title gate changed")
print("PASS", len(ids), "unique Work IDs", dict(counts), "5 page requests")
