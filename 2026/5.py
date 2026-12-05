with open('input', 'r') as f:
    input = f.read()

buttons = [x[1:-1] for x in input.split()]

from itertools import product

def evalButton(display, button):
    if len(button) == 1: # [9] 
        display = display * 10 + int(button)
    elif button[0] == "*":
        display = display * int(button[1:])
    elif button[0] == "/":
        display = display // int(button[1:])
    elif button == "oct":
        display = int(oct(display)[2:])
    elif button == "bksp":
        display = display // 10
    else: # 1->9
        display = int(str(display).replace(button[0],button[-1]))
    return display


s = set()
for n in range(4):
    for buttonSequence in product(buttons, repeat=n):
        display = 0
        for button in buttonSequence:
            display = evalButton(display, button)
        s.add(int(display))

print(sum(s))

visited = set()
stack = list()

stack.append(0)

while len(stack) != 0:
    display = stack.pop()
    for button in buttons:
        newDisplay = evalButton(display, button)
        if len(str(newDisplay)) > 4:
            continue
        if newDisplay not in visited:
            visited.add(newDisplay)
            stack.append(newDisplay)

print(sum(visited))