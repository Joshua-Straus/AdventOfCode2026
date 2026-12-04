grid = []
square_count = 0
with open ('input.txt', encoding='utf-8') as file:
    for line in file:
        grid.append(list(line.strip()))
#O(n^3) solution not hard
for row in range(len(grid)):
    for col in range(len(grid[0])):
        if grid[row][col] != '#': continue
        to_check = min(len(grid) - row, len(grid[0]) - col)
        for i in range(1,to_check):
            if grid[row + i][col + i] == '#' and grid[row][col + i] == '#' and grid[row + i][col] == '#':
                square_count += 1
print(square_count)


