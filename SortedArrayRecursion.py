def sorted_recursion(lst, index = 0):
    if len(lst) <= 1:
        return True
    
    if index == len(lst) - 1:
        return True
    
    if lst[index] > lst[index + 1] :
        return False 
    
    return sorted_recursion(lst, index + 1)

numbers1 = [1, 2, 3, 4, 5]
print("List:", numbers1)
print("Is sorted?: ", sorted_recursion(numbers1))

numbers2 = [1, 2, 3, 4, -8]
print("List:", numbers2)
print("Is sorted?: ", sorted_recursion(numbers2))

numbers3 = [13, 19, 1 , 2, 3]
print("List:", numbers3)
print("Is sorted?: ", sorted_recursion(numbers3))