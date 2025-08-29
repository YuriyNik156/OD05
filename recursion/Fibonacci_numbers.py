def fib(n):
    if n < 2:
        return n
    else:
        return fib(n - 1) + fib(n - 2)

num = fib(40)

print(num)
