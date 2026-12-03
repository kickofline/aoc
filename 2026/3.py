with open('input', 'r') as f:
    input = f.read()

from collections import defaultdict

grid = defaultdict(lambda: '.')
for y, line in enumerate(input.splitlines()):
    for x, char in enumerate(line):
        grid[(x, y)] = char

maxX, maxY = list(grid)[-1]

squares = 0
rotatedSquares = 0
for x,y in list(grid):
    for squareSize in range(1, min(maxX - x, maxY - y) + 1):
        for rotationFactor in range(squareSize):
            if (
                grid[x+rotationFactor, y] == "#" and
                grid[(x+squareSize, y+rotationFactor)] == "#" and
                grid[(x+squareSize-rotationFactor, y+squareSize)] == "#" and
                grid[(x, y+squareSize-rotationFactor)] == "#"):
                    if rotationFactor == 0:
                         squares += 1
                    rotatedSquares += 1
                    
print(squares)
print(rotatedSquares)
