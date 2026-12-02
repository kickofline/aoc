with open('input', 'r') as f:
    input = f.read()

waypoints = 'roygbv'

def walk(inp):
    current = 0
    total = 0
    for letter in inp:
        target = waypoints.find(letter)
        total += (((target - current)-1) % 6) + 1
        current = total % 6
    return(total)

print(walk(input))
print(walk(sorted(input, key= lambda l:'rvbgyo'.find(l))))
