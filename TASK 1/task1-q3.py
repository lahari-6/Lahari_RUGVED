def is_hill_number(n):
    
    if n < 0:
        n = -n 

    s_num = str(n)
    num_len = len(s_num)

    if num_len <= 1:
        return True  

    increasing = True
    peak_found = False

    for i in range(num_len - 1):
        current_digit = int(s_num[i])
        next_digit = int(s_num[i+1])

        if increasing:
            if current_digit > next_digit:
                increasing = False
                peak_found = True
            elif current_digit == next_digit:
                return False 
        else: 
            if current_digit < next_digit:
                return False  
            elif current_digit == next_digit:
                return False  

    return True