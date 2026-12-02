print("--------------------------------------------------")
print("3 + 3")
print("3" + "3")
print(3 + 3)
print(3 / 3)
print("I am", 35, "years old.")

print("--------------------------------------------------")
x = 10
y = "jerome"
print(y)
print(x)
name = "Jerome "
age = 20
bday = "04/17/06 "
print(name)
print(age)
print(bday)
print(name, bday)
print(name + bday)
print(name, age, bday)

print("--------------------------------------------------")
x, y, z = "Orange", "Banana", "Cherry"
print(x)
print(y)
print(z)
fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print(x)
print(y)
print(z) 

x = "jerome"
def test():
  x = "Harvey"
  print("Python is " + x)

test()
print("Python is " + x) 

# INPUT
name = input("Enter your name: ")  #PARA SA TEXT O STRING
age = int(input("Enter your age: "))  #PARA SA NUMBER O INT
number = float(input("Enter number: "))  #PARA SA DECIMAL O FLOAT

# SAMPLE INPUT OUTPUT
print("---------String-----------")
name = input("Enter your name: ")
age = input("Enter your age: ")

print("------------------------------------")
print("Output")
print(name)
print(age)

print("---------Int-----------")
num1 = int(input("Enter number: "))
num2 = int(input("Enter number: "))

print(num1)
print(num2)
print("Addtion Answer: ", num1 + num2)
print("Multi Answer: ", num1 * num2)
print("Divide Answer: ", num1 /num2)
print("Minus Answer: ", num1 - num2)

print("---------Float-----------")
num1 = float(input("Enter number: "))
num2 = float(input("Enter number: "))

print(num1)
print(num2)
print("Addtion Answer: ", num1 + num2)
print("Multi Answer: ", num1 * num2)
print("Divide Answer: ", num1 /num2)
print("Minus Answer: ", num1 - num2)
