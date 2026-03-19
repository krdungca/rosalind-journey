def odd_total(a, b):
    total = 0
    for num in range(a, b + 1):
        if num % 2 == 1:
            total += num
#            print(f"{num} odd TOTAL: {total}")
#        else:
#            print(f"{num} even")
    return total
# --- Interactive Part ---
try:
    # input() always returns a string, so we convert it to an integer
    start_num = int(input("Enter starting number (a): "))
    end_num = int(input("Enter ending number (b): "))
    
    # Run the function with user input
    result = odd_total(start_num, end_num)
    print(result)
except ValueError:
    print("Error: Please enter valid whole numbers.")
