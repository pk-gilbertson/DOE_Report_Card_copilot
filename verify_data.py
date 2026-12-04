import json, sys
from pathlib import Path
root=Path(__file__).parent
def load(name):
 p=root/'data'/name
 if not p.exists(): raise SystemExit(f'Missing {p}. Keep the existing repository data folder.')
 return json.loads(p.read_text())
state=load('state.json'); schools=load('schools.json')
assert isinstance(state.get('groups',{}).get('performance'),list)
assert isinstance(schools.get('schools'),list) and schools['schools']
for row in state['groups']['performance']:
 if row.get('value') is not None: assert 0 <= row['value'] <= 100
for school in schools['schools']:
 assert school.get('id') and school.get('name') and isinstance(school.get('years'),dict)
 for year,metrics in school['years'].items():
  for key in ('ela','math','science','attendance','graduation'):
   value=metrics.get(key)
   if value is not None: assert 0 <= value <= 100,(school['name'],year,key,value)
print(f"Validated {len(schools['schools']):,} school records and {len(state['groups']['performance']):,} statewide performance rows.")
