def divisible_by_three_and_five(n):
    return n % 3 == 0 and n % 5 == 0

print(list(filter(divisible_by_three_and_five, range(1, 51))))
