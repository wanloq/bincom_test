
# this function returns the sum of the first 50 fibonacci numbers
def fibonacci_sum(n):

    a = 0
    b = 1

    total = 0

    for _ in range(n):
        total += a
        a, b = b, a + b

    return total


print("The sum of the first 50 fibonacci numbers is: ", fibonacci_sum(50))

# python3 resurssive_search.py