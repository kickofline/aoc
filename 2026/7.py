with open('input', 'r') as f:
    input = f.read()


import numpy as np
import re

pointNames = sorted(list(set(re.findall(r"\b[A-Z]+\b", input))))

pointIndices = {point: i for i, point in enumerate(pointNames)}

M = np.zeros((len(input.splitlines()),len(pointNames)))

B = np.zeros((len(input.splitlines()), 2))

for i,line in enumerate(input.splitlines()):
    if "is at" in line: # A is at 5,7
        aName = line.split()[0]
        x,y = (tuple([int(x) for x in line.split()[3].split(",")]))
        M[i][pointIndices[aName]] = 1
        B[i][0], B[i][1] = x,y
    elif "between" in line: # B is between A and C
        aName,cName = tuple(line.split("between ")[1].split(" and "))
        bName = line.split()[0]
        M[i][pointIndices[aName]] = -1
        M[i][pointIndices[bName]] = 2
        M[i][pointIndices[cName]] = -1
    elif "from" in line: # A is -2,+8 from B
        xOffset,yOffset = tuple([int(x) for x in line.split()[2].split(",")])
        bName = line.split()[-1]
        aName = line.split()[0]
        M[i][pointIndices[aName]] = 1
        M[i][pointIndices[bName]] = -1
        B[i][0], B[i][1] = xOffset,yOffset


solution = np.linalg.lstsq(M, B, rcond=None)[0]

rounded = np.rint(solution).astype(int)
coords = {name: tuple(row) for name, row in zip(pointNames, rounded.tolist())}

print("SHOVEL:", coords["SHOVEL"])
print("X:", coords["X"])
