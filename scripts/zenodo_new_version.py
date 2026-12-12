#!/usr/bin/env python3
"""Create a new version of Zenodo concept ZENODO_CONCEPT from the checked-out repo zip.
Env: ZENODO_TOKEN, ZENODO_CONCEPT, TAG, DRY_RUN (true=upload+cleanup, skip publish)."""
import datetime, json, os, re, sys, time, urllib.error, urllib.request

API = "https://zenodo.org/api/"
TOKEN = os.environ["ZENODO_TOKEN"]
CONCEPT = os.environ["ZENODO_CONCEPT"]
TAG = os.environ.get("TAG", "").lstrip("v") or datetime.date.today().strftime("%Y.%m%d")
DRY = os.environ.get("DRY_RUN", "false").lower() == "true"

def req(method, url, body=None, raw=None, ctype="application/json", timeout=180):
    data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
    r = urllib.request.Request(url, data=data, headers={"Authorization": "Bearer " + TOKEN,
        "Content-Type": ctype}, method=method)
    for attempt in range(6):
        try:
            with urllib.request.urlopen(r, timeout=timeout) as resp:
                b = resp.read()
                return resp.status, (json.loads(b) if b and not raw else {})
        except urllib.error.HTTPError as e:
            body_txt = e.read().decode("utf-8", "replace")[:400]
            if e.code in (409, 429, 500, 502, 503, 504) and attempt < 5:
                time.sleep(5 * (attempt + 1)); continue
            return e.code, {"_error": e.code, "_body": body_txt}
        except Exception as exc:
            time.sleep(5 * (attempt + 1)); last = str(exc)
    return None, {"_error": last}

import urllib.parse
q = urllib.parse.quote('conceptrecid:"%s"' % CONCEPT)
st, hits = req("GET", f"{API}records?q={q}&sort=newest&size=1")
if st != 200 or not hits.get("hits", {}).get("hits"):
    print("latest lookup failed", st, json.dumps(hits)[:300]); sys.exit(1)
latest_id = str(hits["hits"]["hits"][0]["id"])
print("latest record:", latest_id)

st, nv = req("POST", f"{API}records/{latest_id}/versions")
if st != 201:
    # an open version draft blocks creation; discard it and retry once
    st2, dr = req("GET", f"{API}records/{latest_id}/draft")
    if st2 == 200 and dr.get("id"):
        print("existing draft", dr["id"], "blocks a new version; deleting it")
        req("DELETE", f"{API}records/{dr['id']}/draft")
        st, nv = req("POST", f"{API}records/{latest_id}/versions")
    if st != 201:
        print("new-version failed", st, json.dumps(nv)[:300]); sys.exit(1)
draft_id = nv["id"]
print("new version draft:", draft_id)

# The draft response's metadata is a LOSSY serialization (drops resource_type, creators,
# relation_type ids) and PUT silently drops invalid subfields while returning 200. Rebuild the full
# metadata from the latest PUBLISHED record and normalize to the CURRENT input schema (2026-12-12
# platform update): person_or_org requires type + structured family_name/given_names ("name" string
# fails publish validation); publisher is required for DOI registration.
st, latest = req("GET", f"{API}records/{latest_id}")
if st != 200:
    print("latest metadata fetch failed", st); sys.exit(1)
pm = latest.get("metadata", {})
def split_name(n):
    if ", " in n:
        fam, giv = n.split(", ", 1); return fam, giv
    parts = n.rsplit(" ", 1); return parts if len(parts) == 2 else (n, "")
creators = []
for c in pm.get("creators", []):
    po = c.get("person_or_org", {}) or {}
    nm = po.get("name") or c.get("name", "")
    fam, giv = split_name(nm)
    # dual-key is REQUIRED: structured-only input passes publish validation but names get stripped
    # at publish (2026-12-12 platform behavior); name+family+given survives.
    po2 = {"name": nm, "family_name": fam, "given_names": giv, "type": "personal"}
    if po.get("orcid") or c.get("orcid"):
        po2["orcid"] = po.get("orcid") or c.get("orcid")
    item = {"person_or_org": po2}
    affs = c.get("affiliations") or ([{"name": c["affiliation"]}] if c.get("affiliation") else [])
    if affs:
        item["affiliations"] = affs
    creators.append(item)
rel = pm.get("related_identifiers", [])
if rel and "relation_type" not in rel[0] and "relation" in rel[0]:
    rel = [dict(identifier=r["identifier"], scheme=r.get("scheme"),
                relation_type={"id": (r.get("relation") or r.get("relation_type", {}).get("id", "references")).lower()})
           for r in rel]
meta = {
    "title": re.sub(r"\s*\((v[^)]*)\)\s*$", "", pm.get("title", "")) + f" (v{TAG})",
    "publication_date": datetime.date.today().isoformat(),
    "dates": [{"date": datetime.date.today().isoformat(), "type": {"id": "issued"}}],
    "version": TAG,
    "resource_type": {"id": (pm.get("resource_type") or {}).get("id", "publication-book")},
    "publisher": pm.get("publisher", "National Food Safety Innovation Center (China) · International Division"),
    "creators": creators,
    "related_identifiers": rel,
    "description": pm.get("description", ""),
    "access_right": pm.get("access_right", "open"),
    "license": pm.get("license", {"id": "cc-by-4.0"}),
    "language": pm.get("language", "eng"),
}
st, _ = req("PUT", f"{API}records/{draft_id}/draft", body={"metadata": meta})
print("metadata PUT:", st)

st, files = req("GET", f"{API}records/{draft_id}/draft/files")
for entry in files.get("entries", []) or []:
    req("DELETE", entry["links"]["self"])
    print("removed inherited file:", entry["key"])

fn = "tcm_research_handbook.zip"
st, reg = req("POST", f"{API}records/{draft_id}/draft/files", body=[{"key": fn}])
# authoritative links live on the listing endpoint (registration response omits some)
st, files = req("GET", f"{API}records/{draft_id}/draft/files")
entry = next(e for e in files.get("entries", []) if e.get("key") == fn)
with open("tcm_research_handbook.zip", "rb") as fh:
    content = fh.read()
st, _ = req("PUT", entry["links"]["content"], raw=content, ctype="application/octet-stream")
st, _ = req("POST", entry["links"]["commit"])
print("zip uploaded+committed:", st)

if DRY:
    req("DELETE", f"{API}records/{draft_id}/draft")
    print("DRY RUN OK: draft exercised then deleted; publish skipped")
    sys.exit(0)

st, pub = req("POST", f"{API}records/{draft_id}/draft/actions/publish")
print("publish:", st)
if st not in (201, 202):
    print(json.dumps(pub)[:400]); sys.exit(1)
print("PUBLISHED version DOI:", pub.get("doi"), "| concept:", pub.get("conceptrecid"))
