def descendants(moniker: str) -> int:
    """
    Return the total number of all descendants of a given person.

    Recursively counts children and their descendants.
    Returns 0 if the person has no children or is not in the tree.
    """

    if moniker not in dictionary_names.keys():
        return 0

    total = 0
    for descendant in dictionary_names[moniker]:
        total += 1
        total += descendants(descendant)
    return total


if __name__ == '__main__':
    try:
        n = int(input())
        dictionary_names = {}

        for i in range(n + 1):
            if i == n:
                name = input()
            else:
                relation = input().split()

                if relation[0] in dictionary_names.keys():
                    dictionary_names[relation[0]].append(relation[1])
                else:
                    dictionary_names.update({relation[0]: [relation[1]]})

        print(descendants(name))
    except ValueError:
        print('You are supposed to enter an integer number')