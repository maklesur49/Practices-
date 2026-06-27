#taking the input from the user and checking the following conditions if true #or not
#take user input
#username should not more than 12 characters
#it should not contyain any spaces 
#it shpuld not contain any numbers 

user_name = input("Please enter your username: ")

#conditions for checking
if len(user_name) >12:
  print("Your name should not be more than 12 characters")
elif not user_name.find(" ") ==-1:
  print("user name should not contain any spaces")
elif not user_name.isalpha():
  print("user name should not contain any number")
else:
  print(f"Your user name is {user_name}")
