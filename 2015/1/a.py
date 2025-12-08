with open('2015/1/a.txt', 'r') as f:
    data = f.read()
    count = 0
    for char in data:
        if char == '(':
            count += 1
        elif char == ')':
            count -= 1
    print(count)
