countZeros=0
currentDial=50
with open('2025/1/a.txt', 'r') as f:
    for line in f:
        direction=line[0]

        if direction == 'L':
            currentDial = (currentDial - int(line[1:])) % 100
        elif direction == 'R':
            currentDial = (currentDial + int(line[1:])) % 100
        if currentDial ==0:
            countZeros+=1
        print(currentDial)
        
print(countZeros)
