# at first i thought of creating a long string of the colors and iterate it, then after a while i thought arithmetic math can be used here so lets try that
# 

with open("input.txt", "r") as f:
    command = f.read().strip()

# print(type(command))
# print(command)
# roygbv

dist = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

curr = 0 # since the robot starts at red
total = 0

for c in command:
    target = dist[c]
    diff = (target - curr) % 6
    if diff == 0:  #same color next then
        diff = 6
    total += diff
    curr = target

print(total)
    