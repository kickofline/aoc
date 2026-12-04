with open('input', 'r') as f:
    input = f.read()

def solveBarcode(barcode):
    for patternLen in range(1, len(barcode)+1):
        patternTable = [None for x in range(patternLen)]
        for i,patternDigit in enumerate(barcode):
            slot = i % patternLen
            if patternDigit == "?": continue
            if patternTable[slot] and patternTable[slot] != patternDigit: break
            patternTable[slot] = patternDigit
        else:
            return patternLen
    return len(barcode)
        
print(sum([solveBarcode(b) for b in input.splitlines()]))
print(solveBarcode("".join(input.split())))