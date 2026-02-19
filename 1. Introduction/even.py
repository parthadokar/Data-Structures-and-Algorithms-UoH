def count_even(numbers):
    result = 0
    for x in numbers:
        if x % 2 == 0:
            result += 1
    return result

print(count_even([1,2,3]))
print(count_even([4,2,3,9,8]))
print(count_even([1,2,3,4,5,6,7,8,9,20]))