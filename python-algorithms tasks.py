# TASK 1 - Create a variable that is the sum of two numbers
print(1)
a=2
b=5
sum = a + b
print(sum)

 
# TASK 2 - Create an array and then create a new variable that is equal to the last element in the array
array = [10, 20, 30, 40, 50]
last_element = array[-1]
print(last_element)

 
# TASK 3 - Create a conditional statement that will log "success" to the console with a truthy statement, and it will also log "error" with a falsely statement
a = 25
b = 15
if a > b:
     print("success") 
if b < a:
     print("error")
a = 20
b = 30
if a > b:
     print("error")
# TASK 4 - Create a loop that will log to the console exactly 4 times
#loop that runs 4 times
 
Cart = ["sweater", "shirt", "pants", "shoes"]
for eachitem in Cart:
    print(Cart)


#task 5 - Create a function called max that returns the biggest number in a given array
def max(numbers):
    max_num = numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
    return max_num
print(max([1,27,1,5]))


#task 6 - Create a function called sum that returns the sum of numbers from a given array
def sum(numbers):
    total = 0
    for num in numbers:
        total += num
    return total
print(sum([3,25,33,4]))


# task 7 - Create a function called reverseString that reverses a string and returns the reversed string
string = ("Como estás!")
reversed_string = ''.join(reversed(string))
print(reversed_string)

#task 8 - Create a function called reverseArray that reverses the order of elements in an array and returns it
def reverseArray(arr):
    return arr[::-1]
original_array = ["Bleach, Fabuloso, Pine-sol, Ajax"]
reversed_array = reverseArray(original_array)
print(reversed_array)




"""
TASK 6 - Create a function called sum that returns the sum of numbers from a given array
 
Examples:
 
sum([1,2,3,4]);
 
Output: 10
 
sum([32.7, -45.5, 0, 31])
 
Output: 18.2
"""
 
"""
TASK 7 - Create a function called reverseString that reverses a string and returns the reversed string
 
Examples:
 
reverseString("Hello world")
 
Output: "dlrow olleH"
 
reverseString("My name is Collin")
 
Output: "nilloC si eman yM"
"""
 
"""
TASK 8 - Create a function called reverseArray that reverses the order of elements in an array and returns it
 
Examples:
 
reverseArray([1,2,3,4,5])
 
Output: [5,4,3,2,1]
 
reverseArray(["Hello", "my", 5, true])
 
Output: [true, 5, "my", "Hello"]
"""
 
 
"""
TASK 9 - Create a function called sortNumbers that orders an array of
integers, floating point, or negative numbers from smallest to greatest and returns the array
 
Examples:
 
sortNumbers([5,7,2,8])
 
Output: [2,5,7,8]
 
sortNumbers([-3, 4.5, 2.1, -67, 987])
 
Output: [-67, -3, 2.1, 4.5, 987]
"""
 
"""
TASK 10 - Create a function called firstOccurrence that searches for a specific number and it's
first occurrence in an array, if the number is found, return
the index that the number is at. if it is not found, return "Number not found". The function
should have two parameters: an array and a number to search for
 
Examples:
 
firstOccurrence([1,3,7,2, -4], 7)
 
Output: "First occurrence of 7 was found at index 2"
 
firstOccurrence([-3, 3, 3, 6, 1], 3)
 
Output: "First occurrence of 3 was found at index 1"
 
firstOccurrence([3.7, -2, 6, 90, 1], 798)
 
Output: "798 was not found"
"""