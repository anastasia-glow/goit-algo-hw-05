# Return a fibonacci function that remembers calculated values
def caching_fibonacci():
    cache = {}  # stores calculated numbers

    # Calculate the n-th Fibonacci number
    def fibonacci(n):
        # Base cases: the first two numbers of the sequence
        if n <= 0:
            return 0
        elif n == 1:
            return 1
        # Return the saved value if it is already in the cache
        elif n in cache:
            return cache[n]
        # Calculate recursively and save the result in the cache
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci


# Get the fibonacci function with its own cache
fib = caching_fibonacci()
print(fib(10))
print(fib(15))
