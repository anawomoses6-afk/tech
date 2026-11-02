import operator

def square(n):
    return n * n

squared = map(square, [1, 2, 3, 4])
print(reduce(operator.mul, squared)) 
