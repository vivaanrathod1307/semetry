A = {'blue', 'green'}
B = {'blue', 'yellow'}
result = set()
for item in A:
    if item not in B:
        result.add(item)
for item in B:
    if item not in A:
        result.add(item)
print(result)
