# Write a function to calculate the square of a number.
# a square of a number is the nuber two times
def square(number):
    return 5 * 5
result= square(5)
print(result)


# Write a function that takes two numbers and returns their average.
# Average is the sum of the values divided by 2
def average(num1, num2):
    return num1 + num2 / 2

result = average(60,4)
print(result) #(60 +4)/2


# Write a function that checks if a number is even or odd.
def odd_or_even(number):
    if number % 2 == 0:
        return "even" #this means when the number is divided by zero the it has no remainder
    else:
        return "odd" # this means when the number is divided by zero it has a remainder

num1 = 7
result1 = odd_or_even(num1)
print(result1) #odd

num2 = 12
result2 = odd_or_even(num2)
print(result2) #even

 #reference 
 #class notes