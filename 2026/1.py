with open('input', 'r') as f:
    input = f.read()

lines = input.splitlines()

from collections import defaultdict
ids_map = defaultdict(int)
for id in lines:
    ids_map[int(id)] += 1

d = sorted(ids_map.items(), key=lambda item: item[1])

print(d)
print(d[-1][0]*d[-2][0]*d[-3][0])
print(d[0][0]*d[1][0]*d[2][0])