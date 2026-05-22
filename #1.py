"""
Accepts a string and outputs its words in descending order of frequency.
"""

string = input()
words = string.split()
dictionary = {}

for word in set(words):
    dictionary.update({word: words.count(word)})

dictionary = dict(sorted(dictionary.items(), key=lambda x: x[1], reverse=True))

for key in dictionary.keys():
    print(key)