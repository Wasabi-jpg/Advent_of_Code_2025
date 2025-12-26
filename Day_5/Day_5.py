# Day 5 Solution


def answer():
    ranges = []
    ids = []
    with open("Day_5/input.txt") as f:
        for line in f:
            line = line.strip('\n')
            if "-" in line:
                r = line.split('-')
                r[0],r[1] = int(r[0]), int(r[1])
                ranges.append([r[0],r[1]])

            elif line:
                ids.append(int(line))
    print(ranges)
    print(ids)

    # merge ranges:
    ranges.sort()
    curr_range = 0
    next_range = 1
    while next_range < len(ranges):
        if ranges[curr_range][0] <= ranges[next_range][0] <= ranges[curr_range][1]:
            ranges[curr_range][1] = max([ranges[curr_range][1], ranges[next_range][1]])
            ranges.pop(next_range)
        else:
            curr_range += 1
            next_range += 1
    print(ranges)

    spoiled_count = 0
    # find ids that are in the ranges
    for i in ids:
        found = False
        for r in ranges:
            if r[0] <= i <= r[1]:
                found = True
        if not found:
            spoiled_count += 1

    return len(ids) - spoiled_count

        

def answer_part_2():
    ranges = []
    ids = []
    with open("Day_5/input.txt") as f:
        for line in f:
            line = line.strip('\n')
            if "-" in line:
                r = line.split('-')
                r[0],r[1] = int(r[0]), int(r[1])
                ranges.append([r[0],r[1]])

            elif line:
                ids.append(int(line))
    print(ranges)
    print(ids)

    # merge ranges:
    ranges.sort()
    curr_range = 0
    next_range = 1
    while next_range < len(ranges):
        if ranges[curr_range][0] <= ranges[next_range][0] <= ranges[curr_range][1]:
            ranges[curr_range][1] = max([ranges[curr_range][1], ranges[next_range][1]])
            ranges.pop(next_range)
        else:
            curr_range += 1
            next_range += 1
    print(ranges)

    count = 0
    for r in ranges:
        count += (r[1]-r[0]+1)
    return count



if __name__ == '__main__':
    # answer()
    print(answer())
    print(answer_part_2())