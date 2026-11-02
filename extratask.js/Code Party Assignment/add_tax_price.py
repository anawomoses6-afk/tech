def add_tax(price):
    return price * 1.10

print(list(map(add_tax, [100, 200, 300])))
