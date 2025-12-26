# Day 4 Solution:
import numpy as np


def answer():
    '''
    Given str input of rolls and spaces,
    return the number of rolls that can be
    moved. A roll can be moved if its surrounding
    8 positions only have fewer than 4 rolls in 
    those positions.

    Plan: 
    - convert each line into a list of "." and "@".
    - make a 2D grid use lines

    Cases:
    Corners:
    - Top Left Corner: if space is @, then check [curr_row+1][curr_col], [curr_row+1][curr_col+1], and [curr_row][curr_col+1] has @ (Bottom, Bot Right, Right)
    - Top Right Corner: if space is @, then check [curr_row+1][curr_col], [curr_row+1][curr_col-1], and [curr_row][curr_col-1] has @ ( Bottom, Bot Left, Left)
    - Bottom Left Corner: if space is @, then check [curr_row-1][curr_col], [curr_row-1][curr_col+1], and [curr_row][curr_col+1] has @ (Top, Top Right, Right)
    - Bottom Right Corner: if space is @, then check [curr_row-1][curr_col], [curr_row-1][curr_col-1], and [curr_row][curr_col-1] has @ (Top, Top Left, Left)

    Edges: (Not Including Corners)
    - Top Edge: if space is @, then check [curr_row][curr_col-1], [curr_row+1][curr_col-1], [curr_row+1][curr_col],[curr_row+1][curr_col+1],[curr_row][curr_col+1] (left, bot left, bot, bot right, right)
    - Left Edge: if space is @, then check [curr_row-1][curr_col], [curr_row-1][curr_col+1], [curr_row][curr_col+1],[curr_row+1][curr_col+1],[curr_row+1][curr_col] (top, top right, right, bot right, bot)
    - Right Edge: if space is @, then check [curr_row-1][curr_col], [curr_row-1][curr_col-1], [curr_row][curr_col-1],[curr_row+1][curr_col-1],[curr_row+1][curr_col] (top, top left, left, bot left, bot)
    - Bottom Edge: if space is @, then check [curr_row][curr_col-1], [curr_row-1][curr_col-1], [curr_row-1][curr_col],[curr_row-1][curr_col+1],[curr_row][curr_col+1] (left, top left, top, top right, right)

    Anywhere else:
    Check relative to curr_row, curr_col:
    - top left: [curr_row-1][curr_col-1]
    - top: [curr_row-1][curr_col]
    - top right: [curr_row-1][curr_col+1]
    - left: [curr_row][curr_col-1]
    - right: [curr_row][curr_col+1]
    - bot left: [curr_row+1][curr_col-1]
    - bot: [curr_row+1][curr_col]
    - bot right: [curr_row+1][curr_col+1]

    '''
    
    grid = []

    cols = 0
    rows = 0
    with open("Day_4/input.txt") as f:
        for line in f:
            # row = []
            

            line = line.strip("\n")
            if cols == 0:
                cols = len(line)
            for c in line:
                grid.append(c)
            rows += 1

    grid = np.array(grid)
    # print(grid.shape)
    # print(rows)
    # print(cols)
    grid = np.reshape(grid, (rows, cols))
    # print(grid.shape) # Now (10,10)
    # print(grid.ndim) # 2D
    neighbor_offsets = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
    total_movable_count = 0

    for i in range(rows):
        for j in range(cols):

            
            if grid[i,j] == '@':
                add = True
                neighbor_rolls = 0
                for n_row, n_col in neighbor_offsets:
                    x,y = i+n_row,j+n_col
                    
                    if 0 <= x < rows and 0 <= y < cols: # valid neighbor, not out of bounds
                        if grid[x,y] == '@':
                            neighbor_rolls += 1
                    if neighbor_rolls > 3:
                        add = False
                        break
                total_movable_count += 1 if add else 0
    return total_movable_count

def answer_part_2():
    grid = []

    cols = 0
    rows = 0
    with open("Day_4/input.txt") as f:
        for line in f:
            # row = []
            

            line = line.strip("\n")
            if cols == 0:
                cols = len(line)
            for c in line:
                grid.append(c)
            rows += 1

    grid = np.array(grid)
    
    grid = np.reshape(grid, (rows, cols))
    
    neighbor_offsets = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
    total_movable_count = 0
    curr_count = 0

    while (total_movable_count == 0) or (total_movable_count > 0 and curr_count > 0):

        curr_count = 0
        for i in range(rows):
            for j in range(cols):

                
                if grid[i,j] == '@':
                    add = True
                    neighbor_rolls = 0
                    for n_row, n_col in neighbor_offsets:
                        x,y = i+n_row,j+n_col
                        
                        if 0 <= x < rows and 0 <= y < cols: # valid neighbor, not out of bounds
                            if grid[x,y] == '@' or grid[x,y] == 'x':
                                neighbor_rolls += 1
                        if neighbor_rolls > 3:
                            add = False
                            break
                    curr_count += 1 if add else 0
                    grid[i,j] = '.' if add else '@'
        total_movable_count += curr_count

        for i in range(rows):
            for j in range(cols):
                if grid[i,j] == 'x':
                    grid[i,j] = '.'
    # print(grid)
    
    return total_movable_count

   
    # return total_movable_count


if __name__ == '__main__':
    print(answer())
    print(answer_part_2())