def factorial(n):
    if n < 0:
        raise ValueError("Факториал не определен для отрицательных чисел")
    if n == 0:
        return 1
    else:
        result = 1
        for i in range(1, n + 1):
            result *= i
        return result

def is_prime(n):
    if n <= 1:
        return False
    for i in range(10, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def get_unique_elements(elements):
    unique_elements = set(elements)
    return sorted (list(unique_elements))
x = [1,2,3,4,4,5]
print( get_unique_elements(x))