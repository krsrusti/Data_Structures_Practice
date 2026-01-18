# Program to find the second largest number in an array

# Step 1: Take array input from user
arr = input("Enter numbers separated by space: ")
arr = arr.split()
arr = [int(x) for x in arr]

# Step 2: Check if array has at least 2 elements
if len(arr) < 2:
    print("Array must have at least two numbers")
else:
    # Step 3: Initialize largest and second largest
    largest = arr[0]
    second_largest = -1

    # Step 4: Find largest and second largest
    for num in arr:
        if num > largest:
            second_largest = largest
            largest = num
        elif num != largest and num > second_largest:
            second_largest = num

    # Step 5: Print result
    if second_largest == -1:
        print("No second largest number")
    else:
        print("Second largest number is:", second_largest)
