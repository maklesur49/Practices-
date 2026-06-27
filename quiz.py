#creating a quiz using list, tuple 

questions=(
              ("1. Hottest planet"),
              ("2. Number of days in a week"),
              ("3. Number of months in year"),
              ("4. Number of days in a year"),
              ("5. Number of weeks in month")
)

options=(("A.Earth", "B.Mercury", "C.Pluto", "D.venus"),
        ("A.20", "B.35","C.7", "D.8"),
        ("A.12", "B.13","C.4", "D.2"),
        ("A.300", "B.365", "C.333","D.345 "),
        ("A.3","B.4","C.7","D.8"))

answer=("B","C","A","B","B")
guesses=[]
score=0
question_num=0

for question in questions:
  print("------------------")
  print(question)
  for option in options[question_num]:
    print(option) 
  
  guess=input("choose the option: ").upper()
  guesses.append(guess)
  if guess == answer[question_num]:
    score +=1
    print("Correct")
  else:
    print("Incorrect")
    print(f"Correct answer is {answer[question_num]}")

  question_num +=1

print()
print("--------------")
result=int((score/len(questions))*100)
print(f"Your result is {result}%")
print("--------------")

print("answers: ", end="")
for x in answer:
  print(x, end=" ")
print()

print("guesses: ", end="")
for guess in guesses:
  print(guess, end=" ")