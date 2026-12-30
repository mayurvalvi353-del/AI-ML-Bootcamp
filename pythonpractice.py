'''print("Hello World")
print("How are you ?"); print("Hii")

print("Line test"); print("No this will not work")

print("This is demo of print", end="***")
print("\n \tThis", "is", "the", "demo", "of", "print", sep=" ")
print("House-"*5)
print("*"*20)

name = "Mayur"
profession = "Python Developer"
experience = 3
print("Hello, My Name is", name, ". I am a", profession, "professionally and I have around", experience, "months experience in it.")

x = 5
print("x :", x)
print("Type of x :", type(x))
x = "Hello World"
print("x :", x)
print("Type of x :", type(x))
x = 20.5
print("x :", x)
print("Type of x :", type(x))
x = 1j
print("x :", x)
print("Type of x :", type(x))
x = ["apple", "banana", "cherry"]
print("x :", x)
print("Type of x :", type(x))
x = ("apple", "banana", "cherry")
print("x :", x)
print("Type of x :", type(x))
x = {"name" : "John", "age" : 36}
print("x :", x)
print("Type of x :", type(x))
x = {"apple", "banana", "cherry"}
print("x :", x)
print("Type of x :", type(x))
x = frozenset({"apple", "banana", "cherry"})
print("x :", x)
print("Type of x :", type(x))
x = True
print("x :", x)
print("Type of x :", type(x))
x = b"Hello"
print("x :", x)
print("Type of x :", type(x))
x = bytearray(5)
print("x :", x)
print("Type of x :", type(x))
x = memoryview(bytes(5))
print("x :", x)
print("Type of x :", type(x))
x = None
print("x :", x)
print("Type of x :", type(x))

x = 10
y = 14

z = x + y
print(z)

z = x - y
print(z)

z = x * y
print(z)

z = x / y
print(z)

z = y / z
print(z)

z = y // x
print(z)

z = y % x
print(z)

print(5 ** 2)
print(3 ** 5)

a = 10
b = 15

print("a == b :", a == b)
print("a < b :", a < b)
print("a > b :", a > b)
print("a <= b :", a <= b)
print("a >= b :", a >= b)

a = 10
b = 12
c = 14

print(a is 10)
print(a is 12)
print(a is not 10)
print(a is not 12)

name = input("Please enter your name : ")
print("Hello,", name)

x = int(input("Enter first value for sum : "))
y = int(input("Enter second value for sum : "))
z = x + y
print("Sum :", z)

x = input("Enter first value for sum : ")
y = input("Enter second value for sum : ")
z = int(x) + int(y)
print("Sum :", z)

x = input("Enter first value : ")
# a variable is assigned as x for storing the first value which will taken as input.
y = input("Enter second value : ")
# same a variable as y is assigned for storing the second value which will taken as input. 
z = int(x) * int(y)
# a variable z is assigned to store the result of multiplication & int is written to perform type conversion in both the values.
print("Product :", z)
# displays the result of multiplication

print("2 == 2 :", 2==2)
print("2 == 2. :", 2==2.)
print("'abc' == 'abc' :", 'abc' == 'abc')
abc = 2
print('abc' == abc)
print(2 == abc)
print(1 == abc)
abc = 0
print(1 == abc)

age = int(input("Enter the Age : "))
if age >= 21 :
    print("Eligible for Marriage!"

num = -5
if num > 0 :
    print("The number is positive.")
elif num == 0 :
    print("The number is Zero.")
else :
    print("The number is negative.")

num = 5
if num % 2 == 0 :
    print("The number is even.")
else : 
    print("The number is odd.")

marks = 45
if marks >= 40 :
    print("Pass")
else :
    print("Fail")

a = 25

if a > 0 :
    print("Positive number.")
elif a == 0 :
    print("Zero.")
else :
    print("Negative number.")

a = 25
if a % 3 == 0 and a % 5 == 0 :
    print("The number is divisible by both 3 & 5.")
else : 
     print("The number is not divisible by both 3 & 5.")

marks = int(input("Enter the marks :"))
if marks >= 90 :
    print("A grade")
elif 75<=marks<=89 :
    print("B grade")
elif 50<=marks<=74 :
    print("C grade")
else :
    print("F grade")


num = 1

while num <= 5:
    print(num)
    num += 1

num = 2

while num <= 10 :
    if num % 2 == 0 :
        print(num)
    num += 1

while num <= 10 :
    print(num)
    num += 2

num = 1
while num <= 9 :
    if num % 2 != 0 :
        print(num)
    num += 1

num = 10
while num >= 1 :
    print(num)
    num -= 1

sum = 0
num = 1
while num <= 10 :
    sum += num
    num += 1
print("Sum :", sum)

num = 1
while num <= 10 :
    print(num * 5)
    num += 1

num = 1
while num <= 10 :
    if num > 5 :
        print(num)
    num += 1

num = 1
while num <= 20 :
    if num % 3 == 0 :
        print(num)
    num += 1

factorial = 1
num = 5
while num >= 1 :
    factorial *= num
    num -= 1
print("Factorial of 5 :", factorial)

#Program to find the greater of two numbers entered by the user.
num1 = int(input("Enter the First number : "))
num2 = int(input("Enter the Second number : "))

if num1 > num2 :
    print("The Largest number is", num1)
else :
    print("The Largest number is", num2)

# Program to find the largest of three numbers.
num1 = int(input("Enter the First Number : "))
num2 = int(input("Enter the Second Number : "))
num3 = int(input("Enter the Third Number : "))

largest_num = num1

if num2 > num1 :
    largest_num = num2
if num3 > num2 :
    largest_num = num3 

print("The Largest Number : ", largest_num)

#Program to check whether a person is eligible to vote based on age.
age = 22
if age >= 18 :
    print("Eligible!")
else :
    print("Not Eligible!")

#Program to print numbers from 1 to 10 using a while loop.
i = 1
while i <= 10 :
    print(i)
    i += 1

#Program to print all even numbers from 1 to 20 using a while loop.
i = 1
while i <= 20 :
    if i % 2 == 0 :
        print(i)
    i += 1

#Program to display the multiplication table of a number entered by the user.
m = int(input("Enter the number to print the table : "))
i = 1
while i <= 10 :
    print(m,"X",i,"=",m*i)
    i += 1

#Program to check whether a number is divisible by both 3 and 5.
m = int(input("Enter the number : "))
if m % 3 == 0 and m % 5 == 0 :
    print(m,"is divisible by both 3 and 5.")
else :
    print(m,"is not divisible by both 3 and 5.")

#Program to accept five numbers and find their total using a while loop.
i = 1
sum = 0
while i <= 5 :
    m = int(input("Enter the number : "))
    sum += m
    i += 1
print("The Total of numbers :", sum)

#Program to print numbers from 10 down to 1 using a while loop.
i = 10
while i >= 1 :
    print(i)
    i -= 1

num = 76543
result = 0
while num > 0 :
    temp = num % 10
    result = (result*10) + temp
    num //= 10
print(result)

for count in range(100) :
    print(count)

for count in range(1, 10) :
    if count % 2 != 0 :
        print(count)

for count in range(10, 0, -1) :
    print(count)

sum = 0
for count in range(1, 11) :
    sum += count
print(sum)

for count in range(1, 11) :
    print(f"5 X {count} = {5*count}")

for count in range(1, 21):
    if count % 3 == 0 :
        print(count)

factorial = 1
for count in range(1, 6):
    factorial *= count
print(factorial)

#Program to count the number of digits in 98765.
n = 98765
count = 0
while n > 0 :
    count += 1
    n //= 10
print(count)

#Program to calculate the sum of digits of 12345.
n = 12345
sum = 0
while n > 0 :
    temp = n % 10
    sum += temp
    n //= 10
print(sum)

#Program to print numbers from 1 to 10 but stop when the number reaches 7.
n = 1
while n <= 10 :
    print(n)
    if n == 7 :
        break
    n += 1

#Program to print numbers from 1 to 10, skipping multiples of 3.
n = 1
while n <= 10 :
    if n % 3 != 0 :
        print(n)
    n += 1

#Program to calculate the average of 5 numbers using a while loop.
n = 1
sum = 0
while n <= 5 :
    num = float(input("Enter the number : "))
    sum += num
    n += 1
average = sum / 5
print("The Average of the numbers : ",average)

#Program to find the largest number from 5 user inputs using a while loop.
n = 1
largest_number = 0
while n <= 5 :
    num = int(input("Enter the number : "))
    if largest_number == 0 or largest_number < num:
        largest_number = num
    n += 1
print(largest_number)

#Program using a for loop to print numbers from 1 to 5.
for i in range(1, 6) :
    print(i)

#Program to print even numbers from 2 to 10 using a for loop.
for i in range(1, 11) :
    if i % 2 == 0 :
        print(i)

#Program to print odd numbers from 1 to 9 using a for loop.
for i in range(1, 10) :
    if i % 2 != 0 :
        print(i)

#Program to print numbers from 10 down to 1 using a for loop.
for i in range(10, 0, -1) :
    print(i)

#Program to calculate the sum of numbers from 1 to 10 using a for loop.
sum = 0
for i in range(1, 11):
    sum += i
print(sum)

#Program to print the multiplication table of 5 using a for loop.
for i in range(1, 11) :
    print(f"5 X {i} = {5*i}")

#Program to print each item from the list ["Apple", "Banana", "Mango"].
fruits = ["Apple", "Banana", "Mango"]
for i in fruits :
    print(i)

#Program to print each character of the string "Python" using a for loop.
text = 'Python'
for i in text :
    print(i)

#Program to print numbers from 1 to 20 that are divisible by 3.
for i in range(1, 21) :
    if i % 3 == 0 :
        print(i)

#Program to find the factorial of 5 using a for loop.
factorial = 1
for i in range(1, 6):
    factorial *= i
print(factorial)

#Program to count the number of vowels in the string "programming".
string = 'programming'
vowels_count = 0
for i in string :
    if i == 'a' :
        vowels_count += 1
    elif i == 'e' :
        vowels_count += 1
    elif i == 'i' :
        vowels_count += 1
    elif i == 'o' :
        vowels_count += 1
    elif i == 'u' :
        vowels_count += 1
    else :
        continue
print("number of vowels in the string programming :", vowels_count)

#Program to print only positive numbers from [-3, 5, -1, 8, 0, 4].
num = [-3, 5, -1, 8, 0, 4]
for i in num :
    if i > 0 :
        print(i)

#Program to print numbers from 1 to 10 but skip multiples of 3 using continue.
for i in range(1, 11) :
    if i % 3 == 0 :
        continue
    print(i)

#Program to calculate the average of [70, 80, 90, 60, 100] using a for loop.
num = [70, 80, 90, 60, 100]
sum = 0
for i in num :
    sum += i

average = sum/(len(num))
print(average)

num = 0
while num < 10 :
    num += 1
    if num == 5 :
        continue
    else :
        print(num)

i = 1
while i <= 10 :
    if i % 7 == 0 :
        break
    else :
        print(i)
    i += 1

i = 0
while i < 10 :
    i += 1
    if i % 2 == 0 :
        continue
    else :
        print(i)

#Program to print numbers from 1 to 10 and stop the loop when the number reaches 6 using break.
i = 1
while i <= 10 :
    if i == 6 :
        break
    else :
        print(i)
    i += 1

#Program to print numbers from 1 to 10 but skip number 5 using continue.
i = 0
while i < 10 :
    i += 1
    if i == 5 :
        continue
    else :
        print(i)

#Program to print numbers from 1 to 10 and stop when the number is divisible by 7.
i = 1
while i <= 10 :
    if i % 7 == 0 :
        break
    else :
        print(i)
    i += 1
#Program to print numbers from 1 to 10, skipping all even numbers.
i = 0 
while i < 10 :
    i += 1
    if i % 2 == 0 :
        continue
    else :
        print(i)

#Program to search for the number 8 in a list and stop when it is found.
num = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for i in num :
    if i == 8 :
        break
    else :
        print(i)

#Program to print only positive numbers and skip negative numbers.
num = [1, -1, 2, -2, 3, -3, 4, -4, 5, -5, 10, -10]
for i in num :
    if i < 0 :
        continue
    else : 
        print(i)

#Program to print numbers from 1 to 20 but skip multiples of 3.
for i in range(1, 21) :
    if i % 3 == 0 :
        continue
    else :
        print(i)

#Program to stop searching when the first negative number is found.
num = [1, 2, 3, 4, 5, -5, 6, -6, 7, 8, 9, 10]
for i in num :
    if i < 0 :
        break
    else :
        print(i)

#Program to print all numbers except 0 from a list.
num = [1, 3, 5, 2, 4, 6, 0, 10, 8, 12, 11, 13, 14, 16, 20]
for i in num :
    if i == 0 :
        continue
    else :
        print(i)

numbers = [10, 20, 30 , 40, 50]
print(numbers)
print(type(numbers))

print("First element of numbers :", numbers[0])
print("Second element of numbers :", numbers[1])
print("Third element of numbers :", numbers[2])
print("Fourth element of numbers :", numbers[3])
print("Fifth element of numbers :", numbers[4])

numbers[1] = 100
print(numbers)
print(f'second element : {numbers[1]}')

numbers[0] = numbers[2]
print(f"First element : {numbers[0]}")
print(len(numbers))

myList = ['One', 2, 3.5, True, False, [1, 2, 3]]
print(len(myList))
print(myList)
myList[0] = 1
print(myList)
print(type(myList))

print(len(myList))
del myList[0]
print(len(myList))

print(myList[0])
print(myList[3])

del myList
print(myList)

print(myList[-1])

print(myList[-2])

list = [1, 2, 3, 4, 5]
print(list)
print(len(list))

list.append(6)

print(list)
print(len(list))

list.insert(0, 0)

print(list)
print(len(list))

list = [1, 2, 3, 4, 5]

for i in range(len(list)) :
    print("Element :", list[i])

for i in range(len(list)) :
    print(f'list[{i}] -> {list[i]}')

my_list = []

for count in range(1, 11) :
    my_list.append(count)
print(my_list)

for index in range(len(my_list)) :
    my_list[index] = my_list[index] + 10
print(my_list)

a = 10
b = 20

#1 ----------
#b = a + b
#a = b - a
#b = b - a 

#2 ----------
#c = b
#b = a
#a = c

#3 ----------
#b = a * b
#a = b // a
#b = b // a

a, b = b, a

print(a)
print(b)

#
# list = [8, 10, 6, 2, 4]
list = [2, 4, 8, 6, 10]
count = 0
swapped = True
for index1 in range(len(list)-1) :
    swapped = False
    for index in range(len(list)-(index1 + 1)) :
        count += 1
        if list[index] > list[index + 1] :
            list[index], list[index + 1] = list[index + 1], list[index]
    if swapped == False :
        break
print(list)
print(f"Loop ran for {count} times.")

while swapped :
    swapped = False
    for i in range(len(list) - 1) :
        count += 1
        if list[i] > list[i + 1] :
            swapped = True
            list[i], list[i + 1] = list[i + 1], list[i]

print(list)
print(f"Loop ran for {count} times.")

#Program to create a list of numbers and create a new list containing only the numbers greater than 10.
numbers = [1, 2, 3, 5, 10, 12, 13, 11, 18, 20, 22]
num = []
for i in range(len(numbers)) :
    if numbers[i] > 10 :
        num.append(numbers[i])
print(num)

#Program to create a list of student marks and calculate the average marks.
marks = [22, 39, 42, 25, 55, 34, 47, 49, 30]
sum = 0
for i in marks :
    sum += i
average = sum/(len(marks))

print(average)

#Program to create a list of numbers and count how many numbers are greater than 50.
num = [1, 12, 23, 34, 45, 56, 67, 78, 89, 100, 102, 113, 124, 135, 146, 150]
count = 0
for i in num :
    if i > 50 :
        count += 1
print(count)

#Program to create a list of numbers and reverse the list using reverse().
my_list = ['n', 'o', 'h', 't', 'y', 'P']
my_list.reverse()
print(my_list)

#Program to create a list of numbers and calculate their sum using sum().
num = [1, 2, 3, 4, 5]
total = sum(num)
print(total)

#Program to create a list of numbers and find the smallest number using min().
num = [1, 2, 3, 4, 5]
smallest = min(num)
print(smallest)

#Program to create a list and remove the last element using pop().
num = [1, 2, 3, 4, 5]
num.pop()
print(num)

#Program to create a list of numbers and find the largest number using max().
num = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
maximum = max(num)
print(maximum)

#Bubble Sort
my_list = [8, 10, 6, 2, 4]
for i in range(len(my_list) - 1) :
    for index in range(len(my_list) - 1) :
        if my_list[index] > my_list[index + 1] :
            my_list[index], my_list[index + 1] = my_list[index + 1], my_list[index]
print(my_list)

list_1 = [1]
list_2 = list_1
list_1[0] = 2
print(list_2)

list = []
for i in range(0, 500) :
    list.append(i + 1)

#175 - 450
new_list = list[174:450]
print(new_list)

my_list = [10, 8, 6, 4, 2]
my_list1 = my_list[:]
print("21 in my_list :", 21 in my_list)
print("2 in my_list :", 2 in my_list)

print(my_list1)
my_list1[2] = 18
print("21 in my_list :", 21 in my_list)
print("2 in my_list :", 2 in my_list)
print("18 in my_list :", 18 in my_list)

row = []
for i in range(8) :
    row.append("WHITE_PAWN")
print(row)
print(len(row))

row = ["WHITE_PAWN1" for i in range(8)]
print(row)
print(len(row))

squares = [x**2 for x in range(10)]
print(squares)

squares = [x**2 for x in range(11)]
print(squares)

squares = [x**2 for x in range(1, 11)]
print(squares)

twos = [2**i for i in range(11)]
print(twos)

squares = [x**2 for x in range(11)]

odds = [x for x in squares if x % 2 != 0]
print(odds)

for element in squares :
    print(element)

list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

print(list[0][0])
print(list[0][1])
print(list[2][1])
print(list[3][3])

board = []
for i in range(8) :
    row = ["EMPTY" for i in range(8)]
    board.append(row)

#print(board)

board[0][0] = "ROOKS"
board[0][7] = "ROOKS"
board[7][0] = "ROOKS"
board[7][7] = "ROOKS"

board[0][1] = "KNIGHT"
board[0][6] = "KNIGHT"
board[7][1] = "KNIGHT"
board[7][6] = "KNIGHT"

print(board)

temps = [[h for h in range(24)] for d in range(31)]
print(temps) 
sum = 0

for i in range(len(temps)) :
    sum += temps[i][11]
average = sum / len(temps)
print(average)

greater = -9999999

for row in range(len(temps)) :
    for col in range(24) :
        if greater < temps[row][col] :
            greater = temps[row][col]
print(greater)

def message() :
    print("Enter a value : ")

#print("Enter a value : ")
#message()
#a = int(input())
#message()
#print("Enter a value : ")
#b = int(input())
#message()
#print("Enter a value : ")
#c = int(input())

def greet(name) :
    print("Hello,", name)

name = input("Enter your Name : ")
greet(name)

def greetwithdetails(name, rollNo) :
    print("Hello, Roll Number", rollNo, name)

name = input("Enter your name : ")
rollNo = input("Enter your Roll Number : ")
greetwithdetails(name, rollNo)

def message(what, number) :
    print("Enter", what, "number", number)
message("telephone", 11)
message("price", 5)
message("number", "number")

message(number = 11, what = "telephone")

def adding(a, b, c) :
    print(a, "+", b, "+", c, "=", a+b+c)

adding(1,2,3)
adding(c = 1, b = 2, a = 3)
adding(1, b = 2, c = 3)
adding(a = 1, b = 2, c = 3)

def happy_new_year(wishes = True) :
    print("One......")
    print("Two......")
    print("Three......")
    if not wishes :
        return
    print("Happy new Year!")

happy_new_year()

happy_new_year(False)

def greet():
    print(1)
    print(2)
    print(3)
    return
    print(4)

greet()

def sum(a, b) :
    return a + b
result = sum(11, 5)
print(result)

def sum(a, b, c, d, e) :
    return [a, b, c, d, e]
result = sum(11, 15, 17, 20, 23)
print(result)
print(result[0])
print(result[1])
print(result[2])
print(result[3])
print(result[4])

value = None
if value == None :
    print("Sorry, you don't carry a value.")
print(type(value))

def hello(check) :
    if check is True :
        return
result = hello(False)
print(result)

result = hello(True)
print(result)

def strange_function(n) :
    if n % 2 == 0 :
        return True
print(strange_function(2))
print(strange_function(1))

def strange_list_fun(n):
    strange_list = []
    for i in range(0, n) :
        strange_list.insert(0, i)
    return strange_list

print(strange_list_fun(5))

def greet():
    print("Hello, Python!")

greet()

def welcome(name) :
    print("Welcome", name, "!")

welcome("Mayur")

def multiply(a, b) :
    return a*b
print(multiply(5,2))

def square(n) :
    return n*n
print(square(4))

def is_even(n) :
    if n % 2 == 0 :
        print(n, "is an even number.")
    else :
        print(n, "is not an even number.")

is_even(4)

def scope_test():
    x = 123
scope_test()
print(x)

def my_fuction():
    print("Do I know that variable ?", var)
var = 1
my_fuction()
print(var)

var = 2
def mult_by_var(x):
    return x*var
print(mult_by_var(7))

var = 7 
def mult(x):
    var = 5
    return x*var
print(mult(7))

def my_function():
    global var
    var = 2
    print("Do I know that variable ?", var)
var = 1
my_function()
print(var)

var = 2
print(var)
def return_var():
    global var
    var = 5
    return var
print(return_var())
print(var)

def my_function(n):
    print("I got", n)
    n += 1
    print("I have", n)
var = 1
my_function(var)
print(var)

def my_function(my_list_1):
    print("Print #1 :", my_list_1)
    print("Print #2 :", my_list_2)
    my_list_1 = [0, 1]
    print("Print #3 :", my_list_1)
    print("Print #4 :", my_list_2)
my_list_2 = [2, 3]
my_function(my_list_2)
print("Print #5 :", my_list_2)

def my_function(my_list_1):
    print("Print #1 :", my_list_1)
    print("Print #2 :", my_list_2)  
    my_list_1 = [0, 1]
    my_list_1.append(5)
    print("Print #3 :", my_list_1)
    print("Print #4 :", my_list_2)
    del my_list_1[0]
    print("Print #5 :", my_list_1)
    print("Print #6 :", my_list_2)

my_list_2 = [2, 3]
my_function(my_list_2)
print("Print #7 :", my_list_2)

tuple_1 = (1, 2, 3, 5, 8)
tuple_2 = 1., .5, .25, .125
tuple_3 = 1, 2, 4, 6, 8, 9, 10

print(tuple_1)
print(type(tuple_1))
print(tuple_2)
print(type(tuple_2))
print(tuple_3)
print(type(tuple_3))

my_tuple = 1, 10, 100, 1000
#my_tuple.append(10000)
#del my_tuple[1]
print(my_tuple)
print(my_tuple[0])
print(my_tuple[1])
print(my_tuple[2])
print(my_tuple[3])
print("Length of tuple is", len(my_tuple))

my_tuple1 = (10000, 100000)
my_tuple2 = my_tuple + my_tuple1
print(my_tuple2)
print("Length of my_tuple2 :", len(my_tuple2))

my_tuple2 = my_tuple2 + (12,)
print(my_tuple2)
print("Length of my_tuple2 :", len(my_tuple2)

my_tuple = (1, 10, 100, 1000)
print(my_tuple * 3)

check = 100 in my_tuple
print(check)

check = 200 in my_tuple
print(check)

check = 100 not in my_tuple
print(check)

check = 200 not in my_tuple
print(check)

tuple = (1, 2, 3, 4, 5)
print("---------------------")
for index in range(0, len(tuple)) :
    print(tuple[index])
print("---------------------")
for element in tuple :
    print(element)

my_tuple = 1, 2, "string"
print(my_tuple)
print(type(my_tuple))

my_list = [2, 4, 6]
print(my_list)
print(type(my_list))
tup = tuple(my_list)
print(tup)
print(type(tup))

var = 123

t1 = (1,)
t2 = (2,)
t3 = (3, var)

t1, t2, t3 = t2, t3, t1

print(t1, t2, t3)

dict = {
    "cat" : "meow",
    "dog" : "bhau",
    "cow" : "moo"
}

print(dict)
print(type(dict))
print(len(dict))

dict = {
    'a':"A",
    'a':"AA",
    'b':"B"
}
print(dict)
print(type(dict))
print(len(dict))

dictionary = {
    "cat" : "chat",
    "dog" : "chien",
    "horse" : "cheval"
}

#words = ["cat", "lion", "horse", "dog"]
words = dictionary.keys()
for word in words :
    if word in dictionary :
        print(word, "---->", dictionary[word])
    else :
        print(word, "is not in the dictionary.")
print(words)
print(type(words))

animals = {
    "cat" : "meow",
    "dog" : "bhaw", 
    "cow" : "moo"
}
print(animals.items())
print("------------------------")
for item in animals.items():
    print(item[0], ":", item[1])
print("------------------------")
print(animals.values())
print("------------------------")
for value in animals.values():
    print(value)

dictionary = {
    "cat" : "chat",
    "dog" : "chien", 
    "horse" : "cheval"
}

dictionary1 = dictionary
print("dictionary :", dictionary)
print("dictionary1 :", dictionary1)
dictionary["cat"] = "CAT"
print("-----------------------------")
print("dictionary :", dictionary)
print("dictionary1 :", dictionary1)
print("-----------------------------")
dictionary1 = dictionary.copy()
dictionary["cat"] = "CATTTT"
print("-----------------------------")
print("dictionary :", dictionary)
print("dictionary1 :", dictionary1)

dictionary = {
    "cat" : "chat",
    "dog" : "chien", 
    "horse" : "cheval"
}

dictionary["cat"] = "123"
print(dictionary)
dictionary["parrot"] = "456"
print("-----------------------------------------------")
print(dictionary)
del dictionary["cat"], dictionary["dog"]
print("-----------------------------------------------")
print(dictionary)
print("-----------------------------------------------")
pol_eng_dictionary = {"kwiat":"flower"}
pol_eng_dictionary.update({"gleba":"soil"})
print(pol_eng_dictionary)
print("-----------------------------------------------")
pol_eng_dictionary.popitem()
print(pol_eng_dictionary)

pol_eng_dictionary = {'zamek' : "castle", "woka" : "water", "gleba" : "soil"}

for key, value in pol_eng_dictionary.items():
    print("Pol/Eng ->", key, ":", value)

if "castle".lower() in pol_eng_dictionary :
    print("Yes")
else :
    print("No")

pol_eng_dictionary.clear()
print(pol_eng_dictionary)

name = input("Enter name (press enter to exit) : ")
marks = float(input("Enter marks : "))
a = {}
average = 0
while name:
    if name in a :
        a[name] += (marks,)
    else :
        a.update({name : (marks,)})
    if name :
        name = input("Enter name (press enter to exit) : ")
        if name :
            marks = float(input("Enter marks : "))

print(a)

for name, marks in a.items():
    print("Name :", name, "Average :", sum(marks)/len(marks))

name = input("Enter your name : ")
print("Hey,", name)

age = input("Enter your age : ")
print(f"You are {age} years old!")
#print(type(age))
if type(age) == str :
    print(f"You will live {85 - int(age)} Years more.")

value = int(input('Enter a natural number : '))
print(f"The reciprocal of {value} is {1/value}")

try :
    value = int(input('Enter a natural number : '))
    print(f"The reciprocal of {value} is {1/value}")
except :
    print("I don't know what to do.")

try :
    value = int(input('Enter a natural number : '))
    print(f"The reciprocal of {value} is {1/value}")
except ValueError :
    print("I don't know what to do.")
except ZeroDivisionError :
    print("Division by zero is not possible.")
except :
    print("I am not prepared for this.")

try :
    short_list = [1]
    one_value = short_list[0.5]
except:
    print("Float index is not possible.")

try :
    short_list = [1]
    short_list.append(2)
    short_list.depend(3)
except AttributeError :
    print("Error caught.")

temperature = input("Enter the temperature : ")

try :
    temperature = float(temperature)
    if isinstance(temperature, float) :
        if temperature > 0 :
            print("Above Zero.")
        elif temperature < 0 :
            print("Below Zero.")
        else :
            print("Only float values are allowed!")
except :
    print("Only float values are allowed!")

try :
    num = 10/5
    if num == 2 :
        raise AttributeError
except AttributeError :
    print("Attribute error is raised !")
except :
    print("Exception raised !")
else :
    print("This is else !")
finally :
    print("This is finally !")

import math

print(math.sin(math.pi/2))

import math

def sin(x) :
    if 2 * x == pi :
        return 0.9999
    else :
        return None
pi = 3.14
print(sin(pi/2))

print(math.sin(math.pi/2))

from math import pi, sin
print(sin(pi/2))

def sin(x) :
    if 2 * x == pi :
        return 0.9999
    else :
        return None
pi = 3.14
print(sin(pi/2))

import math as mathematics

print(mathematics.pi)
print(mathematics.sin(mathematics.pi/2))

from math import pi as PI, sin as sine

print(PI)
print(sine(PI/2))

import math

for name in dir(math) :
    print(name)

from math import pi, radians, degrees, sin, cos, tan, asin

ad = 90
ar = radians(ad)
ad = degrees(ar)
print(ad == 90)
print(ar == pi / 2.)
print(sin(ar) / cos(ar) == tan(ar))
print(asin(sin(ar)) == ar)

#Number Guessing Game - Mini Project
import random
attempts = 0
secret = random.randint(1, 100)
while True :
    guess = input("Enter the number you are guessing : ")
    if not guess.isdigit() :
        print("Please Enter a whole number between 1 to 100.")
        continue
    guess = int(guess)
    attempts += 1
    if guess < secret :
        print("Too low! Try again.")
    elif guess > secret :
        print("Too high! Try again.")
    else :
        print(f"Correct! You guessed it in {attempts} attempts.")
        break

'''
'''
#Mini Project - Calculator App
def main_menu() :
    print("-"*40)
    print("Please Choose an Option below :\n1. Addition\n2. Subtraction\n3. Multiplication\n4. Division\n5. Average\n6. Exit")
    print("-"*40)

def addition():
    sum = 0
    while True :
        num = int(input("Please Enter number (-1 to stop) : "))
        if num == -1 :
            break
        sum += num
    return sum

def subtract():
    num = int(input("Please Enter number (-1 to stop) : "))
    num2 = int(input("Please Enter number less than Previous number (-1 to stop) : "))
    difference = num - num2
    return difference

def multiply() :
    product = 1
    while True :
        num = int(input("Please Enter number (-1 to stop) : "))
        if num == -1 :
            break
        product *= num
    return product

def division():
    num = int(input("Please Enter the first number : "))
    num2 = int(input("Please Enter the Second number less than Previous number : "))
    if num == 0 :
         print("Error : Cannot Divide by zero.")
    else :
        quotient = num / num2
    return quotient

def average():
    numbers = []
    while True :
        num = int(input("Enter the number (-1 to stop) : "))
        if num == -1 :
            break
        numbers.append(num)
    avg = sum(numbers) / len(numbers)
    return avg
             

while True :
    main_menu()
    choice = int(input("Enter the choice (1, 2, 3, 4, 5, 6) : "))
    print("-"*40)

    if choice == 1 :
        result = addition()
        print("-"*40)
        print(f"Sum of all Values : {result}")

    if choice == 2 :
            result = subtract()
            print("-"*40)
            print(f"Difference of all Values : {result}")
    
    if choice == 3 :
            result = multiply()
            print("-"*40)
            print(f"Product of all Values : {result}")
    
    if choice == 4 :
                result = division()
                print("-"*40)
                print(f"Quotient of all Values : {result}")                

    if choice == 5 :
                result = average()
                print("-"*40)
                print(f"Average of all Values : {result}")
                    
    if choice == 6 :
         break'''

'''from random import random

for count in range(5) :
    print(random())

for count in range(5) :
    print(random()*100)

from random import random, seed

seed(0)

for i in range(5) :
    print(random()*100)

from random import randrange, randint

print(randrange(11), end = " ")
print(randrange(0, 11), end = " ")
print(randrange(0, 11, 1), end = " ")
print(randint(0, 11))

from random import choice, sample, seed

my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
seed(0)
print(choice(my_list))
print(sample(my_list, 5))
print(sample(my_list, 10))

from platform import platform, machine, processor, system, version
print(platform())
print(platform(1))
print(platform(0, 1))
print(machine())
print(processor())
print(system())
print(version())

from platform import python_implementation, python_version_tuple
print(python_implementation())
print(python_version_tuple())

for atr in python_version_tuple() :
    print(atr, end = ".")'''

#OOPS 

'''class MyFirstClass :
    pass

myFirstClassObj = MyFirstClass()  # () => default constructor'''
'''
() calls the constructor of the class, 
Constructor constructs the memory address to assign methods and properties defined in a class,
MyFirstClass - tells which data type's object should be created,
MyFirstClass() - collectively creates a object and stores a memory address 
= The memory address is given to the variable on left using assignment operator
myFirstClassObj is the variable storing the object's location, so this can be called 
as an Object now.
'''
'''
print("myFirstClassObj : ", myFirstClassObj)
print("type of myFirstClassObj : ", type(myFirstClassObj))

#Stack

stack = []

def push(val) :
    stack.append(val)

def pop():
    val = stack[-1]
    del stack[-1]
    return val

push(3)
print(stack)
push(2)
print(stack)
push(1)
print(stack)
print(pop())
print(stack)
print(pop())
print(stack)
print(pop())
print(stack)'''

'''class Stack :
    def __init__(self) :
        print("This is constructor from Stack!")
        self.stack_list = []

    def push(self, item) :
        self.stack_list.append(item)

    def pop(self) :
        deleted = self.stack_list[-1]
        del self.stack_list[-1]
        return deleted

    def print(self) :
        print(f"Stack : {self.stack_list}  Length : {len(self.stack_list)}")'''

'''print("---------------------------------------------")
stack = Stack()
stack.print()
stack.push(10)
stack.push(20)
stack.push(30)
stack.print()

val = stack.pop()
stack.print()
print("---------------------------------------------")

stack1 = Stack()
stack1.push(stack.pop())
stack1.print()
stack.print()'''

'''class Addingstack(Stack) :
    def __init__(self) :
        super().__init__()
        self.__sum = 0

    def get_sum(self) :
        return self.__sum

    def push(self, item) :
        self.__sum += item
        super().push(item)

    def pop(self) :
        item = self.stack_list[-1]
        self.__sum -= item
        return super().pop()

newAddingStackObj = Addingstack()
newAddingStackObj.push(100)
newAddingStackObj.push(200)
newAddingStackObj.push(300)
newAddingStackObj.print()
print(newAddingStackObj.get_sum())
newAddingStackObj.pop()
newAddingStackObj.print()
print(newAddingStackObj.get_sum())
newAddingStackObj.a = 20
newAddingStackObj.b = 30
print(newAddingStackObj.a)
#del newAddingStackObj.a
print(newAddingStackObj.a)
newAddingStackObj.a = 40
print(newAddingStackObj.a)
print(newAddingStackObj.b)
print("-----------------------------------")
print(f"obj.__dict__ : {newAddingStackObj.__dict__}")'''


'''class Student :
    count = 0
    def __init__(self) :
        Student.count += 1
        self.name = ""
        self.age = 0

    def print(self) :
        print(f"Name : {self.name}, Age : {self.age}")

ankit = Student()
ankit.name = "Ankit"
ankit.age = 20

print(ankit.__dict__)
print(f"Students created : {Student.count}")

abhishek = Student()
abhishek.name = "Abhishek"
abhishek.age = 21

print(abhishek.__dict__)
print(f"Students created : {Student.count}")

mayur = Student()
mayur.name = "Mayur"
mayur.age = 22

print(mayur.__dict__)
print(f"Students created : {Student.count}")

dhruv = Student()
dhruv.name = "Dhruv"
dhruv.age = 23

print(dhruv.__dict__)
print(f"Students created : {Student.count}")'''

'''class Student :
    __count = 0
    def __init__(self) :
        Student.__count += 1
        self.name = ""
        self.age = 0

    def print(self) :
        print(f"Name : {self.name}, Age : {self.age}")

ankit = Student()
ankit.name = "Ankit"
ankit.age = 20

print(ankit.__dict__)
print(f"Students created : {ankit._Student__count}")

abhishek = Student()
abhishek.name = "Abhishek"
abhishek.age = 21

print(abhishek.__dict__)
print(f"Students created : {abhishek._Student__count}")

mayur = Student()
mayur.name = "Mayur"
mayur.age = 22

print(mayur.__dict__)
print(f"Students created : {mayur._Student__count}")

dhruv = Student()
dhruv.name = "Dhruv"
dhruv.age = 23

print(dhruv.__dict__)
print(f"Students created : {dhruv._Student__count}")

print(Student.__dict__)'''

'''class Student :
    __count = 0
    def __init__(self, name, age) :
        if name == "" :
            name = "EmptyName"
        Student.__count += 1
        self.name = name
        self.age = age

    def print(self) :
        print(f"Name : {self.name}, Age : {self.age}")

ankit = Student("Ankit", 20)

print(ankit.__dict__)
print(f"Students created : {ankit._Student__count}")

abhishek = Student("Abhishek", 21)

print(abhishek.__dict__)
print(f"Students created : {abhishek._Student__count}")

try :
    mayur = Student()
    print(mayur.__dict__)

except :
    print("The mayur Object is not created yet!")

class Student :
    __count = 0
    def __init__(self, name, age) :
        if name == "" :
            name = "EmptyName"
        Student.__count += 1
        self.name = name
        self.age = age

    def print(self) :
        print(f"Name : {self.name}, Age : {self.age}")

ankit = Student("Ankit", 20)


abhishek = Student("Abhishek", 21)

print("Is name existing in ankit object :", hasattr(ankit, "name"))
print("Is name existing in abhishek object :", hasattr(abhishek, "name"))

if hasattr(ankit, "name") :
    print("Name :", ankit.name)
else :
    print("Name doesn't exist for Ankit!")

if hasattr(ankit, "abc") :
    print("Name :", ankit.abc)
else :
    print("abc doesn't exist for Ankit!")


print(f"{random()*10000000000000 :.0f}")
from random import random

customer = {}
customer["Account No."] = f"{random()*10000000000000 :.0f}"
for key, value in customer.items() :
    print(f"{key} : {value}")'''

'''
class MyClass :
    test = "This is a Test!"
    def __init__(self) :
        self.a = 0

    def method(self, b) :
        print("Method is executing for a :", self.a)
        self.b = b
        print("b :", self.b)
        self.a = self.a + self.b
        print("a :", self.a)
        self.second_method()

    def second_method(self):
        print("From Second method !")

    def visible(self):
        print("Visible !")

    def __hidden(self) :
        print("Hidden !")

obj = MyClass()
obj.a = 10

print(obj.__name__)
print(MyClass.__name__)
print(type(obj).__name__)

obj.method(1)

obj.visible()
try :
    obj.__hidden()
except :
    print("Failed to call hidden method !")
finally :
    obj._MyClass__hidden()  #Name Mangling

print(obj.__dict__)
print(MyClass.__dict__)

obj.c = 30
print("c :", obj.c)

obj1 = MyClass()
obj1.a = 100
obj1.method(2)

print(obj.__module__)
print(MyClass.__module__)

class SuperOne :
    pass

class SuperTwo :
    pass

class Sub(SuperOne, SuperTwo) :
    pass

print(SuperOne.__bases__)
print(SuperTwo.__bases__)
print(Sub.__bases__)

def printBases(cls):
    print("( ", end = '')
    for x in cls.__bases__ :
        print(x.__name__, end = ' ')
    print(')')

printBases(SuperOne)
printBases(SuperTwo)
printBases(Sub)

class MyClass :
    pass
obj = MyClass()
obj.a = 1
obj.b = 2
obj.i = 3
obj.ireal = 3.5
obj.integer = 4
obj.z = 5

def incIntsI(obj) :
    for name in obj.__dict__.keys():
        if name.startswith('i') :
            val = getattr(obj, name)
            if isinstance(val, int) :
                setattr(obj, name, val + 1)

print(obj.__dict__)
incIntsI(obj)
print(obj.__dict__)


class Star:
    def __init__(self, name, galaxy):
        self.name = name
        self.galaxy = galaxy

    def __str__(self):
        return f"Name : {self.name}, Galaxy : {self.galaxy}"

sun = Star("Sun", "Milky Way")
print(sun)


class Vehicle :
    pass

class LandVehicle(Vehicle) :
    pass

class TrackedVehicle(LandVehicle):
    pass

for cls1 in [Vehicle, LandVehicle, TrackedVehicle] :
    for cls2 in [Vehicle, LandVehicle, TrackedVehicle] :
        print(issubclass(cls1, cls2), end="\t")
    print()

my_vehicle = Vehicle()
my_landvehicle = LandVehicle()
my_trackedvehicle = TrackedVehicle()

for obj in [my_vehicle, my_landvehicle, my_trackedvehicle] :
    for cls in [Vehicle, LandVehicle, TrackedVehicle] :
        print(isinstance(obj, cls), end="\t")
    print()

class SampleClass :
    def __init__(self, val):
        self.val = val

obj_1 = SampleClass(0)
obj_2 = SampleClass(2)
obj_3 = obj_1

obj_3.val += 1

print(obj_1 is obj_2)
print(obj_2 is obj_3)
print(obj_3 is obj_1)

print(obj_1.val, obj_2.val, obj_3.val)

string_1 = "Mary had a little "
string_2 = "Mary had a little lamb"
string_1 += "lamb"
print(string_1 == string_2, string_1 is string_2)

class Vehicle :
    def __init__(self):
        self.type = ""
        self.registration = ""

class LandVehicle(Vehicle) :
    def __init__(self):
        super().__init__()
        self.wheelNumber = 0

car = LandVehicle()

class Vehicle :
    def __init__(self) :
        self.type = ""
        self.registration = ""

    def __str__(self):
        return f"Type : {self.type}, Registration : {self.registration}"

class LandVehicle(Vehicle) :
    def __init__(self):
        Vehicle.__init__(self)
        self.wheelnumber = 0

    def __str__(self):
        return super().__str__()+f", Wheels : {self.wheelnumber}"

car = LandVehicle()
car.type = "Road"
car.registration = "XG1567"
car.wheelnumber = 4

print(car)

#Muti Level Inheritance

class Level1 :
    variable_1 = 100
    def __init__(self):
        self.val_1 = 101
    def fun_1(self) :
        return 102

class Level2(Level1) :
    variable_2 = 200
    def __init__(self):
        super().__init__()
        self.val_2 = 201
    def fun_2(self) :
            return 202

class Level3(Level2) :
    variable_3 = 300
    def __init__(self):
        super().__init__()
        self.val_3 = 301
    def fun_3(self) :
           return 302

obj = Level3()
print(f"Level 1 : {obj.variable_1}, {obj.val_1}, {obj.fun_1()}")
print(f"Level 2 : {obj.variable_2}, {obj.val_2}, {obj.fun_2()}")
print(f"Level 3 : {obj.variable_3}, {obj.val_3}, {obj.fun_3()}")

# Multiple Inheritance

class SuperA :
    var_a = 10
    def fun_a(self) :
        return 11

class SuperB :
    var_b = 20
    def fun_b(self) :
        return 21

class Sub(SuperA, SuperB) :
    pass

obj = Sub()
print(f"SuperA : {obj.var_a}, {obj.fun_a()}")
print(f"SuperA : {obj.var_b}, {obj.fun_b()}")

class Level1 :
    var = 100
    def fun(self) :
        return 101

class Level2(Level1) :
    var = 200
    def fun(self) :
        return 201

class Level3(Level2) :
    pass

obj = Level3()
print(obj.var, obj.fun())

class Left :
    var = "L"
    var_left = "LL"
    def fun(self) :
        return "Left"

class Right :
    var = "R"
    var_right = "RR"
    def fun(self) :
        return "Right"

class Sub(Left, Right) :
    pass

obj = Sub()
print(obj.var, obj.var_left, obj.var_right, obj.fun())

class One :
    def do_it(self) :
        print("do_it from One")

    def doanything(self) :
        self.do_it()

class Two(One) :
    def do_it(self) :
        print("do_it from Two")

one = One()
two = Two()
print(one.doanything())
print(two.doanything())

import time 

class Tracks :
    def change_direction(self, left, on):
        print("tracks :", left, on)

class Wheels :
    def change_direction(self, left, on):
        print("wheels :", left, on)

class Vehicle :
    def __init__(self, controller):
        self.controller = controller

    def turn(self, left) :
        self.controller.change_direction(left, True)
        time.sleep(0.25)
        self.controller.change_direction(left, False)

wheeled = Vehicle(Wheels())
tracked = Vehicle(Tracks())
wheeled.turn(True)
tracked.turn(False)

from datetime import datetime

currentDateTime = datetime.now()
print(currentDateTime)
currentDateTime = currentDateTime.strftime("%d-%m-%Y %H-%M-%S")
print(currentDateTime)

class Top :
    def m_top(self) :
        print("top")

class Middle(Top) :
    def m_middle(self) :
        print("middle")

class Bottom(Top, Middle) :
    def m_bottom(self) :
        print("bottom")

class Top :
    def m_top(self) :
        print("top")

class Middle_Left(Top) :
    def m_middle(self) :
        print("middle-left")

class Middle_Right(Top) :
    def m_middle(self) :
        print("middle-right")

class Bottom(Middle_Left, Middle_Right) :
    def m_bottom(self) :
        print("bottom")
object = Bottom()
object.m_bottom()
object.m_middle()
object.m_top()

def reciprocal(n) :
    try :
        n = 1 / n
    except ZeroDivisionError :
        print("Division Failed!")
        n = None
    else :
        print("Everything was fine!")
    finally :
        print("It's time to say Goodbye!")
    return n
print(reciprocal(2))
print(reciprocal(0))

try :
    i = int("Hello")
except Exception as e :
    print(e)
    print(e.__str__())

def print_exception_tree(thisclass, nest = 0) :
    if nest > 1 :
        print("   |" * (nest - 1), end = "")
    if nest > 0 :
        print("   +---", end = "")
    print(thisclass.__name__)
    for subclass in thisclass.__subclasses__() :
        print_exception_tree(subclass, nest + 1)
print_exception_tree(BaseException)

def print_args(args) :
    lng = len(args)
    if lng == 0 :
        print("-")
    elif lng == 1 :
        print(args[0])
    else :
        print(str(args))

try :
    raise Exception
except Exception as e :
    print(e, e.__str__(), sep = " : ", end = " : ")
    print_args(e.args)

try :
    raise Exception("my exception")
except Exception as e :
    print(e, e.__str__(), sep = " : ", end = " : ")
    print_args(e.args)

try :
    raise Exception("my", "exception")
except Exception as e :
    print(e, e.__str__(), sep = " : ", end = " : ")
    print_args(e.args)

class MyZeroDivisionError(ZeroDivisionError) :
    pass

def do_the_division(mine):
    if mine :
        raise MyZeroDivisionError("some worse news")
    else :
        raise ZeroDivisionError("some bad news")

try :
    do_the_division(0)
except ZeroDivisionError :
    print("Division by zero")
except Exception :
    print("Parent Exception")

try :
    do_the_division(1)
except ZeroDivisionError :
    print("my division by zero")
except Exception :
    print("Original Division by zero")

class PizzaError(Exception):
    def __init__(self, pizza = 'unknown', message = "" ):
        Exception.__init__(self, message)
        self.pizza = pizza

class TooMuchCheeseError(PizzaError) :
    def __init__(self, pizza='unknown', cheese = '>100', message=""):
        PizzaError.__init__(self, pizza, message)
        self.cheese = cheese

def make_pizza(pizza, cheese):
    if pizza not in ['margerita', 'cappricciosa', 'calzone'] :
        raise PizzaError(pizza, "no such pizza on the menu")
    if cheese > 100 :
        raise TooMuchCheeseError(pizza, cheese, "too much cheese")
    print("Pizza ready!")

for (pz, ch) in [('calzone', 0), ('margerita', 110), ('mafia', 20)] :
    try :
        make_pizza(pz, ch)
    except TooMuchCheeseError as tmce :
        print(tmce, ':', tmce.cheese)
    except PizzaError as pe :
        print(pe, ':', pe.pizza)

मयूर = "Mayur"
mayur = "मयूर"

print(मयूर)
print(mayur)

the_string = "silly walks"
for x in range(len(the_string)):
    print(the_string[x], end = " ")

the_string = "silly walks"
for x in the_string:
    print(x, end = " ")

alpha = 'abcdef'
print(alpha[1:3])
print(alpha[3:])
print(alpha[:3])
print(alpha[3:-2])
print(alpha[-3:4])
print(alpha[::2])
print(alpha[1::2])

alphabet = 'abcdefghijklmnopqrstuvwxyz'
print('f' in alphabet)
print('F' in alphabet)
print('1' in alphabet)
print('ghi' in alphabet)
print('Xyz' in alphabet)

print('f' not in alphabet)
print('F' not in alphabet)
print('1' not in alphabet)
print('ghi' not in alphabet)
print('Xyz' not in alphabet)

alphabet = 'abcdefghijklmnopqrstuvwxyz'
del alphabet[0]
print(alphabet)
alphabet.append("A")
alphabet.insert(1, "q")

alphabet = "A" + alphabet
alphabet = alphabet + "Z"
print(alphabet)

print(min('aAbBcdZz'))
print(max('aAbBcdZz'))

t = 'The Knight who say "Ni!"'
print("[" + min(t) + "]")

t = [0, 1, 2]
print(min(t))

t = 'The Knight who say "Ni!"'
print("[" + max(t) + "]")

t = [0, 1, 2]
print(max(t))

print('aAbBcdZz'.index('b'))
print('aAbBcdZz'.index('Z'))
print('aAbBcdZz'.index('A'))
#print('aAbBcdZz'.index('M'))

str_var = "abcdefghi"
#str_var[0] = 'b'
print(str_var)
list_var = list(str_var)
print(list_var)

print('abcdefg'.count("a"))
print('abcdefg'.count("f"))'''

