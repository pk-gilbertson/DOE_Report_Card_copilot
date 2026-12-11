from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
obs=json.loads((root/'data/observations.json').read_text())
errors=[]
for i,o in enumerate(obs):
    if o.get('value') is None: errors.append(f'row {i}: missing value')
    if o.get('measureId') in {'ela','math','science','attendance','grad','completion','ccr'} and not 0 <= o['value'] <= 100:
        errors.append(f'row {i}: percent range')
    if o.get('numerator') is not None and o.get('denominator') is not None and o['numerator'] > o['denominator']:
        errors.append(f'row {i}: numerator exceeds denominator')
print('PASS' if not errors else '\n'.join(errors))
