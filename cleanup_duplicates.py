import json
from collections import defaultdict

# Read the file
with open('data/layouts/layouts.json', 'r') as f:
    data = json.load(f)

# Group layouts by ID
id_groups = defaultdict(list)
for i, layout in enumerate(data['layouts']):
    id_groups[layout['id']].append((i, layout))

# For each ID, keep only the one with layout_version
new_layouts = []
removed_count = 0

for layout_id, entries in id_groups.items():
    if len(entries) == 1:
        # No duplicate, keep it
        new_layouts.append(entries[0][1])
    else:
        # Duplicate found - keep only the one WITH layout_version
        with_version = [e for e in entries if 'layout_version' in e[1]]
        without_version = [e for e in entries if 'layout_version' not in e[1]]
        
        if with_version:
            # Keep the one with layout_version
            new_layouts.append(with_version[0][1])
            removed_count += len(without_version)
        else:
            # All have no version (or mixed), keep first
            new_layouts.append(entries[0][1])
            removed_count += len(entries) - 1

data['layouts'] = new_layouts

# Write back
with open('data/layouts/layouts.json', 'w') as f:
    json.dump(data, f, indent=2)

print(f"Done! Removed {removed_count} duplicate entries without layout_version")
print(f"Final count: {len(new_layouts)} layouts")
