# Day 7 solution
import numpy as np


def answer():
    grid = []
    with open("Day_7/input.txt") as f:
        for line in f:
            line = line.strip('\n')
            new_row = []
            for c in line:
                new_row.append(c)
            grid.append(new_row)

    arr_grid = np.array(grid)
    # print(arr_grid)
    # print(arr_grid.shape)
    # print(arr_grid.ndim) #2D grid
    count = 0

    for i in range(1, len(arr_grid)):
        for j in range(len(arr_grid[i])):
            if arr_grid[i,j] == '.' and (arr_grid[i-1 , j] == 'S' or  arr_grid[i-1 , j] == '|'):
                arr_grid[i,j] = '|'
            elif arr_grid[i,j] == '^' and (arr_grid[i-1 , j] == 'S' or  arr_grid[i-1 , j] == '|'):
                if 0<= j-1 < len(arr_grid[i]):
                    if arr_grid[i,j-1] == '.':
                        arr_grid[i,j-1] = '|'
                        # count += 1
                if 0<= j+1 < len(arr_grid[i]):
                    if arr_grid[i,j+1] == '.':
                        arr_grid[i,j+1] = '|'
                        # count += 1
    # print(arr_grid)
    
    for i in range(1, len(arr_grid)):
        for j in range(len(arr_grid[i])):
            if arr_grid[i,j] == '^':
                if arr_grid[i-1,j] == '|':
                    count += 1
    # print(count)
    return count

def answer_part_2():
    '''
    Probably will need some backtracking.
    Choice: When a ^ is reached, go left or right?
    Constraints: 0 <= j < len(grid), where j is column choice.
    When to BT: When bottom is reached
    '''
    grid = []
    with open("Day_7/input.txt") as f:
        for line in f:
            line = line.strip('\n')
            new_row = []
            for c in line:
                new_row.append(c)
            grid.append(new_row)

    arr_grid = np.array(grid)
    cnt = 0
    hm = {}

    def backtracker(curr_grid, start_row, start_col):
        # nonlocal cnt
        if (start_row, start_col) in hm:
            return hm[(start_row, start_col)]
        else:
            hm[(start_row, start_col)] = 0
        if start_row == curr_grid.shape[0]-1 and curr_grid[start_row, start_col] == '.':
            # cnt += 1
            # return
            hm[(start_row, start_col)] = 1
            return hm[(start_row, start_col)]
        elif curr_grid[start_row,start_col] == 'S' or curr_grid[start_row,start_col] == '.':
            hm[(start_row, start_col)] += backtracker(curr_grid, start_row + 1, start_col)
            
        
        elif curr_grid[start_row,start_col] == '^':
            if 0 <= start_col-1: # Left of carat
                if curr_grid[start_row,start_col-1] == '.':
                    
                    hm[(start_row, start_col)] += backtracker(curr_grid, start_row, start_col-1)

            if start_col+1 < curr_grid.shape[1]: # Right of carat
                if curr_grid[start_row,start_col+1] == '.':

                    hm[(start_row, start_col)] += backtracker(curr_grid, start_row, start_col+1)
        return hm[(start_row, start_col)]
    
    starting_row = 0
    starting_col = 0
    for i in range(len(arr_grid[0])):
        if arr_grid[0,i] == 'S':
            starting_col = i
    # print(starting_col)
    backtracker(arr_grid, starting_row, starting_col)

    return hm[(0,starting_col)]


if __name__ == '__main__':
    print(answer())
    print(answer_part_2())