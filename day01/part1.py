# we have a list of numbers and we have to find top 3 most frequent ones and multiply them to answer

with open("input.txt", "r") as f:
    ids = [int(x) for x in f.read().split()]

# print(ids)

from collections import Counter

# general idea is to create a freq dict using Counter and sort that dict to get top 3

freq = Counter(ids)
# print(freq)
product = 1
# print(type(freq.most_common(3)))

for num, count in freq.most_common(3):
    product *= num

print(product)