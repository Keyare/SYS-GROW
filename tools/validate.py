import json
from pathlib import Path

REQUIRED = {'id','status','hypothesis','baseline','method','metric','stopping_rule','sources','results','limitations','reproduction','review'}

def validate(record):
    if not isinstance(record, dict):
        raise ValueError('Record must be an object')
    missing = REQUIRED - record.keys()
    if missing:
        raise ValueError(f'Missing fields: {sorted(missing)}')
    if record['status'] not in {'proposed','running','completed','abandoned'}:
        raise ValueError('Invalid status')
    for key in REQUIRED - {'sources'}:
        if not isinstance(record[key], str) or not record[key].strip():
            raise ValueError(f'Empty or invalid field: {key}')
    if not isinstance(record['sources'], list) or not all(isinstance(s, str) and s.strip() for s in record['sources']):
        raise ValueError('Sources must be a list of nonempty strings')
    if record['status'] == 'completed' and not record['sources']:
        raise ValueError('Completed experiment requires sources or evidence paths')

if __name__ == '__main__':
    for path in sorted(Path('experiments').glob('*.json')):
        validate(json.loads(path.read_text(encoding='utf-8')))
        print(f'Valid: {path}')
