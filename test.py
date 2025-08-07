# Taking input
s = input()#'"aeiaeia"'
# s = s.replace('"','')
print(s)

def find_max_count_item(list1):
    dict1 = {}
    # Step 1: Count frequency
    for y in list1:
        if y in dict1:
            dict1[y] += 1
        else:
            dict1[y] = 1
    print(dict1)
    # Step 2: Find item with max frequency
    max_item = None
    max_count = 0
    for item, count in dict1.items():
        if count > max_count:
            max_count = count
            max_item = item
    print(max_item, max_count)
    return max_item, max_count

def max_vowel_consonant_sum(s):
    # Write your code here
    vowels = ["a", "e", "i", "o", "u"]
    list_v = []
    list_c = []
    for x in s:
        if x in vowels:
            list_v.append(x)
        else:
            list_c.append(x)
    print(list_v)
    print(list_c)

    item1, count1 = find_max_count_item(list_v)
    item2, count2 = find_max_count_item(list_c)

    # Handle cases where either list is empty
    if not list_v:
        count1 = 0
    if not list_c:
        count2 = 0

    return (count1 + count2)

# Print the output
print(max_vowel_consonant_sum(s))