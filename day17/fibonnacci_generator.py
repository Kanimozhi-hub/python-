def fibonacci_generator():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


# Using the generator
fib = fibonacci_generator()

print(next(fib))  # 0
print(next(fib))  # 1
print(next(fib))  # 1
print(next(fib))  # 2
print(next(fib))  # 3
print(next(fib))  # 5
print(next(fib))  # 8
print(next(fib))  # 13
