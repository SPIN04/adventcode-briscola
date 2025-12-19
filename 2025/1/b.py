with open('2015/1/b.txt', 'r') as f:
    data = f.read()
    count = 0
    i=0
    for char in data:
        if char == '(':
            count += 1
        elif char == ')':
            count -= 1
        if count < 0:
            break
        i+=1
    print(count)
    print(i+1)
