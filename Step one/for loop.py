# For loop:
print("-------------------string-------------------------------")
for x in "food":
  print(x)

print("-------------------int-------------------------------")
for x in range(1,11):
  print(x)

print("-------------------int (countdown)-------------------------------")
for x in reversed(range(1,11)): #Kaya may reverse para sa countdown
  print(x)

print("Happy new year")

print("-------------------int (count by 2 or any number)-------------------------------")
for x in range(1,11, 2):
  print(x)

print("-------------------int (for continue/ if else )-------------------------------")
for x in range(1,16):
  if x == 10:
    continue
  else:
    print(x)

print("-------------------int (for break/ if else)-------------------------------")
for x in range(1,16):
  if x == 10:
    break
  else:
    print(x)
  
print("-------------------string-------------------------------")
  
food = ["adobo", "sinigang", "tinola"]
for x in food:
  print(x)

print("-------------------int-------------------------------")
number = ["1","2","3"]
for x in number:
  print(x)


print("-------------------string-------------------------------")
  
food = ["adobo", "sinigang", "tinola"]
for x in food:
  print(x)
  if x == "sinigang":
     break

print("-------------------string-------------------------------")

food = ["adobo", "sinigang", "tinola"]
for x in food:
  if x == "adobo":
     break
  print(x)
