from collections import defaultdict
total = 0
with open('input.txt', encoding='utf-8') as file:
    for line in file:
        line = line.strip()
        positions = defaultdict(list)
        line_length = len(line)
        for i in range(line_length):
            if line[i] == '?': continue
            positions[line[i]].append(i+1)

        if len(positions.keys()) == 0:
            total += 1
            continue

        min_pattern_len = len(positions.keys())
        max_pattern_len = line_length
        
        for length in range(min_pattern_len, max_pattern_len+1):
            index_set = set()
            no_overlap = True

            for letter in positions.keys():
                local_set = set()
                for idx in positions[letter]:
                    local_set.add(idx % length)
                if not local_set.isdisjoint(index_set):
                    no_overlap = False
                    break
                else:
                    index_set.update(local_set)

            if no_overlap:
                total += length
                break
print(total)
        



