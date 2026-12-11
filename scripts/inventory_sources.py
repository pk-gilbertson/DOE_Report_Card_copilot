from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]; src=root/'source-data'; out=[]
for p in src.rglob('*'):
 if p.is_file() and p.name!='README.md': out.append({'file':p.name,'relativePath':str(p.relative_to(src)),'type':p.suffix.lower(),'sizeBytes':p.stat().st_size})
(root/'data/source-inventory-local.json').write_text(json.dumps(out,indent=2));print(f'Inventoried {len(out)} files')
