# This program says hello and asks for my name.

# print('Hello, world!')
# print('What is your name?')  # Ask for their name.
# my_name = input('>')
# print('It is good to meet you, ' + my_name)
# print('The length of your name is:')
# print(len(my_name))
# print('What is your age?')  # Ask for their age.
# my_age = input('>')
# print('You will be ' + str(int(my_age) + 1) + ' in a year.')

# spam = input()
# if int(spam) == 1:
#     print('Hello')
# elif (int(spam) == 2):
#     print('Howdy')
# else:
#     print('Greetings!')

# total = 0
# for num in range(101):
#     total = total + num
#     print(total)  

# print('Hello!')
# for i in range(5):
#     print('On this iteration, i is set to ' + str(i))
# print('Goodbye!')

# import random
# for i in range(5):
#     print(random.randint(1, 15))

# import sys

# while True:
#     print('Type exit to exit.')
#     response = input('>')
#     if response == 'exit':
#         sys.exit()
#     print('You typed ' + response + '.')

# # This is a guess the number game.
# import random
# secret_number = random.randint(1, 20)
# print('I am thinking of a number between 1 and 20.')

# # Ask the player to guess 6 times.
# for guesses_taken in range(1, 7):
#     print('Take a guess.')
#     guess = int(input('>'))

#     if guess < secret_number:
#         print('Your guess is too low.')
#     elif guess > secret_number:
#         print('Your guess is too high.')
#     else:
#         break  # This condition is the correct guess!

# if guess == secret_number:
#     print('Good job! You got it in ' + str(guesses_taken) + ' guesses!')
# else:
#     print('Nope. The number was ' + str(secret_number))

# for i in range(1,10+1):
#     print(i)

# def counter():
#     i=1
#     while(i<=10):
#         print(str(i))
#         i=i+1

# counter()

# spam = print('Hello!')
# print(spam)
# # This will print 'Hello!' and assign None to spam, since print() returns None.

# print('H', end=',')
# print() #print new line
# print('T', end='.')

# print('cats', 'dogs', 'mice', sep=',')

# def spam():
#     print(eggs)  # ERROR!
#     eggs = 'spam local'
   
# eggs = 'global'
# spam()

# def spam(divide_by):
#     try:
#         # Any code in this block that causes ZeroDivisionError won't crash the program:
#         return 42 / divide_by
#     except ZeroDivisionError:
#         # If ZeroDivisionError happened, the code in this block runs:
#         print('Error: Invalid argument.')

# print(spam(2))
# print(spam(12))
# print(spam(0))
# print(spam(1))

# import time, sys
# indent = 0  # How many spaces to indent
# indent_increasing = True  # Whether the indentation is increasing or not

# try:
#     while True:  # The main program loop
#         print(' ' * indent, end='')
#         print('********')
#         time.sleep(0.1) # Pause for 1/10th of a second.

#         if indent_increasing:
#             # Increase the number of spaces:
#             indent = indent + 1
#             if indent == 20:
#                 # Change direction:
#                 indent_increasing = False
#         else:
#             # Decrease the number of spaces:
#             indent = indent - 1
#             if indent == 0:
#                 # Change direction:
#                 indent_increasing = True
# except KeyboardInterrupt:
#     sys.exit()

# def collatz(number):
#     if (number%2 ==0):
#         print(number//2, end=' ')
#         return number//2
#     else:
#         print(3*number +1, end=' ')
#         return 3*number +1

# i = int(input('>'))
# while (i!=1):
#     i = collatz(i)

# try:
#     num = int(input("Enter a positive number: "))
#     if num <= 0:
#         raise Exception("Number must be positive")
#     print("You entered:", num)
# except Exception as e:
#     print("Error:", e)

# age = -1
# assert age >= 0, "Age cannot be negative" #returns error statement
# age = 1
# assert age >= 0, "Age cannot be negative" #nothing happens, code executes normally

# import logging
# logging.basicConfig(level=logging.DEBUG, format='%(asctime)s -  %(levelname)s -  %(message)s')
# logging.debug('Start of program')

# def factorial(n):
#     logging.debug('Start of factorial(' + str(n) + ')')
#     total = 1
#     for i in range(n + 1):
#         total *= i
#         logging.debug('i is ' + str(i) + ', total is ' + str(total))
#     logging.debug('End of factorial(' + str(n) + ')')
#     return total

# print(factorial(5))
# logging.debug('End of program')


import random

messages = ['It is certain',
    'It is decidedly so',
    'Yes definitely',
    'Reply hazy try again',
    'Ask again later',
    'Concentrate and ask again',
    'My reply is no',
    'Outlook not so good',
    'Very doubtful']

print('Ask a yes or no question:')
input('>')
print(messages[random.randint(0, len(messages) - 1)])
