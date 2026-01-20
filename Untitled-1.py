def solve():
    n = int(input())
    arrays = []
    
    for _ in range(n):
        line = list(map(int, input().split()))
        k = line[0]
        arr = line[1:]
        arrays.append(arr)
    
    # Find maximum length
    max_len = max(len(arr) for arr in arrays)
    
    # For each column position, collect all elements that can reach it
    columns = [[] for _ in range(max_len)]
    
    for arr in arrays:
        for i, val in enumerate(arr):
            columns[i].append(val)
    
    # For lexicographically minimum, we want smallest values first
    # After gravity, each column will be filled from bottom with its available elements
    result = []
    
    for col in columns:
        if col:
            # Sort to get smallest available element for this position
            col.sort()
            result.append(col[0])
    
    print(' '.join(map(str, result)))

t = int(input())
for _ in range(t):
    solve()