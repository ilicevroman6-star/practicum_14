"""
Defines the shape of the object
"""

try:
    n = int(input())
    dictionary = {}

    for i in range(n + 1):
        if i == n:
            subject = input()
        else:
            words = input().split()
            for word in words[1:]:
                dictionary[word] = words[0]

    print(dictionary.get(
            subject,
            'There is no corresponding element in the dictionary.'
    ))
except ValueError:
    print('You are supposed to enter an integer number.')