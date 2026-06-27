#creating a program to check the bmi of a person
#using simple while and if loop
#displaying the inpurt until user gives correct input

weight=0
height=0

while True:
  weight=int(input("Enter youyr body weight in kg: "))
  if weight <=0:
    print("Enter a valid body weight in kg")
  else:
    break

while True:
  height=float(input("Enter your height in meter: "))
  if height <= 0:
    print("Enter a valid body height in meter")
  else:
    break

bmi= weight / pow(height, 2)
print(f"Your body mass index is {bmi: .2f}!")