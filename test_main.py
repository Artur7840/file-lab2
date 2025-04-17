from main3 import(
    factorial,
    is_prime,
    get_unique_elements,
)
from main4 import(
    b
)

def test_factorial():
    assert factorial(2) == 2
    assert factorial(3) == 6
    assert factorial(4) == 24
    assert factorial(5) == 120

def test_is_prime():
    assert is_prime(10) == True

def test_get_unique_elements():
    a = [1,2,3,4,4,5]
    b = [1,2,3,4,5]
    assert get_unique_elements(a) == b

def test_b():
    x = ["дом","кот","дым","яблоко","атом","собака"]
    v = {3: ['дом', 'кот', 'дым'], 6: ['яблоко', 'собака'], 4: ['атом']}
    assert b == v