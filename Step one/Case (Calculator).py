print("---------match/case-----------")
number1 = int(input("Enter number: "))
number2 = int(input("Enter number: "))

compute = input("Choose mathematical operator: +,*,-,/: ")

match compute:
  case "+":
    print(number1 + number2)
  case "*":
    print(number1 * number2)
  case "-":
    print(number1 - number2)
  case "/":
    print(number1 / number2)
  case "_":
     print("error")
