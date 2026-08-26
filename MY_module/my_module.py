#print("Hello python")

""" print("Hello")
print("I am learning Python")
print("It is easy") """

""" name = "Mila"
print(name) """

""" name = "Mila"
age = 33
print(name, age) """

""" a = 17
b = 5
result = a % b
print(result) """

""" age = int(input())
if age >= 18:
    print("Adult")
else:
    print("Minor")
         """

""" number = int(input())
if number >0:
    print("positive")
elif number <0:
    print("negative")
else:
    print("zero") """

""" age = int(input("How old are yoy?"))
if age >= 18 and age <= 65:
    print("Working age")
else:
    print("Not working age") """

#If the number is between 10 and 20 OR equal to 50, print:

""" number = int(input("Give me a number?"))
if number >= 10 and number <= 20 or number ==50:
    print("Accepted")
else:
    print("Rejected") """
""" password = "python"
user_password = input("Give me a password?")
if password != user_password:"
    print("wrong password")
else:
    print("Correct password")
 """

""" age = int(input("How old are you?"))
if age >= 18:
        print("Adult")
        if age >= 65:
                print("Adult + Senior")
else:
        print("Minor") """
""" number = 10
while number >=1:
    print(number)
    number = number - 1 """
""" number = int(input("Give me a number"))
while number >=0:
    if number % 2 == 0:
        print(number)
    number = number -1 """
""" number = 1
while number <=10:
    print(number)
    if number == 7:
        break
    number = number +1
     """

number = 0
while number <= 10:
    number = number + 1
    if number == 5:
        continue
    
    print(number)
    
    