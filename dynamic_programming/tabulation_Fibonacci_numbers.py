def fib_tab(n):
    if n < 2:
        return n
    table = [0] * (n+1)
    table[0], table[1] = 0, 1
    for i in range(2, n+1):
        table[i] = table[i-1] + table[i-2]
    return table[n]

fib = fib_tab(100)
print(fib)
