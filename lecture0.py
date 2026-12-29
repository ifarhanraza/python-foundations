#using print and input functions
input("What's your name?")    #using input function to take input from user
print("Hello, World")   #using print function to display word
#using variable to input value from user and then print it with a message
#ASk name from user
name=input("What's your name: ")
#Display name with a message Hello
print(f"Hello {name}")
#Display output without f string
print("Hello, ",end="")
print(name)
print("Hello " + name)  #using concentration sign to display output
#one more way to display output
print("Hello ",name)   #using comma to display output
print("Hello,", name,sep="???")
name=input("What's your name :").capitalize().strip()  #Here strip()method is usedto remove spaces
print(f"Hello, {name}")   #capitalize() method makes first letter
name=input("What's your name :").title().strip()
first,middle,last=name.split(" ")
print(f"Hello, {last}")   #title() method makes first letter of each word capital
x=int(input("Enter first number :"))
y=int(input("Enter second number :"))
print(x+y)
x=input("Enter first number:")
y=input("Enter second number:")
z=int(x)+int(y)
print(f"The sum of x and y is = {z}")
x=float(input("Enter first number :"))
y=float(input("Enter second number :"))
#print(round(x / y, 2))   #round() method is used to round off the value to 2 decimal places
def hello(user="Buddy"):
    print(f"Hello, {user}")
name=input("Enter you name :").strip().title()
hello(name)
def square(num):
      print(num * num)
n=int(input("Enter the number :"))
square(n)
def area(length,width):
     print(round(1/2*(length*width)))
l=float(input("Enter the length :"))   
w=float(input("Enter the width :"))
area(l,w)
def square(num):
     return num * num
print(square(5))
print(square(5) + 10)