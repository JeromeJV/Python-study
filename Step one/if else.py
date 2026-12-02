# IF ELSE:
# != — Hindi magkapareho (not equal)
# > — Mas malaki sa (greater than)
# < — Mas maliit sa (less than)
# >= — Mas malaki o kapareho (greater than or equal to)
# <= — Mas maliit o kapareho (less than or equal to)


print("|--------------------String--------------------|")

print("|---------if-----------|")
day = "monday"

if day == "monday":
  print("True")

print("|---------if else-----------|")
day = "monday"

if day == "Tuesday":
  print("True")
else:
  print ("False")
  
print("|--------------------int/float--------------------|")

print("|---------if-----------|")
num = 3

if num == 3:
  print("True")

print("|---------if else-----------|")
num = 2

if num > 3:
  print("True")
else:
  print("False")

# If elif else
# Calculator using if elif else
print("---------if/elif/else-----------")
number1 = float(input("Enter number: "))
number2 = float(input("Enter number: "))

compute = input("Choose mathematical operator: +, *, -, /: ")

if compute == "+":
    print(number1 + number2)
elif compute == "*":
    print(number1 * number2)
elif compute == "-":
    print(number1 - number2)
elif compute == "/":
    if number2 == 0:
        print("Cannot divide by zero")
    else:
        print(number1 / number2)
else:
    print("Invalid operator")
