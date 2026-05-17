import json
with open('data/layouts/layouts.json') as f:
    data = json.load(f)

from collections import defaultdict
id_map = defaultdict(list)
for i, layout in enumerate(data['layouts']):
    id_map[layout['id']].append((i, layout))

duplicates = {k: v for k, v in id_map.items() if len(v) > 1}
if duplicates:
    for id_name, items in sorted(duplicates.items()):
        print(f'Duplicate: {id_name} ({len(items)} times)')
        for idx, item in items:
            has_version = 'layout_version' in item
            version = item.get('layout_version', 'N/A')
            print(f'  [{idx}] layout_version: {version}')
else:
    print('No duplicates found')
