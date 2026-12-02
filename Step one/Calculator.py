print("---------Calculator-----------")
num1 = int(input("Enter number: "))
num2 = int(input("Enter number: "))
print("------------------------------")
compute = input("Choose mathematical operator: +,*,-,/ (press q to quit) :  ")


while compute != "q":
    while compute not in ["+", "*", "-", "/"]:
        print("Invalid operator")
        compute = input("Choose mathematical operator: +,*,-,/ (press q to quit) :  ")
        if compute == "+":
            print("Output:", num1 + num2)
        elif compute == "*":
            print("Output:", num1 * num2)
        elif compute == "-":
            print("Output:", num1 - num2)
        elif compute == "/":
            print("Output:", num1 / num2)
        else:
            print("Invalid operator")
        
        num1 = int(input("Enter number: "))
        num2 = int(input("Enter number: "))
        compute = input("Choose mathematical operator: +,*,-,/ (press q to quit):  ")
print("Thank you, bye")