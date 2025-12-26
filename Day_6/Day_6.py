# Day 6 solution
import numpy as np
import math
def convert_to_int(x):
    return int(x)

def answer():
    collection = []
    with open('Day_6/input.txt') as f:

         
        for line in f:
            # line = line.strip('\n')
            
            line_content = []
            curr_num = ''
            for c in line:
                if c == ' ' or c == '\n':
                    if curr_num != '':
                        line_content.append(int(curr_num))
                        curr_num = ''
                elif c in ('*+'):
                    line_content.append(c)
                else:
                    curr_num += c
            

             

            collection.append(line_content)

    print(collection)

    array = np.array(collection)
    print(array)
    print(array.shape)

    new_array = array[:array.shape[0]-1, :]
    conv_to_int_array = np.vectorize(convert_to_int)
    new_array = conv_to_int_array(new_array)
    op_array = np.reshape(array[array.shape[0]-1:array.shape[0], :], (array.shape[1],))
    print(new_array)
    t_array = np.transpose(new_array) # Turn column math into row math
    print(t_array)
    print(t_array.shape)

    print(op_array)
    print(op_array.shape)

    grand_total_sum = 0
    for i in range(op_array.shape[0]):

        if op_array[i] == '*':
            curr_prod = 1
            for j in range(t_array.shape[1]):
                curr_prod *= t_array[i,j]
            grand_total_sum += curr_prod
        elif op_array[i] == "+":
            curr_sum = 0
            for j in range(t_array.shape[1]):
                curr_sum += t_array[i,j]
            grand_total_sum += (curr_sum)
    
    return grand_total_sum


def answer_part_2():
    collection = []

    with open('Day_6/input.txt') as f:
        for line in f:
            # line = line.strip('\n')
            collection.append(line)


    print(collection)

    str_len = len(collection[0])
    print(str_len)

    op = None
    grand_total = 0
    num_set = []
    for n in range(str_len): # which column
        new_int = ''
        changed = False
        for row in range(len(collection)): # which row
            # print(f"Row: {row}")
            # print(f"col: {n}")
            c = collection[row][n] if row < len(collection)-1 else collection[row][n-1]
            if '0' <= c <= '9':
                changed = True
                new_int += c
            elif c in ('*+'):
                op = c
        if changed:
            conv_int = int(new_int)
            num_set.append(conv_int)
            
        elif changed == False:
            print(num_set)
            if op == '+':
                grand_total += sum(num_set)
            elif op == '*':
                grand_total += math.prod(num_set)
            
            num_set = []
            op = None
    
    print(grand_total)


            

   


if __name__ == '__main__':
    # answer()
    # print(answer())
    answer_part_2()