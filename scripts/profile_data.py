from pathlib import Path
import json, openpyxl
root=Path(__file__).resolve().parents[1]; out=[]
for p in (root/'source-data').rglob('*.xlsx'):
 wb=openpyxl.load_workbook(p,read_only=True,data_only=True)
 for ws in wb.worksheets: out.append({'file':p.name,'sheet':ws.title,'rows':ws.max_row,'columns':ws.max_column})
(root/'data/source-profile.json').write_text(json.dumps(out,indent=2));print(f'Profiled {len(out)} sheets')
