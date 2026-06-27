#creating a rock paper scissors game using random method

import random

options = ("rock","paper","scissors")

playing = True

while playing:

  user = None
  computer = random.choice(options)

  while user  not in options:
    user = input("Enter your choice(rock, paper, scissors): ")
    
  print(f"Computer: {computer}")
  print(f"You : {user}") 

  if user == computer:
    print("It's a tie!")
  elif user == "rock" and computer == " scissors":
    print("You win!")
  elif user == "scissors" and computer =="paper":
    print("You win!")
  elif user == "paper" and computer=="rock":
    print("You win!")
  else:
    print("You lose!")

  if not input("Play again(Y/N): ").lower()  =="y":
    playing = False
print("Thank You for palying!")