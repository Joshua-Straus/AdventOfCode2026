#roygbv
#6 - (3 - 1)
#

string = "roygbv"
my_map = dict(zip(string, range(6)))
with open ('input.txt', encoding='utf-8') as file:
    directions = file.read().strip()
distance = 0
curr = 'r'
for direction in directions:
    if my_map[curr] >= my_map[direction]:
        distance += 6 - (my_map[curr] - my_map[direction])
    else:
        distance += (my_map[direction] - my_map[curr]) % 6
    print(f"curr is {curr}, direction is {direction}, distance is {distance}")
    curr = direction
print(distance)

