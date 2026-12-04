string = "roygbv"
my_map = dict(zip(string, range(6)))
with open('input.txt', encoding = 'utf-8') as file:
    directions = list(file.read().strip())
curr = 'r'
distance = 0

def get_rankings():
    rankings = {}
    string = "roygbv"
    for direction in string:
        delta = 6 - (my_map[curr] - my_map[direction]) if my_map[curr] >= my_map[direction] else (my_map[direction] - my_map[curr]) % 6
        rankings[direction] = delta
        rankings = dict(sorted(rankings.items(),key = lambda x: x[1], reverse=True))
    return rankings

while (len(directions) > 0):
       rankings = get_rankings()
       for ranking in rankings.items():
           if ranking[0] in directions:
               distance += ranking[1]
               directions.remove(ranking[0])
               curr = ranking[0]
               break 
print(distance)








