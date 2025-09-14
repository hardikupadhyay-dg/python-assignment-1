# This program generates a list of squares of numbers from 1 to 20 using map and lambda function
numbers = list(range(1, 21))  

squares = list(map(lambda x: x**2, numbers))

print(f'the list of squares is',squares)
