# Day 3 Solution
import heapq

def answer():
    '''
    Iterate over each line.
    For each line, iterate first ptr
    over each character, finding max character.
    If first ptr is at end of the line of numbers,
    then run 2nd ptr from start (index 0) to find
    2nd max character.
    Otherwise, run 2nd ptr from first ptr + 1.
    combine into 1 string, int() said string, add to total_sum.
    '''

    with open("Day_3/input.txt") as f:
        total_sum = 0
        # curr_line = f.readline()
        for line in f:
        # print(curr_line)
        # line = curr_line
            # print(f"original length: {len(line)}")
            line = line.strip('\n')
            first_ptr = 0
            first_max_ptr = 0
            first_max = "0"
            while first_ptr < len(line):
                if line[first_ptr] > first_max:
                    first_max = line[first_ptr]
                    first_max_ptr = first_ptr
                first_ptr += 1

            second_max_ptr = 0
            second_ptr = 0
            second_max = '0'
            # print(f"line length: {len(line)}")
            # print(f"first_max_ptr: {first_max_ptr}")
            if first_max_ptr == len(line)-1:
                while second_ptr < len(line)-1:
                    if line[second_ptr] > second_max:
                        second_max = line[second_ptr]
                        second_max_ptr = second_ptr
                    second_ptr += 1
            else:
                second_ptr = first_max_ptr + 1
                while second_ptr < len(line):
                    if line[second_ptr] > second_max:
                        second_max = line[second_ptr]
                        second_max_ptr = second_ptr
                    second_ptr += 1
            
            if first_max_ptr < second_max_ptr:
                to_int = first_max + second_max
            else:
                to_int = second_max + first_max

            battery = int(to_int)
            # print(battery)
            total_sum += battery
    return total_sum

def answer_part_2():
    '''
    Repeat of answer(), but with 12 numbers.

    Assumption: Always include batteries with highest joltages.
    Plan: Max Heap? 
    - make a list of (joltage, indices), max-heapify
    - draw from it 12 times? What if we get something like 8989, and we only draw 3? We want 989 versus 899
    - max heap of (joltage, index)?
    - after 12 draws, we track min joltage of the list of drawn joltage,index pairs, and save into a variable.
    - wait, what if we have draw 4, for 449449? answer is 9449, but after drawing 4, wouldn't we have saved the first 2 44's? leading to 4499?
    - double max heap? for the min joltage of the first 12 draws, draw all of them from the original line, same (joltage, index), then for the number of min joltages from the 
    first max heap, we draw that many from the 2nd max heap.
    - take all joltage,indexes > min joltage from first list, combine with the drawn from the 2nd max heap, make into a string, int() it, add into collective total_sum

    New Plan: heapq._heappop_max(max heap) 12 times, sort on indices
    - problem, 343434234278 != 434234234278

    New Plan: Greedy  Window:
    Greedy: How many numbers can I fit until I reach max capacity?
    Window: not sliding window, just my considered window (stack)

    Reflections:
    - The max heap didn't work, since it focused on solely the joltage
    values themselves rathern than position of the batteries simulateneously.
    Ex: 234234234234278 should be 434234234278 if you pick 12 numbers to max out 
    joltage. Instead, max heap gets you 343434234278, which eliminated the 2's because
    they, despite having better indices (more so right side), didn't inherently have enough
    joltage.
    - I think it's "greedy" because I'm greedy enough to pick a number
    if it's currently > than the top of my stack and if the number
    of digits left in the line to process exceeds the number of digits
    needed to fill the stack to reach 12. 
    - I learned about combining greedy with stacks, namely
    to always add onto a stack as much as digits_needed < 12
    and to only pop if my current number is > current top and 
    in doing so, I'll still have digits left to process. 
    - I never added a push function within the pop condition, 
    and kept pop and push separate. 
    '''
    total_joltage = 0
    with open("Day_3/input.txt") as f:
        for line in f:
            line = line.strip('\n')

            cap_12 = 12
            stack = []
            for i in range(len(line)):
                digits_left = len(line) - (i+1)
                digits_needed = cap_12 - len(stack)
                # print(f"Digits Left: {digits_left}")
                # print(f"Digits Needed: {digits_needed}")

                curr_num = line[i]
                # print(curr_num)

                while stack != [] and curr_num > stack[-1] and (digits_left >= digits_needed):
                    stack.pop(-1)
                    # cap_12 -= 1
                    digits_needed += 1
                
                if len(stack) < cap_12:
                    stack.append(curr_num)
                    # cap_12 += 1
                # print(f"Curr stack: {stack}")
                # print("-"*20)
            
            print(stack)
            to_int = int("".join(stack))
            print(to_int)
            total_joltage += to_int
        
    return total_joltage


if __name__ == "__main__":
    # print(answer())
    # print("9" > "0")
    print(answer_part_2())