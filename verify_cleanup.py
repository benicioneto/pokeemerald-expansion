import json

with open('data/layouts/layouts.json') as f:
    data = json.load(f)

print('Valid JSON: YES')
print(f'Total layouts: {len(data["layouts"])}')

ids = [l['id'] for l in data['layouts']]
print(f'Unique IDs: {len(set(ids))}')

if len(ids) == len(set(ids)):
    print('All IDs are unique: YES')
else:
    print('Duplicates still exist: YES')
    from collections import Counter
    counts = Counter(ids)
    dups = [id for id, count in counts.items() if count > 1]
    for dup_id in dups[:5]:
        print(f'  - {dup_id}')

without_version = sum(1 for l in data['layouts'] if 'layout_version' not in l)
print(f'Layouts without layout_version: {without_version}')
