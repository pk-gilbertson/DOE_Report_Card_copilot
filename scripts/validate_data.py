#!/usr/bin/env python3
from pathlib import Path
import json,sys,datetime
base=Path("public/data"); schools=json.loads((base/"schools.json").read_text()); state=json.loads((base/"state.json").read_text())
items=schools if isinstance(schools,list) else schools.get("schools",[])
errs=[]; ids=set()
for i,s in enumerate(items):
 for k in ("id","name","district","years"):
  if k not in s: errs.append(f"school[{i}] missing {k}")
 if s.get("id") in ids: errs.append(f"duplicate school id {s.get('id')}")
 ids.add(s.get("id"))
report={"validatedAt":datetime.datetime.now(datetime.timezone.utc).isoformat(),"schoolCount":len(items),"stateKeys":sorted(state.keys()) if isinstance(state,dict) else [],"errors":errs,"status":"PASS" if not errs else "FAIL"}
Path("validation/validation-report.json").write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2));sys.exit(0 if not errs else 1)
