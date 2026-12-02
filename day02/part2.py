# so here an additional step of rearranging the input to have it work like getting the maximal distance
# 
# what i think is to have a Counter and then find the maximal i.e the best color to move forward from the formula in part 1 and then print those exact steps into the 
# input and adding the needed steps into the total distance
from collections import Counter

# with open("test.txt") as f:
with open("input.txt") as f:
    command = f.read().strip()

dist = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
counts = Counter(command)

curr = 0
total = 0

#helper funtion 
def steps(target, curr):
    diff = (target - curr) % 6
    return 6 if diff == 0 else diff

while any(counts.values()):
    best_color = max((c for c, count in counts.items() if count > 0), key=lambda c: steps(dist[c], curr))

    target = dist[best_color]
    step = steps(target, curr)
    k = counts[best_color]

    total += step + 6 * (k - 1)

    curr = target
    counts[best_color] = 0

print(total)