def removeDuplicateAlternative(li):
    unique = []
    for item in li:
        if item not in unique:
            unique.append(item)
    return unique

li=[12,24,35,24,88,120,155,88,120,155]
print(removeDuplicateAlternative(li))
print(removeDuplicateAlternative([7, 7]))
