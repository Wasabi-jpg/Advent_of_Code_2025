# Day 2 Solution

def answer():
    '''
    - Open input.txt
    - split on commas into a list of ranges
    - for loop through list of ranges
    - split again on '-'s for each range
    - make start = left range limit, end = right range limit
    - turn into ints
    - for loop from left to right ints, str() on each one,
    then check if that string is len()%2 == 0. If so, check 
    whether str[:len//2] == str[len//2:], if so, save the value 
    as invalid ID.
    - sum up the saved values
    '''
    invalid_ID_sum = 0
    with open("Day_2/input.txt") as f:
        x = f.readline()
        # print(type(x))

        range_lst = x.split(",")
        # print(range_lst)

        for r in range_lst:
            i_range = r.split("-")
            # print(i_range)
            left, right = int(i_range[0]), int(i_range[1])
            for i in range(left, right+1):
                num_str = str(i)
                n = len(num_str)
                if n % 2 == 0:
                    if num_str[:n//2] == num_str[n//2:]:
                        invalid_ID_sum += i

    return invalid_ID_sum

def answer_part_2():
    '''
    - Open input.txt
    - split on commas into a list of ranges
    - for loop through list of ranges
    - split again on '-'s for each range
    - make start = left range limit, end = right range limit
    - turn into ints
    - for loop from left to right ints, str() each one.
    - each string num, find len(), then for loop from 1 to len()+1, 
    and save all nums that len() % num == 0 into divisor list
    - for loop thru divisor list, stopping once we hit halfway
    - if str()[:num] * divisor list[ptr starting at back] == str(num), add num
    to sum
    '''

    invalid_ID_sum = 0
    with open("Day_2/input.txt") as f:
        x = f.readline()
       

        range_lst = x.split(",")
       

        for r in range_lst:
            i_range = r.split("-")
            
            left, right = int(i_range[0]), int(i_range[1])
            for i in range(left, right+1):
                num_str = str(i)
                n = len(num_str)
                divisors = [j for j in range(1, n+1) if n%j == 0]
                # print(divisors)
                for chunk in divisors:
                    times_repeat = n // chunk # Getting reflected dividend via len / each divisor rather than 2x ptrs
                    if times_repeat != 1:
                        if num_str[:chunk] * times_repeat == num_str:
                            invalid_ID_sum += i
                            break

    return invalid_ID_sum


if __name__ == "__main__":
    print(answer())
    print(answer_part_2())