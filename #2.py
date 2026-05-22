"""
Translates the phrase according to the words if they are
in the dictionary.
"""

try:
    n = int(input())
    dictionary = {}

    for i in range(n + 1):
        if i == n:
            phrase = input().split()
        else:
            pair = input().split()
            dictionary.update({pair[0]: pair[1]})

    for word in phrase:
        if word in dictionary.keys():
            i = phrase.index(word)
            phrase[i] = dictionary[word]
    print(' '.join(phrase))
except ValueError:
    print('You are supposed to enter an integer number.')