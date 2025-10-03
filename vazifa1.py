def remove_duplicates(items):
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


items = [1, 0, 1, 0]
print(remove_duplicates(items))

items = ["The", "big", "cat"]
print(remove_duplicates(items)) 

items = ["John", "Taylor", "John"]
print(remove_duplicates(items))  