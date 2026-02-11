#make a simple CALCULATOR!!!
num1=float(input("digit the first number"))
num2=float(input("the second"))
operation=input("choose an operation: 1=addition, 2=subtraction, 3=multiplication, 4=division")
if operacao == "1":
  print(num1+num2)
elif operacao == "2":
  print(num1-num2)
elif operacao == "3":
  print(num1*num2)
elif operacao == "4":
  print(num1/num2)
else:
  print("operation not found, try again.")
