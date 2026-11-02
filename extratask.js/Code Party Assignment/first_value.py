def first_greater_than_two(pair):
    return pair[0] > 2

pairs = [(1, 'A'), (4, 'B'), (2, 'C')]
print(list(filter(first_greater_than_two, pairs))) 
