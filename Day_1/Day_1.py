# Day 1:
import os


def answer():
    pw = 0 # Times we point to 0    
    lock = [i for i in range(100)]
    # print(lock)
    ptr = 50
    direction = 1
    # print(os.listdir())

    with open("Day_1/input.txt") as f:
        
        for line in f:
            # print(line)
            if line[0] == "L":
                direction = -1
            else:
                direction = 1
            distance = ""
            for c in line[1:]:
                if c != '/n':
                    distance += c
            dist = int(distance) * direction
            # print(dist)
            ptr += dist

            if lock[ptr%100] == 0:
                pw +=1
    return pw

def answer_part_2():
    pw = 0 # Times we point to 0    
    lock = [i for i in range(100)]

    ptr = 50
    direction = 1

    with open("Day_1/input.txt") as f:
        
        for line in f:
            # print(line)
            if line[0] == "L":
                direction = -1
            else:
                direction = 1
            distance = ""
            for c in line[1:]:
                if c != '/n':
                    distance += c
            dist = int(distance) * direction
            # print(dist)
            if direction == -1:
                for times in range(-1*dist):
                    ptr -= 1
                    if lock[ptr%100] == 0:
                        pw +=1
            elif direction == 1:
                for times in range(dist):
                    ptr += 1
                    if lock[ptr%100] == 0:
                        pw +=1

            # if lock[ptr%100] == 0:
            #     pw +=1
    return pw
   

if __name__ == "__main__":
    print(answer())
    print(answer_part_2())