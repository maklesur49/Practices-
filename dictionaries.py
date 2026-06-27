#creating a menu and adding the values to the cart to show the final amount
foods={
  "pizza":3.0,
  "popcorn":4.99,
  "burger":4,
  "french fries":4,
  "coca cola":3,
  "softi":2.99,
  "cold coffee":2

}
cart=[]
total=0


print("-------------MENU------------")
for key, value in foods.items():
 print(f"{key:15}: ${value:.2f}")
print("------------------------------")

while True:
  user=input("Enter the food item(q to quit): ").lower()
  if user =="q":
   print("order successful")
   break
  elif foods.get(user) is not None:
   cart.append(user) 
print()
print("Your cart value")    
for c in cart:
 price = foods.get(c)
 print(f"{c:10}: ${price:.2f}")

for food in cart:
 total += foods.get(food)
print("-------------------------")
print(f"Your total bill: ${total}")

 

 