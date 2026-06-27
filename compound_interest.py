#creating a simnple compound io terest calculator
#using the while true loop for showing the statement until the required field

principle=0
time=0
rate=0

while True:
  principle=float(input("Enter principle amount: "))
  if principle ==0:
   print("principle can not be zero: ")
  else:
    break
while True:
  rate=float(input("Enter rate: "))
  if rate ==0:
   print("Rate can not be zero: ")
  else:
    break

while True:
  time=float(input("Enter time: "))
  if time ==0:
   print("Time can not be zero: ")
  else:
    break
  
compound_interest=principle*pow((1+rate/100), time)
print(f"Your final amount to be paid is ${compound_interest:.2f}")