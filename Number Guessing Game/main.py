#Number Guessing Game Code

import random

#Assigning a random value between 1-100
randomNum = random.randint(1, 100)

attempts=0 #Counting Attempts

while attempts<5:
   #Taking guess input from user 
   n=int(input("Enter Guessing Number between 1-100 :"))    

   if n == randomNum:
      print(f"Found Random Number: {randomNum} ")
      print("You Win !!")
      break
   elif randomNum > n: 
      print("Too Low !! Try Again ")
   else:
      print("Too High !! Try Again ")

   attempts += 1

else: 
     print("You Lose !!") 

print("Random Number was",randomNum)
print("Game Over!!")