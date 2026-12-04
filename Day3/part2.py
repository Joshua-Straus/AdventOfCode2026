grid = []
square_count = 0
with open('input.txt', encoding='utf-8') as file:
    for line in file:
        grid.append(list(line.strip()))

for row in range(len(grid)):
    for col in range(len(grid[0])):
        max_length = min(len(grid) - row, len(grid[0]) - col) #represents the side_length, not number of blocks #.# -> side len = 2
        for i in range(1,max_length): #side len of 2 until max_length
            for rotation_offset in range(0,i): #there are 2 rotation possibilities for a square of side length 2
                bool_1 = grid[row][col + rotation_offset] == '#' and grid[row + rotation_offset][col + i] == '#'
                bool_2 = grid[row + i - rotation_offset][col] == '#' and grid[row + i][col + i - rotation_offset] == '#'
                if bool_1 and bool_2:
                    square_count += 1
                    #print(f"row: {row}, col: {col}, size: {i}, rotation: {rotation_offset}")
print(square_count)
