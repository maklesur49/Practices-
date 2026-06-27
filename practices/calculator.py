#creating a simple calculator using if else statments

query = input("enter the operator(+,-,*,/): ")
num1 = float(input("Enter number 1: "))
num2 = float(input("Enter number 2: "))

#creating the if else statements for different operations
if query =="+":
  result=(num1+num2)
  print(round(result, 3))
elif query=="-":
  result=(num1-num2)
  print(round(result, 3))
elif query =="*":
  result=(num1*num2)
  print(round(result, 3))
elif query =="/":
  result=(num1/num2)
  print(round(result, 3))
else:
  print(f"The {query} is not an operator!")