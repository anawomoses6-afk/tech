def is_palindrome(word):
    return word == word[::-1]

words = ['level', 'world', 'madam', 'python']
print(list(filter(is_palindrome, words))) 
