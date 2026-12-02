print("-----------------------While loop (int)---------------------------")
#note sa variable name gagamitin dapat iisa lg ung gagamitin na variable name para hindi mag infinite loop at mag count sya ng maayos
ipon = 0

while ipon < 500:
  ipon = ipon + 100
  print("Sakto na: " + str(ipon))
  
print("Oks na")

print("-----------------------While loop (int)---------------------------")
num = int(input("Input number 1 to 10: "))
while num < 0 or num > 10:
  print(f"{num} is not valid")
  num = int(input("Input number 1 to 10: "))
print(f"You entered is {num}")


print("-----------------------While loop (string)---------------------------")
age = int(input("Enter your age:" ))

while age < 0: 
   print("Age can't be negative!")
   int(input("Enter your age:" ))

print(F"Your age is {age}")

print("-----------------------While loop (string)---------------------------")
name = input("Enter your name:" )


while name == "": #kaya double coat lg ung naka lagay dahil wla laman at kukunin sa input ung value nya
   print("you did not enter your name!")
   name = input("Enter your name: ")

print(F"Hello {name}")
print("-----------------------While loop (string)---------------------------")
food = input("Enter your favorite food (press q to quit):" )

while not food == "q": # Use "not" para kapag inenter si letter q mag q-quit siya sa loop
   print(f"Your fav food is {food}!")
   food = input("Enter your another favorite food (press q to quit):" )

print("Thank you, bye")
