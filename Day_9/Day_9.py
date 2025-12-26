# Day 9 solution
import math
def calc_area(c1,c2):
    dx = math.sqrt((c1[0] - c2[0])**2) + 1
    dy = math.sqrt((c1[1] - c2[1])**2) + 1
    return dx*dy


def answer():
    coord_list = []
    with open("Day_9/input.txt") as f:
        for line in f:
            line = line.strip('\n')
            coords = line.split(',')

            coord_list.append((int(coords[0]), int(coords[1])))
    print(coord_list)

    max_area = 0
    for i in range(len(coord_list)):
        for j in range(i+1,len(coord_list)):
            area = calc_area(coord_list[i],coord_list[j])
            if area > max_area:
                max_area = area
    return max_area

if __name__ == "__main__":
    print(answer())