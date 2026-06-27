#creating a shopping cart using lis[]
#using the append method to save the elements
#showing the results using for in range method

fruits=[]
prices=[]
total=0

while True:
  fruit=input("Enter fruit name(enter q to quit): ")
  if fruit.lower() == "q":
    break
  else:
    price=float(input("Enter the price $"))
  
  fruits.append(fruit)
  prices.append(price)


print()
print(f"------Your Cart------")
for fruit in fruits:
  print(fruit, end=" ")

for price in prices:
  total += price

print()
print(f"Your cart total is {total}")

