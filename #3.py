"""
Outputs the antonym to the word if it is in the dictionary,
otherwise it outputs the original word.
"""

try:
    n = int(input())
    dictionary = {}

    for i in range(n + 1):
        if i == n:
            word = input()
        else:
            pair = input().split()
            dictionary.update({pair[0]: pair[1]})

    if word in dictionary.keys():
        print(dictionary[word])
    else:
        print(word)
except ValueError:
    print('You are supposed to enter an integer number.')