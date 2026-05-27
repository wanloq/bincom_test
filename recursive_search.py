

while True:
    try:
        target = int(input("Please enter a number:"))
        break
    except ValueError:
        print("That is not a number")

# the function takes an array of numbers, the number to be searched from the array, the lowest possible number and the highest possible number as parameters then returns 
def recursive_search(arr, target, left, right):
    if left > right:
        return -1

    mid = (left + right) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] > target:
        return recursive_search(arr, target, left, mid - 1)
    else:
        return recursive_search(arr, target, mid + 1, right)


numbers = [1,2,3,4,5,6,7,8,9]

if target > len(numbers):
    print("7. Number not found")
else:
    print("7. Number found at index: ", recursive_search(numbers, target, 0, len(numbers)))