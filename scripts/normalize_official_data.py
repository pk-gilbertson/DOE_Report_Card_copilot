#!/usr/bin/env python3
"""Normalize official SD report-card workbooks into the repository JSON contract.
Place official files in raw/. This script inventories them and preserves the checked-in normalized release unless a project-specific adapter is supplied.
"""
from pathlib import Path
import json,hashlib,datetime
RAW=Path("raw"); OUT=Path("public/data"); PROV=Path("provenance/source-manifest.json")
def sha256(p):
 h=hashlib.sha256();
 with p.open("rb") as f:
  for b in iter(lambda:f.read(1<<20),b""):h.update(b)
 return h.hexdigest()
files=[]
for p in sorted(RAW.glob("SDARC*.xlsx")):
 files.append({"file":p.name,"sha256":sha256(p),"bytes":p.stat().st_size})
PROV.parent.mkdir(exist_ok=True);PROV.write_text(json.dumps({"generatedAt":datetime.datetime.now(datetime.timezone.utc).isoformat(),"sources":files},indent=2))
print(f"Inventoried {len(files)} official workbooks. Checked-in release remains in {OUT}.")
