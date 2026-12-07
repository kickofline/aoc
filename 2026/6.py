with open('input', 'r') as f:
    input = f.read()

# input = '''7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3'''


lines = input.splitlines()


from collections import defaultdict


graph = defaultdict(set)

for line in lines:
    node,connections = line.split("-")
    neighbors = connections.split(",")
    graph[node].update(neighbors)
    for neighbor in neighbors:
        graph[neighbor].add(node)


graphCopy = {node: set(neighbors) for node, neighbors in graph.items()}

while len(graph) > 1:
    outerRing = [node for node in graph if len(graph[node]) != 4]
    for node in outerRing:
        if node in graph and len(graph[node]) != 4:
            neighbors = graph.pop(node)
            for neighbor in neighbors:
                graph[neighbor].discard(node)
                
print(list(graph)[0])

graph = graphCopy

from collections import deque

def bfs_distance(start, target):
    if start == target:
        return 0
    
    visited = {start}
    queue = deque([(start, 0)]) 
    
    while queue:
        current_node, distance = queue.popleft()
        
        for neighbor in graph.get(current_node, []):
            if neighbor == target:
                return distance + 1
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, distance + 1))
                
    return -1  # Return -1 if no path exists

target = "2026"
oneDist = bfs_distance("1",target)
twoDist = bfs_distance("2",target)
threeDist = bfs_distance("3",target)

def getManhattenPoints(point,distance):
    points = set()
    cx,cy = point
    for dx in range(-distance,distance+1):
        dy = distance - abs(dx)
        points.add((cx+dx,cy+dy))
        points.add((cx+dx,cy-dy))
    return points

# does not work and gave me four points. I ended up trying all 4
print(getManhattenPoints((47,30),oneDist) &
      getManhattenPoints((29,59),twoDist) &
      getManhattenPoints((56,35),threeDist))