with open("input.txt", "r") as f:
    ids = [int(x) for x in f.read().split()]

from collections import Counter

freq = Counter(ids)
product = 1

#since now we need the least common three we can use array slicing
for num, count in freq.most_common()[-3:]:
    # print(num)
    product *= num

print(product)